---
title: Pullback long / dip buy (in an up-trending stock)
type: setup
setup_id: SET-PULLBACK-LONG
direction: long
family: continuation_pullback
task_id: P5-ENC-E
generated_by: methodology-researcher
status: final
version: 1.0
phase: 5
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
confidence: HIGH
tags: [oliver-research, setup]
---

# Pullback long / dip buy (SET-PULLBACK-LONG)

The pullback long buys a fast pullback into a clear support area in a stock that is already trending up. The entry comes where the pullback holds, or where it briefly breaks the support and then reclaims it (a false breakdown), and the trade is expected to bounce at once. The thesis is that in a bullish trend buyers outnumber sellers. Shorts who sold into the rise are sitting on a quick profit they have not yet taken, so a false breakdown makes them cover just as buyers step in, and the bounce is fast. On 2025-01-16 Oliver set this down as the "low float pullback trade": four steps and a hard warning never to take it in a back-side (weak) stock. He uses the same idea under the names "first pullback", "dip long", "dip buy" and "farmer skill". In July 2025 he called dip buys into a strong stock's support ‘a variation of the capitulation trade’; [CON-260](#con-260--dip-buy-pullback-in-an-uptrend-or-a-capitulation-variation-re-test-of-taxonomy-con-003) tests that overlap.

| Field | Value |
|---|---|
| Direction | long |
| Family | continuation_pullback |
| Parent / children | none / none. Neighbours: [SET-CAPITULATION-LONG](SET-CAPITULATION-LONG.md), [SET-SUPPORT-LONG](SET-SUPPORT-LONG.md), [SET-BREAKOUT-LONG](SET-BREAKOUT-LONG.md), [SET-RANGE-AT-TOP-BREAKOUT](SET-RANGE-AT-TOP-BREAKOUT.md), [SET-BOUNCY-BALL-LONG](SET-BOUNCY-BALL-LONG.md) |
| Period seen | 2024-09-06 to 2025-10-17 (trading dates); 20 distinct evidence dates |
| Oliver evidence / all evidence | 35 / 35 (34 posts in the review channel, written after the session; 1 post in the live room, EV-S-20250926-016-a) |
| Temporal class (extraction) | 25 RETROSPECTIVE, 10 DURING_EXECUTION (9 of the 10 are review posts describing what he did) |
| Trades by status | 27: taken 13, missed 2, rejected 0, unclear 8, hypothetical 4 |
| Trades with a documented result | 6 of 27 (5 win, 1 loss); 21 have no documented result. Two of the six (CHPT, NAK) are matched by label but do not meet the setup's up-trend condition (section 22) |
| Chart records | 56 |
| Overall confidence | HIGH for the definition and mandatory conditions; MEDIUM for entries, stops and management; LOW for outcomes |

## 1. Setup name
- Canonical name: pullback long / dip buy in an up-trending stock (`SET-PULLBACK-LONG`). Oliver's own name for the codified version is "low float pullback trade" (review of 2025-01-16). [EXPLICIT · HIGH] EV-R-20250117-004-a, EV-R-20250117-005-a
- He also calls it the "pullback trade" and, when applied the next day, "low float dip long". [EXPLICIT · HIGH] EV-R-20250117-014-a, EV-R-20250120-002-a

## 2. Alternative terminology
- "pullback long", "first pullback", "pullback support long". [EXPLICIT · MEDIUM] EV-R-20241031-008-a, EV-R-20241031-011-a, EV-R-20241029-017-a
- "buy the dip", "dip long", "dip buy". [EXPLICIT · MEDIUM] EV-R-20240909-001-a, EV-R-20250724-041-a, EV-R-20250716-015-a
- "farmer skill" / "trading farmer skill": his name for buying every dip in a strong trend (gloss from how he uses it; he never defines it). [EXPLICIT · MEDIUM] EV-R-20250213-009-a, EV-R-20250401-039-a
- "sit trend long": a with-trend long held by trailing the trend (LYFT). [EXPLICIT · MEDIUM] EV-R-20250213-013-a
- "first pullback breakout" and "second break": an entry on the break of the pullback's high. This form overlaps with [SET-BREAKOUT-LONG](SET-BREAKOUT-LONG.md). [EXPLICIT · MEDIUM] EV-R-20241111-015-a, EV-R-20251020-012-a
- The anti-label for the same trade in a weak stock: "on9 trade" (Cantonese slang: stupid) and "逆勢trade" (counter-trend trade). [EXPLICIT · HIGH] EV-R-20250117-014-a
- Descriptive labels attached to this setup: "weak pullback", "fast pullback", "gap up and pullback to prior bar high", "pullback to VWAP", "speed up into support". [EXPLICIT · MEDIUM] EV-R-20250109-022-a, EV-R-20250117-022-a, EV-R-20241017-023-a, EV-R-20250213-013-a, EV-R-20250716-032-a

## 3. Underlying trading thesis
- "Bullish Trend mean Buyer > Seller", yet "some seller keep shorting when up up up". [EXPLICIT · MEDIUM] EV-R-20250117-019-a
- "fast pullback is important ... because that mean short seller make a quick profit without profit taking yet". [EXPLICIT · MEDIUM] EV-R-20250117-022-a
- The support area matters "because buyer and seller all watching this area". Shorts hope for a breakdown and may add, but they treat a false breakdown as the signal to cover. [EXPLICIT · MEDIUM] EV-R-20250117-024-a
- Short covering plus new buyers "make the bounce so fast". [EXPLICIT · MEDIUM] EV-R-20250117-028-a
- In the July 2025 knife-catch form the same logic is told through seller exhaustion: one seller keeps pressing the ask, finally market-sells everything at the most panicky moment, and that low "的確大機會見底" (is very likely the bottom). [EXPLICIT · MEDIUM] EV-R-20250716-035-a, EV-R-20250716-036-a, EV-R-20250716-038-a
- Hence the operating test: the trade must bounce immediately, or it is wrong (section 13). [EXPLICIT · HIGH] EV-R-20250117-030-a

