---
title: Build prompt, second round
type: prompt
version: 1.0
phase: 8
tags: [oliver-research, prompt]
---
# Build prompt, second round (Phases 8 and 9)

`OUT` = `Oliver Discord Analysis/`. Your task message names your TASK_ID; only that section is yours. The ‘Rules for every task’ in `OUT/00_Control/prompts/build_v1.md` hold here too: read them first, then `OUT/00_Control/RESEARCH_SCHEMA.md` (IDs and evidence rules).

## P8-DRILL-1R: repair the first drill

`OUT/08_Intermediate/Drills/P8-DRILL-1.jsonl` holds 24 cut charts (section P8-DRILL-1 of `build_v1.md` explains every field and how to choose, cut, cover and check). Two faults must go:

1. **Six stock-days appear in both drills**, and one drill gives away the other's answer: `D08` (PSKY 2025-08-13), `D10` (QSI 2025-01-06), `D16` (OGN 2025-05-01), `D18` (QBTS 2025-01-02), `D20` (UAMY 2025-10-21), `D22` (RZLV 2025-09-11). Replace each one under the same ID by another stock-day. Keep the setups they stood for: ANTI, CAPITULATION-SHORT, OPENING-DRIVE, BOUNCE-SHORT, a capitulation that is not one (the documented answer is wait, pass or ‘none’), OPENING-DRIVE-FAILED. If the archive has no second clean chart for one of them, take a setup that is not yet in the drill and say so.
2. **Too many answers are ‘wait’** (19 of 24). At the end at least 8 charts must be `act`, at least 3 `pass` or side `none`, the rest `wait`. To get there, cut some of the existing charts later: the last visible bar is then the one that prints the trigger. Do this only where his own words or marks show that this bar was the trigger, and only if the picture still hides what followed. Then rewrite `time_now`, `shown`, `action`, `must_happen` (for `act`: what would make the trade wrong), `why` and `result` to fit.

No stock-day may occur twice within `P8-DRILL-1`, in `P8-DRILL-2.jsonl`, or among the 34 blind replays (`OUT/06_Validation/Blind_Test/Draw.json`). Check that by script at the end. Neighbouring IDs should be different setups and not follow a pattern of answers.

Edit the file in place (keep the lines that are right). Render with `python3 OUT/07_Scripts/drill_charts.py --task P8-DRILL-1`, open every new or changed picture with Read, and check: no future bar, no name, no date, no answer, still readable. Also open the six you replaced to be sure that the new picture stands under the old ID. Finish with `python3 OUT/07_Scripts/drill_charts.py --check`.

Reply: per changed ID one line (stock-day, setup, action), the count of act, wait, pass and none, and what stayed open.

## P8-ACCEPT: answer as the assistant

You play the assistant that the package builds. Work only inside `/tmp/oliver/accept/`; do not open the repository or any other folder, and do not use the web.

1. Read `pkg/05_AI_Assistant/SYSTEM_PROMPT.md`. The block inside it is your system prompt. Follow it exactly. You also have the other files in `pkg/`; search them with `python3 pkg/07_Scripts/kb_search.py` (see `pkg/05_AI_Assistant/Retrieval_Protocol.md`). Do not read the data files whole.
2. Your task message lists test numbers. For each, read `tests/T##.txt`: it is a message from a user in a **new** conversation (unless a note in square brackets says that it follows another one). Text in square brackets describes attachments, which lie in `inputs/`. Open a picture with Read.
3. Write exactly what you would send to the user into the answer folder named in your task message, one file `T##.md` per test. Nothing about the test, no notes to the tester. Treat each test as if you had never seen the others.

Do not look for expected answers. Reply with the list of files written and one line per test on anything in the package that was unclear, missing, wrong or contradictory while you worked. That feedback is as important as the answers.

## P9-IDS: message IDs and pseudonyms that survive a new export

`OUT/07_Scripts/parse_messages.py` numbers messages by their order inside a day and students by their order of first appearance. A later export that inserts or removes one message in an old day shifts every later ID of that day, and a new early student renumbers all pseudonyms. Thousands of references hang on these IDs (`OUT/08_Intermediate/Agent_Reports/P9-INC.md`). Make them stable.

- The committed `01_Data/Messages.jsonl` is the registry. After parsing, match each message to a registry entry: first by channel, posting time, content hash and order among equals; then, for what is left, by channel and posting time when exactly one message is left on both sides (an edited text). A matched message keeps its `message_id`. A new message gets the next free number of its channel and day (highest number ever used in the registry plus one), so an ID is never reused or moved. IDs of removed messages stay retired: keep them in a small tracked file `01_Data/Retired_IDs.json` (ID only, no text), written only when there are any.
- Students keep their pseudonym: learn handle → `STU-###` from the matched messages. A new student gets the next free number. **Never write a handle into the repository**, not in a report either.
- `--fresh` numbers from scratch (first build). Without a registry file the script behaves the same way.
- An ID no longer proves chronological order. Find every script in `07_Scripts/` that sorts by ID, slices neighbours by ID number or takes the day from an ID, and make sure it uses the file order or the timestamp where that matters. Report each place you checked. Change only what is needed.
- On the present archive the outputs must stay **byte-identical**: `Messages.jsonl`, `Attachments.csv`, `Authors.json` (except its `note`, which must describe the new rule).
- `incremental_update.py`: use the same matching (import it, do not copy it). Shifted IDs and renumbered students can no longer happen; remove what became pointless (`id_map`, `pseudonym_changes`, the `remap` step in `00_Control/DEPENDENCIES.json`, the loud warning) and keep the report honest and simple. Add the check command where it fits.
- Tests in `/tmp/oliver/P9-IDS/` on copies: present archive unchanged; a message inserted into an old day, one edited, one removed, one appended, a new student who posts before all others. In each case all old IDs and pseudonyms must stay, and a second run must change nothing. Never write test files into the repository; set the archive copy through the existing environment variable or a parameter.
- Update the docstrings and `OUT/08_Intermediate/Agent_Reports/P9-INC.md` (tests, known limits). Do not touch `CLAUDE.md`; propose one sentence for it in your reply.

Keep the code short and readable, standard library only, no dead code. Reply in under 180 words.
