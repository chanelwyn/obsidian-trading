---
title: Project State
type: control
status: active
updated: 2026-12-12T20:30Z
---
# Project State

Single source of truth for resuming work. Update after every completed wave or phase step.

## Current phase
- Phase 4 (full training extraction) in progress. Pilot (Phase 3, January 2025) passed with fixes; fixes are folded into the current prompt files.
- Current prompt files (`00_Control/prompts/`): visual `visual_v3.md`, review-channel text `journal_v2.md`, student-room text `room_v2.md`, documents `docs_v1.md`. Older versions are kept for provenance.

## Completed
- Phase 1 discovery: manifest, revision record, message parse, review blocks, session skeleton, holdout (D-007), batches.
- Phase 2 infrastructure: agent definitions (14) in `.claude/agents/`; schema v2 in `RESEARCH_SCHEMA.md`; decisions D-001..D-012; scripts `common.py`, `build_manifest.py`, `parse_messages.py`, `build_sessions.py`, `holdout.py`, `make_batches.py`, `show.py`, `render_media.py`, `task.py`, `validate.py`, `chart_measure.py`.
- Discovery checks: FI-01 (file-indexer, VERIFIED), DE-01 (data-engineer: HKT confirmed HIGH, lineage verified; VERIFIED).
- Pilot: VB-R-2025-01-a..f, VB-S-2025-01-a, DB-S-01, TB-R-2025-01-a/b, TB-S-2025-01-a (all validate PASS); ACR-PILOT (advanced-chart-reviewer: 10 escalations, 15-record QA, corrections in `08_Intermediate/Chart_Analysis/corrections_ACR-PILOT.jsonl`); IA-PILOT (independent-auditor: PASS WITH FIXES, 56/68 checks; corrections in `08_Intermediate/Agent_Reports/IA-PILOT_corrections.jsonl`).
- Phase 4 wave 1: VB-R-2024-08-a, VB-R-2024-09-a/b/c, VB-R-2024-10-a (validate PASS).

## Key counts (from scripts, 2026-12-12)
| Item | Count |
|---|---|
| Source files | 1,493 (1,490 unique contents; 3 duplicate image files) |
| Messages | 7,234 (review 6,032; student room 1,202) |
| Attachment references | 1,470 (all present; 0 LFS pointers) |
| Image files / unique images | 1,453 / 1,450 (7 with missing or misleading extension, rendered to cache) |
| PDFs / pages | 13 / 174 |
| Other media | 1 DOCX, 1 voice message (91 s, not transcribable here, OQ-002), 1 video (9.6 s), 1 HEIC photo |
| Review blocks | 279 (244 dated, 35 headerless) |
| Sessions | 284 (244 with a dated review, 40 student-room only) |
| Dated review sessions training / holdout | 198 / 46 (holdout = ET date >= 2025-12-01, 18.85%) |
| Training / holdout messages | 5,684 / 1,550 |
| Training / holdout unique images | 1,166 / 284 |

## Batches and progress
- Visual: 72 training (12 done) + 19 holdout. Text: 38 training (3 done) + 14 holdout. Documents: 5 training (1 done).
- Live status: `python3 07_Scripts/task.py summary`; run history: `AGENT_ASSIGNMENTS.md`.
- Agents run as `general-purpose` with the role file and model/effort override (D-009), because project agent types are not loadable in the running session.

## Next steps
1. Phase 4: remaining training visual batches in chronological waves (about 6 to 8 agents per wave), then each month's text batches (journal/room), then DB-S-02..05. Periodic advanced-chart-reviewer QA samples.
2. Write `merge_extraction.py` (applies correction files), `build_index.py`, `validate.py --coverage`, `check_links.py`, `incremental_update.py`.
3. Phase 5 synthesis on training data; Phase 6 audits, framework freeze (hash), holdout extraction and blind evaluation; Phase 7 integration and comparison with the existing rulebook; Phase 8 production; Phase 9 final audit, external audit pack, PR.

## How to resume after interruption
1. `git log --oneline -5` and `git status` on branch `claude/project-thread-et2igl`.
2. Read this file, then `DECISIONS.md` and `RESEARCH_SCHEMA.md`.
3. `python3 "Oliver Discord Analysis/07_Scripts/task.py" summary` shows statuses. Tasks marked IN_PROGRESS with no output files were interrupted: reset them to PENDING and rerun.
4. A batch is complete only if its output files exist, parse, and cover every item in the batch file (`python3 07_Scripts/validate.py --batch <id>`).
5. Never re-run VERIFIED or COMPLETED batches unless their source hashes changed (`07_Scripts/incremental_update.py`).
6. Never run commands with the working directory inside `Oliver Discord Achive/` (a stray `pip download` once wrote files there; see `ERROR_LOG.jsonl`).
