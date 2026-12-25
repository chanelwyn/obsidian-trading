---
title: Oliver Discord Analysis
type: index
status: final
version: 1.0
holdout_status: includes_holdout
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
updated: 2026-12-25
tags: [oliver-research, index]
---
# Oliver Discord Analysis

A reconstruction of Oliver's discretionary day-trading method from the Discord archive in [`Oliver Discord Achive/`](../Oliver%20Discord%20Achive/) (the folder name is spelt "Achive"). It has two uses: learning to read charts the way he describes it, and giving an AI assistant a knowledge base that names its sources.

This is research for study. It is not trading advice and makes no performance claims. Students appear only as `STU-###` pseudonyms.

**Short version:** [EXECUTIVE_SUMMARY.md](EXECUTIVE_SUMMARY.md). **Report on the whole project:** [FINAL_REPORT.md](FINAL_REPORT.md). **How far to trust it:** [Quality_Report.md](06_Validation/Quality_Report.md). **What changed:** [CHANGELOG.md](CHANGELOG.md).

## Where to start

| You want to | Start with | Then |
|---|---|---|
| Learn the method | [Learning_Roadmap.md](04_Manual_Mastery/Learning_Roadmap.md) | [Curriculum](04_Manual_Mastery/Curriculum.md), [Pattern guide](03_Visual_Library/Pattern_Recognition_Guide.md), [Replays](04_Manual_Mastery/Replay_Exercises/README.md) |
| Prepare or review a session | [PreMarket_Checklist.md](04_Manual_Mastery/PreMarket_Checklist.md) | [Live checklist](04_Manual_Mastery/Live_Trading_Checklist.md), [Decision trees](04_Manual_Mastery/Decision_Trees.md), [Review](04_Manual_Mastery/PostMarket_Review.md) |
| Look up a setup | [Setup_Encyclopedia.md](02_Methodology/Setup_Encyclopedia.md) | its page in [Setups/](02_Methodology/Setups/), [Chart_Index.md](03_Visual_Library/Chart_Index.md) |
| Set up the AI assistant | [Integration_Guide.md](05_AI_Assistant/Integration_Guide.md) | [SYSTEM_PROMPT.md](05_AI_Assistant/SYSTEM_PROMPT.md), [Acceptance_Tests.md](05_AI_Assistant/Acceptance_Tests.md) |
| Check the work | [AUDIT_HANDOFF.md](09_External_Audit/AUDIT_HANDOFF.md) | [Reproduction guide](09_External_Audit/REPRODUCTION_GUIDE.md), [Known limitations](09_External_Audit/KNOWN_LIMITATIONS.md) |

## The method in reading order

1. [Master_Rulebook.md](02_Methodology/Master_Rulebook.md): the method on one page, then 60 master rules in decision order, each linked to the detailed principles.
2. [Decision_Hierarchy.md](02_Methodology/Decision_Hierarchy.md) and [Discretionary_Reasoning.md](02_Methodology/Discretionary_Reasoning.md): the nine decision stages, and how he weighs signals that disagree.
3. [Setup_Encyclopedia.md](02_Methodology/Setup_Encyclopedia.md): 23 setups; names and groups are in [Setup_Taxonomy.md](02_Methodology/Setup_Taxonomy.md).
4. The stages: [Market_Context.md](02_Methodology/Market_Context.md), [Stock_Selection.md](02_Methodology/Stock_Selection.md), [Entry_Logic.md](02_Methodology/Entry_Logic.md), [Trade_Management.md](02_Methodology/Trade_Management.md), [Exit_Logic.md](02_Methodology/Exit_Logic.md), [Risk_Management.md](02_Methodology/Risk_Management.md), [No_Trade_Conditions.md](02_Methodology/No_Trade_Conditions.md), [Psychology.md](02_Methodology/Psychology.md).
5. [Support_After_a_Fall.md](02_Methodology/Support_After_a_Fall.md): bounce or next leg down. Written after the blind test had failed there.
6. [Later_Evidence.md](02_Methodology/Later_Evidence.md) and [Strategy_Evolution.md](02_Methodology/Strategy_Evolution.md): what is new since December 2025, and what changed between August 2024 and June 2026.
7. [Exceptions_and_Contradictions.md](02_Methodology/Exceptions_and_Contradictions.md), with today's state in the [Contradiction_Report.md](06_Validation/Contradiction_Report.md).
8. [Comparative cases](03_Visual_Library/Comparative_Cases/README.md): 28 pairs of similar charts with different decisions or results.
9. [Trading_Glossary.md](02_Methodology/Trading_Glossary.md): his terms, the Cantonese and Chinese ones included.

## How to read a finding

