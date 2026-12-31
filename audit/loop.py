"""Harness side of the audit: run audit.py inside the task container and give only the flags back to the worker.

`session` needs `await exec(cmd, timeout_sec=...) -> {"output": str}`. `worker` needs `await run(resume=text)` and the
attributes `turns`, `max_turns`, `finish_margin`. Best effort: any failure leaves the deliverables as they were.
"""
import base64
import json
import os
import shlex

HOME = "/tmp/verify"
MAX_ROUNDS = 2          # repair rounds, on top of the first audit
TURNS_PER_ROUND = 8     # turn budget for each repair
MAX_FLAGS = 20          # flags quoted back to the worker
DELIVERABLE_EXT = ("docx", "xlsx", "md", "txt", "csv", "pdf", "zip", "html")

LEDGER_TEXT = """

Evidence ledger: before you finish, write /tmp/verify/claims.json listing every causal claim and every conclusion in \
your deliverables and final answer: {"claims": [{"claim": "<the sentence>", "source": "<input file path>", "quote": \
"<verbatim text from that file that shows it>"}, {"claim": "<the sentence>", "calc": "c1"}], "calcs": [{"id": "c1", \
"expr": "12.5*4", "value": 50}]}. Quote input files only, never your own deliverables. If you cannot point to \
evidence for a cause, do not state one: write that it is not determined from the record. Never sign, date or mark as \
reviewed on behalf of any person; leave those fields blank and marked pending."""

REPAIR = """An automatic audit of your deliverables raised these flags. They are candidates, not proven errors.
For each: if it is a real problem, fix only that place (recompute with code; delete an unsupported cause or say it is \
not determined; blank a signature or review you cannot vouch for; define or remove a symbol; add the unit). If it is \
a false alarm, leave the text unchanged. Do not rewrite anything that was not flagged. Keep claims.json in step.

{flags}

Then reply with your updated summary of deliverables."""


async def sh(session, cmd, timeout=60):
  return str((await session.exec(cmd, timeout_sec=timeout)).get("output", ""))


async def write_file(session, path, data: bytes):
  b64 = base64.b64encode(data).decode()
  await sh(session, f"mkdir -p {HOME} && : > {path}.b64")
  for i in range(0, len(b64), 8000):
    await sh(session, f"printf %s {b64[i:i + 8000]} >> {path}.b64")
  await sh(session, f"base64 -d {path}.b64 > {path} && rm {path}.b64")


async def start(session):
  """Call before any work: uploads the auditor and marks the time so only new or changed files are audited."""
  with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit.py"), "rb") as f:
    await write_file(session, f"{HOME}/audit.py", f.read())
  await sh(session, f"rm -f {HOME}/claims.json; touch {HOME}/start")


async def deliverables(session, roots):
  names = " -o ".join(f"-name '*.{e}'" for e in DELIVERABLE_EXT)
  cmd = (f"find {' '.join(map(shlex.quote, roots))} -xdev -type f -newer {HOME}/start \\( {names} \\) "
         f"-not -path '{HOME}/*' -not -path '/tmp/notes/*' -not -path '*/node_modules/*' -not -path '*/.*' 2>/dev/null | head -40")
  return sorted({os.path.normpath(l.strip()) for l in (await sh(session, cmd)).splitlines() if l.strip()})


async def run_audit(session, files, root):
  quoted = " ".join(map(shlex.quote, files))
  # the result goes to a file and is read back in pieces, because command output may be cut off
  await sh(session, f"python3 -I {HOME}/audit.py --json --ledger {HOME}/claims.json --root {shlex.quote(root)} "
                    f"{quoted} > {HOME}/result.json 2>{HOME}/error.txt", timeout=120)
  text, offset = "", 1
  while offset < 400_000:
    piece = (await sh(session, f"tail -c +{offset} {HOME}/result.json | head -c 9000 | base64 -w0")).strip()
    if not piece:
      break
    chunk = base64.b64decode(piece.split()[-1])
    text += chunk.decode("latin-1")
    offset += len(chunk)
  return json.loads(text.encode("latin-1").decode("utf-8"))


async def audit_and_repair(session, worker, summary, time_for, root=".", roots=None, log=lambda e: None):
  """Returns the (possibly updated) summary. Logs flag counts for every round, so each run is its own before/after."""
  roots = roots or [root]
  for round_no in range(MAX_ROUNDS + 1):
    try:
      files = await deliverables(session, roots)
      await write_file(session, f"{HOME}/final_answer.md", (summary or "").encode())
      result = await run_audit(session, files + [f"{HOME}/final_answer.md"], root)
    except Exception as e:  # the audit must never break a run
      log({"role": "audit", "round": round_no, "error": repr(e)[:300]})
      return summary
    log({"role": "audit", "round": round_no, "files": len(files), "counts": result["counts"],
         "unread": len(result["unread"]), "claims_skipped": len(result.get("claims_skipped", []))})
    flags = result["flags"]
    if not flags or round_no == MAX_ROUNDS or not time_for(240):
      return summary
    order = ["GARBLED", "RATE", "ARITH", "SUM", "UNIT_CONV", "CONSISTENCY", "SIGNATURE", "BAD_EVIDENCE",
             "UNDEF_SYMBOL", "NO_UNIT", "CLAIM"]
    flags.sort(key=lambda f: order.index(f["type"]))
    lines = [f"{i}. [{f['type']}] {f['file']}: {f['why']}\n   > {f['text']}" for i, f in enumerate(flags[:MAX_FLAGS], 1)]
    if files:  # keep a copy, so a repair cannot lose a deliverable
      await sh(session, f"mkdir -p {HOME}/backup && cp --parents {' '.join(map(shlex.quote, files))} {HOME}/backup/")
    worker.finish_margin = 180
    if worker.max_turns:
      worker.turns = max(0, worker.max_turns - TURNS_PER_ROUND)
    try:
      summary = await worker.run(resume=REPAIR.format(flags="\n".join(lines))) or summary
    finally:
      for f in files:  # restore a deliverable that the repair removed or emptied
        full = f if f.startswith("/") else os.path.join(root, f)
        await sh(session, f"test -s {shlex.quote(f)} || cp {shlex.quote(HOME + '/backup/' + full.lstrip('/'))} "
                          f"{shlex.quote(f)} 2>/dev/null")
  return summary
