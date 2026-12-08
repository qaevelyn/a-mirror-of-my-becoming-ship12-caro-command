## CRAWLER CONTRACT — BOARD READ FIRST (owner ruling 2026-12-08)
Every crawling/agent task (Grok 8:00 AM ET sweep, Qwen on demand, any future agent) MUST, before any search:
1. Fetch https://raw.githubusercontent.com/qaevelyn/a-mirror-of-my-becoming-ship12-caro-command/main/data/console-data.json — the board of record: 27+ rows, all verdicts (GO / APPLIED / PIPELINE / SKIP / NO-GO / KILLED / DEAD / CALL) and tombstones.
2. HTTP != 200 or unparseable JSON -> STOP and report the failure; never crawl from memory (the silent-404 failure mode killed the deck for weeks).
3. Build the SEEN set (company + title + link of every row). KILLED / DEAD / SKIP / NO-GO rows and any row with tombstone text are permanent tombstones — never re-serve in any form, including the same req on another board or through another recruiter.
4. Surface ONLY pairs absent from the file, each through the 60-second gate with verbatim requirements capture (REQUIREMENTS-CAPTURE LAW).
5. Owner verdicts on new rows are committed back into console-data.json — the file is the single memory. data/console-local.json is the private personal layer, NEVER fetched or shipped; data/console-state.json is a retired pointer.