- **IDs.** Messages `R-YYYYMMDD-NNN` (review channel) and `S-YYYYMMDD-NNN` (student room); evidence `EV-<message>-<letter>`; images `IMG-<sha12>`; trades `TRD-YYYYMMDD-TICKER-NN`; sessions `SES-YYYYMMDD`; principles `KR-NNNN`; contradictions `CON-NNN`; comparative cases `CC-NNN`; counterexamples `CX-NNNN`. Formats are in [RESEARCH_SCHEMA.md](00_Control/RESEARCH_SCHEMA.md).
- **Classification:** EXPLICIT (Oliver states it), OBSERVED (his documented behaviour), INFERRED (researcher reading), CONTEXT_DEPENDENT, CONTRADICTED or UNVERIFIED. **Confidence:** HIGH, MEDIUM or LOW, always with a reason.
- **Two periods.** The method was written from posts up to 30 November 2025 and frozen. Posts from 1 December 2025 to 21 June 2026 served as an unseen test and were added afterwards. What they add is marked "Later evidence".
- **Timing.** Discord timestamps are Hong Kong time; markets are US Eastern. Posting date, trading date and chart date are kept apart. Each principle says how much of its support describes the moment of decision and how much was said afterwards.
- **Quotation marks.** Double quotation marks hold words that occur in the archive. ‘Single marks’ hold a translation from Cantonese, a condensed statement or a label.
- **To check a claim:** `python 07_Scripts/show.py --msg R-20250228-010` prints the original message with its neighbours; `python 07_Scripts/query.py ev EV-R-20250228-010-a` prints an evidence record. For messages from December 2025 on, add `--allow-holdout` (after `show.py`, or directly after `query.py`).

## Counts

Whole archive:

<!-- counts:start -->

| Item | Count |
|---|---|
| Files in the archive | 1,493: 1,490 different contents, 3 exact duplicates |
| Messages read | 7,234 of 7,234, by Oliver and 69 students |
| Images looked at | 1,450 of 1,450 |
| Documents and recordings read | 16 of 17; one voice message of 91 seconds could not be transcribed |
| Evidence records | 3,058 |
| Trading sessions with a record | 288 |
| Trades and ideas | 793: 330 taken, 108 missed, 9 rejected, 8 watched, 41 hypothetical, 45 of students, 252 unclear |
| Trades he took with a stated result | 153 of 330. He chooses what he reports, so this gives no win rate |
| Setups | 23, with 76 conditions |
| Principles | 350 |
| Contradictions | 131: 70 explained or corrected, 6 settled, 18 lean to one side, 37 open |
| Glossary terms | 160 |
| Examples and counterexamples for the assistant | 793 and 653 |
| Difficult points passed on for a second look | 102: 71 resolved, 31 unresolved |

<!-- counts:end -->

The numbers in the text of the method documents cover the posts up to 30 November 2025:

| Item | Count |
|---|---|
| Messages and images | 5,684 messages, 1,166 images |
| Trades and trade ideas | 656: 288 taken, 95 missed, 7 rejected, 7 watched, 36 hypothetical, 34 trades or ideas of students, 189 unclear. Results are documented for 153; 503 have no stated result |

Coverage by period and batch: [COVERAGE_REPORT.md](00_Control/COVERAGE_REPORT.md). Every single file: [COVERAGE_MATRIX.csv](09_External_Audit/COVERAGE_MATRIX.csv).

## Main caveats

- **Oliver never wrote the whole method down.** The order of the rules is assembled from partial sequences he wrote and from hundreds of reviewed decisions.
- **Results are thin and selective.** Most trades have no documented result, and he chooses which ones to review. Nothing here says how often a setup works.
- **Much of the support is retrospective.** Many principles rest on evening reviews written after the outcome was known.
- **The blind test was small.** With the framework, readers agreed with his side in 28 and 27 of 34 unseen cases, without it in 23. The clearest gain was in acting or waiting. It measures agreement with his posts, not profit ([Holdout_Evaluation.md](06_Validation/Holdout_Evaluation.md)).
- **The weakest point** is a stock at support after a hard fall. The guide for it is new and untested.
- **Made by AI.** Charts were read, records written and claims audited by language models. Audits found and corrected faults, and some will remain.

## Folder map

| Folder | Contents |
|---|---|
| [00_Control/](00_Control/PROJECT_STATE.md) | Project state, decisions, schema, task list, open questions, coverage report, prompts |
| `01_Data/` | Data made by scripts: messages, evidence, chart records, trades, sessions, questions. `Knowledge_Index.sqlite` is built locally and not tracked |
| `02_Methodology/` | The method |
| `03_Visual_Library/` | Charts by setup, month and stock, with links to the archive |
| `04_Manual_Mastery/` | Learning path, checklists, replays, drills, answer keys |
| `05_AI_Assistant/` | System prompt, knowledge base, protocols, tests |
| `06_Validation/` | Audits, blind test, rule check, contradictions, gaps |
| `07_Scripts/` | Pipeline and checks (Python 3.11 or newer; Pillow and numpy only for chart checks) |
| `08_Intermediate/` | Outputs of the agents, batch by batch |
| `09_External_Audit/` | Handoff for an independent auditor |

## Rebuilding and updating

```bash
cd "Oliver Discord Analysis/07_Scripts"
python run_all.py build --from-source   # rebuild every generated file; git status must stay clean
python run_all.py check                 # all checks
python incremental_update.py            # after a new export: what changed and what to do
```

Use `python3` where `python` is missing. The project rules are in the repository's `CLAUDE.md`.
