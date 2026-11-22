#!/usr/bin/env python3
"""
SHIP 12 BUILD VERIFIER - deck v8 contract. Run from any clone:

    python3 tools/build/verify.py

  1. every JSON document parses (operator.json was repaired Nov 22, 2026)
  2. the gate canon (data/operator.json) carries its required keys and the
     fictional 555-01XX phone placeholder (never a real-looking number)
  3. the deck carries the v8 wiring: tabs, full-ledger lenses, search,
     batch ingest (multiple, no type restriction), export, localStorage,
     the white-chrome skin, and NO stargate machinery
  4. the inline JavaScript parses (node --check, skipped if node is absent)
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

for rel in ["data/console-data.json", "data/console-state.json", "data/operator.json", "manifest.json"]:
    try:
        json.load(open(p(rel), encoding="utf-8"))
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

try:
    html = open(p("index.html"), encoding="utf-8").read()
    n8 = len(re.findall(r"deck v8", html, re.I))
    n7 = len(re.findall(r"deck v7", html, re.I))
    check("deck v8 version markers (6 expected, 0 v7 left)", n8 >= 6 and n7 == 0,
          str(n8) + " v8, " + str(n7) + " v7 left")
    check("white-chrome skin present (brushed-metal gradients)",
          "115deg" in html and "chrome-mid" in html and "#d5dfea" in html)
    for needle in ["data-lens=\"TOMB\"", "data-lens=\"WAITING\"", "data-lens=\"APPLIED\"",
                   "id=\"searchBox\"", "id=\"btnExport\"", "id=\"btnAdd\"", "caro-deck-v6"]:
        check("wiring present: " + needle, needle in html)
    check("file input is multiple with no type restriction",
          '<input type="file" id="fileInput" multiple hidden>' in html and 'accept=".json' not in html)
    check("no stargate machinery (kawoosh / event horizon / gate-module)",
          "kawoosh" not in html.lower() and "event horizon" not in html.lower() and "gate-module" not in html)
    check("fleet ledger behind its tab (board is the default pane)",
          html.index('id="pane-board"') < html.index('id="pane-fleet"'))
except Exception as e:
    check("index.html readable", False, str(e))

try:
    m = re.search(r"<script>\n(.*)\n</script>", html, re.S)
    if shutil.which("node") and m:
        js = m.group(1)
        tmp = p("tools/build/.deck-inline.js")
        open(tmp, "w", encoding="utf-8").write(js)
        r = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
        os.remove(tmp)
        check("inline JavaScript parses (node --check)", r.returncode == 0, r.stderr.strip()[:200])
    else:
        print("SKIP  node --check (node not installed)")
except Exception as e:
    check("inline JS check ran", False, str(e))

for tool in ["tools/crawler/scout-sweep.py", "tools/ingest.py", "tools/pii/scan_pii.py"]:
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
    print("VERIFIER: %d FAIL - fix before committing." % len(fails))
    sys.exit(1)
print("VERIFIER: ALL CHECKS PASS - the build is the build; the data moves.")