## 4. Suitable market environment
- He said that opening-drive-up stocks that pull back and form a setup (long the pullback support or the breakout) were "super effective when 2021 market". [EXPLICIT · MEDIUM] EV-R-20241029-017-a
- In late October 2024 he said the very bullish market forced him to watch long setups he rarely does. RDDT was ‘just adapting to the market’. [EXPLICIT · MEDIUM] EV-R-20241031-010-a, EV-R-20241031-014-a
- From late August 2025 he prefers longs in general, because short locates under SSR became hard to fill while "long no limit". This affects all longs, not this setup in particular. [CONTEXT_DEPENDENT · MEDIUM] EV-R-20250830-009-a, EV-R-20250830-010-a
- Index or regime filters specific to this setup: UNKNOWN — not documented in the training material (searched: pullback/dip evidence for SPY, QQQ, index, market). For regime in general see KR-0102 and KR-0109 in [Market_Context.md](../Market_Context.md).

## 5. Stock selection requirements
- The stock must be trending up: "Must BEBEBE ... UPUPUP Trending stock". [EXPLICIT · HIGH] EV-R-20250117-014-a
- For low-float longs: "confirm daily is strong intraday is strong then you only can do: 1 breakout long 2 dip long". [EXPLICIT · MEDIUM] EV-R-20250724-041-a
- Pick the right stock first: "don't stupid try short every day low or long every day high in ramdom stock" (R-20250401-037, said just before the ICCT dip example). [EXPLICIT · MEDIUM] EV-R-20250401-039-a
- The documented names were in play for a reason:
  - RDDT and IONQ: a daily breakout (IONQ with a partnership headline) plus a strong opening drive. [EXPLICIT · MEDIUM] EV-R-20241031-011-a, EV-R-20241111-015-a
  - LAES: the premarket broke the prior daily bar high. [EXPLICIT · HIGH] EV-R-20250120-006-a
  - CAN: a "Super strong" day 1. [EXPLICIT · MEDIUM] EV-R-20250716-015-a
- The idea is not confined to low floats. LYFT, RDDT and IONQ are larger names, while the four-step rule was drawn from low-float examples. [OBSERVED · MEDIUM] EV-R-20250213-013-a, EV-R-20241031-008-a, EV-R-20250117-004-a
- Cross-reference: KR-0202 (in play), KR-0208 (low-float universe) and KR-0213 (momentum longs want a catalyst and a strong daily) in [Stock_Selection.md](../Stock_Selection.md).

