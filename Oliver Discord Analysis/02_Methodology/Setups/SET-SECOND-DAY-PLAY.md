---
title: Second day play (day 2)
type: setup
setup_id: SET-SECOND-DAY-PLAY
direction: either
family: multi_day
task_id: P5-ENC-E
generated_by: methodology-researcher
status: final
version: 1.0
phase: 5
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
confidence: MEDIUM
tags: [oliver-research, setup]
---

# Second day play (SET-SECOND-DAY-PLAY)

The second day play trades a stock in the session after a big Day-1 event: a news gap, very heavy volume, a daily breakout or breakdown, or a daily turn. The direction follows whatever Day 1 set up. Oliver uses Day 1's levels (high, low, close, support) as the map for Day 2:
- A Day 1 that closes near its low after bad news is shorted on the Day-2 break of the Day-1 low.
- A Day 1 that closes strong near its high is bought on the Day-2 break of the premarket or Day-1 high, or on consolidation above it.
- After a Day-1 turn in an over-extended runner, he says Day 2 is where he usually makes his money.

It was a named playbook item from August 2024 ("Playbook: Seond day play"), and he sees more of these plays outside earnings season. The setup is defined by the day count, not by one chart shape, so it overlaps with breakout, breakdown, bouncy-ball and dip-buy entries.

| Field | Value |
|---|---|
| Direction | either; trades long 8, short 7, unclear 4 |
| Family | multi_day |
| Parent / children | none / none. Modifier `MOD-DAY-2` in [Setup_Taxonomy.md](../Setup_Taxonomy.md). Neighbours: [SET-MULTIDAY-BREAKOUT](SET-MULTIDAY-BREAKOUT.md), [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md), [SET-BREAKOUT-LONG](SET-BREAKOUT-LONG.md), [SET-BREAKDOWN-SHORT](SET-BREAKDOWN-SHORT.md), [SET-DAY-LOW-BREAKDOWN](SET-DAY-LOW-BREAKDOWN.md), [SET-BOUNCY-BALL-SHORT](SET-BOUNCY-BALL-SHORT.md), [SET-SUPPORT-LONG](SET-SUPPORT-LONG.md), [SET-PULLBACK-LONG](SET-PULLBACK-LONG.md) |
| Period seen | 2024-08-23 to 2025-10-15 (trading dates); 20 distinct evidence dates |
| Oliver evidence / all evidence | 33 / 34: 31 review-channel posts, 2 live-room items (his Trade Ideas layout), 1 student playbook post |
| Temporal class (Oliver, extraction) | 22 RETROSPECTIVE, 7 PRE_DECISION (plans and alerts told in reviews, plus the scanner layout), 3 DURING_EXECUTION, 1 POST_OUTCOME |
| Trades by status | 19: taken 10, missed 2, rejected 0, unclear 5, student_trade 2 |
| Trades with a documented result | Oliver: 5 of 17 (5 win). Students: 2 (1 win, 1 loss), which are not evidence of Oliver's method |
| Chart records | 22 |
| Overall confidence | MEDIUM |

## 1. Setup name
- Canonical name: second day play (`SET-SECOND-DAY-PLAY`). First written as "Playbook: Seond day play" (sic) for IQ, 2024-08-23. [EXPLICIT · MEDIUM] EV-R-20240826-002-a
- Also "Second day play" (Unity, TIGR, PRQR, GPUS), "Day 2 play" (JBLU, CAN) and "Second Day Playbook 教學" (second day playbook tutorial; a Patreon post whose content is not in the archive). [EXPLICIT · MEDIUM] EV-R-20240914-004-a, EV-R-20241005-004-a, EV-R-20241031-002-a, EV-R-20241005-007-a

## 2. Alternative terminology
- Short forms:
  - "Second day Breakdown, Trend continuation" (IQ). [EXPLICIT · MEDIUM] EV-R-20240826-007-a
  - "breakdown day1 low" (JBLU). [EXPLICIT · HIGH] EV-R-20241031-004-a
  - "Day 2 bouncy ball at Day 1 low breakdown" (LCID). [EXPLICIT · MEDIUM] EV-R-20250904-002-a
  - "MNSO Day 2, Breakdown day low, Bouncy ball short again". [EXPLICIT · MEDIUM] EV-R-20240925-002-a
- Long forms:
  - "breakout day 1 high entry" (PRQR). [EXPLICIT · MEDIUM] EV-R-20241018-007-a
  - "Consolidation Above Day 1 High" (TIGR). [EXPLICIT · MEDIUM] EV-R-20241005-004-a
  - "this is Day 2, gap up above day 1 high" (CAPR). [EXPLICIT · MEDIUM] EV-R-20240926-017-a
  - "day 1 is down, and next day gap up above day 1 high" (NIO, a "Good gap"). [EXPLICIT · MEDIUM] EV-R-20250912-012-a
  - ‘daily breakout day 2’ (PONY). [EXPLICIT · MEDIUM] EV-R-20250508-004-a
