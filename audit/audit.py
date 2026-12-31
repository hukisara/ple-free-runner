#!/usr/bin/env python3
"""Deterministic pre-"done" audit of engineering deliverables. Standard library only, no model calls.

  python3 audit.py [--ledger claims.json] [--root DIR] [--json] FILE...

Flags are candidates for the author to check, not proof of error. Checks are generic: nothing here
depends on a task, a file name, a clause number or an answer.

Types
  ARITH         a written "a x b = c" that does not compute
  UNIT_CONV     "H hours M minutes (X min)" that disagrees with itself
  RATE          a table row or sentence that contradicts a stated "N <unit> per <unit>" rate
  SUM           a total row that is not the sum of the rows above it
  CONSISTENCY   one labelled quantity given two different values
  UNDEF_SYMBOL  an equation using symbols the document never defines
  NO_UNIT       a physical quantity in a table with no unit
  SIGNATURE     a signature, review or approval attributed to a person
  CLAIM         a causal or concluding sentence with no verified evidence in the ledger
  BAD_EVIDENCE  a ledger entry whose quote or calculation does not check out
  GARBLED       text damaged while writing: shell expansion ate "$..." or a "\\t" became a tab

Ledger (written by the author of the deliverables):
  {"claims": [{"claim": "<sentence>", "source": "<input file>", "quote": "<verbatim text in it>"},
              {"claim": "<sentence>", "calc": "c1"}],
   "calcs":  [{"id": "c1", "expr": "12.5*4", "value": 50}]}
A verified quote shows the evidence exists. It does not show that the evidence supports the claim.
"""
from __future__ import annotations

import argparse
import ast
import csv
import io
import json
import math
import operator
import os
import re
import sys
import zipfile
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
X = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
MAX_BYTES = 8_000_000
MAX_CLAIMS = 8
TEXT_EXT = {".md", ".txt", ".rst", ".html"}
READABLE = TEXT_EXT | {".docx", ".xlsx", ".csv", ".pdf", ".zip", ".json"}


# ---------------------------------------------------------------- extraction
class Doc:
  def __init__(self, name):
    self.name, self.paras, self.tables, self.unread = name, [], [], []

  def text(self):
    rows = [" | ".join(r) for t in self.tables for r in t]
    return "\n".join(self.paras + rows)


def _docx(data, doc):
  z = zipfile.ZipFile(io.BytesIO(data))
  body = ET.fromstring(z.read("word/document.xml")).find(W + "body")
  text = lambda el: "".join((n.text or "") if n.tag == W + "t" else " " for n in el.iter()
                            if n.tag in (W + "t", W + "tab", W + "br")).strip()

  def walk(el):
    for child in el:
      if child.tag == W + "p":
        if text(child):
          doc.paras.append(text(child))
      elif child.tag == W + "tbl":
        rows = []
        for tr in child.findall(W + "tr"):
          rows.append([" ".join(filter(None, (text(p) for p in tc.iter(W + "p")))) for tc in tr.findall(W + "tc")])
        doc.tables.append(rows)
      else:
        walk(child)

  walk(body)