## 6. Higher-timeframe context
- A strong or breaking-out daily supports the long bias: "if have the daily breakout, strong opening drive upmove ... then form bull bias". [EXPLICIT · MEDIUM] EV-R-20241111-025-a, EV-R-20241031-011-a
- He reads the daily by the prior bar more than by moving averages. LAES had faded on the daily from a spike (chart IMG-3c749e11682f), yet "daily chart pre market break prior bar high, ready to go" was enough for the dip long; see [CON-261](#con-261--up-trend-requirement-versus-the-laes-dip-long-under-a-faded-daily). [EXPLICIT · HIGH] EV-R-20250120-006-a
- The multi-day version: a dip on day 2 into day-1 support after a super-strong day 1 (CAN). [EXPLICIT · MEDIUM] EV-R-20250716-015-a
- LYFT's daily was "not very weak, look like range bounce pattern". The plan was two-sided around 12: long if it held above 12, short if it broke 12 with volume. [EXPLICIT · MEDIUM] EV-R-20250213-007-a
- Back side (a turned daily with lower highs and lower lows intraday) excludes the setup; see KR-0111 in [Market_Context.md](../Market_Context.md). [EXPLICIT · MEDIUM] EV-R-20250426-007-a, EV-R-20250117-014-a
- Timeframe for reading the pullback: on GPUS the "5min chart is good pullback trade chart" when the 2-minute view looks noisy. [EXPLICIT · MEDIUM] EV-R-20251007-026-a

## 7. Intraday structure
- His sequence: "1 bullish trend (Must be) -> 2 form intraday support area, and fast pullback to that area -> 3 false breakdown as a entry -> 4 tape show buying power". [EXPLICIT · HIGH] EV-R-20250117-005-a
- On LAES the next day: "1 powerful upmove, 2 fast drop, 3 intraday support". [EXPLICIT · HIGH] EV-R-20250120-008-a
- Support areas seen in his examples:
  - the shelf where price consolidated before the last push (BMRA). [OBSERVED · MEDIUM] EV-R-20250117-005-a · IMG-3bb7b127c941
  - VWAP on the first pullback (LYFT). [EXPLICIT · MEDIUM] EV-R-20250213-013-a
  - the 2-minute bar low at the MA (BYND, 2025-09-29). [EXPLICIT · MEDIUM] EV-R-20250930-012-a
  - rising EMAs (ICCT). [OBSERVED · MEDIUM] EV-R-20250401-039-a · IMG-5607d260f69d
  - the broken premarket high (BYND, 2025-10-17). [EXPLICIT · MEDIUM] EV-R-20251020-012-a
  - the prior daily bar high (LAC). [EXPLICIT · MEDIUM] EV-R-20241017-023-a
  - day-1 support (CAN). [EXPLICIT · MEDIUM] EV-R-20250716-015-a
- "the easiest long the dip, is the Strrong up leg, and first pullback". [EXPLICIT · MEDIUM] EV-R-20250401-039-a
- A shallow "weak pullback" that holds high is a different reading of the same structure. It usually leads to a breakout entry rather than a buy at the support; see [CON-262](#con-262--fast-pullback-versus-weak-pullback). [EXPLICIT · MEDIUM] EV-R-20250109-022-a, EV-R-20250116-041-a, EV-R-20250829-008-a

## 8. Visual recognition characteristics
- BMRA 2-minute, 2025-01-16 (inspected). Oliver writes "1" beside a near-vertical premarket staircase from about 0.34 to about 1.2. "2" marks a sharp red drop at the open on the day's largest volume bars, back to the shelf near 0.96 where price had paused earlier. "3" is a circle on a horizontal line at that shelf: the last bar dips to about 0.94, under the line, and price is already back at 0.96, which is his false breakdown. The second picture shows that bar closing green near 1.02 and the next one running to about 1.16, before a second dip under 1.00 (circled). [OBSERVED · HIGH] EV-R-20250117-005-a · IMG-3bb7b127c941, IMG-78ae8219a5e8
- LYFT 2-minute, 2025-02-12 (inspected). The open spikes from about 12.06 to about 13.6 in roughly 30 minutes. Three or four red bars then pull back to the rising VWAP, and a small bar near 13.0 is circled with a line drawn under it. [OBSERVED · HIGH] EV-R-20250213-013-a · IMG-4fff8ff4668c
- ICCT 2-minute, 2025-03-31 (inspected). After the break of the premarket range high, two steep legs (red arrows) are each followed by a shallow pullback (red ovals) that holds above the rising EMAs. [OBSERVED · HIGH] EV-R-20250401-039-a · IMG-5607d260f69d
- Not re-inspected; per chart records:
  - DATS: a run to about 6.2, then a sharp pullback to about 5.55 where step 3 is marked. [OBSERVED · MEDIUM] IMG-0c1e7a89d91c
  - HOLO: a four-panel example ending in a tape panel of steady small prints. [OBSERVED · MEDIUM] IMG-c4da46b1fb89
  - CAN: a stop-run wick through the 0.90 day-1 support on about 2.2M volume, then a close back above about 0.92. [OBSERVED · MEDIUM] IMG-305bf9ed6109
  - A hand-drawn schematic contrasts a pullback buy in an up-trend (works) with one in a falling trend ("on9"). [OBSERVED · MEDIUM] IMG-08c144b99c35

## 9. Mandatory conditions
- **An up-trending, strong stock.** He states this on three dates in different words:
  - "1 bullish trend (Must be)" and "don't do that pullback trade in back side (weak stock or bearish stock)" (2025-01-16);
  - "接飛刀前, 你要知道本身隻野係強" (before catching a falling knife you must know the stock itself is strong; 2025-07-15);
  - "confirm daily is strong intraday is strong" (2025-07-23).
  - [EXPLICIT · HIGH] EV-R-20250117-005-a, EV-R-20250117-014-a, EV-R-20250716-025-a, EV-R-20250724-041-a
- **A clear support area that the pullback reaches.** He states it as "form intraday support area" and "intraday support" (2025-01-16, 2025-01-17), and as "你要知道咩位係明確support" (you must know which level is clear support; 2025-07-15). [EXPLICIT · HIGH] EV-R-20250117-005-a, EV-R-20250120-008-a, EV-R-20250716-025-a
- **Speed for the at-support entry.** The pullback into the area should be fast: "fast pullback is important", "2 fast drop", and on CAN "the speed and slope is everything" (R-20250716-014). The weak-pullback breakout variant does not need this ([CON-262](#con-262--fast-pullback-versus-weak-pullback)). [EXPLICIT · MEDIUM] EV-R-20250117-022-a, EV-R-20250120-008-a, EV-R-20250716-015-a

## 10. Optional confirmation
- **Tape showing buying power.** This is step 4 of his sequence and comes after the entry step, so it works as confirmation, or as the trigger for the immediate-bounce exit when it is missing. On LYFT "the tape are all green print almost". [EXPLICIT · MEDIUM] EV-R-20250117-005-a, EV-R-20250213-009-a · IMG-c4da46b1fb89
- For the knife-catch form he lists tape reading as a skill he must have first ("你要知道盤點打", you must know how to read and play the order book). [EXPLICIT · MEDIUM] EV-R-20250716-025-a
- **A false breakdown of the support.** This is the entry in the low-float version (RDDT: "I long the support false breakdown"). LYFT was entered on a hold at VWAP without one, so it is not required. [OBSERVED · MEDIUM] EV-R-20250117-005-a, EV-R-20241031-013-a, EV-R-20250213-013-a
- **A reference line holding.** VWAP on LYFT; EMA10, EMA20 and VWAP on BYND 2025-10-17; the MA on BYND 2025-09-29. These are preferences, not filters; see KR-0124 in [Market_Context.md](../Market_Context.md). [EXPLICIT · MEDIUM] EV-R-20250213-013-a, EV-R-20251020-012-a, EV-R-20250930-012-a

## 11. Entry triggers
- **(a) Buy the false breakdown of the intraday support area.** This is the low-float rule. On the BMRA zoom the circle sits on a dip just under the line near 1.00. [EXPLICIT · MEDIUM] EV-R-20250117-005-a · IMG-78ae8219a5e8
- **(b) Buy the hold at a reference line.** LYFT was "the first time pullback to VWAP and hold". When a 2-minute bar low formed near 13 he bought 13 with a stop at 12.98. [EXPLICIT · MEDIUM] EV-R-20250213-013-a
- **(c) Buy near the pullback low with the stop at the day low.** LICY: "long .94 stop day low". [EXPLICIT · MEDIUM] EV-R-20250116-037-a
- **(d) Buy into the flush on tape (knife-catch form).** On CAN: "down there buy buy buy". On OPEN: spot a seller pressing the ask on one ECN, then buy the final market-sell low. [EXPLICIT · MEDIUM] EV-R-20250716-024-a, EV-R-20250716-036-a
- **(e) Buy the break of the pullback's high** ("first pullback breakout", "buy me the second break"). The stop sits under the 1-minute breakout bar. [EXPLICIT · MEDIUM] EV-R-20241111-015-a, EV-R-20241111-028-a, EV-R-20251020-012-a
- **(f) Repeat the entry on each dip while the trend stays strong** ("I long every dip pullback ... using farmer skill"). [EXPLICIT · MEDIUM] EV-R-20250213-009-a, EV-R-20250401-039-a

## 12. Entry timing
- The first pullback after a strong up-leg is the preferred spot. He says this explicitly for ICCT and points to it on RDDT ("第一個pullback", the first pullback), LYFT and BYND. [EXPLICIT · MEDIUM] EV-R-20250401-039-a, EV-R-20241031-011-a, EV-R-20250213-013-a, EV-R-20251020-012-a
- The documented entries cluster in the first hour:
  - BMRA, DATS and LAES at or just after 09:30;
  - CAN between 09:30 and 09:34, OPEN at about 09:40;
  - BYND (2025-09-29) at about 09:38, LYFT at about 10:05.
  - Exception: the IXHL dip at about 10:48.
  - [OBSERVED · MEDIUM] IMG-5f8bd5c96b14, IMG-c3c464d42de7, IMG-7a7f3b0c4afb, IMG-c3a0154545fb, IMG-4fff8ff4668c, IMG-28c44fb61cad
- If the push is already over-extended, he waits for the pullback rather than chasing. BYND: "之後升到1.6 有D over extended, wait pullback" (after rising to 1.6 it was a bit over-extended; wait for a pullback). See KR-0803 in [Psychology.md](../Psychology.md). [EXPLICIT · MEDIUM] EV-R-20250930-012-a

## 13. Invalidation conditions
- **No immediate bounce.** "when buy, and slow or no any bounce ... then stop it ... because this setup should be bounce immediately" (2025-01-16). On 2025-07-17 he repeats the logic as a general rule: if the price is still there after you buy, it is 90% the wrong spot. See KR-0613 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · HIGH] EV-R-20250117-030-a, EV-R-20250718-021-a
- **The structure under the entry breaks:** the 2-minute bar low under 13 on LYFT, the day low on LICY. [EXPLICIT · MEDIUM] EV-R-20250213-013-a, EV-R-20250116-037-a
- **The level breaks with volume**, which flips the plan to short (LYFT: "if you break down 12 with vol, then i go for short mindset"). [EXPLICIT · MEDIUM] EV-R-20250213-007-a
- **The stock turns into a back side.** Then it is no longer a pullback trade but an "on9 trade". Back side shows as lower highs and lower lows on the intraday chart after a daily turn. [EXPLICIT · HIGH] EV-R-20250117-014-a, EV-R-20250426-007-a

## 14. Stop placement
- "the stop loss same as breakout trade": at the trigger structure, one bar low or a cent or two past the level. See KR-0608 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · MEDIUM] EV-R-20250117-030-a
- Documented stops:
  - LYFT: bought 13, stop 12.98, two cents under the bar low near 13. [EXPLICIT · MEDIUM] EV-R-20250213-013-a
  - LICY: bought 0.94, stop at the day low (KR-0609). [EXPLICIT · MEDIUM] EV-R-20250116-037-a
  - First-pullback breakouts: the 1-minute breakout-bar low, ‘just a few cents of risk’. [EXPLICIT · MEDIUM] EV-R-20241111-028-a
- In the knife-catch form no stop price is given; he reduced when it was "唔對路" (not right) and added back later. Stop level: UNKNOWN (searched the CAN and OPEN review blocks of 2025-07-15). [EXPLICIT · MEDIUM] EV-R-20250716-024-a

## 15. Risk considerations
- Taking it in a back-side stock means "輸到仆街" (losing until you are wrecked). [EXPLICIT · HIGH] EV-R-20250117-014-a
- The knife-catch dip buy is "唔係easy trade for beginner" and "not beginner friendly". [EXPLICIT · MEDIUM] EV-R-20250716-025-a, EV-R-20250716-038-a
- Size varies a lot and the reasons are mostly unstated. He went "heavy size, around 60-70k" on CAN (unit not stated) and "huge size ... 20k" on the LICY $1 break. On NAK "唔大2400 股" (not big, 2,400 shares) still lost 400-odd when it "一下閃落1.25" (flashed down to 1.25 in one go). See KR-0612 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · MEDIUM] EV-R-20250716-018-a, EV-R-20250116-041-a, EV-R-20250718-016-a, EV-R-20250718-018-a

## 16. Profit-taking logic
- On CAN the target was the day high: "my target is day high, hold Veru well". [EXPLICIT · MEDIUM] EV-R-20250716-020-a
- Partial exits, then trail on the 2-minute bar: on FUBO "hold and out some, until 2min bar break, then out all" (KR-0611). [EXPLICIT · MEDIUM] EV-R-20250109-022-a
- Exit on tape at a level: the LICY $1-break position was cut whole at about 1.06 on repeated re-offers (KR-0610). [EXPLICIT · HIGH] EV-R-20250116-045-a
- On LYFT he sold everything near 13.25 "without any reason" and called it on9; the chart shows price continuing higher. [EXPLICIT · HIGH] EV-R-20250213-018-a · IMG-850ae62a6980
- A scalp on the immediate bounce. On OPEN the legend-defined diamonds show a buy at the flush low near 0.955 and a sell on the next bar near 0.988, and he says he held it badly. Neither price is stated in his text. [OBSERVED · LOW] EV-R-20250716-034-a · IMG-7a7f3b0c4afb

## 17. Trade management
- Re-enter on each pullback while the trend and the tape stay strong ("farmer skill"). [EXPLICIT · MEDIUM] EV-R-20250213-009-a, EV-R-20250401-039-a
- In the flush, scale in, reduce when it is not working and add back when it is: "唔對路, 減減減, 最後一野見對路又再加返" (not right, reduce, reduce, reduce; in the end, when it looked right, add back). [EXPLICIT · MEDIUM] EV-R-20250716-024-a
- Add on the next trigger: on FUBO he bought near the pullback low and "break $5 add more" (KR-0614). [EXPLICIT · MEDIUM] EV-R-20250109-022-a
- "sit trend long": hold the with-trend long and trail it rather than scalping it. [EXPLICIT · MEDIUM] EV-R-20250213-013-a

## 18. Disqualifying conditions
- A back-side, weak or bearish stock. [EXPLICIT · HIGH] EV-R-20250117-014-a · IMG-08c144b99c35
- Missing any of: strength proven first, a clear support, the ability to read the tape. [EXPLICIT · MEDIUM] EV-R-20250716-025-a
- A random stock that is not in play (R-20250401-037). [EXPLICIT · MEDIUM] EV-R-20250401-039-a
- A stock falling all morning into a daily area with no prior strength (NAK). He called his dip buy there "好stupid" (very stupid) and judged it afterwards by capitulation criteria. [EXPLICIT · MEDIUM] EV-R-20250718-016-a, EV-R-20250718-028-a

## 19. Common execution mistakes
- Sitting on a dip buy that did not bounce: "1.45 買完仲on99 咁坐係到希望佢會反彈" (after buying 1.45 I sat there like an idiot hoping it would rebound). [EXPLICIT · MEDIUM] EV-R-20250718-024-a
- Selling the whole position early without a reason (LYFT, self-labelled on9). [EXPLICIT · HIGH] EV-R-20250213-018-a
- Holding the bounce poorly (OPEN). [EXPLICIT · MEDIUM] EV-R-20250716-034-a
- Not being present for the re-entry. On UNCY the computer was already off; in hindsight he would have chased long again on the two weak pullbacks. [EXPLICIT · MEDIUM] EV-R-20250611-010-a, EV-R-20250611-012-a
- Taking the pullback trade in a back-side stock is the generic error he warns about. [EXPLICIT · HIGH] EV-R-20250117-014-a

## 20. Successful historical examples
Results are documented for 6 of 27 trades. Five are wins, listed here. The 21 trades with unknown results are counted, not listed.

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-09-06 | CHPT | TRD-20240906-CHPT-01; EV-R-20240909-001-a | IMG-5f92307d6aea, IMG-bc69da58b330 | He had shorted the open; price plunged on volume to about 1.32 | Long on the dip at about 1.32, bounce to about 1.37 (chart) | "quick 500 usd" for the short and the dip buy together. Structurally a flush bounce, not a with-trend pullback (section 22) |
| 2024-10-30 | RDDT | TRD-20241030-RDDT-01; EV-R-20241031-011-a, EV-R-20241031-013-a, EV-R-20241031-014-a | IMG-3bcb3fc2c8ad | Daily breakout, strong premarket, opening drive from about 104 to 110; a tight first pullback towards about 108 | Long on the support false breakdown; push to about 112 by the last bar | not his easy-money trade, just adapting to the market, and it paid off (paraphrase) |
| 2025-01-15 | LICY | TRD-20250115-LICY-02; EV-R-20250116-041-a, EV-R-20250116-045-a | IMG-c36de0f0fab2, IMG-003998a07fa4 | Weak pullback and a tight range under $1 after a failed first long | Bought the $1 break "huge size" (20k), sold all at about 1.06 on re-offers | Prices stated, no P&L figure. Weak-pullback variant with a breakout entry |
| 2025-02-12 | LYFT | TRD-20250212-LYFT-02; EV-R-20250213-013-a, EV-R-20250213-018-a | IMG-4fff8ff4668c, IMG-850ae62a6980 | First pullback to a rising VWAP after the open run; green tape; 2-minute bar low near 13 | Long 13, stop 12.98, all out near 13.25; price kept rising | "easy sit trend long"; the exit "without any reason" was on9 |
| 2025-07-15 | CAN | TRD-20250715-CAN-01; EV-R-20250716-015-a, EV-R-20250716-018-a, EV-R-20250716-020-a, EV-R-20250716-024-a | IMG-195c5e350ace, IMG-305bf9ed6109, IMG-c3c464d42de7 | Day 2 after a super-strong day 1; plan was a day-1-high breakout; the open dropped fast from 0.94 to 0.88 into day-1 support 0.90/0.88 | Heavy dip buy (60-70k, unit not stated); reduced and re-added; held towards the day high | "this 1.5k almost all my profit"; ‘not easy trade for beginner’ |

## 21. Failed historical examples

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2025-07-17 | NAK | TRD-20250717-NAK-01; EV-R-20250718-014-a, EV-R-20250718-016-a, EV-R-20250718-018-a, EV-R-20250718-024-a, EV-R-20250718-028-a | IMG-f16540f0f7dd, IMG-bd927bbd5595, IMG-d113d04f38ab | A waterfall from about 2.38 to about 1.43 since the open, into a daily area near 1.4 that he thought could turn | Long at 1.45 with 2,400 shares; it flashed to 1.25; "一下輸400幾" (lost 400-odd in one go) | "好stupid" (very stupid); best opportunities leave only a short buying window; wait for x2 volume on capitulations. Matched by the "dip buy" label but fails the up-trend condition |

- No losing trade that met all the mandatory conditions is documented. Searched: all 27 matched trades, plus Oliver evidence containing pullback/dip terms together with loss, stop or mistake words outside this digest.

## 22. Similar-looking counterexamples

| Case | Looked like | Separating feature | Evidence |
|---|---|---|---|
| NAK 2025-07-17 | Dip buy at a daily area | No up-trend: the stock had fallen all morning; Oliver reframed it by capitulation rules (x2 volume, short buy window) | EV-R-20250718-014-a, EV-R-20250718-028-a vs EV-R-20250117-014-a |
| CHPT 2024-09-06 | "buy the dip" | A flush bounce after he shorted a fading open, closer to [SET-CAPITULATION-LONG](SET-CAPITULATION-LONG.md); shows the dip-buy label spanned both contexts from the start | EV-R-20240909-001-a · IMG-5f92307d6aea |
| Back-side pullback (schematic) | Pullback to support | A falling trend: "don't call it pullback trade, call it on9 trade" | EV-R-20250117-014-a · IMG-08c144b99c35 |
| NFE 2025-09-08 | Pullbacks in a trend | A weak daily that gapped below support: pullbacks there are shorted (‘short every possible short setup, pullback or breakdown’) | EV-R-20250909-009-a |
| IONQ, UPST, AAOI, XPEV 2024-11-07/08 | "first pullback breakout" | Entry on the break of a pause with a 1-minute bar-low stop: breakout mechanics; see [SET-BREAKOUT-LONG](SET-BREAKOUT-LONG.md) | EV-R-20241111-015-a, EV-R-20241111-028-a |
| OTLK 2025-08-28 | "strong opening drive, weak pullback" | The weak pullback set up a break of 0.93 with a big ask holding: a breakout, his "play of the day" | EV-R-20250829-008-a, EV-R-20250829-002-a |
| XYZ 2025-05-02 | Pullback in a bounce | Pullback held above 50% and ranged near the range high: read as a range that breaks up; see [SET-RANGE-AT-TOP-BREAKOUT](SET-RANGE-AT-TOP-BREAKOUT.md) | EV-R-20250504-019-a |
| AIIO 2025-09-26 | "dip buy" after a fade | A base at a low after a volume spike, labelled bouncy ball / hold ask; see [SET-BOUNCY-BALL-LONG](SET-BOUNCY-BALL-LONG.md) | EV-S-20250926-016-a · IMG-509bb79feca1 |
| CAN, OPEN 2025-07-15 | Pullback into day-1 support | Called ‘a variation of the capitulation trade’; overlap case ([CON-260](#con-260--dip-buy-pullback-in-an-uptrend-or-a-capitulation-variation-re-test-of-taxonomy-con-003)) | EV-R-20250716-029-a, EV-R-20250716-032-a |

## 23. Missed opportunities

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-10-16 | LAC | TRD-20241016-LAC-01; EV-R-20241017-023-a | IMG-005ea389d2b8, IMG-3fc8c881febf | Gap up above the prior daily bar high (2.82 line) | Open sell-off retested 2.82 at about 09:49, then a rally to about 3.78 (chart) | "another easy money" (whether he traded it is not stated; recorded as missed) |
| 2025-06-10 | UNCY | TRD-20250610-UNCY-02; EV-R-20250611-010-a, EV-R-20250611-012-a | IMG-23470dac86a7 | Opening-range breakout long already taken and sold too early; two weak pullbacks on the way up | Stock continued higher | Would "consider chase long again given the weak pullback"; his computer was already off |
| 2025-08-28 | OTLK | TRD-20250828-OTLK-01; EV-R-20250829-008-a, EV-R-20250829-012-a | IMG-22572dc2e7d3 | Strong opening drive, weak pullback, big ask at 0.93 holding | Break of 0.93 at about 09:46 and a run to about 1.22 | Hypothetical "50k share = 10k usd profit" (as written); boundary with breakout |

## 24. Exceptions and discretionary variations
- **Two entry philosophies.** He buys at the support (false breakdown or hold) or buys the resumption break of the pullback high. Both are documented and he does not rank them. [OBSERVED · MEDIUM] EV-R-20250117-005-a, EV-R-20251020-012-a
- **Fast versus weak pullback.** A fast drop is bought at the support; a weak, shallow pullback is usually bought on the break ([CON-262](#con-262--fast-pullback-versus-weak-pullback)). [INFERRED · MEDIUM] EV-R-20250117-022-a, EV-R-20250109-022-a
- **Knife-catch form.** Into an over-extended, fast drop to a clear support in a strong stock, he enters on tape at the panic low and manages it "緊加微觀" (even more micro). [EXPLICIT · MEDIUM] EV-R-20250716-029-a, EV-R-20250716-036-a
- **Daily-level pullback.** A gap up that pulls back to the prior daily bar high (LAC). [EXPLICIT · MEDIUM] EV-R-20241017-023-a
- **Repeated dip entries ("farmer skill")** when the trend and the tape are strong, rather than one entry. [EXPLICIT · MEDIUM] EV-R-20250213-009-a
- **The chart timeframe is discretionary:** 2-minute by default, 5-minute when that shows the pullback more cleanly. [EXPLICIT · MEDIUM] EV-R-20251007-026-a
- **Trend can be judged by the prior daily bar** rather than by the daily trend line (LAES, [CON-261](#con-261--up-trend-requirement-versus-the-laes-dip-long-under-a-faded-daily)). [INFERRED · MEDIUM] EV-R-20250120-006-a

## 25. Evolution over time
- **First use, 2024-09-06:** "buy the dip" on CHPT, a flush bounce. [EXPLICIT · MEDIUM] EV-R-20240909-001-a
- **October-November 2024:** inside opening-drive and daily-breakout longs (RDDT "first pullback", IONQ and UPST "first pullback breakout"), in a market he called very bullish. [EXPLICIT · MEDIUM] EV-R-20241031-011-a, EV-R-20241111-015-a, EV-R-20241031-010-a
- **January 2025:** set down as the "low float pullback trade" with four steps, the back-side warning, the psychology and the stop rule, and applied the next day on LAES. 12 of the 35 Oliver items date from this month, mostly from one review. [EXPLICIT · HIGH] EV-R-20250117-005-a, EV-R-20250120-002-a
- **February-March 2025:** "farmer skill" dip buys (LYFT, ICCT). [EXPLICIT · MEDIUM] EV-R-20250213-009-a, EV-R-20250401-039-a
- **July 2025:** the dip buy is reframed as a capitulation variation (CAN, OPEN); a failed dip buy follows on NAK; the low-float rule appears (‘breakout long or dip long’ only). [EXPLICIT · MEDIUM] EV-R-20250716-029-a, EV-R-20250718-016-a, EV-R-20250724-041-a
- **Last use, September-October 2025:** BYND dip buy at the 2-minute bar low and MA; GPUS on the 5-minute chart; BYND first pullback holding above the premarket high. [EXPLICIT · MEDIUM] EV-R-20250930-012-a, EV-R-20251007-026-a, EV-R-20251020-012-a
- Oliver items by month: 2024-09 1, 2024-10 4, 2024-11 2, 2025-01 12, 2025-02 2, 2025-03 1, 2025-05 1, 2025-06 1, 2025-07 6, 2025-08 1, 2025-09 2, 2025-10 2. None appear in December 2024 or April 2025.
- The January peak looks like one teaching review, not a change in frequency. The July reframing is a change in wording, not in conditions: the conditions of January reappear in July ([CON-260](#con-260--dip-buy-pullback-in-an-uptrend-or-a-capitulation-variation-re-test-of-taxonomy-con-003)). [INFERRED · MEDIUM] EV-R-20250117-005-a, EV-R-20250716-025-a

## 26. Supporting evidence references
- EV-R-20250117-005-a: the four-step low-float pullback rule.
- EV-R-20250117-014-a: must be up-trending; back side = "on9" / "逆勢trade".
- EV-R-20250117-022-a: why the pullback must be fast.
- EV-R-20250117-024-a: why the intraday support area matters.
- EV-R-20250117-030-a: stop as for a breakout; no immediate bounce means stop.
- EV-R-20250120-006-a, EV-R-20250120-008-a: LAES daily trigger and the 1-2-3 structure.
- EV-R-20250213-009-a, EV-R-20250213-013-a, EV-R-20250213-018-a: LYFT "farmer skill", VWAP entry 13 / stop 12.98, on9 exit.
- EV-R-20250401-039-a: easiest dip = first pullback after a strong up-leg.
- EV-R-20250716-015-a, EV-R-20250716-025-a, EV-R-20250716-029-a: CAN conditions, the knife-catch preconditions, the capitulation variation.
- EV-R-20250718-016-a, EV-R-20250718-021-a: NAK failure and the immediate-bounce lesson.
- EV-R-20250724-041-a: low-float long = breakout long or dip long only.
- EV-R-20241031-011-a, EV-R-20241031-013-a: RDDT first pullback and support false breakdown.
- EV-R-20250930-012-a, EV-R-20251020-012-a: BYND dip buy at the MA and first-pullback second break.

## 27. Confidence and limitations
- **Definition and mandatory conditions: HIGH.** They are stated on 2025-01-16, 2025-07-15 and 2025-07-23 and checked in the original messages (R-20250117-004 to -031, R-20250716-003 to -040, R-20250724). They are consistent with the taken trades in strong stocks and with the self-criticised NAK failure.
- **Entries and stops: MEDIUM.** Six entry forms are documented, most from one trade each; exact stop prices exist for two trades (LYFT, LICY).
- **Exits and management: MEDIUM.** Targets and exits are documented for LYFT, LICY, CAN and FUBO. Sizing logic is largely unstated.
- **Examples: LOW.** 21 of 27 trades have no documented result, and two of the six with results do not meet the setup's conditions.
- **Timing of the evidence.** 34 of 35 items are review-channel posts written after the session. The ten DURING_EXECUTION items are retrospective accounts of execution; material from the session itself is limited to intraday screenshots (for example the LYFT status line at 10:48) and one live-room post.
- **Extraction uncertainty.** The digest's label match pulls in breakout-type "first pullback breakout" trades and capitulation-type dip buys. These are separated in sections 11 and 22.
- **Open questions:** the stop in the knife-catch form; whether tape confirmation is required before entry or only validates it afterwards; how far below the support a false breakdown may go before it counts as a real break.

<!-- later-evidence:start setup -->
## 28. Later evidence (December 2025 to June 2026)

Sections 1 to 27 rest on evidence up to 30 November 2025. This section adds what came after the framework was frozen. Some stock-days below are replay cases, so do the [blind replays](../../04_Manual_Mastery/Replay_Exercises/README.md) first.

**The conditions of section 9, compared with the later months** (full table: [Holdout_Rule_Check.md](../../06_Validation/Holdout_Rule_Check.md)):

| No. | Condition, first words | Later | What was seen | Evidence |
|---|---|---|---|---|
| 1 | An up-trending, strong stock. He states this on three dates in different words: - 1 bullish … | held, on three or more dates | He cites "uptrend, strong upmove" (IRBT, 17 December) and "daily uptrend" (SPCE); his course slide lists a strong leg first (posted 8 February). | EV-R-20251218-010-a, EV-R-20251210-011-a, EV-S-20260208-011-a |
| 2 | A clear support area that the pullback reaches. He states it as "form intraday support area" … | held and extended, on three or more dates | IRBT and SPCE used named intraday or daily support. The slide lists no separate support condition, and the EMA area is a bonus, not a requirement. New: Course slide: retracement no more than 50%, two to three pullback bars on lower volume, entry over the last red bar; reaching the 10/20 EMA area only adds points. | EV-R-20251218-010-a, EV-R-20251210-011-a, EV-S-20260208-011-a, EV-S-20260208-012-a |
| 3 | Speed for the at-support entry. The pullback into the area should be fast: fast pullback is … | held, on two dates | He wrote "Speed and slope is most important factor to play bounce" (29 January), and bought DVLT after a fast drive into daily support (23 December); neither is labelled a pullback long. | EV-S-20260130-015-a, EV-S-20260130-014-a, EV-R-20251224-003-a |

**Later rules that bear on it:** KR-1328 Fix the possible reward before the entry, then manage against it ([Later_Evidence.md](../Later_Evidence.md)); KR-1334 A proper consolidation: enough time and tight bars ([Later_Evidence.md](../Later_Evidence.md)).

**Later trades with a label of this setup:** 7 (unclear 3, taken 2, hypothetical 1, missed 1). Results of the trades taken: unknown 2. Results are what he posted, not a sample of all his trades.

| Date | Stock | Side | Status | Result | Trade | Charts |
|---|---|---|---|---|---|---|
| 2025-12-03 | SERV | long | hypothetical | – | TRD-20251203-SERV-01 | IMG-1a02c196d9fc |
| 2025-12-08 | WVE | long | missed | – | TRD-20251208-WVE-01 | IMG-ded893f69a9c, IMG-4a015faa4675 |
| 2025-12-09 | SPCE | long | unclear | – | TRD-20251209-SPCE-01 | IMG-f504595cd933, IMG-32dd95ee814a |
| 2026-01-14 | ASST | long | taken | unknown | TRD-20260114-ASST-01 | IMG-b3f57bf56b09 |
| 2026-01-14 | ASST | long | taken | unknown | TRD-20260114-ASST-03 | IMG-b3f57bf56b09 |
| 2026-03-19 | DVLT | long | unclear | – | TRD-20260319-DVLT-02 | IMG-32ff6d33e573, IMG-9666689dbf19 |
| 2026-04-22 | FFAI | short | unclear | – | TRD-20260422-FFAI-02 | IMG-e2a27fca76dc |
<!-- later-evidence:end setup -->

## Contradictions

### CON-260 · "Dip buy": pullback in an uptrend, or a capitulation variation (re-test of taxonomy CON-003)
- **Position A: with-trend pullback** (2025-01-16, 2025-02-12, 2025-03-31, 2025-07-23). "1 bullish trend (Must be)"; "farmer skill to buy the dip" in a strong LYFT; "the easiest long the dip, is the Strrong up leg, and first pullback"; "confirm daily is strong intraday is strong ... 2 dip long". EV-R-20250117-005-a, EV-R-20250117-014-a, EV-R-20250213-009-a, EV-R-20250401-039-a, EV-R-20250724-041-a.
- **Position B: capitulation variation** (2025-07-15). "呢D dip buy ,其實係capitulation trade 既一種變化 ... 買入點打法差唔多, 不過緊加微觀" (these dip buys are really a variation of the capitulation trade; the entry approach is about the same, but even more micro). OPEN is described as "over extended, speed up into support". EV-R-20250716-029-a, EV-R-20250716-032-a, EV-R-20250716-015-a.
- **Test.** The July cases meet every January condition, read on a multi-day scale. CAN had a super-strong day 1 (trend; "接飛刀前, 你要知道本身隻野係強", before catching a falling knife you must know the stock is strong). It had a named support (day-1 support 0.90/0.88), a fast drop ("the speed and slope is everything"), a stop-run wick through 0.90 that closed back above it (a false breakdown, IMG-305bf9ed6109) and a tape read ("你要知道盤點打"). EV-R-20250716-025-a, EV-R-20250716-015-a.
  - What differs is the entry mechanics: he buys into the panic low on tape and scales in and out (‘more micro’), rather than waiting for the false breakdown and a clean bounce.
  - The label "dip buy" was already used in September 2024 for a flush bounce in a fading stock (CHPT, EV-R-20240909-001-a).
  - When the strong-stock condition was missing (NAK, 2025-07-17), the dip buy failed and he judged it by capitulation criteria (x2 volume, short buy window). EV-R-20250718-016-a, EV-R-20250718-028-a.
- **Conclusion.** Not a conflict in method. "Dip buy" names an entry tactic: buy a fast drop into a clear support and get out if there is no immediate bounce. He applies it to two contexts.
  - In a proven-strong stock it is this setup.
  - When the drop itself is the over-extended exhaustion move, it belongs to the capitulation family ([SET-CAPITULATION-LONG](SET-CAPITULATION-LONG.md)).
  - The July 2025 cases sit in the overlap: strong on the daily, capitulation-like on the intraday. That is why both names fit.
  - Proven prior strength is what separates them. This agrees with the ‘EXPLAINED in part’ reading in [Setup_Taxonomy.md](../Setup_Taxonomy.md) and in the capitulation-long entry, and adds the NAK and CHPT cases.
- **Status: EXPLAINED.** [INFERRED · MEDIUM] Rests on one January review, one July review and three trades.

### CON-261 · Up-trend requirement versus the LAES dip long under a faded daily
- **Position A:** "don't do that pullback trade in back side (weak stock or bearish stock)" (2025-01-16). EV-R-20250117-014-a.
- **Position B:** the next session (2025-01-17) he took the LAES dip long ‘using the same method’. On its daily chart the stock had faded from a spike to about 11 back to about 4.8, under a falling 10 EMA. EV-R-20250120-002-a · IMG-3c749e11682f.
- **Explanation.** His stated daily read was "daily chart pre market break prior bar high, ready to go", and the intraday structure was a "powerful up move" (EV-R-20250120-006-a, EV-R-20250120-008-a). He defines back side by a turn through the prior daily bar together with lower highs and lower lows intraday (EV-R-20250426-007-a; KR-0111 in [Market_Context.md](../Market_Context.md)), not by the moving-average trend. A premarket break of the prior bar high is the opposite signal.
- **Status: EXPLAINED.** [INFERRED · LOW] One case. The daily chart was re-checked on audit: price is above the prior bar high but under a falling 10 EMA.

### CON-262 · "Fast pullback" versus "weak pullback"
- **Position A:** "fast pullback is important" because shorts hold quick, untaken profits (2025-01-16); "2 fast drop" (2025-01-17); "the speed and slope is everything" (2025-07-15). EV-R-20250117-022-a, EV-R-20250120-008-a, EV-R-20250716-015-a.
- **Position B:** a "weak pullback" is read as strength and as the reason to buy:
  - FUBO "the pullback only above 4.90 ... weak pullback" (2025-01-08);
  - LICY "when the pullback is so weak" (2025-01-15);
  - TIGR's A+ ‘strong intraday up-leg with a weak pullback’ (2024-10-03);
  - OTLK "strong opening drive, weak pullback" (2025-08-28);
  - UNCY "given the weak pullback" (2025-06-10).
  - EV-R-20250109-022-a, EV-R-20250116-041-a, EV-R-20241004-016-a, EV-R-20250829-008-a, EV-R-20250611-012-a.
- **Explanation.** The words describe different properties and lead to different entries:
  - "fast" describes the speed of the drop into a support, bought at the support;
  - "weak" describes a shallow pullback with little selling that holds high. It is usually bought on the next break ($5 on FUBO, $1 on LICY, 0.93 on OTLK), the boundary with [SET-BREAKOUT-LONG](SET-BREAKOUT-LONG.md) and [SET-RANGE-AT-TOP-BREAKOUT](SET-RANGE-AT-TOP-BREAKOUT.md).
  - Both read the trend as strong.
- **Status: EXPLAINED.** [INFERRED · MEDIUM] Oliver never compares the two terms himself.

## Related documents
- [Setup_Taxonomy.md](../Setup_Taxonomy.md) (CON-003) · [SET-CAPITULATION-LONG](SET-CAPITULATION-LONG.md) · [SET-SUPPORT-LONG](SET-SUPPORT-LONG.md) · [SET-BREAKOUT-LONG](SET-BREAKOUT-LONG.md) · [SET-RANGE-AT-TOP-BREAKOUT](SET-RANGE-AT-TOP-BREAKOUT.md) · [SET-BOUNCY-BALL-LONG](SET-BOUNCY-BALL-LONG.md) · [SET-SECOND-DAY-PLAY](SET-SECOND-DAY-PLAY.md)
- [Risk_Management.md](../Risk_Management.md) (KR-0608, KR-0609, KR-0610, KR-0611, KR-0612, KR-0613, KR-0614) · [Market_Context.md](../Market_Context.md) (KR-0102, KR-0109, KR-0111, KR-0124) · [Stock_Selection.md](../Stock_Selection.md) (KR-0202, KR-0208, KR-0213) · [Psychology.md](../Psychology.md) (KR-0803)
- [Working notes for this task](../../08_Intermediate/Synthesis/P5-ENC-E/notes.md)
