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

## Tests (copies in `/tmp/oliver/P9-INC/`, deleted afterwards)
1. Present archive, `--strict`: ‘No change’, 1493 files unchanged, exit 0, about 6 s.
2. Copy with a message inserted into an old day, one edited, one removed, one appended with a new image, a message from a new author, a renamed, a changed and a deleted image; `--strict` exit 1:
   - files: new 1, modified 3, renamed 1, deleted 1;
   - messages: added 3, removed 1, text changed 1, image lost or swapped 3, IDs shifted 38 (10 after the insertion, 28 after the removal);
   - loud warning first: 2 days, 39 IDs, 916 references at risk;
   - images: new 2, gone 2; new author 1 (place only); dependants listed by kind; 38 next steps.
3. Copy with a new student posting before all others, an image renamed with its link updated, and a reaction added: 69 pseudonyms would be renumbered; file reported as renamed; reaction counted as ‘layout only’; no false message change.
4. `DEPENDENCIES.json`: every script exists except the three marked `planned` (`integrate_later_evidence.py`, `build_chart_library.py`, `build_replays.py`); every `--flag` occurs in its script; agent roles match `.claude/agents` (plus `coordinator`).

## Known limits
- No script applies `id_map` or `pseudonym_changes`. Until one does, an export that inserts or removes a message inside an old day needs that remap written first. `CLAUDE.md` says existing IDs are stable; this holds only for appended messages.
- Run before `build_manifest.py` and `parse_messages.py`, which overwrite the recorded state.
- References are found by ID and by renamed file name. Indirect dependence (a page citing only an affected KR) and ID ranges are not followed.
- Trading dates of added review messages are estimates (preamble merge and hand overrides not applied).
- An edit that rewrites most of a message is reported as one removal plus one addition.
- A change of export time zone is only warned about (same text at another time, 10 or more).
- Batch contents are not simulated: after `make_batches.py`, use `git diff` to see which to reset.
- The build graph is hand-written; update it when a script is added.
