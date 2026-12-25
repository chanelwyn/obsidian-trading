---
title: Quality report
type: validation
status: final
version: 1.0
phase: 9
generated_by: coordinator
date: 2026-12-25
holdout_status: includes_holdout
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, validation]
---
# Quality report

How well the work was checked, what the checks found, and how far to trust the result.

## Result

- **The archive is covered.** Every message was read, every picture was looked at, and every file is accounted for. One voice message could not be transcribed.
- **The claims rest on his posts.** Of 470 claims in two audits, 385 were right or had a small fault, 79 were partly right and 6 were wrong. All faults found were corrected.
- **The method predicts his behaviour better than chance, not perfectly.** Clearest for acting or waiting, weakest at support after a hard fall.
- **It is not proven to make money,** and this archive cannot prove it.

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

## How far to trust what

| Part | Trust | Why |
|---|---|---|
| Quotes, dates, message references | high | checked by script against the archive, all of them |
| What he says about setups, levels, stops | high to medium | audited samples; each claim shows its own confidence |
| The order of the nine stages | medium | put together from partial sequences |
| Which condition is a must and which a preference | medium | the most frequent fault in the first audit; three conditions were later contradicted |
| Prices read from pictures | medium | approximate; most pictures had one reading |
| Principles from December 2025 on | medium to low | no unseen test |
| Support after a fall | low to medium | written after the test had failed there |
| How often a setup works | none | results are stated for less than half of his trades |

## Checks by reading

All of these were done by AI agents that had not written what they checked, with two exceptions: the coordinator checked the word ‘gap’ and marked the answers of the assistant.

| Check | Size | Result | What was done |
|---|---|---|---|
| Pilot audit and chart review, December 2026 | 68 checks, 15 chart records, 10 difficult points | 56 checks passed; one chart record with a material misreading | instructions for all later agents rewritten |
| Phase 6 audit ([Evidence_Audit.md](Evidence_Audit.md)) | 245 claims, 30 chart records, 19 difficult points | 118 correct, 81 small faults, 43 partly right, 3 wrong | 222 text and 141 data corrections |
| Blind test ([Holdout_Evaluation.md](Holdout_Evaluation.md)) | 34 unseen decisions, 3 readers, 2 judges | side 28, 27 and 23 of 34; act or wait 30, 26 and 19 | support after a fall studied and written |
| Frozen rules against later posts ([Holdout_Rule_Check.md](Holdout_Rule_Check.md)) | 133 rules and conditions, 66 checked twice | 49 supported, 67 extended, 3 contradicted, 14 not seen | later evidence added to each rule |
| Older rulebook and vault notes ([Existing_Rulebook_Comparison.md](Existing_Rulebook_Comparison.md)) | 432 statements, 24 read twice | 204 confirmed, 122 overstated, 41 contradicted | list of corrections for the notes |
| Final audit | 225 claims written after the freeze | 148 correct, 38 small faults, 36 partly right, 3 wrong | 287 records and many texts corrected |
| Chart library on the pictures ([first part](../08_Intermediate/Agent_Reports/P9-ACR-V.md), [second part](../08_Intermediate/Agent_Reports/P9-ACR-V2.md)) | all 140 entries on 127 pictures | 13 correct, 99 small faults, 24 partly right, 4 wrong | 426 edits, 11 entries moved; the same faults corrected in setup pages, comparisons and records |
| The word ‘gap’ in chart notes ([P9-GAP.md](../08_Intermediate/Agent_Reports/P9-GAP.md)) | 491 chart records | wrong in 131 charts and in 71 trade and evidence records | corrected; one condition of the bouncy-ball short is weaker than thought |
| Reading of all trade records for hindsight | 792 records | 340 fields in 272 trades held something known only later | moved or reworded |
| Assistant ([Assistant_Acceptance.md](Assistant_Acceptance.md)) | 15 prompts, 2 models, 5 rounds | every point met in 13 and 12 of 15; nothing forbidden in the last three rounds | package repaired after each round |

### Final audit by part

| Part | Claims | Correct | Small fault | Partly right | Wrong |
|---|---|---|---|---|---|
| Later principles | 35 | 27 | 3 | 5 | 0 |
| Contradictions, later-evidence lines, rule check | 58 | 35 | 9 | 14 | 0 |
| Learning material | 48 | 32 | 11 | 5 | 0 |
| Trades, counterexamples, comparisons, conditions | 84 | 54 | 15 | 12 | 3 |

