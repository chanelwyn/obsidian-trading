---
title: Holdout Evaluation
type: validation
status: blind test and rule check recorded on 24 December 2026; the frozen framework was not changed before this record
phase: 6
date: 2026-12-24
corrections_added: 2026-12-25
holdout_status: includes_holdout
tags: [oliver-research, validation, holdout]
---
# Holdout Evaluation

## Freeze record

| Item | Value |
|---|---|
| Frozen at | 2026-12-24T09:01:03+00:00 |
| Git commit of the frozen framework | `5efd851835a9c6ae9895f9b23431411aed732ab0` |
| Files | 49 (`02_Methodology/`, `03_Visual_Library/`, `RESEARCH_SCHEMA.md`) |
| SHA-256 over all files | `5f638a842c5eaf42fe02e68d0289400f61e1f1192b6bac23191a9b38c875d03e` |
| Hash of each file | [Framework_Freeze.json](Framework_Freeze.json) |
| Check | `python3 07_Scripts/freeze_framework.py --verify` |
| Test rules, fixed before the holdout was opened | [Holdout_Protocol.md](Holdout_Protocol.md) |

The holdout (US trading dates from 2025-12-01) stayed sealed until this record was committed. No message, image or record from it was used in the framework.

## Result in short

- The framework carries information about Oliver's decisions, most clearly about **when to act** and about his **short trades**. With 34 cases the gain on the side alone is not proven.
- Readers with the framework named his side in 28 and 27 of 34 cases, the same language model without it in 23, and ‘always long’ is right in 18.
- They agreed on acting now or waiting in 30 and 26 of 34 cases. Without the framework it was 19, and ‘always act’ is right in 23.
- **Main weakness:** a stock that has fallen hard and sits at a support. Six of the eight cases in which a framework reader got the side wrong are of this kind. The framework describes both answers, the bounce and the next leg down, but not how he chooses between them.
- Out of sample, 52 of 133 rules and conditions are supported, 67 are extended by something new, 3 are contradicted and 11 are not seen ([Holdout_Rule_Check.md](Holdout_Rule_Check.md)).
- **Corrections of 25 December 2026** stand in [Found after the test](#found-after-the-test). The recorded numbers above and below were not changed. With the corrections the picture stays the same.

This is agreement with one trader's posted decisions. It says nothing about profit.

## Blind test

34 decisions from 1 December 2025 to 23 April 2026, drawn by seed, shown as cut-off charts without names or dates. Rules: [Holdout_Protocol.md](Holdout_Protocol.md). Every number below is calculated by `python3 07_Scripts/blind_score.py --check`.

| Step | Record |
|---|---|
| Cases drawn | [Draw.json](Blind_Test/Draw.json) |
| Charts, instructions and answer key committed before any reader started | commit `9272cc5` |
| Answers committed before scoring | commit `99bfd02`, [Answers](Blind_Test/Answers/E1.jsonl), [Run_Record.json](Blind_Test/Run_Record.json) |
| Scores and the two judges' marks | commit `beec552`, [Scores.json](Blind_Test/Scores.json) |
| Access check | No file outside the readers' folders was opened during the test; no answer is void |

### Agreement

| Measure | E1 (Opus, framework) | E2 (Sonnet, framework) | E3 (Sonnet, no framework) | Fixed guess |
|---|---|---|---|---|
| **Side** | 28 of 34, 82% (67–92) | 27 of 34, 79% (63–90) | 23 of 34, 68% (51–81) | always long: 18 of 34, 53% |
| **Act now or wait** | 30 of 34, 88% (73–95) | 26 of 34, 76% (60–88) | 19 of 34, 56% (40–71) | always act: 23 of 34, 68% |
| Both right | 26 of 34, 76% | 22 of 34, 65% | 16 of 34, 47% | – |
| Setup family, first choice | 28 of 34, 82% | 27 of 34, 79% | 21 of 34, 62% | most common training setup: 18 of 34, 53% |
| Trigger mark, 0 to 2 | 1.5 | 1.4 | 1.0 | – |
| Reasoning mark, 0 to 3 | 2.4 | 2.1 | 1.9 | – |
| Stop mark, 0 to 2 (6 to 7 cases) | 1.5 | 1.0 | 1.2 | – |

Brackets hold 95% Wilson intervals. The setup row uses the wide key of clarification 8; with the strict key it is 23, 24 and 18 of 34, against 13 for the fixed guess. Nobody abstained, so coverage is 34 of 34 for every reader. Trigger, stop and reasoning are averages of two judges who did not know which reader wrote what. The judges gave the same mark in 93 of 101 trigger pairs and 89 of 102 reasoning pairs, and never differed by more than one point.

### Same model with and without the framework

| Measure | Only E2 right (or better) | Only E3 right (or better) | Sign test, p |
|---|---|---|---|
| Side | 8 | 4 | 0.39 |
| Act now or wait | 8 | 1 | 0.04 |
| Both | 9 | 3 | 0.15 |
| Setup family | 10 | 4 | 0.18 |
| Trigger mark | 13 | 6 | 0.17 |
| Reasoning mark | 13 | 7 | 0.26 |

All six differences point the same way, but only one is below 0.05, and six tests were made. E1 against E3 also mixes in the stronger model: side 9 to 4 (p = 0.27), act or wait 14 to 3 (0.01), reasoning 16 to 4 (0.01).

### Reading under the rules fixed in advance

The protocol named three possible outcomes. This one lies **between the first and the second**. The framework readers beat the fixed guess on the side, and E1 also does on the action. Compared with the same model without the framework, the gain is measurable for acting or waiting and only a tendency for side, setup, trigger and reasoning. A larger test could settle it; this archive has no further unseen material.

### Where the framework helps

| Group | Cases | E1 side / action | E2 side / action | E3 side / action |
|---|---|---|---|---|
| He took it, short | 8 | 7 / 8 | 7 / 5 | 1 / 4 |
| He took it, long | 13 | 9 / 11 | 9 / 10 | 13 / 10 |
| Missed, waited or passed | 13 | 12 / 11 | 11 / 11 | 9 / 5 |
| He acted at this moment | 23 | 21 / 23 | 19 / 15 | 16 / 10 |
| He waited or passed | 11 | 7 / 7 | 8 / 11 | 7 / 9 |

- **Shorts.** E3 answered ‘long’ in 29 of 34 cases. General trading knowledge reads a deep fall as a chance to buy; the framework tells the reader when Oliver shorts it.
- **Longs.** The price is paid here: E3 is right on all 13 longs, the framework readers on 9.
- **Confidence means something.** With a confidence of 70 or more, E1 is right on the side in 18 of 20 cases and E2 in 17 of 17. Below 70 it is 10 of 14 and 10 of 17.
- **Two styles.** E1 never missed a trigger but acted too early four times. E2 never acted too early but waited through 8 of 23 triggers.

### Where it fails, and what was missing

| Case | Oliver | Framework readers | What decided it for him |
|---|---|---|---|
| C15 DCH, 13 Feb | waits for a long | both: short, bouncy ball | "very over extended" plus a daily support area; the turn out of the base was his signal (R-20260214-005, R-20260214-012) |
| C25 DVLT, 23 Dec | waits for a long | both: breakdown short | He expected a fast opening drop into daily support and bought it (R-20251224-003, R-20251224-007) |
| C32 IBM, 23 Apr | waits for a long | E1: opening-drive short, act | "over extended enough" for a very large company, with a daily support area below (R-20260424-005, R-20260424-008) |
| C16 GUTS, 29 Jan | short, acts | both: long at the premarket low | A plan for both sides, "long above the range or short below the range"; the first bar broke the range (R-20260130-008) |
| C20 NFE, 18 Mar | waits for a short | both: capitulation long | "too over extended, wait it bouncy ball": at support he waits for the next base instead of buying (R-20260319-007) |
| C31 ASST, 14 Jan | long, acts | both: failed-drive short | "long the first pullback" after the opening push; yesterday's fall did not count against it (R-20260115-013) |
| C05 NTSK, 12 Mar | long, acts | E2: short, waits | He bought the turn of the opening flush near the prior daily low (R-20260313-004) |
| C19 MVIS, 5 Mar | wanted the short | E2: none, too thin | He counts a late break of a flat shelf as a miss (R-20260306-016) |

1. **Which side at a support after a hard fall?** C05, C15, C16, C20, C25 and C32 turn on this. In C15, C25 and C32 the reader itself named Oliver's side as the main alternative, so the framework had the pieces but no way to weigh them. What he adds in his own words is how far the move is stretched, whether the level is a daily one, and speed.
2. **How far is far enough?** E1 acted too early in C04, C07, C20 and C32. Oliver wanted a much deeper fall, one or two more small bars, or a daily area that had not been reached.
3. **Size of the idea.** In the five cases that he graded A, all framework readers gave B. Their own A grades went to other cases. The framework does not reproduce his grades.
4. **Information they asked for.** Most answers name the news, the tape, the shares to borrow and the daily chart, where it was not shown. Oliver had all four in front of him.

### Checks on the result

| Cases left out | Cases left | Side E1 / E2 / E3 | Action E1 / E2 / E3 |
|---|---|---|---|
| None | 34 | 28 / 27 / 23 | 30 / 26 / 19 |
| Trace of the next bar at the chart edge (C09, C10, C15) | 31 | 26 / 25 / 21 | 27 / 23 / 17 |
| Another case hints at the outcome (C16, C25, C29) | 31 | 27 / 26 / 21 | 27 / 24 / 17 |
| Stock recognised by E1 (C12, C14, C22, C32) | 30 | 25 / 23 / 21 | 27 / 24 / 17 |
| All of these | 24 | 22 / 20 / 17 | 21 / 19 / 13 |

The picture does not change when the doubtful cases are left out.

### Limits

- **Small sample.** 34 cases of one trader over five months; intervals span about 25 to 30 points.
- **His selection.** He posts memorable trades after the close. The cases are not a fair sample of his day, and ‘he passed’ is rare.
- **The key is partly our reading.** The setup label is his own word in most cases; where he gave none, the coordinator chose the closest setups. The coordinator also knew the framework.
- **The last bar is complete.** A trigger bar that closed strongly shows a few minutes of what followed. It can also mislead: in C16 the first bar had already bounced from the low he shorted into.
- **Model knowledge.** E1 recognised four stocks. Hidden names lower that risk and do not remove it.
- **Judges.** Wording can hint at a reader who knows the framework, so the judges were not perfectly blind.
- **No live test.** Charts were rebuilt from full-session screenshots; there was no tape, no news feed and no time pressure.

## Rules out of sample

Not blind: four agents compared every master rule and every mandatory setup condition with all evidence from the holdout, and an auditor re-checked 40 items. Full table: [Holdout_Rule_Check.md](Holdout_Rule_Check.md).

| | Items | Supported | Extended | Contradicted | Not seen |
|---|---|---|---|---|---|
| Master rules | 60 | 20 | 39 | 0 | 1 |
| Mandatory conditions of the setups | 73 | 32 | 28 | 3 | 10 |

- **Contradicted.** Two conditions say that a bouncy-ball short needs a gap down or a daily over-extended uptrend. His NFE trade of 18 March 2026, "A+ Trade", had neither. The third says that the opening-range side follows the daily gap; he plans both sides and trades the one that breaks (GUTS, OLMA, TPET).
- **Not seen** is not refuted. The Anti, the range scalp, the reversal patterns and most capitulation shorts hardly occur in these months.
- **Error rate of this check.** The auditor changed the verdict in 4 of 40 items and corrected details in 6 more. In the randomly drawn part it was 1 and 5 of 23. The 93 items without a second look will hold some errors of the same kind.

## Found after the test

Added on 25 December 2026. The cases became the learning sets, and the final audit read them again. Answers, key and scores stay as they were recorded on 24 December.

### Faults in single cases

| Case | Fault | What it means |
|---|---|---|
| C06 RERE | He bought at 5.50. The last bar shown closes at 5.70, close to his exit. | ‘Act’ at the price shown was not his trade. Waiting for a return to 5.50 is a fair answer, but it scored zero. |
| C03, C05, C11, C16 | His entry and part of the move after it lie inside the last bar shown (in C03 probably). | ‘Act’ means at the break, not at the close of the bar. |
| C26 IRBT | The daily chart leaves out the bar of 4 December, the pause day. | The readers could not see the whole setup. |
| C27 SMPL | The packet gives a held ask at 10.80 as a fact. He wrote it from memory (R-20260410-003). | The fact is less certain than it looked. |
| C24 KITT | The key says ‘act’. He did not trade, because it was too late in the day (R-20251205-002). | ‘Act’ is what he teaches with the chart, not what he did. |
| C34 OLMA | The key says ‘wait’ at 09:36. He bought the break of 14 two minutes later (TRD-20260309-OLMA-01). | Wait and act were close together. |
| C09 UAVS | The key names the 1.49 high as the trigger. His mark on the chart is at about 1.44. | The trigger marks for this case are soft. |
| C29 IRBT | The stop of 2.09 does not match the day low on his own chart, 2.12. | The stop marks for this case are soft. |
| C01 JOBY | The key cuts his sentence before "and failed long" (R-20260130-018). | He missed the short at the open, as the key says. The sentence goes on to a later long. |
| C02 WVE | He does not use the name bouncy ball. | The setup name is our reading. |
| C17 TME, C30 DVLT | The setup that fits best, the trapped gap, was named only after the test. | No reader could have named it. |

### The marks without the doubtful cases

| Cases left out | Cases left | Side E1 / E2 / E3 | Action E1 / E2 / E3 |
|---|---|---|---|
| None | 34 | 28 / 27 / 23 | 30 / 26 / 19 |
| The last bar already holds part of his move (C03, C05, C06, C11, C16) | 29 | 24 / 24 / 19 | 25 / 23 / 16 |
| A statement in the packet or the key is in doubt (C24, C26, C27, C34) | 30 | 24 / 23 / 19 | 26 / 22 / 17 |
| The facts shown or his own words support the key only weakly (C01, C14, C15, C16, C19, C20, C25, C28, C31) | 25 | 24 / 24 / 19 | 22 / 21 / 17 |
| All of these | 17 | 16 / 17 / 11 | 14 / 14 / 12 |

The reader without the framework comes last in every row. The groups are small, so read this as a check of the picture and not as a new result. The numbers come from [Found_Later.json](Blind_Test/Found_Later.json), calculated by the same script.

### The rule check after the final audit

The final audit read 30 more verdicts against the original messages. Three conditions moved from supported to not seen, because the later posts touch them only from the side: SET-ANTI-M5, SET-BOUNCE-SHORT-M1 and SET-CAPITULATION-SHORT-M2. The current count is:

| | Items | Supported | Extended | Contradicted | Not seen |
|---|---|---|---|---|---|
| Master rules | 60 | 20 | 39 | 0 | 1 |
| Mandatory conditions of the setups | 73 | 29 | 28 | 3 | 13 |
| Together | 133 | 49 | 67 | 3 | 14 |

In both audits together, 66 of the 133 items were read a second time. The final verdict differs from the first one in 5 of them.

## What follows for the framework

The frozen version stays available at the commit above. After this record was committed, the evidence was added to the final knowledge base, and every change is listed in the project's change log:

1. The three contradicted conditions become preferences, with the counter cases named.
2. The extensions are added to the rules, marked as evidence from December 2025 on.
3. New behaviour gets its own entries: trapped buyers' stops, offering prices, halts, staged capitulation entries, stop width chosen by the reward that is left.
4. The open question at a support after a hard fall is written up with all known cases from both periods, as a decision guide and not as a rule.
