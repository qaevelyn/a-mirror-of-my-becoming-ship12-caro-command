# SHIP 12 — CARO COMMAND · SCOUT OPS
## The build is the build. The data moves. Nothing else.

**Owner:** Evelyn Caro · **Ship:** 12 of 13 · **Live:** https://qaevelyn.github.io/a-mirror-of-my-becoming-ship12-caro-command/

---

## What this is

A job-scouting command console that needs **no server, no database, and no rebuilds — ever**.
One frozen HTML build reads one dynamic JSON document. A crawler updates that document
around the clock. The owner sees fresh jobs on every visit. She flips switches and leaves
notes in the browser; one button exports her orders as a file she commits back to the
repo. The loop closes with no infrastructure at all beyond GitHub Pages.

This came from an owner ruling (Nov 6, 2026): *"build it right the first time and have it
reading from a dynamic document to keep itself updated. no versions of software or builds.
the crawler is pulling information around the clock and dumping it on the forms so the
console can read that and populate the data for me."*

The URL is ours. The pattern belongs to the world — fork it, edit one config file, and it
is yours.

---

## The two kinds of files

### FROZEN — the build (never regenerated for data, never versioned)

| File | Role |
| --- | --- |
| `index.html` | The console. Contains **zero data** — structure, styles, and the wiring that fetches the dynamic document on load and every 20 seconds. |
| `assets/gate-module.css` | The SGC control-room skin. |
| `assets/gate-module.js` | The Stargate event-horizon canvas + the kawoosh. Click the gate. |
| `manifest.json` | Static fleet-canon snapshot for tools and humans. The console does not read it — the fleet renders from the dynamic document. |

### DYNAMIC — the moving parts (the only things that ever change)

| File | Role |
| --- | --- |
| `data/console-data.json` | **THE DYNAMIC DOCUMENT.** Ships, jobs, feed, standing rules, pay floor. The crawler writes it; the console reads it; nothing else exists as a data source. |
| `data/console-state.json` | **The owner's orders of record.** Exported by the console's `SYNC TO REPO` button (her switches + notes). The agent reads this before building anything. A comment overrides a switch. |
| `data/operator.json` | **The requirements canon** — the 60-second gate as data: pay floor, never-claim list, employer kills, funding branches, watchlist, contact rules, absolute rules. Fork this file and the whole pipeline obeys YOUR requirements. |
| `tools/crawler/scout-sweep.py` | **The crawler canon.** Takes a sweep payload (candidate rows captured from public postings) and merges the survivors into the dynamic document after running every one through the gate in `operator.json`. |

---

## The loop

```
        ┌──────────────────────────────────────────────────────────────┐
        │                                                              │
        ▼                                                              │
  scout sweep (web, read-only, public postings only)                   │
        │  candidate rows → sweep payload JSON                         │
        ▼                                                              │
  tools/crawler/scout-sweep.py                                         │
        │  runs the 60-second gate from data/operator.json:            │
        │    title test → pay floor → requirements scan → funding      │
        │    → physical-work law → employer gate → tombstones          │
        │  survivors = plain-English rows, verdict first,              │
        │  new SQ numbers, TOP of the GO section                       │
        ▼                                                              │
  data/console-data.json  ←────── the one dynamic document             │
        │                                                              │
        ▼                                                              │
  index.html (the frozen build)                                        │
        │  fetches on load + every 20 s + REFRESH SCAN button          │
        ▼                                                              │
  the owner reads the board                                            │
        │  flips GO switches · leaves notes in the cards               │
        ▼                                                              │
  SYNC TO REPO button → downloads console-state.json                   │
        │  she commits + pushes it (she presses every button)          │
        ▼                                                              │
  the agent reads data/console-state.json = orders of record ──────────┘
        builds the authorized packets, appends the feed line
```

**Sort law on the board:** GO (newest on top) → CALL → APPLIED → SKIP → DEAD (bottom).
New rows the crawler queues land at the top of GO, because they are the newest GOs.

**Precedence law on verdicts:** committed `console-state.json` fills any browser that
has never seen a switch; the live browser's own state stays the in-hand truth while
she is using it.

---

## The 60-second gate (as code, in `scout-sweep.py`)

1. **Title test** — no Senior / Lead / II / III / Principal / Staff / Manager.
2. **Rate test** — bottom of band × 2,080 vs the $62,400 floor ($30/hr). No posted band
   = never a clean GO; capped until verified on a live free channel.
3. **Requirements line** — the captured requirements block is scanned against the
   never-claim list. Any hit = auto-kill **quoting the verbatim JD line**. The Atlassian
   suite (Jira · Confluence · Trello) is claimable with receipts (owner ruling Nov 5).
4. **Requirements-capture law** — no captured block = BENCH digest line, never a queue row.
5. **Car gate** — remote, or 100%-travel company-paid, or VRE/Metro corridor **with
   employer-paid transit**.
6. **Patient gate** — no end-user / help-desk support.
7. **Employer gate** — Amazon/AWS as employer dies sight-unseen. No exceptions.
8. **Physical-work law** — indoor desk/machine work only; outdoor craft dies regardless
   of pay or funding.
9. **Schedule gate** — retired (owner: "Available immediately"); start dates are captured,
   never used to reject.
10. **Funding branches** — all-in (gold mine) / partial (gap named) / self-funded (kill) /
    silent (never assume funding; the written first-contact question stands).
11. **Exception clause** — a tripped hard gate is not silent when the package is
    exceptional: it becomes **YOUR CALL** with the trade named, owner decides.

Every row surfaces in plain English: **GO** / **YOUR CALL** / **SKIP**, reason first.
No scores, no jargon, no checkmark cascades in the owner-facing layer.

---

## For the world: fork this

1. Fork the repo (it works on GitHub Pages as-is — a static site with a fetch).
2. Edit `data/operator.json` — your name, your pay floor, your never-claim list,
   your employers, your lanes. **The crawler and console obey it automatically.**
3. Edit `data/console-data.json` — your fleet, your standing rules, your first rows
   (or start with an empty `jobs: []` and `feed: []`).
4. Feed candidate rows to `tools/crawler/scout-sweep.py` (payload schema is in its
   docstring) from any source you scout with. Commit the document it writes.
5. The console updates itself. You never rebuild. You never version.
6. Your switches and notes export from the console; commit them back; your agent
   (or you) reads `data/console-state.json` as the orders of record.

That is the whole contract: **the build is the build; the data is the only thing that
moves; and the owner presses every button that matters.**

---

## Local preview

The console reads its data over HTTP (that is the point — no stale snapshots):

```bash
cd <this folder>
python3 -m http.server 8080
# open http://localhost:8080
```

Opening `index.html` by double-click (`file://`) shows a loud banner explaining this
instead of silently showing stale data. That is deliberate.