- Reversal form: "day 2 can't push back after breakout day 1 low and come back to day 1 range" (WOLF, long). [EXPLICIT · MEDIUM] EV-R-20250401-042-a
- Bare day counts: "day 2" (MLGO, ALTS, BURU) and watchlist notes "C, day2" (ENVX, AVTR). [EXPLICIT · MEDIUM] EV-R-20250523-013-a, EV-R-20250904-004-a, EV-R-20251016-043-a, EV-R-20250805-001-a
- The scanner window "Second Day Play" in his Trade Ideas layout. [OBSERVED · MEDIUM] EV-S-20241231-001-f

## 3. Underlying trading thesis
- **Day 1's character carries into Day 2.**
  - IQ: "Day one Bad News Gap down, Breakdown daily support" and "Day one run lower and Close Near Day Low !", so he set an alert at 2.50, under the Day-1 low of 2.53, "for Second day Breakdown, Trend continuation". [EXPLICIT · MEDIUM] EV-R-20240826-004-a, EV-R-20240826-005-a, EV-R-20240826-006-a, EV-R-20240826-007-a
  - Unity: "Day 1 with good news, Big Vol, Breakout daily resistance, Gap up in day 2, pre market trend well, Buy the pre market high Breakout". [EXPLICIT · MEDIUM] EV-R-20240914-004-a
- **Day 2 is easier than the Day-1 turn.** In his words: "好多時, 我賺既係佢地既day 2 ... 呢個day 1 turn 我係賺唔到 ... 原因係day 1 turn 好難捉 ... 因為佢可以繼續升多唔知幾多日先turn". In English: often what I earn is their Day 2; I cannot make money on the Day-1 turn, because it is hard to catch and the stock can keep rising for who knows how many days before turning. [EXPLICIT · MEDIUM] EV-R-20250925-031-a
- **Day-1 levels are known to everyone and mark Day 2.** GPUS 0.55: "because 8-Oct-2025 I traded GPUS, I know that level important". OKLO's Day-1 close is the intraday support for Day 2. [EXPLICIT · MEDIUM] EV-R-20251010-002-a, EV-R-20241119-004-a

## 4. Suitable market environment
- "this is market cycle ... non earnning season -> more second day play, more daily over extended play, less fresh day bouncy ball play". See KR-0103 in [Market_Context.md](../Market_Context.md) and KR-0218 in [Stock_Selection.md](../Stock_Selection.md). [EXPLICIT · MEDIUM] EV-R-20240914-017-a
- Index filters specific to second-day plays: UNKNOWN — not documented in the training material (searched: day 2 and second-day evidence for SPY, QQQ, index).

## 5. Stock selection requirements
- **The stock was in play the day before:** "因為呢隻再上一日都有炒, 所以有留意到佢, 呢日係day 2 再up 20%" (because this one was also traded the day before I noticed it; this day is Day 2, up 20% again; MLGO). [EXPLICIT · MEDIUM] EV-R-20250523-013-a
- **A scanner window.** His Trade Ideas layout (shared 2024-12-30) includes a "Second Day Play" window. Recorded parameters include MinRV=2, MinFloat=10000000, MinVol5D=3000000 and a price band of 1-500, plus inverted change-from-close and range bounds that the extractor read as "either side" (UNVERIFIED interpretation). See KR-0225 in [Stock_Selection.md](../Stock_Selection.md). [OBSERVED · MEDIUM] EV-S-20241231-001-f, EV-S-20241231-001-a
- **Grades vary by candidate.** TIGR was "A+ ( I missed)"; CAPR "A+ for me"; ENVX and AVTR were noted "C, day2". See KR-0201 in [Stock_Selection.md](../Stock_Selection.md). [EXPLICIT · MEDIUM] EV-R-20241005-001-a, EV-R-20240926-017-a, EV-R-20250805-001-a
- **He planned to widen the scope:** "I need to expand my play into watch more daily, day 2, long low float world" (September 2025). [EXPLICIT · MEDIUM] EV-R-20250904-008-a

## 6. Higher-timeframe context
- **Day 1 is the event bar on the daily chart:**
  - IQ: a bad-news gap down that broke daily support. [EXPLICIT · MEDIUM] EV-R-20240826-004-a · IMG-5aab3fccadf5
  - TIGR: the wide, high-volume bar of 3 October. [EXPLICIT · MEDIUM] EV-R-20241005-002-a · IMG-b8e6779ff99a
  - PRQR: "day 1 , strong, close near high". [EXPLICIT · HIGH] EV-R-20241018-005-a · IMG-e01b14eb5193
  - JBLU: a big red day closing near 6.04. [EXPLICIT · HIGH] EV-R-20241031-002-a · IMG-fad4f00e092f
  - RR: a daily turn in an over-extended runner. [EXPLICIT · MEDIUM] EV-R-20250925-031-a · IMG-1e0844e29441
