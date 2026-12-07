[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24025882.svg)](https://doi.org/10.5281/zenodo.24025882)

# A Mirror of My Becoming™ — Ship 12 · Caro Command Deck™

**A job-scouting command console that is two self-contained HTML files.**
No server. No database. No build step. No fetch. Nothing sends itself —
the deck never contacts anyone.

## The two files

- **index.html — the owner's instance.** Her board, populated: every gated
  row on record, kills included, as thin clickable strips.
- **template.html — the empty deck, for you.** Whoever downloads this repo
  opens template.html, gets three example rows and a fill-me banner, and
  builds their own ledger. This is the file the world uses.

The latest is the latest under the same name — no version numbers anywhere.

## The chrome ledger

- **Thin strips that scroll.** One strip per job — tier gem, company — title,
  verdict chip, tier tag, pay · where, open link. Click a strip and its row
  opens in the drawer (edit everything, mark the tier, delete).
- **Tier marks, one click in the drawer:** DREAM (gold chrome) · UNICORN
  (prismatic) · WHITE WHALE (ice chrome). The board sorts white whale →
  dream → unicorn → unmarked, then by verdict, and a tier filter row counts
  each mark. Nothing is pre-marked — the marks are the owner's.
- **Six lenses with live counts:** ALL · GO · APPLIED+ · WAITING ON ME ·
  TOMBSTONED · INTAKE — plus a search box.
- **Batch ingest, no limits:** drop as many files as you want, any type, any
  size — JSON, CSV/TSV/pipe tables, or any text one-job-per-line, verdicts
  sniffed. Rows append and duplicate-check (URL or company+title). Every file
  is named in the report; binary or empty files are flagged, never silent.
- **The durable copy:** EXPORT downloads console-data.json — commit it and
  your board travels. The board also lives in the browser (localStorage).

## data/operator.json — the 60-second gate as data

Pay floor, lane rankings, never-claim list, employer kills, funding branches,
physical-work law, tombstones, contact rules, absolute rules, dream titles.
Fork it and the whole pipeline obeys YOUR requirements — no code edits.
tools/crawler/scout-sweep.py runs every candidate row through that gate.

## Run it / deploy it

- **Locally:** double-click index.html or template.html — file:// works.
- **GitHub Pages:** Settings → Pages → Deploy from branch → main / (root).
  Keep the filename index.html.

## Verify the contract

From the repo root:

    python3 tools/build/verify.py

Checks: every JSON document parses (data/operator.json carries the gate canon
and the reserved fictional 555-01XX phone placeholder — never a real-looking
number), the chrome ledger wiring (strips, tier gems, tier filter, drawer
tier field, lenses, batch ingest, export, fresh localStorage key, moving
sheen, scanline frame), ZERO version markers in both files, the instance
seed (28 gated rows), the template emptiness (3 template rows + fill-me
banner), the inline JavaScript parses in both files, and the tools compile.

## Retired on purpose

The v4 stargate architecture was retired by owner order — no stargate, board
first; the console never loads legacy assets. The pre-commit Quartermaster
hook (tools/pii/scan_pii.py) still runs on every commit;
.pii-allowlist.json documents every intentional public value.

**Owner:** Evelyn Caro · **Ship:** 12 of 13 · License: AGPL-3.0-only or commercial (see LICENSE)

## Cite this repository

Caro, E. (2026). *a-mirror-of-my-becoming-ship12-caro-command* [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.24025882 · ORCID: 0009-0007-3295-3147
