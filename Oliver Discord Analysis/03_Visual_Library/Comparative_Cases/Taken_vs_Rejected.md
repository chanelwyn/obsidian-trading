---
title: "Taken versus rejected opportunities"
type: visual_library
status: final
version: 1.0
phase: 5
task_id: P5-CONTRAST
generated_by: contrastive-analyst (content); 07_Scripts/build_comparative_cases.py (links, index tables)
holdout_status: pre_freeze
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, visual-library, comparative-cases]
---
# Taken versus rejected opportunities

## Purpose and scope

Pairs in which Oliver took one trade and explicitly rejected a comparable one. Case A is the taken trade and case B the rejected one. Two pairs come from a single session (PSKY, OPEN); one pairs two names nine days apart (UAMY, FMC). Method and conventions are in [README.md](README.md).

## Summary

- Every rejection cited a missing climax or a missing turn: no big green bars or volume x2-x3 at the PSKY top (CC-020), no capitulation while OPEN was far above VWAP (CC-021), no x2 in FMC's steady decline (CC-022).
- In the two same-session pairs the taken trade came after the turn: a prior-bar-low break at the 10 EMA (PSKY) and a failed bounce off a large bid on the backside (OPEN).
- The rejections were rule-based, not outcome-based. In hindsight the PSKY top and the OPEN crush would have paid; the FMC rejection avoided a further decline.
- The one taken trade that lost (UAMY) broke the rule that the FMC rejection applied; his long bias at daily support made the difference.

## Pairs

### CC-020 · PSKY: the capitulation short he rejected versus the turn short he took
- **Setups:** [SET-ANTI](../../02_Methodology/Setups/SET-ANTI.md), [SET-CAPITULATION-SHORT](../../02_Methodology/Setups/SET-CAPITULATION-SHORT.md), [SET-BREAKDOWN-SHORT](../../02_Methodology/Setups/SET-BREAKDOWN-SHORT.md)
- **Case A — PSKY, trading date 2025-08-13 (taken: short the breakdown after the turn, win stated):** TRD-20250813-PSKY-03 · Evidence: EV-R-20250814-021-a, EV-R-20250814-025-a, EV-R-20250814-029-a, EV-R-20250814-033-a, EV-R-20250814-036-a, EV-R-20250814-037-a, EV-R-20250814-042-a · Charts: [PSKY 2-minute, first red bar breaking the prior bar low · IMG-f9aa20ac958a](../../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-342e771820ae0935.png), [PSKY 2-minute, two shorts · IMG-0952f436aae7](../../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-b114b5ed5ffafdc6.png)
  - *Decision-time:* After a range of about two hours, a parabolic extension to about 17.5 by about 13:10 (chart). His alternative to a capitulation short: "就係用關鍵買賣點既Anti concept" (that is, the Anti concept from the key buy/sell points): wait for the first big red bar that breaks the prior bar low (his line near 17.05), then "等佢form lower high" (wait for it to form a lower high). In the event: "ok, this time is short the breakdown": the first S stands near 16.7-16.9 (about 13:18-13:20), just above the 10 EMA, which was his target ("first short target EMA").
  - *Afterwards:* "and that break prior bar high so that i flat all"; a second short on the renewed breakdown near 16.0, then a steady fall to VWAP (chart). "大家睇我好似賺好多, 但其實我都好廢, 我會因為second short, short 20k 太大, 而又太快有profit 而走得太快" (everyone sees me making a lot, but I was poor: the second short at 20k was too big and the profit came too fast, so I left too early); "if second short can hold, that would be 35k" (hindsight). Lesson: "big picture !!! if you spot stock over extended, and turn, you can just stupidly short every breakdown = =".
- **Case B — PSKY, trading date 2025-08-13 (rejected: capitulation short at the top):** TRD-20250813-PSKY-02 · Evidence: EV-R-20250814-016-a, EV-R-20250814-017-a, EV-R-20250814-018-a · Charts: [PSKY 2-minute, first red bar breaking the prior bar low · IMG-f9aa20ac958a](../../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-342e771820ae0935.png)
  - *Decision-time:* During the climb: "price 沒有super big green and green" (price had no super-big green bars); "vol 亦都沒有x2x3 咁上" (volume did not rise x2 or x3 either). The chart shows no volume expansion into the top.
  - *Afterwards:* "so I didn't short any capitulation". The stock fell from the top to VWAP (chart), so a top short would have paid in hindsight.
