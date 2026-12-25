---
title: Oliver Discord Analysis
type: index
status: in progress (Phase 6 of 9)
holdout_status: pre_freeze
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
updated: 2026-12-24
tags: [oliver-research, index]
---
# Oliver Discord Analysis

A reconstruction of Oliver's discretionary day-trading method from the Discord archive in [`Oliver Discord Achive/`](../Oliver%20Discord%20Achive/) (the folder name is spelt "Achive"). Every finding cites the original messages and images, so each claim can be checked against the source.

This is research for study. It is not trading advice and makes no performance claims. Students appear only as `STU-###` pseudonyms.

## Status

- **Done:** Phases 1 to 5. The archive is inventoried and parsed, every training message and image has been processed, and the method has been written up as 16 methodology documents, 22 setup entries and 28 comparative case pairs.
- **Phase 6 so far:** independent auditors re-checked 245 claims against the original messages, and their corrections are in every document ([Evidence_Audit.md](06_Validation/Evidence_Audit.md)).
- **Not yet done:** the framework freeze and blind test on the sealed holdout (rest of Phase 6), Phase 7 (comparison with the archive's existing rulebook and summaries), Phase 8 (learning system and AI assistant pack) and Phase 9 (final checks and audit handoff).
- **Holdout:** messages with a US Eastern trading date on or after 2025-12-01 are sealed and have not been read. Everything here comes from ET trading dates 2024-08-19 to 2025-11-24, plus 12 historical example trades from slides Oliver posted (2019 and May 2024).
- Live progress and the resume point: [00_Control/PROJECT_STATE.md](00_Control/PROJECT_STATE.md).

## Reading order

1. [Master_Rulebook.md](02_Methodology/Master_Rulebook.md): the method on one page, then 60 master rules in decision order, each linked to the detailed principles.
2. [Decision_Hierarchy.md](02_Methodology/Decision_Hierarchy.md) and [Discretionary_Reasoning.md](02_Methodology/Discretionary_Reasoning.md): the nine decision stages and how Oliver weighs conflicting signals.
3. [Setup_Encyclopedia.md](02_Methodology/Setup_Encyclopedia.md), then the pages in [Setups/](02_Methodology/Setups/) and [Setup_Taxonomy.md](02_Methodology/Setup_Taxonomy.md).
4. The stage documents: [Market_Context.md](02_Methodology/Market_Context.md), [Stock_Selection.md](02_Methodology/Stock_Selection.md), [Entry_Logic.md](02_Methodology/Entry_Logic.md), [Trade_Management.md](02_Methodology/Trade_Management.md), [Exit_Logic.md](02_Methodology/Exit_Logic.md), [Risk_Management.md](02_Methodology/Risk_Management.md), [No_Trade_Conditions.md](02_Methodology/No_Trade_Conditions.md), [Psychology.md](02_Methodology/Psychology.md).
5. [Strategy_Evolution.md](02_Methodology/Strategy_Evolution.md): what changed over the 15 months, with dates.
6. [Exceptions_and_Contradictions.md](02_Methodology/Exceptions_and_Contradictions.md): where Oliver contradicts himself, and the open questions.
7. [Comparative cases](03_Visual_Library/Comparative_Cases/README.md): pairs of similar charts with different decisions or outcomes.
8. [Trading_Glossary.md](02_Methodology/Trading_Glossary.md): 151 terms, including 42 Cantonese or Chinese terms, for reference.

## How to read a finding

- **IDs.** Messages `R-YYYYMMDD-NNN` (review channel) and `S-YYYYMMDD-NNN` (student room); evidence `EV-<message>-<letter>`; images `IMG-<sha12>`; trades `TRD-YYYYMMDD-TICKER-NN`; sessions `SES-YYYYMMDD`; principles `KR-NNNN`; contradictions `CON-NNN`; comparative cases `CC-NNN`. Formats are in [RESEARCH_SCHEMA.md](00_Control/RESEARCH_SCHEMA.md).
- **Classification:** EXPLICIT (Oliver states it), OBSERVED (his documented behaviour), INFERRED (researcher reading), CONTEXT_DEPENDENT, CONTRADICTED or UNVERIFIED. **Confidence:** HIGH, MEDIUM or LOW, always with a reason.
- **Timing.** Discord timestamps are Hong Kong time; markets are US Eastern. Posting date, trading date and chart date are kept apart, and each principle counts how much of its support describes the decision as it was made, how much was said after the fact, and how much was posted live.
- **Quotation marks.** Double quotation marks hold words that occur in the archive. ‘Single marks’ hold a translation from Cantonese, a condensed statement or a label.
- **To check a claim:** `python3 07_Scripts/show.py --msg R-20250228-010` prints the original message with its neighbours and image descriptions; `python3 07_Scripts/query.py ev EV-R-20250228-010-a` prints an evidence record.

## Counts (training split)

| Item | Count |
|---|---|
| Source files (unique contents) | 1,493 (1,490); 3 exact duplicates; no Git LFS pointers; none unreadable |
| Messages | 7,234: 5,684 training, all processed; 1,550 holdout, sealed |
| Unique images | 1,166 training, all visually inspected; 284 holdout, sealed |
| Evidence records | 2,574 (plus 5 superseded) |
| Trades and trade ideas | 656: 288 taken, 95 missed, 7 rejected, 7 watched, 36 hypothetical, 34 trades or ideas of students, 189 unclear. Results are documented for 153; 503 have no stated result |
| Sessions | 227 |
| Principles | 255 detailed (KR-0100 to KR-1201) and 60 master rules (KR-0001 to KR-0089) |
| Contradictions | 120 logged: 67 explained, 53 open |
| Setups | 22 setups and 61 modifiers; 98.3% of label occurrences map to the taxonomy |
| Escalations | 73: 60 resolved, 13 unresolved |

Message and image coverage is detailed in [COVERAGE_REPORT.md](00_Control/COVERAGE_REPORT.md).

## Main caveats

- **Oliver never wrote the whole method down.** The order of the rules is assembled from partial sequences he wrote and from hundreds of reviewed decisions.
- **Outcomes are thin and selective.** Most trades have no documented result, and he chooses which ones to review. Wins outnumber losses among the reported results, while he puts his own win rate at "3x%" and later "40-50%". Nothing here says how often a setup works.
- **Much of the support is retrospective.** Many principles rest on evening reviews written after the outcome was known. Only 43 of the 435 records that describe his thinking at decision time were posted during the session. Each principle gives its own counts.
- **Translation.** Cantonese is kept in the original and glossed in English; glosses are marked as translations.
- **Not yet tested.** The framework has been audited but not checked against the sealed holdout.

## Folder map

| Folder | Contents |
|---|---|
| [00_Control/](00_Control/PROJECT_STATE.md) | Project state, decisions, schema, task queue, open questions, coverage report, prompts |
| `01_Data/` | Canonical data, generated by scripts only: messages, evidence, chart records, trades, sessions, escalations; `Knowledge_Index.sqlite` is rebuilt locally and not tracked |
| `02_Methodology/` | The reconstructed method (start with the master rulebook) |
| `03_Visual_Library/` | Chart cases that link to the source images (no copies); comparative cases so far |
| `06_Validation/` | Holdout manifest; audits and the holdout evaluation come in Phase 6 |
| `07_Scripts/` | Reproducible pipeline (Python 3.11+, standard library) |
| `08_Intermediate/` | Per-batch agent outputs, synthesis notes, corrections and escalation verdicts |

`04_Manual_Mastery/`, `05_AI_Assistant/` and `09_External_Audit/` will be filled in Phases 8 and 9.

## Reproducing the data

```bash
cd "Oliver Discord Analysis/07_Scripts"
python3 build_manifest.py && python3 parse_messages.py && python3 build_sessions.py && python3 holdout.py
python3 make_batches.py
python3 merge_extraction.py && python3 build_index.py && python3 validate.py --coverage
python3 check_methodology.py --all && python3 check_links.py --pending-ok
```

The agent extraction between `make_batches.py` and `merge_extraction.py` is recorded in `08_Intermediate/` and `00_Control/TASK_QUEUE.json`. The project rules are in the repository's `CLAUDE.md`.
