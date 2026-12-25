---
title: Changelog
type: control
status: final
version: 1.0
holdout_status: includes_holdout
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research]
---
# Changelog

What changed in the method and its records, newest first. Decisions about the way of working are in [DECISIONS.md](00_Control/DECISIONS.md). Dates are UTC.

## Version 1.0, 25 December 2026

First complete release. The basis for comparison is the framework frozen on 24 December 2026 (commit `5efd851`), before the later posts were opened.

| | At the freeze | Version 1.0 |
|---|---|---|
| Posts used | to 30 November 2025 | all, to 21 June 2026 |
| Principles | 315 | 350 |
| Setups | 22 | 23 |
| Contradictions logged | 120 | 131 |
| Trade and idea records | 655 | 793 |
| Glossary terms | 151 | 160 |

No principle was deleted, and no rule was silently rewritten to fit the later posts. What they add stands in lines or blocks marked as later evidence. The frozen version can be restored with `python 07_Scripts/freeze_framework.py --export DIR`.

### New principles

**[Support after a fall](02_Methodology/Support_After_a_Fall.md)**, written because the blind test failed there. It has not been tested on unseen cases.

- KR-1300 Place first: level held, or air below
- KR-1301 A fast leg into a held level favours the bounce
- KR-1302 No new short into a fast leg
- KR-1303 The first bounce shows who holds the level
- KR-1304 He prefers a turn sign, yet often buys into the fall
- KR-1305 Volume climax: strongest buy sign, most needed without a level
- KR-1306 Room: short towards the next level, not at it
- KR-1307 Weak premarket at the low: short the opening break
- KR-1308 Massive gap: let the open decide
- KR-1309 Back at the level on a later day without a bounce: weaker
- KR-1310 Overrules: news, index, no way to short, stock habit
- KR-1311 Nothing clear: two paths or no trade

**[Later evidence](02_Methodology/Later_Evidence.md)**, ideas first seen from December 2025 on.

- KR-1320, 1321 Trapped buyers and trapped shorts
- KR-1322, 1323 Offering news: a named price sets a level, and that price is target and turning area
- KR-1324 Halts: the bounce after the third down-halt
- KR-1325 Measured move: an area where the fall may end
- KR-1326 Capitulation in stages, with an easy and a hard mode
- KR-1327, 1328 Stop width follows the reward still open; fix that reward before the entry
- KR-1329, 1330 No follow-through while he watches the book: out. One idea, many executions, one trade
- KR-1331, 1332 Trade the repeat of a stock's habit; one easy name, watched to the end
- KR-1333 Swing as an extension, sized by equity
- KR-1334 A proper consolidation: enough time and tight bars
- KR-1335, 1336, 1337 The sheet before the session; scanner hits are candidates; names that follow a futures price rank low
- KR-1338 Back side: confirmed only when the prior daily bar low breaks
- KR-1339 When the index breaks down, search for bases that break
- KR-1340, 1341 Early entry over the pullback highs; the three-leg run into yesterday's high
- KR-1342 One easy setup first, then size, then further setups

**New setup:** [Trapped gap](02_Methodology/Setups/SET-TRAPPED-GAP.md), from two cases in one week. Confidence is low.

### Modified interpretations

| Where | Before | Now |
|---|---|---|
| Holding or banking a winner (CON-160, 250) | open | the reward that is left decides: far from the target he keeps the bar stop, near it he takes profit |
| Buying a flush with news (CON-120, 204) | open | allowed, but ‘hard mode’ |
| Offering gaps (CON-127) | open | the offering price is the target; above it there is room to fall |
| Swing trades (CON-082) | a possible shift | an extension for times when day trading does not pay |
| Four-stage market model (KR-1117, KR-1121) | known from a summary | read in the original screenshot (IMG-5d1f064ec92f); only a strong stage 2 and the over-extended phase have a playbook |
| Daily "back side" (CON-103) | gap-up days as an exception | his test is the break of the prior daily bar low; on PONY he took the other reading back the next session |
| Bouncy ball short, daily condition (CON-229, 405) | needed | a preference: a later trade that he graded A+ had neither |
| Three setup conditions | mandatory | contradicted by later posts and marked so in the [rule check](06_Validation/Holdout_Rule_Check.md) |

Of 133 frozen rules and conditions, the later posts support 49, extend 67 and contradict 3; 14 were not seen again.

### Corrected errors