- **What changed the decision:** The capitulation criteria (big green bars, volume x2-x3) were absent, so he waited for the turn instead of shorting strength.
- **Missing condition:** For B, a climax: neither price nor volume expanded at the top.
- **Separating variables:** (1) Climax criteria absent at the top. (2) A turn trigger: the first big red bar breaking the prior bar low, then a breakdown at the 10 EMA.
- **Dominant signal:** The turn (the prior-bar-low break) after a top without a climax.
- **What invalidated the thesis:** For B, nothing was invalidated: it was never valid by his criteria. For A, the first short was closed flat when price broke the prior bar high.
- **Recognisable beforehand:** YES — bar size and volume at the top, and the first prior-bar-low break, are visible as they print.
- **Classification:** EXPLICIT · **Confidence:** HIGH — both decisions are in his words in one review, and both rules recur on other dates: the x2 condition (EV-R-20250718-028-a, EV-R-20251031-006-a) and waiting for the backside (EV-R-20241113-004-a, EV-R-20250722-004-a).
- **Support timing:** A pre-decision 1, during 2, post-outcome 1, retrospective 3; B retrospective 3 (posted from 2025-08-14 00:26 ET, the night after the session).

### CC-021 · OPEN: the short he refused above VWAP versus the backside short at the bid
- **Setups:** [SET-CAPITULATION-SHORT](../../02_Methodology/Setups/SET-CAPITULATION-SHORT.md), [SET-BOUNCY-BALL-SHORT](../../02_Methodology/Setups/SET-BOUNCY-BALL-SHORT.md), [SET-DAILY-OVEREXTENDED-TURN](../../02_Methodology/Setups/SET-DAILY-OVEREXTENDED-TURN.md)
- **Case A — OPEN, trading date 2025-07-21 (taken: short at the 3.90 bid on the backside, win stated):** TRD-20250721-OPEN-01 · Evidence: EV-R-20250722-020-a, EV-R-20250722-023-a, EV-R-20250722-025-a, EV-R-20250722-029-a · Charts: [OPEN 2-minute, peak and crush · IMG-c12476deab03](../../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-ddcb047816556fe6.png), [OPEN 1-minute, drift into 3.90 · IMG-fbb509d4c591](../../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-c0ca701b5e6b8b0d.png)
  - *Decision-time:* After the peak near 4.40 and the crush to about 3.98 on near-record volume, price drifted lower in small bars towards 3.90 by about 11:50 (charts): "because 3.90 have a huge 120k bid there ... and chart give you a bouncy ball pattern"; "then here is really talking to me !!! ... baby, ready to short me". Fill price and time are not stated.
  - *Afterwards:* "meet the huge bid, and can't bounce at all ... this is gift"; "i will say this one can be easily 5k or 10k ... but i only won 2k".
- **Case B — OPEN, trading date 2025-07-21 (rejected: short during the three-leg push above VWAP):** TRD-20250721-OPEN-02 · Evidence: EV-R-20250722-004-a, EV-R-20250722-006-a, EV-R-20250722-007-a, EV-R-20250722-010-a, EV-R-20250722-011-a, EV-R-20250722-016-a · Charts: [OPEN 2-minute, three legs · IMG-962a06adf297](../../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-2db738423883f059.png), [OPEN 2-minute, peak and crush · IMG-c12476deab03](../../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-ddcb047816556fe6.png)
  - *Decision-time:* A three-stage climb from an opening flush at 2.62 to about 4.24 by about 11:32, far above VWAP (about 3.32) (chart). "but can say 3 leg push up, in this daily content is so crazy already !!!"; yet "as lance said, if above vwap, don't short it unless it really capitulate"; "i would say, even at this point, OPEN still not capitulate"; "I still don't think short is a good decision now"; "wait for the backside !!!!".
  - *Afterwards:* The parabola peaked near 4.40 and reversed in three or four red bars to about 3.98 on near-record volume (chart): "turn out this pullback, for me impossible to catch". A short from about 4.24 would first have had to sit through the push to about 4.40 (researcher reading of the chart).
- **What changed the decision:** The turn. Above VWAP without a climax he would not short; once the crush had happened and price could not bounce off a large bid, he did.
- **Missing condition:** For B, a capitulation (a volume and bar spike) or a backside.
- **Separating variables:** (1) Position relative to VWAP and the turn: far above VWAP in the push versus on the backside after the crush. (2) Tape: a large bid that price could not bounce from. (3) Climax: none during the push.
- **Dominant signal:** The backside, triggered by the failure to bounce off the 3.90 bid.
- **What invalidated the thesis:** For B, the thesis was never active; the A+ daily context alone was not a trigger.
- **Recognisable beforehand:** YES — the distance from VWAP, the absence of a climax and the bid at 3.90 were visible at each decision.
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — both decisions are in his words in one review; the rejection rests on a rule he attributes to another trader, and the crush that followed shows the rejection gave up the fastest part of the move.
- **Support timing:** A post-outcome 1, retrospective 3; B post-outcome 1, retrospective 5 (posted from 2025-07-22 00:25 ET, the night after the session).

