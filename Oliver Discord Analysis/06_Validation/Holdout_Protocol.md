---
title: Blind Test Protocol
type: validation
status: fixed before the holdout was opened; clarifications listed in section 10
phase: 6
date: 2026-12-24
holdout_status: sealed when this page was committed
tags: [oliver-research, validation, holdout, protocol]
---
# Blind Test Protocol

This page was written and committed **before anyone opened the holdout**. It fixes the cases, questions and scoring, so the results cannot shape the test. Changes made later are listed at the end, with the reason.

## 1. Question

Given only what could be known at one moment, does the frozen framework say what Oliver then did or said he would do?

The test measures **agreement with Oliver**, not profit. A trade that lost money can be a correct reading of his method, and the reverse.

## 2. Material

- **Framework:** the files and hashes in [Framework_Freeze.json](Framework_Freeze.json). They come from US trading dates up to 2025-11-24.
- **Holdout:** US trading dates from 2025-12-01, 46 dated review sessions, 1,550 messages and 284 images ([Holdout_Manifest.json](Holdout_Manifest.json)).
- **Order of work:** freeze, commit, open the holdout, extract it with the same prompts as the training months, build the cases, collect the answers, commit the answers, then score.
- The agents that extract the holdout do not read the framework, so their labels are Oliver's words and not ours.

## 3. Cases

**Which decisions qualify.** Oliver's own decisions in the holdout that have a ticker, a trading date, a stated decision (took it, missed it, waited, or passed) and at least one posted chart on which the moment of decision can be found.

**Sampling.** A script draws about 36 cases with seed `20261225`:

| Group | Target |
|---|---|
| Took it, long | 12 |
| Took it, short | 12 |
| Missed, waited or passed | 12 |

At most two cases per session and one per ticker and day. If a group has too few qualifying decisions, all of them are used and the shortfall goes to the other groups.

**Moment shown.** For trades he took, the script also draws, with equal chance, one of two moments:

- *at the trigger*: the chart ends on the bar where he acted;
- *before the trigger*: the chart ends 4 to 8 bars earlier, when he had not yet acted.

The answers must therefore separate ‘now’ from ‘not yet’. A chart that always ended on the entry bar would give the answer away.

**What a case contains.** One or two charts, cut off at the chosen bar, and a short neutral list of facts that he says he knew before acting (daily picture, news, premarket, market).

**What is removed.** The ticker, the dates, everything to the right of the chosen bar, the price tag and status line, his drawn marks, his setup name, his grade, his decision and the result. Names are hidden because the language model may remember real price moves from these months.

**Check for leaks.** The coordinator reads every case next to the source before use. A case that gives away the answer is repaired or dropped, and dropped cases are listed.

## 4. Who answers

| Reader | Model | Sees the framework | Purpose |
|---|---|---|---|
| E1 | Opus | yes | Best use of the framework |
| E2 | Sonnet | yes | Second reader |
| E3 | Sonnet | no | Control: what general trading knowledge gives without the framework |

- The readers work in a separate folder that holds only the exported framework (E1, E2) and the cases. A file monitor logs any access to the archive, the data folder or the holdout outputs during the test, and an answer set with such an access is void.
- The readers do not see each other's answers. They are told that some charts end before a possible entry and that some stocks were never traded.

## 5. Answer form

For each case, before seeing anything further:

| Field | Values |
|---|---|
| Side | long, short, none |
| Action now | act, wait, avoid |
| Waiting for | the event that would end the wait |
| Setup | first and second choice from the 22 setups (the control names the setup in its own words) |
| Trigger | event and price area |
| Stop | place and reason |
| First target or exit idea | in words |
| Grade | A, B, C or not enough information |
| Missing information | what would most change the answer |
| Confidence | 0 to 100 for side, action and setup |
| Abstain | yes or no for each of side, action and setup |
| Rules used | framework rule numbers (E1, E2) |

## 6. Scoring

The answer key holds Oliver's documented decision with message IDs and is written before the answers are read. A separate auditor scores the answers without knowing which reader wrote them.

