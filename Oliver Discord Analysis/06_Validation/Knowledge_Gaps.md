---
title: Knowledge gaps
type: validation
status: final
version: 1.0
phase: 7
generated_by: coordinator
date: 2026-12-25
holdout_status: includes_holdout
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, validation, gaps]
---
# Knowledge gaps

What this research does not know, why, and what could close each gap. Questions where his posts disagree are in the [Contradiction report](Contradiction_Report.md).

## The four gaps that matter most

1. **How he chooses at support after a hard fall.** The framework names both answers, the bounce and the next leg down. The blind readers failed here most often. The [guide written afterwards](../02_Methodology/Support_After_a_Fall.md) has never been tested on unseen cases.
2. **How often anything works.** 177 of the 330 trades that he took have no stated result, and he chooses what he posts. No win rate or expected value can be calculated.
3. **What he sees live.** Order book, tape, news feed and fills are not in the archive. Nearly all posts were written after the close.
4. **What he passes on.** Only 9 rejected trades are on record, against 330 taken ones.

## Sources that are missing

| Missing | Effect | Can it be closed? |
|---|---|---|
| A voice message of 91 seconds from January 2025 (attachment `ATT-da12e19ae371f56d`) | It may hold teaching content. It could not be transcribed here. | **Yes.** Listen to it and write down what he says (OQ-002). |
| Videos, Patreon posts, YouTube and Evernote links that he mentions | Some reviews, and his swing-trading journal, are only there. The swing method is probably under-documented. | Only with access to them (OQ-005). |
| His classes and course notes | Students quote them in the room, for example a stop one or two ticks beyond the level (EV-S-20260131-044-a). Only such second-hand remarks are in the archive. | Only with the notes. |
| Days without a review | In the first 15 months, 217 of 322 US sessions have one. He says that he stops writing when he is losing. Bad days are under-represented. | No. |
| Reviews after 24 April 2026 | The student room continues until 21 June 2026, and 62 of its last 142 messages are his, but none is a daily review. Later changes may be missing. | With a new export: `07_Scripts/incremental_update.py`. |
| Author and sources of the older rulebook in the archive | It was compared, not used as evidence. | Only if Chan knows (OQ-003). |

**If you have access to his Patreon,** these posts promise the most, judging by their titles:

| Post | Could answer |
|---|---|
| "Second Day Playbook 教學" and "Second day play vs Daily capitulation Mindset" (R-20241005-007, R-20241005-008) | attack on day 1 or on day 2 after a daily turn |
| "Daily Capitulation Playbook: XPEV, TAL", 7 April 2025 (R-20250408-001) | buying after a hard fall |
| "Volume Overview成交量概述" (R-20250715-026) | when the doubled volume bar is needed (CON-421) |
| "如何有效地控制Bad Day" (R-20241009-001) | how to control a bad day (CON-042, CON-301) |
| "3-April-2025 UAA Anti Opening drive" (R-20250404-001) | what "Anti" means in his titles (CON-215) |

## Setups with thin evidence

| Setup | What is missing |
|---|---|
| [Trapped gap](../02_Methodology/Setups/SET-TRAPPED-GAP.md) | Defined after the freeze from two cases in one week. No stop and no exit are documented. |
| [Range scalp](../02_Methodology/Setups/SET-RANGE-SCALP.md) | Three wins, no loss, no stop. Not seen again in the later months. |
| [Reversal pattern](../02_Methodology/Setups/SET-REVERSAL-PATTERN.md) | Each shape on one to three dates. Head and shoulders and triple tops have no stated conditions. Not seen again. |
| [Anti](../02_Methodology/Setups/SET-ANTI.md) | No trade shows all four of his conditions before the entry. No stop of its own. |
| [Capitulation short](../02_Methodology/Setups/SET-CAPITULATION-SHORT.md) | The trigger he used is recorded for few trades. No later trade is filed under this name. |
| [Failed opening drive](../02_Methodology/Setups/SET-OPENING-DRIVE-FAILED.md) | Entry timing rests on three trades. No later trade is filed under this name. |
| [Bounce short](../02_Methodology/Setups/SET-BOUNCE-SHORT.md) | The label changed its meaning between 2024 and 2025. |

For all setups, **exits and stops are weaker than entries**. He states them less often, and his own exits often differ from his rule.

## What was never tested

- **Everything written after the freeze:** the 12 principles of the support guide, the 23 later principles and the trapped gap. They were made from the same posts that would test them.
- **Rules that never came up again:** KR-0011 and thirteen setup conditions (capitulation short M2 to M4, Anti M2 to M5, bounce short M1, reversal pattern M1 to M3, range scalp M1 and M2). Not seen is not refuted.
- **Quiet moments.** The 34 blind cases come from trades that he posted. Nobody has tested whether the framework says ‘nothing here’ when there is nothing.
- **Live use.** The assistant was tested with written cases, not on a running market.

## What this archive cannot answer

- Whether the method makes money, for him or for anyone else.
- What size to trade. He gives share counts for single trades, not a rule tied to an account.
- How the method does in other years. The posts cover August 2024 to June 2026.
- How to read the tape. He describes it in words, and a few still pictures of an order book are no substitute for watching it.

## Open questions about single cases

31 of 102 questions about charts and wording stay unresolved, for example which of two stocks a remark means. They are listed in `01_Data/Escalations.jsonl` and `Escalations_Holdout.jsonl`. Two of them touch a rule: whether a 1- or 2-minute bar carries the stop, and whether the doubled-volume bar is needed for the first entry or only for adding.

## Five questions to ask Oliver

If you can reach him, these answers would close the most.

1. A stock falls fast into daily support. What makes you buy the turn, and what makes you wait and short the base?
2. When do you use the 1-minute bar and when the 2-minute bar for your trigger and stop?
3. After a daily turn, when do you attack on day 1 and when do you wait for day 2?
4. When do you enter before the break? What must be true?
5. What makes you give up on a stock for the day?

## How to close gaps yourself

| Step | Closes |
|---|---|
| Listen to the voice message and add a short note | one missing source |
| Take a screenshot **at** each decision, with time, bar, stop and reason ([Post-market review](../04_Manual_Mastery/PostMarket_Review.md)) | your own test data, free of hindsight |
| Record the trades you pass on, with the reason | the missing ‘no’ cases |
| Add each new Discord export with `incremental_update.py` and test the later principles on it **before** reading his comments | the untested principles |