- **Where Day 1 closed is the recurring qualifier:** near the low for the short continuation (IQ), near the high for the long continuation (PRQR). [EXPLICIT · MEDIUM] EV-R-20240826-005-a, EV-R-20241018-005-a
- **Day-1 support and resistance frame Day 2:** CAN "day 1 clear support 0.90, 0.88xx" and "day 1 clear resistance 0.99". [EXPLICIT · MEDIUM] EV-R-20250716-007-a
- **Day-count context:** see KR-0118 in [Market_Context.md](../Market_Context.md). Day-3 patterns belong to [SET-MULTIDAY-BREAKOUT](SET-MULTIDAY-BREAKOUT.md).

## 7. Intraday structure
- **Long forms seen on Day 2:**
  - A gap up with a well-trending premarket, then a break of the premarket high (Unity). [EXPLICIT · MEDIUM] EV-R-20240914-004-a
  - A gap above the Day-1 high with the premarket in a small range just below its high (CAPR). [EXPLICIT · MEDIUM] EV-R-20240926-017-a
  - Consolidation above the Day-1 high (TIGR). On the chart the open dips under the Day-1-high line and reclaims it; a small range above the line follows, and its break is the first circle. [EXPLICIT · MEDIUM] EV-R-20241005-004-a · IMG-f8f61c304f97
  - A break of the Day-1 high (PRQR 4.12; the CAN plan, 0.98-0.99). [EXPLICIT · MEDIUM] EV-R-20241018-007-a, EV-R-20250716-004-a
  - A tight opening range on Day 2 of a daily drop, then its breakout (BURU, flat high near 0.38, target 0.40). [EXPLICIT · MEDIUM] EV-R-20251016-043-a
- **Short forms seen on Day 2:**
  - A small bounce at the level just under the Day-1 low, then the breakdown (IQ 2.50). [EXPLICIT · MEDIUM] EV-R-20240826-009-a · IMG-a3d7ee4394ce
  - A break of the Day-1 low at the open (JBLU $6). [EXPLICIT · HIGH] EV-R-20241031-004-a · IMG-876ad8a2b75c
  - Bouncy balls at the day low or the Day-1 low (MNSO, LCID) and range-low breakdowns (WOLF, 2025-09-10). [EXPLICIT · MEDIUM] EV-R-20240925-002-a, EV-R-20250904-002-a, EV-R-20250911-006-a
- **Reversal form:** Day 2 breaks the Day-1 low, cannot extend, and returns into the Day-1 range, which is a long (WOLF, 2025-03-31). [EXPLICIT · MEDIUM] EV-R-20250401-042-a

## 8. Visual recognition characteristics
- **IQ 2-minute, 2024-08-23 (inspected).** The prior session ends in the 2.56-2.67 area and the premarket is flat near 2.63-2.66. The 09:30 bar drops to about 2.51. A small bar bounces at a circled red line near 2.50, then long red bars fall to about 2.31 on rising volume. [OBSERVED · HIGH] EV-R-20240826-009-a · IMG-a3d7ee4394ce
- **TIGR 2-minute, 2024-10-04 (inspected).** A red horizontal line near 9.5 marks the Day-1 high. After hours price spiked to about 10.6 and faded. The Day-2 open dips to about 9.24 and quickly reclaims 9.5. For about forty minutes price then holds between two short red lines at about 9.70 and 9.97. The first circle is the break of 9.97 at about 10:50, on the heaviest bar; the others mark a retest and two later breaks on the way to about 11.2. [OBSERVED · HIGH] EV-R-20241005-004-a · IMG-f8f61c304f97
- **PRQR 2-minute, 2024-10-17 (inspected).** Day 1 rallies from about 1.9 to the 4.12 line, which is drawn. On Day 2 price opens near 3.4 and spikes through 4.12 (circled) to about 4.6. It then holds just above 4.12 for the rest of the session. [OBSERVED · HIGH] EV-R-20241018-007-a · IMG-c22acfcb196d
- **Per chart records (not re-inspected):** CAN's 15-minute Day-2 plan chart (IMG-195c5e350ace); GPUS Day 2 on the daily and 15-minute charts (IMG-968b88014eb9, IMG-b96211b304b5); BURU's tight opening range (IMG-f3b5ba03e994). [OBSERVED · MEDIUM]

## 9. Mandatory conditions
- **A Day-1 event the stock is known for:** a news gap, big volume, a daily break, a large drop or a turn. Stated or shown on several dates (2024-08-23, 2024-09-13, 2024-10-17, 2025-05-22, 2025-09-25). [EXPLICIT · HIGH] EV-R-20240826-004-a, EV-R-20240914-004-a, EV-R-20241018-005-a, EV-R-20250523-013-a, EV-R-20250925-031-a
- **Day-1 reference levels mapped before the open.** Examples: the Day-1 low (IQ 2.53, alert at 2.50), Day-1 support and resistance (CAN), the Day-1 traded level (GPUS 0.55, alert at 0.56), the prior-day high (PONY 14.4) and the Day-1 close (OKLO). [OBSERVED · HIGH] EV-R-20240826-006-a, EV-R-20240826-007-a, EV-R-20250716-007-a, EV-R-20251010-002-a, EV-R-20250508-004-a, EV-R-20241119-004-a
- **Direction is set by Day 1's character and the Day-2 price action at the Day-1 level, not fixed in advance.** When Day 2 does not follow the plan, the planned trigger is dropped (CAN, WOLF). [INFERRED · MEDIUM] EV-R-20250716-009-a, EV-R-20250401-042-a

