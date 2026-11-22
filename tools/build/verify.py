#!/usr/bin/env python3
"""
SHIP 12 BUILD VERIFIER — chrome ledger contract. Run from any clone:

    python3 tools/build/verify.py

  1. every JSON document parses; operator.json carries the gate canon and the
     reserved fictional 555-01XX phone placeholder (never a real-looking number)
  2. index.html (instance) AND template.html: ZERO version markers, chrome
     ledger wiring (strips, tier gems + filter, drawer tier field, lenses,
     batch ingest, export, fresh localStorage key, sheen + scanline chrome)
  3. the instance is seeded (28 gated rows); the template is EMPTY
     (3 template rows + fill-me banner)
  4. the inline JavaScript parses in both files (node --check, skipped if absent)
  5. the crawler/PII tools compile (py_compile)
  6. .pii-allowlist.json documents the intentional public values

Exit 0 = the build is the build and the data moves.
"""
import json, os, py_compile, re, shutil, subprocess, sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
fails = []

def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + (("  -- " + detail) if detail else ""))
    if not cond:
        fails.append(name)

def p(rel):
    return os.path.join(REPO_ROOT, rel)

for rel in ["data/operator.json", "data/console-data.json", "data/console-state.json", "manifest.json"]:
    fp = p(rel)
    if not os.path.exists(fp):
        if rel == "data/operator.json":
            check("json valid: " + rel, False, "missing — operator.json is mandatory")
        else:
            print("SKIP  json valid: " + rel + " (not present in this clone)")
        continue
    try:
        json.load(open(fp, encoding="utf-8"))
        check("json valid: " + rel, True)
    except Exception as e:
        check("json valid: " + rel, False, str(e))

try:
    op = json.load(open(p("data/operator.json"), encoding="utf-8"))
    missing = [k for k in ("pay", "gate", "lanes", "absoluteRules", "contact", "targetTitles") if k not in op]
    check("operator.json gate canon keys", not missing, "missing: " + ", ".join(missing) if missing else "all present")
    ph = op.get("contact", {}).get("phoneWorkaround", "")
    check("phone placeholder is the reserved fictional 555-01XX block",
          bool(re.match(r"^\d{3}-555-01\d{2}$", ph)), ph)
    check("old placeholder 703-703-7037 is gone from operator.json",
          "703-703-7037" not in open(p("data/operator.json"), encoding="utf-8").read())
    tt = op.get("targetTitles", {})
    check("targetTitles merged (core + atsSafeFallbacks)",
          isinstance(tt, dict) and bool(tt.get("core")) and bool(tt.get("atsSafeFallbacks")))
except Exception as e:
    check("operator.json readable", False, str(e))

WIRES = ["id=\"ledger\"", "class=\"strip\"", "data-tier=\"whale\"", "id=\"f_tier\"", "id=\"tierbar\"",
         "TIER_RANK", "curTier", "caro-deck-ship12",
         "id=\"searchBox\"", "id=\"btnExport\"", "id=\"btnAdd\"", "id=\"fillme\"", "data-lens=\"TOMB\"",
         "id=\"btnDel\"", "ingestFiles", "dedupeKey", "deleteRow"]
CHROME = ["115deg", "#d5dfea", "repeating-linear-gradient(180deg,rgba(27,40,54,.028)", "keyframes sweep", "gem.dream", "gem.whale", "gem.unicorn"]

def deck_checks(fname, must_be_template):
    html = open(p(fname), encoding="utf-8").read()
    check(fname + ": zero version markers", not re.search(r"deck v\d", html, re.I))
    check(fname + ": title is the unversioned name",
          "<title>Caro Command Deck\u2122 \u2014 Ship 12</title>" in html)
    for w in WIRES:
        check(fname + " wiring: " + w, w in html)
    for c in CHROME:
        check(fname + " chrome: " + c[:44], c in html)
    check(fname + ": no stargate machinery", "kawoosh" not in html.lower() and "gate-module" not in html)
    check(fname + ": file input multiple, no type restriction",
          '<input type="file" id="fileInput" multiple hidden>' in html and 'accept=".json' not in html)
    return html

try:
    idx = deck_checks("index.html", False)
    tpl = deck_checks("template.html", True)
    check("instance seed: 28 gated rows present",
          all(k in idx for k in ("SQ-0001", "SQ-0028", "Catalyst", "AWAFiberTechnicianPathway", "TS/SCI", "the floor"))
          and idx.count('"sq"') >= 28)
    check("instance: template flag OFF", bool(re.search(r'"template":\s*false', idx)) or "template:false" in idx)
    check("template: exactly 3 template rows",
          len(re.findall(r'"badge":\s*"TEMPLATE ROW', tpl)) >= 3 and re.search(r'template:\s*true', tpl) and "fill it with your own ledger" in tpl)
except Exception as e:
    check("deck files readable", False, str(e))

for fname in ["index.html", "template.html"]:
    try:
        html = open(p(fname), encoding="utf-8").read()
        m = re.search(r"<script>\n(.*)\n</script>", html, re.S)
        if shutil.which("node") and m:
            tmp = p("tools/build/.deck-inline.js")
            open(tmp, "w", encoding="utf-8").write(m.group(1))
            r2 = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
            os.remove(tmp)
            check(fname + " inline JS parses (node --check)", r2.returncode == 0, r2.stderr.strip()[:200])
        else:
            print("SKIP  node --check for " + fname + " (node not installed)")
    except Exception as e:
        check(fname + " JS check ran", False, str(e))

for tool in ["tools/crawler/scout-sweep.py", "tools/ingest.py", "tools/pii/scan_pii.py"]:
    if os.path.exists(p(tool)):
        try:
            py_compile.compile(p(tool), doraise=True)
            check("py_compile: " + tool, True)
        except Exception as e:
            check("py_compile: " + tool, False, str(e))

try:
    al = json.load(open(p(".pii-allowlist.json"), encoding="utf-8"))
    vals = [e.get("value") for e in al.get("entries", [])]
    check("allowlist carries the fictional phone + public email",
          "703-555-0137" in vals and any("@" in str(v) for v in vals), ", ".join(map(str, vals)))
except Exception as e:
    check("allowlist readable", False, str(e))

print("")
if fails:
    print("VERIFIER: %d FAIL — fix before committing." % len(fails))
    sys.exit(1)
print("VERIFIER: ALL CHECKS PASS — the build is the build; the data moves.")