26 different faults were material: they would change how a rule or a case is used. The most frequent kinds were weak or wrong evidence (27), a missing counterexample (15), a conclusion that is too broad (13), a wrong class or status (11) and wrong timing (9).

## Checks by script

`python 07_Scripts/run_all.py check` runs them all. What each one proves is in the [reproduction guide](../09_External_Audit/REPRODUCTION_GUIDE.md#4-run-the-checks).

| Check | Last result, 25 December 2026 |
|---|---|
| Form of all records, 148 batches | pass |
| IDs in 136 documents exist, later evidence only in marked places | pass |
| Words in double quotation marks occur in the archive | about 6,300 found, 0 missing |
| Counts and timing lines quoted in the text | current |
| Links | no broken link |
| Generated pages, assistant data, audit tables | equal to a fresh build |
| Frozen framework and blind-test scores | hashes and scores reproduced |
| Drill and blind-test charts | cut again from the archive, equal pixel for pixel |
| Student names in the outputs | none |
| Archive | unchanged since the start |

A rebuild from the archive in a fresh copy of the repository gave the same files, on Linux and with the Windows builds of Python and Git.

## Faults found late

These slipped through several checks. They show where others may still hide.

1. **Ideas of students filed as Oliver's.** Eight records. Found because a tester of the assistant wondered about one of them, not by an audit.
2. **Hindsight in ‘known before the decision’.** Every third trade record held some. Reviews are written afterwards, and the first readers did not always separate the two.
3. **Doubtful blind-test cases.** In 17 of 34 the picture, a statement or the key had a weak point. The judges had not been asked about that.
4. **Rules stated too strictly.** One remark about one stock easily becomes a rule. The older rulebook has the same fault more often.
5. **‘Gap’ written for a long first bar.** A reviewer found it on four of 36 pictures of the library. The check of all such notes then found it on 131. Other words of the chart notes have not been checked one by one like this.
6. **One wrong reading in several places.** A sample of 36 library notes had nine faults that mattered, so the other 104 were opened too. Those had 13 more. Some of the same readings stood on the setup pages as well: a base under a falling VWAP that was flat, an entry one bar too early, a trade under the wrong setup name.

## Completion criteria of the brief

| Criterion | State | Evidence |
|---|---|---|
| Every source accounted for | met | [COVERAGE_MATRIX.csv](../09_External_Audit/COVERAGE_MATRIX.csv) |
| Every accessible message processed | met | [COVERAGE_MESSAGES.csv](../09_External_Audit/COVERAGE_MESSAGES.csv) |
| Every unique accessible image visually inspected | met | same matrix, column `visual_status` |
| Missing sources documented | met | [Knowledge_Gaps.md](Knowledge_Gaps.md), [KNOWN_LIMITATIONS.md](../09_External_Audit/KNOWN_LIMITATIONS.md) |
| Attachment links verified | met | 1,470 attachments, all present |
| Material findings traceable | met | [CLAIMS_REGISTER.csv](../09_External_Audit/CLAIMS_REGISTER.csv) |
| Chronology audited | met | timing was the first point of both audits; four header dates corrected (D-006) |
| Contradictions investigated | met; 37 stay open | [Contradiction_Report.md](Contradiction_Report.md) |
| Cross-references valid | met | `check_links.py`, `check_methodology.py --all` |
| Holdout evaluation documented | met | [Holdout_Evaluation.md](Holdout_Evaluation.md) |
| Educational material usable | met; not yet tried by a learner | [Learning_Roadmap.md](../04_Manual_Mastery/Learning_Roadmap.md) |
| Knowledge base searchable | met | `05_AI_Assistant/`, `07_Scripts/kb_search.py` |
| Assistant prompt ready for testing | met | [Assistant_Acceptance.md](Assistant_Acceptance.md) |
| Portability verified | in part | same files and all checks pass on Linux and with the Windows builds of Python and Git; a real Windows PC and macOS not tried |
| Audit materials available | met | [AUDIT_HANDOFF.md](../09_External_Audit/AUDIT_HANDOFF.md) |
| Limitations reported | met | [KNOWN_LIMITATIONS.md](../09_External_Audit/KNOWN_LIMITATIONS.md) |

## What would improve it most

1. An audit from outside with its own sample.
2. The five questions to Oliver in [Knowledge_Gaps.md](Knowledge_Gaps.md#five-questions-to-ask-oliver).
3. A test of the untested principles on the next Discord export, before his comments are read.
4. Your own screenshots taken at the moment of decision.