### CC-022 · UAMY versus FMC: the waterfall long he took versus the one he refused nine days later
- **Setups:** [SET-CAPITULATION-LONG](../../02_Methodology/Setups/SET-CAPITULATION-LONG.md), [SET-CAPITULATION](../../02_Methodology/Setups/SET-CAPITULATION.md)
- **Case A — UAMY, trading date 2025-10-21 (taken: long into daily support, loss stated):** TRD-20251021-UAMY-01 · Evidence: EV-R-20251022-002-a, EV-R-20251022-005-a · Charts: [UAMY 2-minute waterfall · IMG-278496c134f4](../../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-2830afb14e9e497e.png)
  - *Decision-time:* As in CC-019: consecutive red bars from about 12.6 to about 11.3 in about 15 minutes after the open, volume not expanding, into the 11-11.30 support: "bar 既角度係over extended into daily support ... my bias looking for long".
  - *Afterwards:* A loss (amount not stated): "over extended 唔等於Capitulation ... price 沒有x2 ... vol 沒有x2".
- **Case B — FMC, trading date 2025-10-30 (rejected: long after a gap-down waterfall):** TRD-20251030-FMC-01 · Evidence: EV-R-20251031-004-a, EV-R-20251031-006-a · Charts: [FMC 2-minute · IMG-a5b49eeb714f](../../../Oliver%20Discord%20Achive/Oliver%20MTJ%20-%20Trading%20-%20oliver-review.txt_Files/image-e8a177e53dd31801.png)
  - *Decision-time:* Fresh bad news on Day 1 (the trade record lists an earnings miss, a guidance cut and a dividend cut) in a long daily downtrend: "Daily long term down trend, bad fundamental no one willing to buy ... low prob for playing bounce in rubblish stock Fresh news, First day gap down. ... Don't Fight the Trend Until it Really Really Capitulatory". On the 2-minute chart, a premarket spike to about 22 at 09:28, then a steady staircase of red bars with lower highs to about 15.8 by about 10:10 on steady volume: "2min even drop a lot, but the red bar so steady nor the Vol suddenly spike x2 ... No reason to play long until it make right side of V, higher low, higher high, then risk low of the day".
  - *Afterwards:* A small bounce to about 16.4 that faded (chart); no trade.
- **What changed the decision:** Whether the climax rule was applied. In UAMY a long bias from daily support overrode it; in FMC the daily (downtrend, fresh news, Day 1) agreed with it.
- **Missing condition:** In both, price x2 and volume x2; in B also any reason for a long bias.
- **Separating variables:** (1) The x2 climax rule applied versus overridden by bias. (2) Daily context and news: a marked support after a big run (bias long) versus a long-term downtrend with fresh negative news on Day 1 (no long bias).
- **Dominant signal:** The absence of a climax, once bias no longer overrode it.
- **What invalidated the thesis:** For A, the waterfall continued without a climax; for B, the steady decline never formed a right side of the V.
- **Recognisable beforehand:** YES — neither 2-minute picture had a climax as it printed, and the daily and the news were known before the open.
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — both sides are in his words with the same criteria; that the UAMY loss shaped the FMC decision nine days later is a researcher inference (INFERRED) that he does not state.
- **Support timing:** A post-outcome 1, retrospective 1; B retrospective 2 (posted 2025-10-30 21:50 ET).

## Open questions and evidence gaps

- Only seven rejected-trade records exist in the training set; other rejections may sit in messages without a trade record.
- Whether the UAMY loss influenced the FMC decision is not stated.
- The fill price and time of the OPEN short at 3.90 are not stated.

## Related documents

- [README.md](README.md), [Reversals_Successful_vs_Failed.md](Reversals_Successful_vs_Failed.md), [High_vs_Low_Conviction.md](High_vs_Low_Conviction.md)
- [No_Trade_Conditions.md](../../02_Methodology/No_Trade_Conditions.md), [Setup_Encyclopedia.md](../../02_Methodology/Setup_Encyclopedia.md)
