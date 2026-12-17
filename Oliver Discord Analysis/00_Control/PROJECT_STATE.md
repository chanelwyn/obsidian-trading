---
title: Project State
type: control
status: active
updated: 2026-12-17T19:45Z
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
- Wave D: `Entry_Logic.md` (P5-ENTRY, KR-0300..0325, CON-140..142), `Exit_Logic.md` + `Trade_Management.md` (P5-EXIT, KR-0400..0416 and KR-0500..0514, CON-160..164), `Strategy_Evolution.md` (P5-EVO, KR-1100..1126, CON-080..087), `03_Visual_Library/Comparative_Cases/` (P5-CONTRAST: 28 pairs CC-001..028 in 8 categories, CON-284..287; assembled by `07_Scripts/build_comparative_cases.py` from the agent's drafts, D-018). Totals: 236 principles, 103 contradiction blocks (61 explained, 42 open). Working digests: `07_Scripts/extract_principles.py` writes `08_Intermediate/Synthesis/principles_index.md`, `principles_digest.md`, `contradictions_digest.md` (git-ignored).
- Coordinator corrections: `08_Intermediate/Agent_Reports/P5-COORD_corrections.jsonl` (9 field corrections checked in the original messages); `P5-ENC-C1_corrections.jsonl` (3 trade directions).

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
- Pacing: Chan was asked on 2026-12-17 (decision card) how to pace against the weekly limit; no answer yet. Following the recommended option: finish Phase 5, then pause for Chan's review before Phase 6. Chan's earlier choice (2026-12-13) was "Full speed".
- Wave E (started 2026-12-17 ~19:50Z): P5-DH (Decision_Hierarchy.md + Discretionary_Reasoning.md, KR-0900..1099, CON-020..039), P5-EXC (Exceptions_and_Contradictions.md, consolidates all CON blocks and answers the 12 open interpretive escalations, KR-1200..1299 if needed), P5-GLOSS (Trading_Glossary.md).
- Then P5-MASTER (Master_Rulebook.md, KR-0001..0099) once DH and EXC are done. P5-ESC is folded into P5-EXC. P5-ACR02 (11 open and 8 unresolved chart escalations) runs with the Phase 6 audit (D-016).
- After Phase 5: Phase 6 audit, framework freeze (hash), holdout extraction (19 VBH + 14 TBH batches) and blind evaluation; Phase 7 integration and rulebook comparison; Phase 8 production; Phase 9 final audit, `09_External_Audit/`, PR. Phase 9 to-dos: `incremental_update.py`, rename or document `Sessions.jsonl` vs the brief's `Trading_Sessions.jsonl`.

## How to resume after interruption
1. `git log --oneline -5` and `git status` on branch `claude/project-thread-et2igl`.
2. Read this file, then `DECISIONS.md` and `RESEARCH_SCHEMA.md`.
3. `python3 "Oliver Discord Analysis/07_Scripts/task.py" summary` shows statuses. Tasks marked IN_PROGRESS with no output files were interrupted: reset them to PENDING and rerun.
4. A batch is complete only if its output files exist, parse, and cover every item in the batch file (`python3 07_Scripts/validate.py --batch <id>`).
5. Never re-run VERIFIED or COMPLETED batches unless their source hashes changed (`07_Scripts/incremental_update.py`).
6. Never run commands with the working directory inside `Oliver Discord Achive/` (a stray `pip download` once wrote files there; see `ERROR_LOG.jsonl`).