def _xlsx(data, doc):
  z = zipfile.ZipFile(io.BytesIO(data))
  shared = []
  if "xl/sharedStrings.xml" in z.namelist():
    for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(X + "si"):
      shared.append("".join(t.text or "" for t in si.iter(X + "t")))
  for name in sorted(n for n in z.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml$", n)):
    rows = []
    for row in ET.fromstring(z.read(name)).iter(X + "row"):
      cells = {}
      for c in row.findall(X + "c"):
        col = 0
        for ch in re.match(r"[A-Z]*", c.get("r", "A")).group():
          col = col * 26 + ord(ch) - 64
        v = c.find(X + "v")
        if c.get("t") == "s" and v is not None:
          value = shared[int(v.text)]
        elif c.get("t") == "inlineStr":
          value = "".join(t.text or "" for t in c.iter(X + "t"))
        else:
          value = (v.text or "") if v is not None else ""
        cells[max(col, 1)] = value
      if cells:
        rows.append([cells.get(i, "") for i in range(1, max(cells) + 1)])
    if rows:
      doc.tables.append(rows)


def _plain(data, doc, ext):
  s = data.decode("utf-8", "replace")
  if ext == ".csv":
    doc.tables.append([row for row in csv.reader(io.StringIO(s))])
    return
  table = []
  for line in s.splitlines() + [""]:
    line = line.strip()
    if line.startswith("|") and line.endswith("|"):
      cells = [c.strip(" *`") for c in line.strip("|").split("|")]
      if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
        table.append(cells)
      continue
    if table:
      doc.tables.append(table)
      table = []
    if line:
      doc.paras.append(line.replace("**", "").replace("`", ""))


def _pdf(data, doc):
  try:
    import pypdf  # optional
    for page in pypdf.PdfReader(io.BytesIO(data)).pages:
      doc.paras += [l.strip() for l in (page.extract_text() or "").splitlines() if l.strip()]
  except Exception:
    doc.unread.append(doc.name)


def load(name, data=None, depth=0):
  """Returns the Docs inside one file (a zip yields one per readable member)."""
  if data is None:
    if os.path.getsize(name) > MAX_BYTES:
      d = Doc(name)
      d.unread.append(name)
      return [d]
    with open(name, "rb") as f:
      data = f.read()
  ext = os.path.splitext(name)[1].lower()
  doc = Doc(name)
  try:
    if ext == ".zip" and depth < 2:
      out = []
      z = zipfile.ZipFile(io.BytesIO(data))
      for info in z.infolist():
        if not info.is_dir() and info.file_size <= MAX_BYTES:
          out += load(f"{name}!{info.filename}", z.read(info), depth + 1)
      return out
    if ext == ".docx":
      _docx(data, doc)
    elif ext == ".xlsx":
      _xlsx(data, doc)
    elif ext == ".pdf":
      _pdf(data, doc)
    elif ext in TEXT_EXT | {".csv", ".json"}:
      _plain(data, doc, ext)
    else:
      doc.unread.append(name)
  except Exception:
    doc.unread.append(name)
  return [doc]


# ---------------------------------------------------------------- numbers and units
NUM = r"(?<![\w.])-?\d{1,3}(?:,\d{3})+(?:\.\d+)?|(?<![\w.])-?\d+(?:\.\d+)?"
UNIT_WORDS = {
    "s": "s", "sec": "s", "secs": "s", "second": "s", "seconds": "s", "min": "min", "mins": "min", "minute": "min",
    "minutes": "min", "h": "h", "hr": "h", "hrs": "h", "hour": "h", "hours": "h", "day": "day", "days": "day"}
UNITS = (r"(?:m³/s|m/s|L/s|%|°[CF]?|\$|USD|in|ft|mm|cm|m|km|m²|m³|sf|sq ft|CY|cy|kg|lb|lbs|kip|kips|N|kN|MN|Pa|kPa|MPa|psi|psf|pcf|ksi|"
         r"s|sec|seconds?|min|minutes?|h|hr|hours?|days?|W|kW|MW|kWh|MWh|V|kV|A|kA|VA|kVA|MVA|Hz|K|rpm|gpm|cfm|L|gal|"
         r"fps|fpm|tons?|BTU|Btu|MBH|dB|lux|fc)")
UNIT_RE = re.compile(r"(?<![A-Za-z])" + UNITS + r"(?![A-Za-z])")
CAL = re.compile(r"\d{1,4}[/-]\d{1,2}[/-]\d{1,4}|\d{1,2}:\d{2}")


def num(s):
  return float(s.replace(",", ""))


def half_ulp(s):
  s = s.replace(",", "")
  return 0.5 * 10 ** -len(s.split(".")[1]) if "." in s else 0.5


def rel_err(s):
  """Relative rounding error of an operand; whole numbers are taken as exact."""
  return half_ulp(s) / abs(num(s)) if "." in s and num(s) else 0.0


def sentences(doc):
  for p in doc.paras:
    for s in re.split(r"(?<=[.!?。])\s+(?=[A-Z(•\d])|(?<=。)", p):
      if s.strip():
        yield s.strip()


def plain_math(s):
  s = re.sub(r"\s*(?:\\|\t)(?:times|imes)\b\s*", " × ", s)
  s = re.sub(r"\s*\\cdot\b\s*", " · ", s)
  s = re.sub(r"(?:\\|\t)(?:text|ext)\{([^{}]*)\}", r"\1", s)
  return s.replace("$", "") if "=" in s else s


GARBLE = [
    (re.compile(r"/usr/bin/(?:ba)?sh\b"), "the shell's own path inside the text ($0 was expanded)"),
    (re.compile(r"(?<=[\s(])(?<!\d )(?<!\d, ),\d{3}\b(?!,)"), "an amount that lost its leading digits"),
    (re.compile(r"\t(?:imes|ext\{|heta|au\b)"), "a LaTeX command turned into a tab"),
]


def check_garbled(doc):
  text = doc.text()
  for rx, what in GARBLE:
    hits = list(rx.finditer(text))
    if hits:
      m = hits[0]
      yield ("GARBLED", text[max(0, m.start() - 60):m.end() + 40].replace("\n", " "), f"{what} ({len(hits)} place(s))")


def segments(doc):
  """Sentences and table rows: the spans within which numbers are taken to belong together."""
  yield from sentences(doc)
  for t in doc.tables:
    for r in t:
      yield " | ".join(r)


# ---------------------------------------------------------------- numeric checks
OPS = {"×": "*", "*": "*", "·": "*", " x ": "*", "/": "/", "÷": "/", "+": "+", "−": "-", " - ": "-"}
OP = r"(?:\s*[×*·/÷+−]\s*|\s+[x-]\s+)"
TERM = rf"(?:{NUM})(?:\s?{UNITS}(?![A-Za-z]))?"
EXPR = re.compile(rf"(?<![\^√_])((?:{TERM})(?:{OP}(?:{TERM}))+)\s*(=|≈)\s*\$?({NUM})")


def check_arith(doc):
  for seg in map(plain_math, segments(doc)):
    for m in EXPR.finditer(seg):
      before = seg[:m.start()].rstrip()
      if before.endswith(("×", "*", "·", "/", "÷", "+", "−", "-", "(", ")", "^")):
        continue  # only part of a longer expression
      expr = UNIT_RE.sub("", m.group(1))
      nums = re.findall(NUM, expr)
      py = expr.replace(",", "")
      for k, v in OPS.items():
        py = py.replace(k, v)
      try:
        value = safe_eval(py)
      except Exception:
        continue
      stated = m.group(3)
      if "%" in seg[m.end():m.end() + 2]:
        value *= 100 if abs(value) <= 1.5 else 1
      spread = (sum(half_ulp(n) for n in nums if "." in n) if re.search(r"[+−]| - ", m.group(1))
                else abs(value) * sum(rel_err(n) for n in nums))
      tol = half_ulp(stated) * 1.05 + spread + abs(value) * (0.02 if m.group(2) == "≈" else 0.0005)
      if abs(value - num(stated)) > tol:
        yield ("ARITH", seg, f"{m.group(1).strip()} computes to {value:.6g}, written {stated}")


HM = re.compile(rf"({NUM})\s*(?:hours?|hrs?|h)\s*(?:({NUM})\s*(?:minutes?|mins?|m))?\s*\(\s*({NUM})\s*(?:minutes?|mins?)\b")


def check_conv(doc):
  for seg in segments(doc):
    for m in HM.finditer(seg):
      a = num(m.group(1)) * 60 + num(m.group(2) or "0")
      if abs(a - num(m.group(3))) > (0.51 if m.group(2) else 3.0) + half_ulp(m.group(3)):
        yield ("UNIT_CONV", seg, f"{m.group(0).strip()}) : {a:g} min vs {m.group(3)} min")


def unit_key(word):
  return UNIT_WORDS.get(word.lower(), word.lower().rstrip("s") or word.lower())


RATE = re.compile(rf"({NUM})\s+([A-Za-z]+)\s+per\s+(?:(?:simulated|linear|square|cubic|installed)\s+)?([A-Za-z]+)\b")


def values_in(seg, unit):
  words = [w for w, k in UNIT_WORDS.items() if k == unit] or [unit, unit + "s"]
  alt = "|".join(sorted(map(re.escape, words), key=len, reverse=True))
  return re.findall(rf"({NUM})\s?(?:{alt})(?![A-Za-z])", seg)


def check_rate(doc):
  rates = {}
  for seg in segments(doc):
    for m in RATE.finditer(seg):
      a, b = unit_key(m.group(2)), unit_key(m.group(3))
      if a != b:
        rates.setdefault((a, b), {})[m.group(1)] = seg
  for (a, b), stated in rates.items():
    if len(stated) != 1:
      continue  # two rates for one pair of units: ambiguous
    rate = next(iter(stated))
    for seg in segments(doc):
      if RATE.search(seg):
        continue
      plain = HM.sub(lambda m: f"{m.group(3)} min", seg)  # "H hours M minutes (X min)" is one value
      xs, ys = values_in(plain, b), values_in(plain, a)
      if len(xs) != 1 or len(ys) != 1:
        continue
      want = num(xs[0]) * num(rate)
      tol = half_ulp(ys[0]) * 1.05 + want * (rel_err(rate) + rel_err(xs[0]) + 0.0005)
      if abs(want - num(ys[0])) > tol:
        yield ("RATE", seg, f"{xs[0]} {b} x {rate} {a}/{b} = {want:.6g} {a}, written {ys[0]}")


TOTAL = re.compile(r"^\W*(?:(?:grand|sub)\s*-?\s*)?(?:total|sum|合計|小計|計)\s*(?:\([^)]*\))?\W*$", re.I)
CELL = re.compile(rf"^\s*\$?\s*({NUM})\s*({UNITS})?\s*$")


def check_sum(doc):
  for t in doc.tables:
    start = 1
    for i, row in enumerate(t):
      if not row or not TOTAL.search(row[0]):
        continue
      for col in range(1, len(row)):
        total = CELL.match(row[col])
        parts = [CELL.match(r[col]) if col < len(r) else None for r in t[start:i]]
        parts = [p for p in parts if p]
        if not total or len(parts) < 2 or len(parts) < (i - start) * 0.7:
          continue
        if {p.group(2) for p in parts} - {total.group(2), None}:
          continue
        s = sum(num(p.group(1)) for p in parts)
        tol = half_ulp(total.group(1)) * 1.05 + sum(half_ulp(p.group(1)) for p in parts if "." in p.group(1))
        if abs(s - num(total.group(1))) > tol:
          yield ("SUM", " | ".join(row), f"column {col + 1}: rows add to {s:.6g}, total says {total.group(1)}")
      start = i + 1


SYMBOL_ASSIGN = re.compile(rf"(?<![\w/*·×+−-])([A-Za-zΔρμτσγηφ][A-Za-z]{{0,3}}(?:_[A-Za-z0-9,]+|[₀-₉∞*]+)?)\s*=\s*({NUM})\s*({UNITS})?(?!\w|\.\d)(?!\s*[×*·/÷+−^])")


def check_consistency(docs):
  seen = {}
  for doc in docs:
    for t in doc.tables:
      if not t or max(len(r) for r in t) != 2:
        continue
      for row in t:
        m = len(row) == 2 and CELL.match(row[1])
        label = re.sub(r"\W+", " ", row[0]).strip().lower() if row else ""
        if m and m.group(2) and len(label) > 3:
          seen.setdefault((label, m.group(2)), []).append((m.group(1), " | ".join(row), doc))
    for seg in segments(doc):
      for m in SYMBOL_ASSIGN.finditer(seg):
        if m.group(3) and (len(m.group(1)) > 1 and ("_" in m.group(1) or not m.group(1).isalpha())):
          seen.setdefault((m.group(1), m.group(3)), []).append((m.group(2), seg, doc))
  for (label, unit), items in seen.items():
    first = items[0]
    for value, seg, doc in items[1:]:
      if abs(num(value) - num(first[0])) > half_ulp(value) + half_ulp(first[0]):
        yield doc, ("CONSISTENCY", seg, f"'{label}' is {first[0]} {unit} in one place and {value} {unit} in another")
        break


GREEK = "αβγδεζηθλμνξρστφχψωΔΣΦΨΩ"
SYM = rf"(?<![A-Za-z{GREEK}])[A-Za-z{GREEK}](?:\u0307|\u0304)?(?:_\{{?[A-Za-z0-9,]+\}}?|[₀-₉ₐ-ₜ∞]+|[a-z](?![A-Za-z]))?\*?(?![A-Za-z{GREEK}])"
FORMULA = re.compile(rf"(?<![A-Za-z])((?:{SYM}))\s*=\s*([^=;|]*?(?:√|\^|[⁰¹²³⁻]|·|×)[^=;|]*?)(?=$|=|;|\||,\s|\.\s|\.$)")
CONSTANTS = {"g", "e", "π"}


def check_symbols(doc):
  text = doc.text()
  done = set()
  for seg in segments(doc):
    for m in FORMULA.finditer(seg):
      rhs = re.sub(rf"(?<=\d)\s*(?:\\text\{{)?\s*{UNITS}(?![A-Za-z_])\}}?(?:\^\{{?\d\}}?|[²³])?", " ", plain_math(m.group(2)))
      rhs = re.sub(r"\b(?:sqrt|min|max|log|ln|exp|sin|cos|tan)\b", " ", rhs)
      if len(re.findall(r"[A-Za-z]{4,}", rhs)) > 1:
        continue  # prose, not an equation
      missing = []
      for s in dict.fromkeys(re.findall(SYM, rhs)):
        if s in CONSTANTS or s == "x":
          continue
        q = re.escape(s)
        defined = re.search(
            rf"(?<![\w*]){q}(?![\w*])\s*(?:=|:|is\b|denotes\b|=)|\bwhere\b[^.]{{0,200}}(?<![\w*]){q}(?![\w*])|"
            rf"(?:diameter|length|height|width|area|load|rate|density|velocity|temperature|pressure|force|moment|flow|"
            rf"coefficient|factor|depth|span|stress|power|current|voltage)\s*,?\s*\(?{q}(?![\w*])", text, re.I if len(s) > 2 else 0)
        if not defined:
          missing.append(s)
      key = (m.group(1), tuple(missing))
      if missing and key not in done:
        done.add(key)
        yield ("UNDEF_SYMBOL", seg, f"{m.group(1)} = ... uses {', '.join(missing)}, never defined in this document")


QUANTITY = re.compile(r"\b(?:time|duration|period|load|force|moment|stress|strength|pressure|temperature|length|height|width|depth|"
                      r"thickness|diameter|area|volume|flow|velocity|speed|mass|weight|density|power|energy|current|voltage|"
                      r"frequency|capacity|deflection|settlement|spacing)\b", re.I)
UNITLESS = re.compile(r"ratio|factor|coefficient|index|number|no\.|count|id\b|%|percent|fraction", re.I)


def check_units(doc):
  for t in doc.tables:
    if len(t) < 2:
      continue
    header = t[0]
    for row in t[1:]:
      for col in range(1, len(row)):
        if not re.fullmatch(rf"\s*(?:{NUM})\s*", row[col]) or re.fullmatch(r"\s*0(\.0+)?\s*", row[col]):
          continue
        head = header[col] if col < len(header) else ""
        context = f"{row[0]} {head}"
        if not QUANTITY.search(context) or UNITLESS.search(context):
          continue
        if re.search(r"[(\[][^)\]]*[A-Za-z%°][^)\]]*[)\]]", context) or UNIT_RE.search(context) \
           or any(UNIT_RE.fullmatch(c.strip()) for c in row):
          continue
        yield ("NO_UNIT", " | ".join(row), f"'{row[0]}' / '{head}' = {row[col].strip()} has no unit")


SIGN = [
    (re.compile(r"/s/"), "typed '/s/' signature"),
    (re.compile(r"\b(?:Peer[- ]Reviewe[rd](?: by)?|Reviewed(?:\s*(?:&|and)\s*Approved)?(?: by)?|Approved by|Checked by|"
                r"Countersigned by|Verified by)\b\s*[:)]?\s*[A-Z][a-z]+\.? [A-Z][a-z]+"), "review or approval attributed to a named person"),
    (re.compile(r"\b(?:has|have) been (?:reviewed|approved|peer[- ]reviewed|sealed)\b", re.I), "asserts a review or approval took place"),
]


def check_signature(doc):
  for seg in segments(doc):
    for rx, what in SIGN:
      for _ in rx.finditer(seg):
        yield ("SIGNATURE", seg, f"{what}: leave it blank and mark it pending unless the person did it")


# ---------------------------------------------------------------- claims and evidence
CAUSAL = re.compile(r"\b(?:because|due to|caused by|driven by|attributable to|owing to|as a result of|resulted from|"
                    r"stems from|led to|root cause)\b|のため|が原因|による", re.I)
CONCLUDE = re.compile(r"\b(?:we conclude|it is concluded|therefore|consequently|determination\s*:|verdict\s*:|"
                      r"conclusion\s*:|recommendation\s*:)|結論", re.I)
NORMATIVE = re.compile(r"\bshall\b|^\W*(?:if|when|where)\b", re.I)  # requirement or condition text, not a finding
HEDGED = re.compile(r"not (?:determined|established|known)|undetermined|unknown|不明|未確定|not (?:be )?confirmed", re.I)


def norm(s):
  return re.sub(r"\s+", " ", re.sub(r"[*`_\"“”'’]", "", s)).strip().lower()


def safe_eval(expr):
  ops = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
         ast.Pow: operator.pow, ast.USub: operator.neg, ast.UAdd: operator.pos}

  def ev(n):
    if isinstance(n, ast.Constant) and type(n.value) in (int, float):
      return n.value
    if isinstance(n, ast.BinOp) and type(n.op) in ops:
      a, b = ev(n.left), ev(n.right)
      if isinstance(n.op, ast.Pow) and abs(b) > 10:
        raise ValueError("exponent too large")
      return ops[type(n.op)](a, b)
    if isinstance(n, ast.UnaryOp) and type(n.op) in ops:
      return ops[type(n.op)](ev(n.operand))
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "sqrt" and len(n.args) == 1:
      return math.sqrt(ev(n.args[0]))
    raise ValueError("unsupported expression")

  return ev(ast.parse(expr.strip(), mode="eval").body)