- **Trades of students filed as Oliver's:** eight ideas from student documents and questions now carry the status `student_trade`. A question in the assistant's acceptance test led to the find; all trades were then checked for it.
- **Hindsight in ‘known before the decision’:** all 792 trade records were read again. 340 fields in 272 trades were moved to the outcome or to hindsight, or reworded.
- **One trade was two:** WOLF on 31 March 2025 is now a win and a mixed trade.
- **Trade directions** that did not match the text (CON-228) were put right.
- **Posting times** in US Eastern were wrong in 200 evidence records and are recomputed.
- **‘Gap’ where there was none:** 131 chart notes and 71 trade and evidence records called a long first bar a gap, or gave the change of the whole day as its size. The two contexts he names for the bouncy-ball short (gap down, over-extended daily) therefore fit fewer of his early examples than the files said. ABR, his "perfect example", had neither. This agrees with the later posts: a preference, not a condition.
- **Chart library:** a second reader opened the picture of every one of the 140 entries. 426 corrections went in, and eleven entries moved to the right page or setup. The same wrong readings were corrected in the setup pages, the comparisons and the records.
- **PLUG on 7 October 2025** is a bouncy ball, not a lower-high short. He underlines the name in his own list of plays.
- **Settled questions called open:** about 18 sentences. A script now compares every such sentence with the escalation records.
- **Final audit:** of 225 claims written after the freeze, 36 were partly right and 3 wrong. The faults were corrected wherever they occurred ([Quality report](06_Validation/Quality_Report.md)).
- **Blind-test material:** 17 of the 34 cases have a doubtful point, found after the test. Answers and scores were left as they are; the effect is calculated in the [evaluation](06_Validation/Holdout_Evaluation.md#found-after-the-test).
- **One second-hand rule** that no record held was added: a student says how stops are taught in class (EV-S-20260131-044-a).

### Contradictions

- **Settled by his later posts (6):** CON-082, 120, 127, 160, 204, 250.
- **Leaning to one side (18):** listed in the [contradiction report](06_Validation/Contradiction_Report.md).
- **New (11):** CON-400 to 405 and 420 to 422 come from the later posts and the support study. CON-430 (stay with the working name, or change fast) and CON-431 (offering news) come from the final reading.
- **Open:** 37. Fifteen questions among them change a decision.

### Learning material, chart library and assistant

- New: roadmap, curriculum, checklists, decision trees, 34 blind replays, two drills with 48 cut charts, answer keys, 140 chosen chart entries, an index of all charts, and the assistant package.
- The assistant package has its own version. Three test rounds on 0.2 to 0.4 led to 1.0. Version 1.1 took in the final audit, and 1.2 the fourth test round. Results: [Assistant_Acceptance.md](06_Validation/Assistant_Acceptance.md).

### Remaining uncertainties

- How he chooses at support after a hard fall. The guide is new and untested.
- How often anything works: 177 of the 330 trades that he took have no stated result, and he chooses what he posts.
- Exits and stops rest on fewer statements than entries.
- One voice message of 91 seconds could not be transcribed.

The full list is in [Knowledge_Gaps.md](06_Validation/Knowledge_Gaps.md).

### Source revision

Unchanged since the start: Git tree `42f680f4f13a4145918362d4f4d87f0d69590d54`, 1,493 files, 7,234 messages, last message 21 June 2026.

## Before the release

| Date | Commits | What |
|---|---|---|
| 24 December 2026 | `8d689f3` | Phase 6 audit of 245 claims: 118 correct, 81 with a small fault, 43 partly right, 3 wrong. 222 text and 141 data corrections. Quotation marks, strength labels, support timing and counts checked across all documents |
| 24 December 2026 | `5efd851`, `05e5b31` | Framework frozen, then the freeze recorded |
| 24 December 2026 | `9272cc5` to `1449796` | Blind test and check of the frozen rules against the later posts |
| 13 to 18 December 2026 | `b5ff11b` to `d4168d4` | Phase 5: the method written from the records |
| 12 and 13 December 2026 | `e7c9d7a` to `6efee2e` | Pilot month, then all messages, charts and documents to November 2025 |
| 12 December 2026 | `edc6448` | Inventory, message data, sessions, holdout, agents |

## How to add an entry

After a new export, follow [`incremental_update.py`](07_Scripts/incremental_update.py). Then add a section on top with: new principles, modified interpretations, corrected errors, resolved contradictions, remaining uncertainties and the source revision (old and new tree hash, number of messages).
