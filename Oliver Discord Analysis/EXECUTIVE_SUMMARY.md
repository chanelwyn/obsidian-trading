---
title: Executive summary
type: index
status: final
version: 1.0
holdout_status: includes_holdout
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
updated: 2026-12-25
tags: [oliver-research, index]
---
# Executive summary

Oliver never wrote his method down in one place. This project read everything in the Discord archive (July 2024 to June 2026) and put the method together from what he said and did. The result serves two purposes: learning to read charts this way yourself, and giving an AI assistant a knowledge base that names its sources.

It is research for study, not advice. It cannot say whether the method makes money.

## The method in ten points

1. **Tradability first.** A stock that cannot be borrowed, or not at a sensible size, is out. Hardly anything else removes a trade by itself; most conditions change the size (KR-0002, KR-0022).
2. **The daily chart names the side and the room.** Then come the news, and how strong the stock is against its group (KR-0024, KR-0025, KR-0028, KR-0030).
3. **Plan before the open:** levels, what happens if they break or hold, alerts, a target. Stocks between two levels are left alone (KR-0035, KR-0036).
4. **The open tests the plan.** Live price at the level can overrule it, and the index helps with timing (KR-0040, KR-0041).
5. **Wait for the setup's own shape and trigger.** For a capitulation that is mostly a climax bar on about twice the volume (KR-0045, KR-0047, KR-0055).
6. **The stop belongs to the trigger,** usually the breakout bar or one cent past the level. He enters where that stop is closest (KR-0060, KR-0608).
7. **Size follows the grade and the expected value,** within what the stock's liquidity carries (KR-0004, KR-0060).
8. **In the trade, the reward that is left decides.** Far from the target he keeps the bar stop; near it he sells into speed (KR-0070, KR-1328).
9. **Waiting is a decision, with a named end** (KR-0006).
10. **Review the decision, not the money,** and let the review change the next session (KR-0085).

He breaks several of these rules himself and says so. Holding winners is his main unresolved weakness (KR-0073).

## What was discovered

- **His rules are weights, not switches.** A trade with a missing condition is often taken smaller, not skipped.
- **Names mean different things at different times.** "Capitulation", "back side" and "bounce short" changed their use; the glossary dates each meaning.
- **The older rulebook in the archive is too strict.** Of 223 claims in it, 126 hold; 62 are overstated, 18 contradicted, 9 falsely precise and 8 not found. Most faults are remarks about one stock turned into general rules.
- **He plans exits less clearly than entries,** and his own exits often differ from what he teaches.
- **New since December 2025:** fix the possible reward before the entry, ask who is trapped, treat news as a harder case, and wait for the prior daily low to break before calling a daily turn.

## How well it holds

| Test | Result |
|---|---|
| 34 unseen decisions, shown without name or date | The framework's readers agreed with his side in 28 and 27 cases; the same language model without the framework in 23; ‘always long’ is right in 18 |
| Act now or wait, same cases | 30 and 26, without the framework 19 |
| 133 frozen rules and conditions against seven new months | 49 supported, 67 extended, 3 contradicted, 14 not seen |
| Two rounds of independent audits, 470 claims | 385 correct or with a small fault, 79 partly right, 6 wrong; the faults were corrected |
| Assistant package, 15 fixed prompts | no forbidden answer in the last three rounds; every point met in 13 (Claude Sonnet) and 12 (Claude Haiku) of 15 |

With 34 cases, only the gain in acting or waiting is statistically visible. Details and doubts are in the [evaluation](06_Validation/Holdout_Evaluation.md).

## What stays uncertain

- **Support after a hard fall.** The blind readers failed here most often. The [guide](02_Methodology/Support_After_a_Fall.md) written afterwards is untested.
- **How often anything works.** 177 of the 330 trades that he took have no stated result.
- **37 contradictions are open.** Fifteen questions among them change a decision ([Contradiction_Report.md](06_Validation/Contradiction_Report.md)).
- **One voice message** of 91 seconds could not be transcribed.
- **The auditors are AI models too.** The [audit pack](09_External_Audit/AUDIT_HANDOFF.md) is made for somebody outside to check the work.

## What is here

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

## How to begin

1. Read [the method on one page](02_Methodology/Master_Rulebook.md#the-method-on-one-page).
2. Follow the [learning roadmap](04_Manual_Mastery/Learning_Roadmap.md), and do the [replays](04_Manual_Mastery/Replay_Exercises/README.md) before you open their answer keys.
3. Set up the assistant with the [integration guide](05_AI_Assistant/Integration_Guide.md) once you can read a chart without it.
