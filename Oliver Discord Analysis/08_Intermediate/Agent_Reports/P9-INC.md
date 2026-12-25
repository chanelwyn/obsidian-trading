---
batch_id: P9-INC
role: data-engineer
model: claude-sonnet-5-6
status: COMPLETED
---
# Update tool for new exports: test report

## Delivered
- `07_Scripts/incremental_update.py`: compares an archive folder with `SOURCE_MANIFEST.json` and `Messages.jsonl`; reports and changes nothing (only `--json` writes a file).
- `00_Control/DEPENDENCIES.json`: build graph (`nodes`) and ordered next steps (`steps`, filtered by what changed).

## First round tests (before stable IDs; copies in `/tmp/oliver/P9-INC/`, deleted afterwards)
1. Present archive, `--strict`: ‘No change’, 1493 files unchanged, exit 0, about 6 s.
2. Copy with a message inserted into an old day, one edited, one removed, one appended with a new image, a message from a new author, a renamed, a changed and a deleted image; `--strict` exit 1:
   - files: new 1, modified 3, renamed 1, deleted 1;
   - messages: added 3, removed 1, text changed 1, image lost or swapped 3, IDs shifted 38 (10 after the insertion, 28 after the removal);
   - loud warning first: 2 days, 39 IDs, 916 references at risk;
   - images: new 2, gone 2; new author 1 (place only); dependants listed by kind; 38 next steps.
3. Copy with a new student posting before all others, an image renamed with its link updated, and a reaction added: 69 pseudonyms would be renumbered; file reported as renamed; reaction counted as ‘layout only’; no false message change.
4. `DEPENDENCIES.json`: every script exists except the three marked `planned` (`integrate_later_evidence.py`, `build_chart_library.py`, `build_replays.py`); every `--flag` occurs in its script; agent roles match `.claude/agents` (plus `coordinator`).

## Stable IDs and pseudonyms (P9-IDS)
- `parse_messages.py` now treats the committed `Messages.jsonl` as the registry; the rule is in its docstring. `--fresh` numbers from scratch.
- `Retired_IDs.json` (created only when needed) holds vanished message IDs and vanished `STU-###` numbers, so neither is reused.
- `incremental_update.py` calls the same parser and matching. `id_map`, `pseudonym_changes`, the ID risk warning and the `remap` step are gone.
- One step was added to the specified matching: same channel, time, text and attachments. Without it, two messages of one minute that both gain a reaction would lose their IDs (6,362 of 7,234 messages share a minute).

### Tests (copy of the project in `/tmp/oliver/P9-IDS/`)
- Present archive: `Messages.jsonl` and `Attachments.csv` byte-identical, `Authors.json` differs in `note` only, no retired file; the same with `--fresh` and with no registry; `--strict` reports no change.
- Each case below: all surviving IDs keep their author and posting time, a second run changes nothing, the added IDs equal those predicted by `incremental_update.py`, and `--strict` then reports no change.

| Case | Result |
|---|---|
| Message inserted into an old day | all 7,234 kept; new one gets `-025` |
| One edited | all kept |
| One removed, then another inserted on that day | removed ID retired and not reused |
| One appended | all kept |
| New student before all others | `STU-070`; no renumbering |
| That student removed, then another new one | `STU-070` retired; next is `STU-071` |
| Reactions added to two messages of one minute | all kept |
| Insert, append, new student, removal and edit together | 7,233 kept, 1 retired, 3 added |

### Places checked for ID order
- Neighbour context (`show.py --msg`, `--range`, documents; `make_batches.py`; `build_sessions.py`; `holdout.py`): file order. No change.
- `incremental_update.py` review-date estimate sorted by ID within a minute: now file order.
- Day taken from an ID (`parse_messages.py` conversations, `kb_search.py`, `rule_check.py` for Q&A): still right, as a new ID carries its posting day.
- Sorting by evidence ID (`merge_extraction.py`, `build_digests.py`, `rule_check.py`): listing order only. A message inserted later lists after its neighbours of that day. No change.
- `check_methodology.py` splits KR and CON numbers only, not message IDs.

## Known limits
- Two or more messages of one channel and minute that are all edited cannot be paired: old IDs are retired, new ones issued.
- A removed message that returns in a later export gets a new ID.
- A partial or time-shifted export retires every unmatched ID. Run `incremental_update.py` first; recover by restoring `01_Data/` from git.
- A new student whose first message replaces another student's removed message in the same minute could inherit that pseudonym.
- `privacy_scan.py` still numbers handles by first appearance for its hit labels (and `--common`). The search is unaffected, but after a new early student the labels differ from the data. Not changed (outside this task).
- Block IDs (`RB-`) and conversation IDs (`CONV-`) are still sequence numbers within a day and can shift.
- Run before `build_manifest.py` and `parse_messages.py`, which overwrite the recorded state.
- References are found by ID and by renamed file name. Indirect dependence (a page citing only an affected KR) and ID ranges are not followed.
- Trading dates of added review messages are estimates (preamble merge and hand overrides not applied).
- A change of export time zone is only warned about (same text at another time, 10 or more).
- Batch contents are not simulated: after `make_batches.py`, use `git diff` to see which to reset.
- The build graph is hand-written; update it when a script is added.
