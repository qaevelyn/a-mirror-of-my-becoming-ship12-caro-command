# A Mirror of My Becoming(TM) - Ship 12 - Caro Command Deck (deck v8)

**A job-scouting command console that is one self-contained HTML file.**
No server. No database. No build step. No fetch. Your board lives in your
browser (localStorage); the EXPORT button is the durable copy you commit.
Nothing sends itself - the deck never contacts anyone.

**Skin:** white-chrome - brushed silver, bright, metallic sheen. Not flat
white, not dark. No stargate (retired by owner order).

**This instance (the owner's):** https://qaevelyn.github.io/a-mirror-of-my-becoming-ship12-caro-command/
**The pattern:** belongs to the world - download this repo, ingest your own
data, and it is yours.

## What deck v8 does

Four tabs - THE BOARD (default) / FLEET LEDGER / INTAKE / RECORD.

### THE BOARD - full-ledger lenses

One row per job, every verdict on one board, seen through six lenses with live
counts, plus a search box (title / company / notes / pay / link):

- ALL - every row ("what do I have?")
- GO - verdict GO ("what did I greenlight?")
- APPLIED+ - APPLIED / INTERVIEW / OFFER ("every job I've applied to")
- WAITING ON ME - HESITATION / PARKED / BENCH / PIPELINE ("every job waiting for my decision")
- TOMBSTONED - KILLED / DEAD ("every job that was tombstoned")
- INTAKE - TEMPLATE / PASS ("what's unsorted")

Edit or delete any row on the card (Edit opens the drawer - verdicts, pay,
where, link, the job in one line, requirements canon, comment).

### INTAKE - batch ingest, no limits

Drop as many files as you want, of any type, at any size - or paste text,
or use the file picker (no type restriction, multiple-select on):

- JSON - a deck export, a jobs array, an object with jobs / rows / data /
  results / items / applications, or a single job object.
- CSV / TSV / pipe tables - header row auto-detected and mapped
  (title/role/position, company/employer, verdict/status, pay/salary,
  location/where, url/link, notes/comment, requirements).
- Any other text - one job per line; verdicts are sniffed from the text
  (APPLIED, INTERVIEW, OFFER, KILLED, DEAD, GO, PASS, PIPELINE); unmatched
  lines land as PIPELINE for you to triage.

Rows APPEND by default and duplicate-check on the posting URL or
company+title, so re-uploading a file is always safe. A checkbox switches to
replace-the-board if you ever want the old behavior. Every file is named in
the report - binary or empty files are flagged, never silently dropped.
Everything lands in the board instantly; the feed records the batch.

### The durable copy

EXPORT downloads console-data.json - commit it to the data/ folder in your
fork and your board travels with the repo. Reset restores the public shell.

## The two kinds of files

- TEMPLATE - belongs to the world: index.html (the whole console), tools/,
  this README.
- INSTANCE - yours alone: your localStorage + your exported
  console-data.json, and data/operator.json - the requirements canon.

data/operator.json is the 60-second gate as data: pay floor, lane
rankings, never-claim list, employer kills, funding branches, physical-work
law, tombstones, contact rules, absolute rules, dream titles. Fork it and the
whole pipeline (crawler included) obeys YOUR requirements - no code edits.
tools/crawler/scout-sweep.py runs every candidate row through that gate;
tools/build/verify.py proves the contract any time you want.

## For the world: make it yours

1. Download or fork this repo. index.html works as-is - double-click it,
   no server needed.
2. Edit data/operator.json: your name, your pay floor, your never-claim
   list, your kill-listed employers, your dream titles.
3. Open the deck -> INTAKE -> drop your job files (spreadsheet exports, saved
   JSON, pasted text - anything). Rows append and de-duplicate.
4. Set your pay line: click the pay-line stat in the header.
5. EXPORT -> commit console-data.json -> push -> your GitHub Pages URL shows
   the shell; your board rides in your browser and travels by export.

## Run it / deploy it

- Locally: open index.html by double-click (v8 needs no fetch - file:// works).
- GitHub Pages: Settings -> Pages -> Deploy from branch -> main / (root).
  Keep the filename index.html.

## Verify the contract

Run this from the repo root:

    python3 tools/build/verify.py

Checks: every JSON document parses (including data/operator.json - repaired
Nov 22, 2026, orphan targetTitles block merged back into the object), the
gate canon carries its required keys, the deck carries the v8 wiring (tabs,
lenses, batch ingest, export, chrome skin, no stargate machinery), the inline
JavaScript parses, and the crawler tools compile.

## Retired on purpose

The v4 stargate architecture (SGC gate room, assets/gate-module.*, 20-second
fetch polling) was retired by owner order - no stargate, board first. The
asset files are unreferenced legacy kept for history; the console never loads
them. The pre-commit Quartermaster hook (tools/pii/scan_pii.py) still runs
on every commit; .pii-allowlist.json documents every intentional public
value (the owner's contact email; a reserved fictional 555-01XX phone used
only to satisfy mandatory form fields - never a real number).

Owner: Evelyn Caro - Ship 12 of 13 - License: AGPL-3.0-only or commercial (see LICENSE)