def load_ledger(path, root, deliverables):
  """Returns (verified claim strings, BAD_EVIDENCE flags)."""
  if not path or not os.path.exists(path):
    return [], []
  try:
    with open(path, encoding="utf-8") as f:
      data = json.load(f)
    claims, calcs = data.get("claims", []), {c["id"]: c for c in data.get("calcs", [])}
  except Exception as e:
    return [], [("BAD_EVIDENCE", path, f"ledger is not readable JSON of the documented shape: {type(e).__name__}")]
  own = {os.path.realpath(p) for p in deliverables}
  good, bad, cache = [], [], {}
  for c in claims if isinstance(claims, list) else []:
    claim = str(c.get("claim", "")) if isinstance(c, dict) else ""
    why = None
    if not claim:
      continue
    if c.get("calc"):
      calc = calcs.get(c["calc"])
      try:
        value = safe_eval(calc["expr"])
        if abs(value - float(calc["value"])) > max(abs(value) * 0.005, 1e-9):
          why = f"calc {c['calc']} computes to {value:.6g}, ledger says {calc['value']}"
      except Exception:
        why = f"calc {c['calc']} is missing or not plain arithmetic"
    else:
      src, quote = str(c.get("source", "")), norm(str(c.get("quote", "")))
      full = os.path.realpath(os.path.join(root, src))
      if not src or len(quote) < 12:
        why = "needs a source file and a quote of at least 12 characters"
      elif full in own:
        why = "a deliverable cannot be its own evidence"
      elif full.startswith(("/tmp/verify/", "/tmp/notes/")):
        why = "your own notes are not evidence; quote the input file"
      elif not os.path.isfile(full):
        why = f"source file not found: {src}"
      else:
        if full not in cache:
          cache[full] = norm(" ".join(d.text() for d in load(full)))
        if quote not in cache[full]:
          why = f"quote not found in {src}"
    if why:
      bad.append(("BAD_EVIDENCE", claim, why))
    else:
      good.append(norm(claim))
  return good, bad


