---
title: Project State
type: control
status: active
updated: 2026-12-17T20:30Z
---
# Project State

Single source of truth for resuming work. Update after every completed wave or phase step. Brief requirements for the remaining phases: `BRIEF_REQUIREMENTS.md`.

## Current phase
- Phase 5 (methodology reconstruction) is COMPLETE on training data (2026-12-17 20:30Z). Work is paused for Chan's review before Phase 6, following the recommended option on the 2026-12-17 pacing card (unanswered when Phase 5 closed). Resume only when Chan answers or asks to continue.
- Usage limits (D-015): the account has a 5-hour cap (about 1.1-1.4M opus subagent tokens, or about 2.3M sonnet) and a weekly cap (hit 2026-12-13 23:11Z, reset 2026-12-17 04:00Z; the next reset is expected 2026-12-24 04:00Z). Plan waves of about 4 opus agents per window; agents keep notes so a cut-off loses little. Finishing Phase 5 took about four 5-hour windows this week, more than the "about half of the weekly limit" estimated on the pacing card.

## Completed
- Phases 1-4: discovery, infrastructure (14 agents, schema, scripts), pilot (January 2025) and full training extraction: 72/72 visual, 38/38 text, 5/5 document batches, all `validate.py` PASS. Merged into `01_Data` by `merge_extraction.py`; `Knowledge_Index.sqlite` by `build_index.py` (git-ignored, rebuildable); `COVERAGE_REPORT.md` by `validate.py --coverage`.
- Merged training data: 2,574 evidence records (+5 superseded), 1,166 chart records (all visually inspected), 655 trades, 227 sessions, 57 Q&A pairs, 17 documents, 73 escalations (63 open: 42 interpretive, 20 chart, 1 chronology).
- Phase 5 done (all pass `check_methodology.py`): `Risk_Management.md` (P5-RISK, KR-0600..0630, CON-040..044), `Psychology.md` (P5-PSY, KR-0800..0829, CON-060..063), `Market_Context.md` (P5-CTX, KR-0100.., CON-100..), `Stock_Selection.md` (P5-SEL, KR-0200.., CON-120..), `Setup_Taxonomy.md` + `setup_taxonomy.json` (P5-TAX: 22 setups, 61 modifiers, 98.3% of label uses mapped; built by `07_Scripts/build_taxonomy.py` from the agent's files in `08_Intermediate/Synthesis/P5-TAX/`).
- Setup encyclopedia: all 22 entries in `02_Methodology/Setups/` (P5-ENC-A..F, CON-200..277), index `Setup_Encyclopedia.md` rendered by `07_Scripts/build_encyclopedia_index.py`. `No_Trade_Conditions.md` (P5-NOTRADE, KR-0700..0720, CON-180..182). Escalations: synthesis verdicts merged (`merge_extraction.py` reads `Synthesis/*/escalations.md`). Links: `07_Scripts/check_links.py --pending-ok` (0 broken).
- Wave D: `Entry_Logic.md` (P5-ENTRY, KR-0300..0325, CON-140..142), `Exit_Logic.md` + `Trade_Management.md` (P5-EXIT, KR-0400..0416 and KR-0500..0514, CON-160..164), `Strategy_Evolution.md` (P5-EVO, KR-1100..1126, CON-080..087), `03_Visual_Library/Comparative_Cases/` (P5-CONTRAST: 28 pairs CC-001..028 in 8 categories, CON-284..287; assembled by `07_Scripts/build_comparative_cases.py` from the agent's drafts, D-018). Totals: 236 principles, 103 contradiction blocks (61 explained, 42 open). Working digests: `07_Scripts/extract_principles.py` writes `08_Intermediate/Synthesis/principles_index.md`, `principles_digest.md`, `contradictions_digest.md` (git-ignored).
- Wave E: `Decision_Hierarchy.md` + `Discretionary_Reasoning.md` (P5-DH, KR-0900..0909 and KR-1000..1006, CON-020..024; nine stages S0-S8 replace the candidate twelve), `Exceptions_and_Contradictions.md` (P5-EXC, KR-1200..1201, CON-300..302; 106-row register, grading scale, five high-impact open questions; P5-ESC folded in), `Trading_Glossary.md` (P5-GLOSS, 151 terms, 42 Cantonese/Chinese, CON-320..326).
- `Master_Rulebook.md` (P5-MASTER): method on one page, 60 master rules KR-0001..0089 grouped by stage (chain KR-0001..0006; S0 0010-; S1 0015-; S2 0021-; S3 0035-; S4 0040-; S5 0045-; S6 0055-; S7 0070-; S8 0085-), setup map, stable-versus-changed table, 15 open questions, CON-330..331, cross-reference map, limitations. Master rules link down to the detailed KR IDs.
- Phase 5 totals: 16 methodology documents, 22 setup entries, 28 comparative pairs; 255 detailed principles + 60 master rules; 120 contradiction blocks (70 explained, 50 open); escalations 42 resolved, 20 unresolved, 11 open. All documents pass `check_methodology.py --all`; `check_links.py --pending-ok` 0 broken.
- Output README: `Oliver Discord Analysis/README.md` (status, reading order, counts, caveats, folder map).
- Coordinator corrections: `08_Intermediate/Agent_Reports/P5-COORD_corrections.jsonl` (17 field corrections checked in the original messages, incl. BURU 2025-10-14: breakdown short taken/win inferred, capitulation long missed); `P5-ENC-C1_corrections.jsonl` (3 trade directions); chart record IMG-e9103aeee7b4 via `08_Intermediate/Chart_Analysis/corrections_P5-COORD.jsonl`. Translated phrases presented as quotes were marked as translations (Risk_Management CON-040, Strategy_Evolution).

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

## Next steps (after Chan's go-ahead)
- Pacing: Chan chose "Full speed" on 2026-12-13 (before the weekly cap was known). The 2026-12-17 pacing card (finish Phase 5 then pause / full speed / half of each week) was unanswered when Phase 5 closed; check the thread first.
- Phase 6: independent-auditor audit of Phase 5 claims (sample against originals, hindsight and selection bias), P5-ACR02 (open and unresolved chart escalations, D-016), the seven weak EXPLAINED verdicts flagged by P5-EXC (CON-043, -103, -122, -140, -217, -230, -261), then framework freeze (hash recorded in `06_Validation/Holdout_Evaluation.md`), holdout extraction (19 VBH + 14 TBH batches, `merge_extraction.py --include-holdout`) and blind evaluation.
- Phase 7: holdout integration; comparison with the existing rulebook, monthly KB and Chan's vault notes (`06_Validation/Existing_Rulebook_Comparison.md`).
- Phase 8: `04_Manual_Mastery/`, the rest of `03_Visual_Library/`, `05_AI_Assistant/` (Knowledge_Base.jsonl can start from `principles.jsonl`).
- Phase 9: `incremental_update.py`, `Sessions.jsonl` vs the brief's `Trading_Sessions.jsonl`, `09_External_Audit/`, `EXECUTIVE_SUMMARY.md`, `CHANGELOG.md`, final PR update and the 12-section report. OQ-002: mention the 91 s voice message Chan could listen to.

## How to resume after interruption
1. `git log --oneline -5` and `git status` on branch `claude/project-thread-et2igl`.
2. Read this file, then `DECISIONS.md` and `RESEARCH_SCHEMA.md`.
3. `python3 "Oliver Discord Analysis/07_Scripts/task.py" summary` shows statuses. Tasks marked IN_PROGRESS with no output files were interrupted: reset them to PENDING and rerun.
4. A batch is complete only if its output files exist, parse, and cover every item in the batch file (`python3 07_Scripts/validate.py --batch <id>`).
5. Never re-run VERIFIED or COMPLETED batches unless their source hashes changed (`07_Scripts/incremental_update.py`).
6. Never run commands with the working directory inside `Oliver Discord Achive/` (a stray `pip download` once wrote files there; see `ERROR_LOG.jsonl`).
