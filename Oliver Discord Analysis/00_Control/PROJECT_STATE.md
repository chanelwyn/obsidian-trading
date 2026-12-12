---
title: Project State
type: control
status: active
updated: 2026-12-12T19:20Z
---
# Project State

Single source of truth for resuming work. Update after every completed batch or phase step.

## Current phase
- Phase 2 (infrastructure) complete except first commit; Phase 3 pilot (January 2025) next.

## Completed
- Phase 1 discovery: manifest (`SOURCE_MANIFEST.json`), revision record, message parse, review blocks, session skeleton, holdout (D-007), batches (148).
- Agent definitions (14) in `.claude/agents/`; schema in `RESEARCH_SCHEMA.md`; decisions D-001..D-012.

## Key counts (from scripts, 2026-12-12)
| Item | Count |
|---|---|
| Source files | 1,493 (1,490 unique contents; 3 duplicate image files) |
| Messages | 7,234 (review 6,032; student room 1,202; Oliver 6,638; students 596 from 69 people) |
| Attachment references | 1,470 (all present; 0 LFS pointers) |
| Image files / unique images | 1,452 / 1,449 |
| PDFs / pages | 13 / 174 |
| Other media | 1 DOCX, 1 LTI scan file, 1 voice message (91 s, not transcribable), 1 video (9.6 s), 1 corrupt MP4 named .jpg |
| Review blocks | 283 (243 dated, 40 headerless) |
| Dated review sessions | 243 (training 197, holdout 46) |
| Training / holdout messages | 5,684 / 1,550 |
| Training / holdout unique images | 1,166 / 283 |

Reconciliation with the brief's earlier local inventory: 1,446 images by extension matches exactly (1,399 png + 46 jpg + 1 jpeg); by content there are 1,452 image files (6 extensionless images and one `.html` PNG added, one `.jpg` that is a video removed). 2 logs, 18 monthly files, 13 PDFs, 1 rulebook, 1 JSON KB all match. No files appear to be missing from the GitHub upload: every attachment referenced by the logs exists and no attachment is orphaned.

## Batches
- Visual: 72 training + 18 holdout. Text: 38 training + 14 holdout. Documents: 5 training + 1 holdout.
- Status: see `TASK_QUEUE.json` (`python3 07_Scripts/task.py summary`).

## Next steps
1. Commit and push infrastructure.
2. Verify project agent types load; else use general-purpose fallback (D-009).
3. Pilot A: VB-R-2025-01-a, VB-R-2025-01-b, VB-S-2025-01-a, DB-S-01 + data-engineer time-zone check (DE-01).
4. Review pilot A, fix schema issues, then pilot B (rest of Jan 2025 visual, then TB-R-2025-01-a/b, TB-S-2025-01-a), then pilot QA (advanced-chart-reviewer + independent-auditor).
5. Full training extraction, merge, index, synthesis, freeze, holdout evaluation, integration, production, final audit.

## How to resume after interruption
1. `git log --oneline -5` and `git status` on branch `claude/project-thread-et2igl`.
2. Read this file, then `DECISIONS.md` and `RESEARCH_SCHEMA.md`.
3. `python3 "Oliver Discord Analysis/07_Scripts/task.py" summary` shows statuses. Tasks marked IN_PROGRESS with no output files were interrupted: reset them to PENDING and rerun.
4. A batch is complete only if its output files exist, parse, and cover every item in the batch file (`python3 07_Scripts/validate.py --batch <id>`).
5. Never re-run VERIFIED batches unless their source hashes changed (`07_Scripts/incremental_update.py`).