def check_claims(doc, verified):
  done = set()
  for seg in segments(doc):
    kind = "causal" if CAUSAL.search(seg) else "conclusion" if CONCLUDE.search(seg) else None
    n = norm(seg)
    if not kind or n in done or len(n) < 40 or HEDGED.search(seg) or NORMATIVE.search(seg):
      continue
    done.add(n)
    if not any(v in n or (len(n) > 40 and n in v) for v in verified if len(v) > 20):
      yield ("CLAIM", seg, f"{kind} claim without verified evidence: add it to the ledger, delete it, "
                           f"or say it is not determined from the record")


# ---------------------------------------------------------------- audit
def audit(paths, ledger=None, root="."):
  docs, flags, unread = [], [], []
  for p in paths:
    if os.path.isfile(p):
      docs += load(p)
  verified, bad = load_ledger(ledger, root, paths)
  add = lambda doc, f: flags.append({"type": f[0], "file": doc, "text": f[1][:300], "why": f[2]})
  for f in bad:
    add(ledger, f)
  for d in docs:
    unread += d.unread
    data_file = os.path.splitext(d.name)[1].lower() in (".csv", ".json")
    checks = [check_sum] if data_file else [check_arith, check_conv, check_rate, check_sum, check_symbols,
                                            check_units, check_signature]
    for check in checks + ([] if data_file else [check_garbled]):
      for f in check(d):
        add(d.name, f)
    if not data_file:
      for f in check_claims(d, verified):
        add(d.name, f)
  for d, f in check_consistency([d for d in docs if not d.name.endswith((".csv", ".json"))]):
    add(d.name, f)
  container = lambda name: str(name).split("!")[0]  # all members of one zip count together
  claims = {}
  for f in flags:
    if f["type"] == "CLAIM":
      claims.setdefault(container(f["file"]), set()).add(f["text"])
  claims_skipped = [k for k, v in claims.items() if len(v) > MAX_CLAIMS]  # reads as requirement text, not findings
  flags = [f for f in flags if not (f["type"] == "CLAIM" and container(f["file"]) in claims_skipped)]
  unique, seen = [], set()
  for f in flags:
    key = (f["type"], f["file"], f["text"], f["why"])
    if key not in seen:
      seen.add(key)
      unique.append(f)
  counts = {}
  for f in unique:
    counts[f["type"]] = counts.get(f["type"], 0) + 1
  return {"flags": unique, "counts": counts, "documents": len(docs), "unread": unread, "claims_skipped": claims_skipped}


def main(argv=None):
  ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
  ap.add_argument("files", nargs="+")
  ap.add_argument("--ledger")
  ap.add_argument("--root", default=".")
  ap.add_argument("--json", action="store_true")
  a = ap.parse_args(argv)
  r = audit(a.files, a.ledger, a.root)
  if a.json:
    print(json.dumps(r, ensure_ascii=False))
  else:
    for f in r["flags"]:
      print(f"[{f['type']}] {f['file']}: {f['why']}\n    {f['text']}")
    print(f"documents={r['documents']} unread={len(r['unread'])} counts={json.dumps(r['counts'])}")
  return 0


if __name__ == "__main__":
  sys.exit(main())