## 10. Optional confirmation
- Day 1 closing near its extreme (IQ near the low; PRQR near the high). [EXPLICIT · MEDIUM] EV-R-20240826-005-a, EV-R-20241018-005-a
- A gap beyond the Day-1 extreme (CAPR, NIO "Good gap"). [EXPLICIT · MEDIUM] EV-R-20240926-017-a, EV-R-20250912-012-a
- A tidy premarket: "pre market trend well" (Unity); a small range just below the high (CAPR). See KR-0222 in [Stock_Selection.md](../Stock_Selection.md). [EXPLICIT · MEDIUM] EV-R-20240914-004-a, EV-R-20240926-017-a
- A small bounce at the level before the breakdown: "So good 2.50 form a small bounce ... So I can play the Breakdown Short". [EXPLICIT · MEDIUM] EV-R-20240826-009-a
- A non-earnings-season day, by his cycle remark. [EXPLICIT · MEDIUM] EV-R-20240914-017-a

## 11. Entry triggers
- **Long:**
  - break of the premarket high (Unity). [EXPLICIT · MEDIUM] EV-R-20240914-004-a
  - break of the Day-1 high (PRQR). [EXPLICIT · MEDIUM] EV-R-20241018-007-a
  - consolidation above the Day-1 high (TIGR). [EXPLICIT · MEDIUM] EV-R-20241005-004-a
  - ‘the 1min bar break high’ at the open when the first bar is a range bar or a red bar (NIO; the rule of an outside room he was studying). [EXPLICIT · MEDIUM] EV-R-20250912-014-a, EV-R-20250912-006-a
  - tight opening-range breakout (BURU). [EXPLICIT · MEDIUM] EV-R-20251016-043-a
  - hitting a big ask at a whole number (MLGO $2). [EXPLICIT · MEDIUM] EV-R-20250523-014-a
- **Short:**
  - break of the Day-1 low after a small bounce at the level (IQ). [EXPLICIT · MEDIUM] EV-R-20240826-009-a
  - break of the Day-1 low (JBLU). [EXPLICIT · HIGH] EV-R-20241031-004-a
  - bouncy ball near a Day-1 level, then the break (GPUS 0.55, filled 0.56). [EXPLICIT · HIGH] EV-R-20251010-002-a, EV-R-20251010-012-a, EV-R-20251010-057-a
- **Reversal:** long when the Day-1-low break fails and price is back in the Day-1 range. WOLF's actual entry was the 2.6 breakout. [EXPLICIT · MEDIUM] EV-R-20250401-042-a, EV-R-20250401-044-a

## 12. Entry timing
- Mostly at or soon after the open, from alerts set at the Day-1 levels:
  - IQ at the open;
  - JBLU breaking at the open;
  - Unity's 09:30 premarket-high break;
  - NIO's first 1-minute bar;
  - BURU's opening range.
  - [OBSERVED · MEDIUM] EV-R-20240826-009-a, EV-R-20241031-004-a, EV-R-20240914-004-a, EV-R-20250912-014-a, EV-R-20251016-043-a
