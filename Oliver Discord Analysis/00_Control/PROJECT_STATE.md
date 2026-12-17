---
title: Project State
type: control
status: active
updated: 2026-12-17T09:45Z
---
# Project State

Single source of truth for resuming work. Update after every completed wave or phase step. Brief requirements for the remaining phases: `BRIEF_REQUIREMENTS.md`.

## Current phase
- Phase 5 (methodology reconstruction) in progress on training data only. Shared prompt: `00_Control/prompts/synthesis_v1.md`. Inputs: digests in `08_Intermediate/Synthesis/*.tsv` (rebuild with `07_Scripts/build_digests.py`; git-ignored), `07_Scripts/query.py`, `07_Scripts/show.py`. Check every methodology document with `07_Scripts/check_methodology.py <file> --kr <range> --con <range>`.
- Usage limits (D-015): the account has a 5-hour cap (about 1M opus subagent tokens, or about 2.3M sonnet) and a weekly cap (hit 2026-12-13 23:11Z, reset 2026-12-17 04:00Z). Plan waves of about 4-5 opus agents per window; agents keep notes so a cut-off loses little.

## Completed
- Phases 1-4: discovery, infrastructure (14 agents, schema, scripts), pilot (January 2025) and full training extraction: 72/72 visual, 38/38 text, 5/5 document batches, all `validate.py` PASS. Merged into `01_Data` by `merge_extraction.py`; `Knowledge_Index.sqlite` by `build_index.py` (git-ignored, rebuildable); `COVERAGE_REPORT.md` by `validate.py --coverage`.
- Merged training data: 2,574 evidence records (+5 superseded), 1,166 chart records (all visually inspected), 655 trades, 227 sessions, 57 Q&A pairs, 17 documents, 73 escalations (63 open: 42 interpretive, 20 chart, 1 chronology).
- Phase 5 done (all pass `check_methodology.py`): `Risk_Management.md` (P5-RISK, KR-0600..0630, CON-040..044), `Psychology.md` (P5-PSY, KR-0800..0829, CON-060..063), `Market_Context.md` (P5-CTX, KR-0100.., CON-100..), `Stock_Selection.md` (P5-SEL, KR-0200.., CON-120..), `Setup_Taxonomy.md` + `setup_taxonomy.json` (P5-TAX: 22 setups, 61 modifiers, 98.3% of label uses mapped; built by `07_Scripts/build_taxonomy.py` from the agent's files in `08_Intermediate/Synthesis/P5-TAX/`).
- Setup encyclopedia: all 22 entries in `02_Methodology/Setups/` (P5-ENC-A..F, CON-200..277), index `Setup_Encyclopedia.md` rendered by `07_Scripts/build_encyclopedia_index.py`. `No_Trade_Conditions.md` (P5-NOTRADE, KR-0700..0720, CON-180..182). Escalations: synthesis verdicts merged (`merge_extraction.py` reads `Synthesis/*/escalations.md`). Links: `07_Scripts/check_links.py --pending-ok` (0 broken).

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

## Phase 5 plan (task IDs in TASK_QUEUE.json, kind `synthesis`)
- Next: P5-ENTRY (Entry_Logic, KR-0300..0399, CON-140..159), P5-EXIT (Exit_Logic + Trade_Management, KR-0400..0599, CON-160..179), P5-EVO (Strategy_Evolution, KR-1100..1199, CON-080..099), P5-GLOSS (Trading_Glossary), P5-CONTRAST (comparative cases). P5-ACR02 (open chart escalations + QA sample) is deferred to the Phase 6 audit (D-016).
- Then P5-ESC (remaining interpretive escalations), P5-DH (Decision_Hierarchy + Discretionary_Reasoning, KR-0900..1099), P5-EXC (Exceptions_and_Contradictions), P5-MASTER (Master_Rulebook).
- Escalation verdicts written by synthesis tasks: `08_Intermediate/Synthesis/<TASK_ID>/escalations.md` (merge_extraction must be extended to read them).
- After Phase 5: Phase 6 audit, framework freeze (hash), holdout extraction (19 VBH + 14 TBH batches) and blind evaluation; Phase 7 integration and rulebook comparison; Phase 8 production; Phase 9 final audit, `09_External_Audit/`, PR. Phase 9 to-dos: `check_links.py`, `incremental_update.py`, rename or document `Sessions.jsonl` vs the brief's `Trading_Sessions.jsonl`.

## How to resume after interruption
1. `git log --oneline -5` and `git status` on branch `claude/project-thread-et2igl`.
2. Read this file, then `DECISIONS.md` and `RESEARCH_SCHEMA.md`.
3. `python3 "Oliver Discord Analysis/07_Scripts/task.py" summary` shows statuses. Tasks marked IN_PROGRESS with no output files were interrupted: reset them to PENDING and rerun.
4. A batch is complete only if its output files exist, parse, and cover every item in the batch file (`python3 07_Scripts/validate.py --batch <id>`).
5. Never re-run VERIFIED or COMPLETED batches unless their source hashes changed (`07_Scripts/incremental_update.py`).
6. Never run commands with the working directory inside `Oliver Discord Achive/` (a stray `pip download` once wrote files there; see `ERROR_LOG.jsonl`).