| Measure | Counted as agreement |
|---|---|
| **Side** (main measure) | Same side as the side he took, wanted or was watching. For a stock he passed on entirely, ‘none’. |
| **Action** (main measure) | ‘act’ at the trigger of a trade he took or says he wanted; ‘wait’ before the trigger; ‘wait’ or ‘avoid’ where he waited or passed, as documented. |
| **Setup** | First choice in the same setup family; second choice reported separately. |
| **Trigger** | Same structure (for example, break of the same level). |
| **Stop** | Same structure, where he states a stop. |
| **Grade** | Same letter, where he states one. |
| **Reasoning** | 0 to 3: does the answer rest on the reasons he gave? Scored without regard to the result of the trade. |

- An abstention counts as neither right nor wrong. Coverage (answers given) and agreement on the answered cases are both reported.
- Results are given as counts with 95% Wilson intervals. With about 36 cases an interval spans roughly 30 points, so small differences mean nothing.

**Comparisons.**

1. Fixed guesses: always ‘long’, always ‘act’, and the most common setup in the training trades.
2. E2 against E3: the same model with and without the framework, case by case (exact sign test).
3. High-confidence answers against low-confidence answers.

## 7. Rules out of sample

Separately from the cases, every master rule and each setup's required conditions are checked against all holdout evidence: supported, extended, contradicted or not seen, with message IDs. This check is not blind, because the reader knows the rule. An auditor re-checks a sample.

## 8. What will count as what

| Outcome | Reading |
|---|---|
| E1 and E2 agree with Oliver clearly more often than the fixed guesses and E3 | The framework carries information about his decisions. |
| E1 and E2 beat the fixed guesses but not E3 | The charts and general knowledge explain the agreement; the framework adds little that is measurable here. |
| Neither beats the fixed guesses | The framework does not predict his decisions at this level of detail. |

The result is recorded in [Holdout_Evaluation.md](Holdout_Evaluation.md) whatever it is. The frozen framework is not changed until then.

## 9. Known limits, stated in advance

- Oliver posts mostly after the close and chooses what to post, so the cases are his memorable decisions and not a fair sample of his day.
- Cut-off charts are rebuilt from full-session screenshots. The facts beside them come from his later account of what he knew.
- The readers are language models. Their knowledge may include market history from these months; hidden names reduce that risk but do not remove it.
- One person's decisions over five months, seen through about 36 cases, support broad statements only.

## 10. Changes after commitment

Made on 24 December 2026, after the holdout was read and **before the cases were drawn**:

1. **Daily-chart decisions** (three qualify) are always shown at the trigger. Four to eight daily bars earlier he was not watching the stock, so that moment would test nothing.
2. **Decisions with several entries** use the first marked bar.
3. **‘Stated decision’** is read strictly. A chart with ‘short’ or ‘long’ written on it does not qualify when no message says that he took, missed, waited for or passed on the trade. This leaves out 62 of his chart examples and keeps the answer key to what he says he did.

Made on 24 December 2026, after the draw and **before any reader started**:

4. **Two decision bars moved by one bar.** Measured against the time axis, the marked breakout in case C02 is the 10:16 bar (the draw said 10:14), and the range break in case C21 is the 13:54 bar (the draw said 13:52). [Draw.json](Blind_Test/Draw.json) keeps the original values; [Answer_Key.json](Blind_Test/Answer_Key.json) holds the corrected ones.
5. **The packet.** 34 cases with 49 charts were built and none was dropped. The coordinator compared every chart with its source. Names, dates, price tags, Oliver's marks and level lines, and all later bars are gone. The last bar is shown complete, so a trigger bar that closed strongly shows a few minutes of what followed. Facts about shares to borrow and short-sale restrictions are left out, because they point to one side.
6. **An extra answer field, `recognised`.** The reader says whether it thinks it knows the stock or the day. Cases with a correct guess are also reported separately.
7. **Two instances per reader.** Each reader runs as two separate instances with 17 cases each (C01 to C17 and C18 to C34), because the framework and all charts together do not fit one working memory. The instructions are the same.
8. **Setup agreement at two levels.** Strict: the first choice belongs to the family of the setup listed first in the key. Wide: it belongs to any family the key accepts, because Oliver's words sometimes fit two setups. Where he gave no name, the key marks the mapping as the coordinator's reading.
9. **Case C34** has a plan on both sides. ‘Long’ and ‘short’ both count as the right side there, ‘none’ does not.
10. **The control reader** gets one neutral sentence about the trader and nothing else about his method.