- Later in the day when the level breaks later (LCID's Day-1 low around midday, by the chart record). [OBSERVED · LOW] EV-R-20250904-002-a · IMG-e877913fd2c5
- Alerts are set before the open (IQ 2.50; GPUS 0.56; PONY 14.4 follow-through). [EXPLICIT · MEDIUM] EV-R-20240826-007-a, EV-R-20251010-012-a, EV-R-20250508-004-a

## 13. Invalidation conditions
- **The Day-2 open does not follow the plan.** CAN "didn't follow my plan, and drop Very fast" and no buyer held 0.90, so the Day-1-high breakout plan was dropped. He switched to a dip buy ([SET-PULLBACK-LONG](SET-PULLBACK-LONG.md)). [EXPLICIT · MEDIUM] EV-R-20250716-009-a, EV-R-20250716-004-a
- **The continuation break fails and price returns into the Day-1 range,** which flips the read to long (WOLF). [EXPLICIT · MEDIUM] EV-R-20250401-042-a
- **For a long break at a whole number:** the level breaks but price will not extend while a seller holds, so he flips short (PONY Day 2). [EXPLICIT · MEDIUM] EV-R-20250508-020-a, EV-R-20250508-027-a

## 14. Stop placement
- Stops for Oliver's own Day-2 trades: UNKNOWN — not documented in the training material. Searched: the evidence for IQ, JBLU, MNSO, PRQR, PONY, MLGO, CAN, GPUS and BURU. The structural rules in KR-0608 and KR-0609 ([Risk_Management.md](../Risk_Management.md)) apply only by inference.
- For trailing, the 2-minute bar low is what he says would have kept him in PRQR. [EXPLICIT · HIGH] EV-R-20241018-012-a
- A student's Day-2 short (STU-001) used a stop 0.11 above the entry and was stopped at once. This is not evidence of Oliver's method. [UNVERIFIED · LOW] EV-S-20250115-010-a

## 15. Risk considerations
- **Size can be heavy before the trigger.** On PRQR he went "long heavy there... 3.75 area", 4,800 shares, below the 4.12 Day-1 high. [EXPLICIT · HIGH] EV-R-20241018-009-a
- **On MLGO he felt he could have taken far more size** ("absolutely" 100k, eating 7 ticks for about 7k USD; actual size not stated). [EXPLICIT · MEDIUM] EV-R-20250523-018-a
- **Grades set aggression:** A+ (TIGR, CAPR) versus C (ENVX, AVTR). [EXPLICIT · MEDIUM] EV-R-20241005-001-a, EV-R-20250805-001-a
- **Shorting the Day-1 turn too early is the risk he avoids by waiting for Day 2.** [EXPLICIT · MEDIUM] EV-R-20250925-031-a

## 16. Profit-taking logic
- PRQR: he earned only 800 USD; "look at the 2min bar low..." shows the trail that would have kept him in. [EXPLICIT · HIGH] EV-R-20241018-011-a, EV-R-20241018-012-a
- MLGO: he hit the big ask at $2 together with others and took a quick profit. [EXPLICIT · MEDIUM] EV-R-20250523-014-a
- GPUS: he took profit into the one-second flush to 0.51 ("1.7k"). [EXPLICIT · MEDIUM] EV-R-20251010-012-a
- BURU: the target was 0.40, which was reached ("Good boy"); no figures are given. [EXPLICIT · MEDIUM] EV-R-20251016-043-a, EV-R-20251016-049-a
- CAN: the target was the day high, after the switch to a dip buy. [EXPLICIT · MEDIUM] EV-R-20250716-020-a

## 17. Trade management
- **Process over result:** "money is not important... I just really need to manage the trade well, then the result just let the market decide". [EXPLICIT · HIGH] EV-R-20241018-014-a
- **Adds and the flip on PONY Day 2.** He added at 14.40, 14.80 and 14.98-14.99 for the 15.00 break, then flipped short when the break failed against a seller. [EXPLICIT · MEDIUM] EV-R-20250508-011-a, EV-R-20250508-020-a
- **Repeated scalps on a weak Day 2:** "WOLF day 2, I scalp all breakdown range low". [EXPLICIT · MEDIUM] EV-R-20250911-006-a
- **Scaling in the flush (CAN):** buy, reduce, add back. [EXPLICIT · MEDIUM] EV-R-20250716-024-a

## 18. Disqualifying conditions
- No explicit disqualifier specific to second-day plays is documented. Searched: day 2 and second-day evidence for "don't", "not", "avoid", "no" and "skip".
- Context limits from neighbouring rules:
  - "don't chase shorting in day 3 over extended down move" marks where the Day-2 short idea stops. [EXPLICIT · MEDIUM] EV-R-20250926-019-a
  - An over-extended stock that gaps further reads as exhaustion. See KR-0113 in [Market_Context.md](../Market_Context.md). [EXPLICIT · MEDIUM] EV-R-20250208-005-a
- A Day-2 open that goes against the plan cancels the planned trigger (section 13). [EXPLICIT · MEDIUM] EV-R-20250716-009-a

## 19. Common execution mistakes
- **Poor management of a winner.** On PRQR: "I managed so Bad !!!!" and "again, I failed manage the trade". [EXPLICIT · HIGH] EV-R-20241018-002-a, EV-R-20241018-012-a
- **Missing an A+ second-day play** (TIGR). [EXPLICIT · HIGH] EV-R-20241005-001-a
- **Watching another stock while the room took the planned trade.** On NIO the room went long at the open; he did not follow because he was watching RZLV. [EXPLICIT · HIGH] EV-R-20250912-017-a
- **Finding the best second-day play only in hindsight on a losing day** (Unity: "雖然呢日輸錢,不過馬後炮去睇返都有兩個Best opp", although I lost money that day, with hindsight there were two best opportunities). [EXPLICIT · MEDIUM] EV-R-20240914-003-a

## 20. Successful historical examples
Results are documented for 5 of Oliver's 17 trades, all wins; 12 have no documented result. The two student trades are not listed.

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-09-13 | U (Unity) | TRD-20240913-U-01; EV-R-20240914-003-a, EV-R-20240914-004-a, EV-R-20240916-012-a | IMG-af4bb79ce4d1, IMG-f6d048600331 | Day 1: good news, big volume, daily resistance breakout; Day 2: gap up with a well-trending premarket | Premarket-high breakout at 09:30 (chart) | Called a hindsight "Best opp" on a losing day; later "不過星期5 隻unity 係幾好, 我都賺錢" (but Friday's Unity was pretty good, I made money too). Result LOW confidence |
| 2024-09-24 | MNSO (short) | TRD-20240924-MNSO-01; EV-R-20240925-002-a, EV-R-20240925-003-a | IMG-6ca4108f9054 | Day 2; premarket spike, sell-off from the open, weak bounce (chart record) | Short on the day-low break about 10:06, covered on the same bar about 0.16 lower (fill marks on his chart) | "MNSO Day 2, Breakdown day low, Bouncy ball short again" |
| 2024-10-17 | PRQR | TRD-20241017-PRQR-01; EV-R-20241018-005-a, EV-R-20241018-009-a, EV-R-20241018-011-a, EV-R-20241018-012-a | IMG-e01b14eb5193, IMG-c22acfcb196d, IMG-085d0a5c434e | Day 1 strong, closing near the high at the 4.12 line | Long heavy at about 3.75 (4,800 shares); spike through 4.12 to about 4.6; earned 800 USD | "I managed so Bad"; the 2-minute bar low would have kept him in |
| 2025-07-15 | CAN | TRD-20250715-CAN-01; EV-R-20250716-004-a, EV-R-20250716-009-a, EV-R-20250716-018-a, EV-R-20250716-020-a | IMG-195c5e350ace, IMG-305bf9ed6109 | Day-2 plan: bouncy ball near 0.98, then the Day-1-high breakout; Day-1 support 0.90/0.88 | The open dropped fast; he dip-bought into Day-1 support and held towards the day high | "this 1.5k almost all my profit"; the entry belongs to [SET-PULLBACK-LONG](SET-PULLBACK-LONG.md) |
| 2025-10-09 | GPUS (short) | TRD-20251009-GPUS-01; EV-R-20251010-002-a, EV-R-20251010-007-a, EV-R-20251010-012-a, EV-R-20251010-057-a | IMG-968b88014eb9, IMG-b96211b304b5, IMG-d403378c0fef | 0.55 was the Day-1 traded level, a breakout level and a support on the daily and 15-minute charts; hoped for a bouncy ball near 0.55 | Alert at 0.56; chased the short, filled at 0.5600; a one-second drop to 0.51 where he took profit | "呢一下1.7k" (this one, 1.7k) |

## 21. Failed historical examples
- No losing second-day trade by Oliver is documented. Searched: all 19 matched trades, and Oliver evidence with day 2 or second-day terms combined with loss, stop or mistake words.
- The only documented loss is a student's first Day-2 short on RGTI (STU-001, 2025-01-08). It was stopped at once; the student's planned second short then worked. That is the student's own account, with no Oliver comment in the evidence. [UNVERIFIED · LOW] EV-S-20250115-010-a

## 22. Similar-looking counterexamples

| Case | Looked like | Separating feature | Evidence |
|---|---|---|---|
| WOLF 2025-03-31 | Day-2 break of the Day-1 low (continuation short) | Could not extend and came back into the Day-1 range: a long. He judged it "not A+" (over-extended, no news, no tape), though it was a fast winner | EV-R-20250401-042-a, EV-R-20250401-044-a, EV-R-20250401-046-a vs EV-R-20240826-007-a |
| RR 2025-09-25 | Continuation short after the turn | Day 3 of an over-extended down move, not Day 2: "don't chase shorting in day 3"; see [SET-ANTI](SET-ANTI.md) and its CON-006 | EV-R-20250926-019-a, EV-R-20250925-057-a |
| Day-1 turn shorts | Shorting the first red day | Which day to attack is settled in [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md) (taxonomy CON-005): the first day that breaks the prior bar low. That is often his "Day 2" | EV-R-20250925-031-a |
| CAN 2025-07-15 | Planned Day-1-high breakout | The open dropped instead; the trade became a dip buy into Day-1 support ([SET-PULLBACK-LONG](SET-PULLBACK-LONG.md)) | EV-R-20250716-004-a, EV-R-20250716-009-a, EV-R-20250716-015-a |
| DVLT, CAN 2025-09-25 | Day after a strong Day 1 | Day 2 is the quiet bar; the trade is the Day-3 breakout ([SET-MULTIDAY-BREAKOUT](SET-MULTIDAY-BREAKOUT.md)) | EV-R-20250926-022-a, EV-R-20250926-028-a |
| GPUS 2025-10-08 vs 2025-10-09 | The same 0.55 level | A support long on 10-08 after a sharp rejection ([SET-SUPPORT-LONG](SET-SUPPORT-LONG.md)); a Day-2 bouncy-ball short on 10-09 after the open lost it | EV-R-20251009-029-a, EV-R-20251010-002-a |

## 23. Missed opportunities

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-10-04 | TIGR | TRD-20241004-TIGR-01; EV-R-20241005-001-a, EV-R-20241005-002-a, EV-R-20241005-004-a | IMG-b8e6779ff99a, IMG-f8f61c304f97 | Day 1 (3 October) a wide high-volume bar; Day-1 high near 9.5 | Held above the Day-1 high after the open flush and stepped up to about 11.2 | "A+ ( I missed)" |
| 2025-09-11 | NIO | TRD-20250911-NIO-01; EV-R-20250912-012-a, EV-R-20250912-014-a, EV-R-20250912-017-a | IMG-a647e2d24eb5 | Day 1 down; Day 2 gapped above the Day-1 high | The room went long on the 1-minute bar-high break at the open | "Good gap"; he was watching RZLV and did not follow |

## 24. Exceptions and discretionary variations
- **Both directions under one name**, and a reversal when the continuation fails (WOLF). [OBSERVED · MEDIUM] EV-R-20240826-007-a, EV-R-20240914-004-a, EV-R-20250401-042-a
- **The Day-2 trigger is chosen from several:** premarket-high break, Day-1-high break, consolidation above the Day-1 high, opening-range break, 1-minute bar break, bouncy ball at a Day-1 level, or a whole-number ask. [OBSERVED · MEDIUM] EV-R-20240914-004-a, EV-R-20241018-007-a, EV-R-20241005-004-a, EV-R-20251016-043-a, EV-R-20251010-002-a
- **A Day-2 long after a Day-1 drop is possible** when Day 2 shows strength: BURU's tight opening range after "daily drop a lot"; NIO's gap above a down Day 1. [EXPLICIT · MEDIUM] EV-R-20251016-043-a, EV-R-20250912-012-a
- **"Second day play vs Daily capitulation Mindset"** is a Patreon topic he cites. Its content is UNKNOWN (not in the archive). [EXPLICIT · LOW] EV-R-20241005-007-a

## 25. Evolution over time
- **First use, 2024-08-23:** "Playbook: Seond day play" (IQ short), already a named playbook item. [EXPLICIT · MEDIUM] EV-R-20240826-002-a
- **September-October 2024:** the most frequent period: Unity, MNSO, CAPR, TIGR, PRQR, JBLU, and the earnings-cycle remark. [EXPLICIT · MEDIUM] EV-R-20240914-017-a, EV-R-20241005-001-a, EV-R-20241018-002-a, EV-R-20241031-002-a
- **December 2024:** the "Second Day Play" scanner window in his layout. [OBSERVED · MEDIUM] EV-S-20241231-001-f
- **2025:** sporadic use: WOLF (March), PONY and MLGO (May), CAN (July), watchlist grades (August). Then a September 2025 cluster: LCID, ALTS, WOLF, NIO, the RR remark that Day 2 is where he earns, and the plan to watch more Day-2 names. GPUS and BURU follow in October. [EXPLICIT · MEDIUM] EV-R-20250904-008-a, EV-R-20250925-031-a, EV-R-20251010-002-a
- Oliver items by month: 2024-08 5, 2024-09 5, 2024-10 8, 2024-12 2, 2025-03 1, 2025-05 2, 2025-07 1, 2025-08 1, 2025-09 6, 2025-10 2.
- The counts are too thin to test his earnings-cycle remark. The September 2025 cluster coincides with his stated wish to widen into Day-2 names, a renewed focus rather than a new principle. [INFERRED · LOW] EV-R-20250904-008-a

## 26. Supporting evidence references
- EV-R-20240826-002-a, EV-R-20240826-005-a, EV-R-20240826-007-a, EV-R-20240826-009-a: IQ playbook; Day-1 close near the low; alert under the Day-1 low; small bounce then the break.
- EV-R-20240914-004-a: Unity Day-1 conditions and the premarket-high breakout.
- EV-R-20240914-017-a: more second-day plays outside earnings season.
- EV-R-20240926-017-a: CAPR gap above the Day-1 high, A+.
- EV-R-20241005-001-a, EV-R-20241005-004-a: TIGR A+ missed; consolidation above the Day-1 high.
- EV-R-20241018-005-a, EV-R-20241018-007-a, EV-R-20241018-012-a: PRQR Day 1 strong; Day-1-high break entry; 2-minute bar-low trail.
- EV-R-20241031-004-a: JBLU Day-1-low breakdown short.
- EV-R-20250401-042-a: WOLF reclaim of the Day-1 range (reversal).
- EV-R-20250523-013-a: noticed because it was traded the day before.
- EV-R-20250716-004-a, EV-R-20250716-009-a: CAN plan versus actual open.
- EV-R-20250925-031-a: ‘often what I earn is their Day 2’.
- EV-R-20251010-002-a, EV-R-20251010-012-a: GPUS second-day short at the Day-1 level.
- EV-R-20251016-043-a: BURU Day-2 tight opening-range breakout.
- EV-S-20241231-001-f: "Second Day Play" scanner window.

## 27. Confidence and limitations
- **Definition: MEDIUM.** The day count and the use of Day-1 levels are clear and verified in the originals (R-20240826-001 to -011, R-20240914-003 to -017, R-20241018-002 to -014, R-20250925-028 to -036, R-20251010-002 to -012). But the label covers both directions and several entry types, so "second day play" works more as a frame than as one setup.
- **Conditions: MEDIUM-HIGH.** The Day-1 event and the mapped levels are documented on many dates; the direction rule is INFERRED from examples.
- **Entries: MEDIUM. Stops: UNKNOWN. Exits: MEDIUM.**
- **Examples: LOW.** 5 of 17 of Oliver's trades have a documented result, all wins; Unity is at LOW confidence and MNSO is read from the fill marks on his chart. No documented loss.
- **Timing of the evidence.** All of Oliver's items are retrospective, apart from the scanner layout. The PRE_DECISION items are plans told in reviews.
- **Overlap.** Many Day-2 trades are also breakout, breakdown, bouncy-ball or dip-buy entries; their entry and exit rules live in those entries.

<!-- later-evidence:start setup -->
## 28. Later evidence (December 2025 to June 2026)

Sections 1 to 27 rest on evidence up to 30 November 2025. This section adds what came after the framework was frozen. Some stock-days below are replay cases, so do the [blind replays](../../04_Manual_Mastery/Replay_Exercises/README.md) first.

**The conditions of section 9, compared with the later months** (full table: [Holdout_Rule_Check.md](../../06_Validation/Holdout_Rule_Check.md)):

| No. | Condition, first words | Later | What was seen | Evidence |
|---|---|---|---|---|
| 1 | A Day-1 event the stock is known for: a news gap, big volume, a daily break, a large drop or a … | held, on three or more dates | Day-2 names carry a known day-1 event: SERV large rise, IRBT bankruptcy news, FFAI daily breakdown, NVO guidance news. | EV-R-20251205-020-a, EV-R-20251217-005-a, EV-R-20260207-005-a |
| 2 | Day-1 reference levels mapped before the open. Examples: the Day-1 low (IQ 2.53, alert at … | held, on three or more dates | Day-1 references are used: IRBT and KITT highs marked ahead, IRBT premarket against the day-1 low, SERV day-1 close, PYPL "alert day 1 low". | EV-R-20251205-047-a, EV-R-20251217-005-a, EV-R-20251205-019-a |
| 3 | Direction is set by Day 1's character and the Day-2 price action at the Day-1 level, not fixed … | held and extended, on three or more dates | Direction waits for price: "price action need to prove me" (IRBT, KITT), three scenarios for IRBT, a short-cover long only if the open holds. His 4 February sheet plans "day 2 short". New: He may write an intended day-2 direction before the session; price action at the level still has to trigger it. | EV-R-20251205-050-a, EV-R-20251217-006-a, EV-R-20251205-038-a, EV-S-20260205-003-a |

**Later rules that bear on it:** KR-1309 Back at the level on a later day without a bounce: weaker ([Support_After_a_Fall.md](../Support_After_a_Fall.md)); KR-1321 Trapped shorts: a hold after a collapse, or a break above the pullback ([Later_Evidence.md](../Later_Evidence.md)); KR-1340 Early entry over the pullback highs, before the day-1 high ([Later_Evidence.md](../Later_Evidence.md)).

**Later trades with a label of this setup:** 4 (unclear 2, missed 1, student trade 1). Results are what he posted, not a sample of all his trades.

| Date | Stock | Side | Status | Result | Trade | Charts |
|---|---|---|---|---|---|---|
| 2026-02-04 | NVO | unclear | unclear | – | TRD-20260204-NVO-01 | IMG-db0cb596982a |
| 2026-02-06 | FFAI | short | unclear | – | TRD-20260206-FFAI-01 | IMG-23201bd807f1 |
| 2026-04-17 | LCID | short | missed | – | TRD-20260417-LCID-01 | IMG-85d4a591cb83 |
| 2026-04-17 | LCID | short | student trade | – | TRD-20260417-LCID-02 | IMG-ebc13cabd6c1 |
<!-- later-evidence:end setup -->

## Contradictions
- No new contradiction found. Searched: day 2, second-day and day-1 terms with loss, mistake and "don't" words, and the Day-1 turn versus Day-2 statements.
- The apparent conflict between ‘the first day breaking the prior bar low is the best attack day’ and ‘often what I earn is their Day 2’ (taxonomy CON-005) is re-tested and reconciled in [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md): the two match once the days are aligned to the bars. This entry adds no new evidence against that conclusion. EV-R-20250925-031-a

## Related documents
- [Setup_Taxonomy.md](../Setup_Taxonomy.md) (MOD-DAY-2, CON-005) · [SET-MULTIDAY-BREAKOUT](SET-MULTIDAY-BREAKOUT.md) · [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md) · [SET-PULLBACK-LONG](SET-PULLBACK-LONG.md) · [SET-SUPPORT-LONG](SET-SUPPORT-LONG.md) · [SET-BREAKOUT-LONG](SET-BREAKOUT-LONG.md) · [SET-BREAKDOWN-SHORT](SET-BREAKDOWN-SHORT.md) · [SET-ANTI](SET-ANTI.md)
- [Market_Context.md](../Market_Context.md) (KR-0103, KR-0113, KR-0118) · [Stock_Selection.md](../Stock_Selection.md) (KR-0201, KR-0218, KR-0222, KR-0225) · [Risk_Management.md](../Risk_Management.md) (KR-0608, KR-0609)
- [Working notes for this task](../../08_Intermediate/Synthesis/P5-ENC-E/notes.md)
