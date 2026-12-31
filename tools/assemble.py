"""Import the missing dev tasks' deliverables from this repo's own Actions artifacts.

Runs inside GitHub Actions. Public repo: print task ids, rewards and counts only, never content.
Per missing task it takes the newest artifact whose run ended "ok" with a reward and is not an
audit run (newest, not best score). Trajectories are never kept.
"""
import hashlib, io, json, os, pathlib, re, shutil, subprocess, sys, tempfile, zipfile

repo = os.environ["GITHUB_REPOSITORY"]
entry = pathlib.Path(sys.argv[1]).resolve()
kit = pathlib.Path(sys.argv[2]).resolve()
out = pathlib.Path(sys.argv[3]).resolve()
# App-state deliverables (app/tools/ dumps, hidden folders) carry task data. They are never put in the public-bound
# set: they go to a second entry copy that is pushed only while this repo is private.
held_entry = pathlib.Path(sys.argv[4]).resolve() if len(sys.argv) > 4 else None


def gh(path):
    return subprocess.run(["gh", "api", path], check=True, capture_output=True).stdout


present = json.loads((entry / "artifacts/manifest.json").read_text())["tasks"]
have = {t for t, v in present.items() if v.get("ended") == "ok"}  # a run that ended badly may be replaced
arts = json.loads(gh(f"repos/{repo}/actions/artifacts?per_page=100"))["artifacts"]
arts = sorted((a for a in arts if not a["expired"] and a["name"].startswith("artifacts-")),
              key=lambda a: a["created_at"], reverse=True)
chosen, held, checked = {}, {}, []
later = []  # ran to the end but has no grade (grader quota): used only if no graded run exists
work = pathlib.Path(tempfile.mkdtemp())
def consider(a, ungraded):
    task = a["name"][len("artifacts-"):]
    if task in have or task in chosen or task in held or (ungraded and task in present):
        return
    blob = gh(f"repos/{repo}/actions/artifacts/{a['id']}/zip")
    digest = "sha256:" + hashlib.sha256(blob).hexdigest()
    if a.get("digest") and a["digest"] != digest:
        sys.exit(f"digest mismatch for artifact {a['id']}")
    dest = work / f"{a['id']}-{int(ungraded)}"
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        for n in z.namelist():
            # only the exported deliverables; task folders and traces are never extracted
            if n.startswith("harness/artifacts/") and not n.endswith("/trajectory.json"):
                z.extract(n, dest)
        audit = any(n == "ple-kit/status.log" and b"audit:" in z.read(n) for n in z.namelist())
    mf = dest / "harness/artifacts/manifest.json"
    info = json.loads(mf.read_text())["tasks"].get(task) if mf.is_file() else None
    # upload-artifact drops hidden folders by default: a task whose listed files are not all there
    # (app-state deliverables) is incomplete, and its file list names task files. Leave it out.
    lost = info and any(not (mf.parent / task / "files" / f).is_file() for f in info.get("files", {}))
    graded = bool(info) and info.get("reward") is not None
    why = dict(manifest=bool(info), ended=info and info.get("ended"), graded=graded,
               files=len(info.get("files", {})) if info else 0, lost=bool(lost), audit=audit)
    # second pass (`ungraded`): no clean graded run exists, so take any run that left files, and record how it ended
    usable = bool(info) and ((info.get("ended") == "ok" and graded) or (ungraded and bool(info.get("files"))))
    if audit or lost or not usable:
        if not ungraded:
            checked.append({"task": task, "artifact": a["id"], "used": False, **why})
            later.append(a)
        return
    # app state = the tool/app data dumps and hidden folders; ordinary outputs can also sit under app/files/
    state = any(f.startswith("app/tools/") or "/." in "/" + f for f in info.get("files", {}))
    target = held_entry if state else entry
    if target is None:
        checked.append({"task": task, "artifact": a["id"], "used": False, "why": "app state, repo public"})
        return
    r = subprocess.run(["uv", "run", "python", "-m", "kit", "artifacts", str(target), "--from", str(dest / "harness")],
                       cwd=kit, capture_output=True, text=True)
    if not (target / "artifacts" / task).is_dir():
        sys.exit(f"import failed for {task} (rc={r.returncode})")
    model = json.loads(mf.read_text())["harness"].get("model_api")
    (held if state else chosen)[task] = {"artifact": a["id"], "run": a["workflow_run"]["id"], "created": a["created_at"],
                    "sha256": digest, "reward": info.get("reward"), "model": model, "ended": info.get("ended")}


for a in arts:
    consider(a, False)
for a in later:
    consider(a, True)

for root in filter(None, (entry, held_entry)):
    for t in root.glob("artifacts/*/trajectory.json"):
        t.unlink()

# key-pattern scan, looking inside zipped office files too
KEY = re.compile(rb"AIza[0-9A-Za-z_\-]{35}|hf_[A-Za-z0-9]{30,}|AQ\.[A-Za-z0-9_\-]{40,}|gh[ps]_[A-Za-z0-9]{36}|sk-[A-Za-z0-9_\-]{32,}")
hits = 0
for f in [p for root in filter(None, (entry, held_entry)) for p in (root / "artifacts").rglob("*")]:
    if not f.is_file():
        continue
    blobs = [f.read_bytes()]
    if zipfile.is_zipfile(f):
        with zipfile.ZipFile(f) as z:
            blobs += [z.read(n) for n in z.namelist()]
    hits += sum(bool(KEY.search(b)) for b in blobs)
if hits:
    sys.exit(f"key pattern found in {hits} place(s); nothing pushed")

r = subprocess.run(["uv", "run", "python", "-m", "kit", "artifacts", str(entry)], cwd=kit, capture_output=True, text=True)
summary = [l for l in r.stdout.splitlines() if "dev tasks usable" in l]
print(f"kit artifacts rc={r.returncode}", *summary, sep="\n")
fmt = lambda v: "ungraded" if v is None else f"{v:.3f}"
for c in checked:
    print("skipped", c)
for t, c in sorted(chosen.items()):
    print(f"{t}\t{fmt(c['reward'])}\t{c['artifact']}\t{c['model']}\t{c['ended']}")
print(f"imported {len(chosen)}; skipped candidates {len(checked)}; total tasks {len(json.loads((entry / 'artifacts/manifest.json').read_text())['tasks'])}")
for t, c in sorted(held.items()):
    print(f"held\t{t}\t{fmt(c['reward'])}\t{c['artifact']}")
if held:
    shutil.copytree(held_entry / "artifacts", out.parent / "held" / "artifacts")
    (out.parent / "held" / "selection.json").write_text(json.dumps(held, indent=1))
shutil.copytree(entry / "artifacts", out / "artifacts")
(out / "selection.json").write_text(json.dumps({"rc": r.returncode, "summary": summary, "chosen": chosen, "skipped": checked}, indent=1))
