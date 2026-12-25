---
title: Capitulation long (downside capitulation, buy the turn)
type: setup
setup_id: SET-CAPITULATION-LONG
direction: long
family: reversal
task_id: P5-ENC-A
generated_by: methodology-researcher
status: final
version: 1.0
phase: 5
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
confidence: HIGH
tags: [oliver-research, setup]
---
# Capitulation long (downside capitulation, buy the turn) (SET-CAPITULATION-LONG)

The long side of [SET-CAPITULATION](SET-CAPITULATION.md): a fast, accelerating sell-off with a volume climax, ideally into daily support and in a strong market, exhausts the sellers, and Oliver buys the turn to ride the snap-back to the 10 EMA, then the 20 EMA and VWAP. His entries range from buying the exact low when the tape shows a holding bid or green prints, to waiting for a failed break of the 2-minute prior bar low. It became his dominant capitulation form in 2025, with the mechanics set out in an April 2025 study and volume x2 made the explicit trigger in July 2025. Everything not stated here is as in the parent entry.

| Field | Value |
|---|---|
| Direction | long |
| Family | reversal |
| Parent / children | parent [SET-CAPITULATION](SET-CAPITULATION.md); no children |
| Period seen | child digest: evidence trading dates 2024-11-06 to 2025-10-23 (34 dates); classified trades 2024-11-05 to 2025-10-30; the case list adds "Capitulation A+" longs from 2024-11 and 2024-12 (EV-S-20241214-002-d) |
| Oliver evidence / all evidence | child digest 52 / 52 (retrospective 29, during execution 19, pre-decision 3, post-outcome 1); many long-side statements carry the bare "capitulation" label and sit in the parent digest |
| Trades by status | child digest 40: taken 31, missed 6, unclear 3. Researcher-classified downside-capitulation longs across the family (one with-trend "dip buy" removed; list in `07_Scripts/doc_counts.py`): 60: taken 40, missed 9, unclear 6, hypothetical 4, rejected 1 |
| Trades with a documented result | child digest 15 of 40 (win 11, loss 3, mixed 1; one of the losses, ACHR, is a short of a "capi bounce"); classified set 19 of 60 (win 14, loss 4, mixed 1). FLNC (mixed, direction inferred long) is tabled in the parent entry |
| Chart records | 86 (child digest) |
| Overall confidence | HIGH for the definition, conditions and targets; MEDIUM for entries and examples |

## 1. Setup name
- Capitulation long, `SET-CAPITULATION-LONG`. Oliver's labels: "capitulation long", "capi long", "capi bounce" / "capitulation bounce", "buy the turn", "long the bottom", ‘flush long’, ‘bottom bounce’. [EXPLICIT · HIGH] EV-R-20250130-041-a, EV-R-20251009-025-a, EV-R-20250312-006-a, EV-R-20250226-004-a, EV-R-20250221-012-a, EV-R-20250211-009-a, EV-R-20250522-011-a

## 2. Alternative terminology
- As in the parent entry, plus "capitulation down side" for the move, the scanner names "Capitulation Downside" and "Small Capi downside", ‘over-extended bottom long’ (December 2024), "capitulation long breakout" (QBTS) and "SSR Capi Bounce" (DELL, case list). [EXPLICIT · MEDIUM] EV-R-20250730-004-a, EV-S-20241231-001-b, EV-R-20241220-030-a, EV-R-20241212-009-a, EV-S-20241214-002-d
- "dip buy" in July 2025 is "capitulation trade 既一種變化" (a variation of the capitulation trade); see section 24 and taxonomy CON-003. [EXPLICIT · MEDIUM] EV-R-20250716-029-a

## 3. Underlying trading thesis
- As in the parent entry: the last sellers are exhausted and price reverts to the averages. [EXPLICIT · MEDIUM] EV-R-20251022-020-a
- Speed is the attraction: "i like the speed of drop" (UPS); "if you pick the Good capitulation stock which is far away from ema, and panic the turn should be more powerful". [EXPLICIT · HIGH] EV-R-20250131-026-a, EV-R-20250402-025-a
- The daily structure sets the size of the bounce: "Strong daily , and capi intraday down, then play the long ... because daily structure, if they bounce, and they can bounce so strong". [EXPLICIT · MEDIUM] EV-R-20251015-022-a
- After the volume climax the long side carries the higher expected value: "after vol x2 happen, don't chase short ... only focus on long bias". [EXPLICIT · MEDIUM] EV-R-20251030-008-a, EV-R-20251030-010-a

## 4. Suitable market environment
- As in the parent entry. Most specific to the long side: "1 Bull market -> capitulation downmove, easy to bounce" (2025-07-10); "the long, capi opp market" (2025-07-09); "capi era" (2025-10-14). [EXPLICIT · MEDIUM] EV-R-20250711-033-a, EV-R-20250710-048-a, EV-R-20251015-018-a
- Market-wide flushes: with SPY gapping up and rising, gap-down stocks "都有可能大幅反彈" (may also bounce strongly) (CPNG, 2024-11-06); after the SPY plunge of 2025-02-20 he bought HIMS at the bottom. [CONTEXT_DEPENDENT · MEDIUM] EV-R-20241107-009-a, EV-R-20250221-012-a, EV-R-20250221-019-a

## 5. Stock selection requirements
- As in the parent entry. Long-side scanners: "Capitulation Downside" (5-day fall of at least 10%, float at least 10M, price at least 1, 5-day volume at least 2M) and the "Small Capi downside" alert (ASST, TNGX). [OBSERVED · HIGH] EV-S-20241231-001-b, EV-S-20250923-008-a, EV-R-20251023-032-a
- Fundamentals matter more on this side: a profitable company "at least 佢會有底" (will at least find a floor); FMC was "rubblish" with bad fundamentals, a no. See KR-0217 (extreme gap-downs as long candidates) in [Stock_Selection.md](../Stock_Selection.md). [EXPLICIT · MEDIUM] EV-R-20250212-037-a, EV-R-20251031-004-a
- Sub-$1 low-float stocks need extra caution: in his view they have no intrinsic value and can keep diving with no bid (GPUS). [EXPLICIT · MEDIUM] EV-R-20251010-045-a, EV-R-20251010-025-a

## 6. Higher-timeframe context
- Daily support beneath the flush: SES "capitulate drop to near daily support 1.85 area ... make it more attractive to bounce"; SMMT "same time, daily support area"; GPUS "daily 連跌5日, 第5日capi into daily support" (daily down five days in a row, on the fifth day capi into daily support); ALTS "day 3 gap down into daily support"; ASAN premarket low plus daily support; TLRY "into daily support". [EXPLICIT · HIGH] EV-R-20250108-016-a, EV-R-20250603-014-a, EV-R-20251014-006-a, EV-R-20250905-014-a, EV-R-20250312-006-a, EV-R-20250730-004-a
- A strong daily chart (ELBM; BULL ranked far above DVLT "consider the daily"). [EXPLICIT · MEDIUM] EV-R-20251015-022-a, EV-R-20251009-002-a
- Multi-day selling into the event: VFF "strong uptrend, but 3 days selll off plus today capi down"; PONY's daily over-extension ‘after a 3-day fall’. [EXPLICIT · MEDIUM] EV-R-20250905-039-a, EV-R-20250605-026-a
- No daily support (FLNC) or a long-term downtrend with fresh bad news (FMC) argue against the long. [EXPLICIT · MEDIUM] EV-R-20250212-011-a, EV-R-20251031-004-a

## 7. Intraday structure
- Usually the opening flush or the first hour: open-bar flushes (ABR, PLRX), the open flush then a hold (SERV), "this opening drive is crazy large move" (HUMA), PROK and ABVE around 10:00, GPUS at about 09:52. [EXPLICIT · MEDIUM] EV-R-20250226-004-a, EV-R-20250211-009-a, EV-R-20250218-018-a, EV-R-20251008-024-a, EV-R-20250715-016-a, EV-R-20250715-021-a, EV-R-20251014-006-a
- Into a premarket level: "capitulation long 113 pre market support" (UPS); "capi bounce at pre market low" (ASAN); CE "capi down to opening low + pre market low ... normally this can bounce once before it really drop". [EXPLICIT · MEDIUM] EV-R-20250131-023-a, EV-R-20250312-006-a, EV-R-20250220-002-a
- A failed opening drive down on a daily over-extended or day-3 stock: "I just look for any strong down move and failed then go long" (ALTS); "everytime , daily over extended, and opening drive capitulation , that failed should be really good opp" (PONY). [EXPLICIT · MEDIUM] EV-R-20250905-014-a, EV-R-20250605-026-a

## 8. Visual recognition characteristics
- DVLT (viewed): three or four consecutive red 2-minute bars, the last about twice the size of the others, the circled last volume bar the largest; Level 2 and time and sales at 09:37 show the first prints at the ask; Oliver: "DVLT Classic chart of capitulation ... price x2 vol x2". [OBSERVED · MEDIUM] IMG-f35355b35d23; [EXPLICIT · MEDIUM] EV-R-20251030-002-a
- PROK (viewed): a steady slide from about 4.85 to 4.25, then two huge red bars to about 3.67 on roughly three to four times the earlier volume, circled; "now i trade capitualtion , always look for the 2x vol". [OBSERVED · MEDIUM] IMG-1e15ad3c93e0; [EXPLICIT · HIGH] EV-R-20250715-016-a
- GPUS daily (chart record): five consecutive red daily bars, the last wicking to the 0.41 line that earlier bars also touched. [OBSERVED · MEDIUM] IMG-64853e1c97c6
- At the low on the tape: "all green print at bottom ... may be short seller try to cover" (EDU); TNYA crushed the 1.00 bid but "only drop to 0.99 with all green print". [EXPLICIT · HIGH] EV-R-20250122-006-a, EV-R-20241218-012-a

## 9. Mandatory conditions
- As in the parent entry (real price capitulation; volume x2 for full size; known news that does not drive the trend; a turn signal), with these long-side specifics.
- **A floor beneath:** daily support is a ‘common point’ of the good cases and its absence makes the EV "so low"; a long-term downtrend with fresh bad news is a no. Practice varies (ABR and CORT name no daily level), so this works as a grade condition. [CONTEXT_DEPENDENT · MEDIUM] EV-R-20250711-033-a, EV-R-20250212-011-a, EV-R-20251031-004-a
- **Do not buy before the turn shows:** "the breakdown 2 min prior bar low, can't push lower alert me to long and buy the turn"; "No reason to play long until it make right side of V, higher low , higher high, then risk low of the day". This is his default, not a gate: he took at least six exact-low entries (CON-208, open). [CONTEXT_DEPENDENT · MEDIUM] EV-R-20250402-018-a, EV-R-20251031-006-a, EV-R-20241113-012-a

## 10. Optional confirmation
- Green prints or a holding bid at the low (EDU, TNYA, ATYR "1 bid hold, and green print so aggressive", UPS "113.0x something bid long"). [EXPLICIT · HIGH] EV-R-20250122-006-a, EV-R-20241218-012-a, EV-R-20250916-008-a, EV-R-20250131-023-a
- A big bid showing at the low (ELBM, reported by another room member and confirmed by Oliver). [EXPLICIT · MEDIUM] EV-R-20251015-026-a
- Two immediate failed breakdowns at the low (UAMY's "123 low"). [EXPLICIT · MEDIUM] EV-R-20251022-020-a
- A strong market or rebounding SPY. [EXPLICIT · MEDIUM] EV-R-20250711-033-a, EV-R-20250221-009-a

## 11. Entry triggers
- **Failed break of the 2-minute prior bar low:** CORT, 2025-04-01 (quoted in section 9). [EXPLICIT · HIGH] EV-R-20250402-018-a
- **Buy the turn just off the low:** ABR "I buy the turn 11.55" after the flush to about 11.50; BULL "I use the same skill catch the capitulation long". [EXPLICIT · HIGH] EV-R-20250226-004-a, EV-R-20251009-009-a
- **The exact low, on tape:** SOUN "I long exactly the bottom 10.42, .10.43 area, 7200 share"; HIMS "I long the bottom"; ATYR "I long huge size at bottom"; CLF "I long exaxtly this bar bottom". See CON-208. [EXPLICIT · HIGH] EV-R-20250218-028-a, EV-R-20250221-012-a, EV-R-20250916-008-a, EV-R-20241106-031-a
- **A level break after the flush holds:** SERV "I long very aggressively for the break 13.30"; QBTS "capitulation long breakout 4.25 level"; QSG at 5 (lost); INDO at 4 (failed). [EXPLICIT · MEDIUM] EV-R-20250218-018-a, EV-R-20241212-009-a, EV-R-20250403-005-a, EV-R-20250617-009-a
- **After the volume x2 bar, a prior-bar-high break:** VFF "After I saw this vol spike x2, then i look for entry"; KDP buys the break above the 2-minute prior bar high after a failed opening drive. [EXPLICIT · MEDIUM] EV-R-20250905-042-a, EV-R-20250828-008-a
- **Fast versus late buy points:** TNYA "the fastest buy point is 0.99 ... the late buy point is break 1.02". [EXPLICIT · MEDIUM] EV-R-20241218-018-a

## 12. Entry timing
- After the climax, not into the slide (NAK: ‘the real capitulation volume always comes later’; GPUS: "vol 再x2", vol x2 again). [EXPLICIT · MEDIUM] EV-R-20250718-026-a, EV-R-20250718-035-a, EV-R-20251010-020-a
- The buying window is short, and a bounce that is slow means the read is probably wrong (parent section 12); on ELBM (review of 2025-10-15): "it bounce so well to 3.3 ... but just not so fast so strong, then i know". [EXPLICIT · HIGH] EV-R-20250718-021-a, EV-R-20251016-054-a
- Missing the exact low is acceptable when the bounce is large: "if you miss the bottom , actually never mind ... 0.82 bounce to 0.92 is huge" (WOLF). [EXPLICIT · MEDIUM] EV-R-20250522-011-a

## 13. Invalidation conditions
- A break of the day low (the structural stop). [EXPLICIT · HIGH] EV-R-20250221-012-a, EV-R-20250122-013-a
- A slow, weak bounce (ELBM; the 90% rule). [EXPLICIT · HIGH] EV-R-20251016-054-a, EV-R-20250402-024-a
- After entry: another volume x2 bar to the downside (GPUS, NAK). Before entry, he waits for that bar. [EXPLICIT · MEDIUM] EV-R-20251010-020-a, EV-R-20250718-026-a
- Sellers holding just above the entry: HUMA "1.65 seller holding ... then i out half 1.64". [EXPLICIT · MEDIUM] EV-R-20251008-036-a

## 14. Stop placement
- Day low (HIMS; SMMT "stop loss = day low", a plan described in the review; EDU's second half; HUMA's last half), bar low (SERV), prior bar low after the target (BULL), the low of the day after a right side of the V (FMC). See KR-0609 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · HIGH] EV-R-20250221-012-a, EV-R-20250603-016-a, EV-R-20250122-013-a, EV-R-20251008-036-a, EV-R-20250218-018-a, EV-R-20251009-009-a, EV-R-20251031-006-a

## 15. Risk considerations
- As in the parent entry. Size on this side has been large when the tape confirmed (CAN "heavy size , around 60-70k"; ATYR "huge size"; QSG "5.36 huge size and stop out"; units unstated). [EXPLICIT · MEDIUM] EV-R-20250716-018-a, EV-R-20250916-008-a, EV-R-20250403-005-a
- Wide spreads: SMMT "i long small size because this stock spread and slippage"; CORT "very patient to wait ... because this stock with crazy spread". [EXPLICIT · MEDIUM] EV-R-20250603-017-a, EV-R-20250402-008-a
- Low-float sub-$1 flushes can trap a long with no bid (GPUS, about 1k in one second on about 40k shares). [EXPLICIT · MEDIUM] EV-R-20251010-020-a, EV-R-20251010-025-a

## 16. Profit-taking logic
- As in the parent entry: 10 EMA, then 20 EMA and VWAP. Long-side cases: ASTS EMA; SOUN "vwap and ema as the capitulation first target"; SERV VWAP; ABR "hold to 11.7x vwap"; SMMT "target 17.1 area , (just because of ema)"; HUMA 20 EMA and prior bar low at 1.78; DVLT "target ema 20"; GPUS "target ema and vwap". [EXPLICIT · HIGH] EV-R-20250130-041-a, EV-R-20250218-028-a, EV-R-20250218-018-a, EV-R-20250226-004-a, EV-R-20250603-016-a, EV-R-20251008-027-a, EV-R-20251009-022-a, EV-R-20251014-006-a
- Scaling: HIMS 3/4 at 61.5 and 1/4 at 62.8; EDU half at 46.20. [EXPLICIT · HIGH] EV-R-20250221-014-a, EV-R-20250122-013-a
- Holding for more is an open lesson: VFF "target wrongly at VWAP ... give it more room"; BULL "may be i should hold some for swing?"; ELBM "should really hold some". See CON-205 in the parent entry. [EXPLICIT · MEDIUM] EV-R-20250905-044-a, EV-R-20251009-009-a, EV-R-20251016-067-a

## 17. Trade management
- Re-entry after a failed first attempt: SES "0.82 唔對路就走哂, 再急跌去到0.80 再long , 0.81 食哂" (at 0.82 not going right, sold everything; after another sharp drop to 0.80, long again, took it all at 0.81); CAN bought several times, cut when wrong and added back; GPUS re-bought on the right side with bigger size. [EXPLICIT · MEDIUM] EV-R-20250708-016-a, EV-R-20250716-024-a, EV-R-20251010-040-a
- Adding into the first break: ATYR "add into the 1.1 break". [EXPLICIT · MEDIUM] EV-R-20250916-008-a
- Half left on the day-low stop (EDU, HUMA). [EXPLICIT · MEDIUM] EV-R-20250122-013-a, EV-R-20251008-036-a

## 18. Disqualifying conditions
- As in the parent entry, plus: a steady, accelerating-free decline (UAMY, FMC); no daily support with weak fundamentals (FLNC); fresh news such as an offering (CODX "if some people don't check the news, may be they will keep fighting this trend, and wonder why don't bounce"). [EXPLICIT · HIGH] EV-R-20251022-005-a, EV-R-20251031-006-a, EV-R-20250212-011-a, EV-R-20251029-038-a

## 19. Common execution mistakes
- Buying before the climax and then sitting (NAK: "所以我呢到好stupid 咁試左一下long", so here I stupidly tried a long; 2,400 shares, flash to 1.25, about 400 lost). [EXPLICIT · MEDIUM] EV-R-20250718-016-a, EV-R-20250718-024-a
- Buying the first x2 bar on a sub-$1 name (GPUS). [EXPLICIT · MEDIUM] EV-R-20251010-020-a, EV-R-20251010-045-a
- Treating over-extension as capitulation (UAMY). [EXPLICIT · HIGH] EV-R-20251022-005-a
- Large size on a level-break version on an over-trading day (QSG). [EXPLICIT · MEDIUM] EV-R-20250403-005-a, EV-R-20250403-001-a
- Exiting too early or targeting too tight (HIMS, VFF, BULL, ELBM). See KR-0628 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · MEDIUM] EV-R-20250221-014-a, EV-R-20250905-044-a, EV-R-20251009-009-a, EV-R-20251016-067-a

## 20. Successful historical examples
Downside-capitulation longs with a documented win (14). All results are Oliver's statements or chart and statement reads; amounts mostly unstated.

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-11-15 | OKLO | TRD-20241115-OKLO-02; EV-R-20241116-016-a | IMG-8a2f5095fb82 | Capitulation down to the 19.20 area after an opening-drive breakdown | Long 19.20 area to about 20 | Listed under "What I earned yesterday" |
| 2025-01-07 | SES | TRD-20250107-SES-01; EV-R-20250108-016-a, EV-R-20250108-018-a | IMG-c7efc32e41ce | Capitulation drop to near daily support (about 1.85) | "this one i long around 12k make it 1k so fast" (units not stated) | "Second Easy trade"; daily support made it "more attractive to bounce" |
| 2025-01-29 | ASTS | TRD-20250129-ASTS-01; EV-R-20250130-036-a, EV-R-20250130-038-a, EV-R-20250130-041-a | IMG-17ce22a7e756, IMG-9c0b7a0bf669 | Alert after the flush; heavy volume ("I like this vol capi") | Reached the falling EMA target | "so happy with the target EMA" |
| 2025-01-30 | UPS | TRD-20250130-UPS-02; EV-R-20250131-023-a, EV-R-20250131-026-a | IMG-4a11b7c954e5 | Fast drop into the 113 premarket support; bid at 113.0x | Caught the leg to about 114.50 | "easy for me"; "i like the speed of drop" |
| 2025-02-14 | SERV | TRD-20250214-SERV-02; EV-R-20250218-018-a | IMG-f4866b3fb239, IMG-3cf5ce6bbd54 | Stock holding after the open flush | Long the 13.30 break, VWAP target, bar-low stop | "most profit from SERV come from this" |
| 2025-02-20 | HIMS | TRD-20250220-HIMS-01; EV-R-20250221-012-a, EV-R-20250221-014-a | IMG-548ce50fb920 | SPY-led flush with price and volume capitulation | Long 60.50; 3/4 out 61.5, 1/4 out 62.8 | "so on9" (so stupid; the referent is unclear) |
| 2025-02-24 | ABR | TRD-20250224-ABR-01; EV-R-20250226-004-a | IMG-5080077eb5e7 | Open-bar flush to about 11.50, called by a teammate | Bought the turn 11.55, held to VWAP 11.7x | The two trades of the day "earn more" (aggregate) |
| 2025-07-07 | SES | TRD-20250707-SES-01; EV-R-20250708-016-a, EV-S-20250708-004-b | IMG-d3f5f8566a5c | "純粹係capitulatiion" (purely a capitulation) | Long 0.81, out, re-long 0.80, out 0.81; "win another 200 usd" | "明顯唔係D 咩good setup" (clearly not a good setup) |
| 2025-07-15 | CAN | TRD-20250715-CAN-01; EV-R-20250716-015-a, EV-R-20250716-018-a | IMG-305bf9ed6109 | Super-strong day 1; steep, fast dip into day-1 support | Heavy size; "this 1.5k almost all my profit" | Called a dip buy, a variation of the capitulation trade |
| 2025-09-04 | ALTS | TRD-20250904-ALTS-01; EV-R-20250905-014-a, EV-R-20250905-017-a | IMG-acfa7e5f5b3d | Day-3 gap down into daily support (April low) | Long the failed first opening-drive drop; out when 4 rejected | "I change my plan and take proffit" |
| 2025-10-07 | HUMA | TRD-20251007-HUMA-01; EV-R-20251008-019-a, EV-R-20251008-024-a, EV-R-20251008-036-a | IMG-673a19f35c6e | "Tier 1 gap" (news) with a "crazy large" opening drive down; daily support 1.5-1.6 | Long 1.63; half out 1.64 under a 1.65 seller, rest 1.70 | "i like the capitulation long here"; target was 1.78 |
| 2025-10-08 | BTM | TRD-20251008-BTM-01; EV-R-20251009-025-a | IMG-9d2f3026f203 | Sell-off of about 9.5% to about 3.21 | "BTM 450" | "BTM i also catch the capi long" |
| 2025-10-08 | BULL | TRD-20251008-BULL-01; EV-R-20251009-002-a, EV-R-20251009-009-a | IMG-896816e59fdf, IMG-fa24f32d8d12 | Daily slide from about 15 to 11.58; volume surge on the break below the opening range | Out at the 20 EMA and on the prior-bar-low break; "BULL 550"; later V recovery | "Today A+ should be BULL"; "may be i should hold some for swing?" |
| 2025-10-13 | GPUS | TRD-20251013-GPUS-01; EV-R-20251014-006-a | IMG-64853e1c97c6 | Five red daily bars into daily support; intraday vol x2 | Win | "一注獨贏" (a single winning bet) on a day with few other chances |

## 21. Failed historical examples
| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2025-01-21 | EDU (mixed) | TRD-20250121-EDU-01; EV-R-20250122-006-a, EV-R-20250122-010-a, EV-R-20250122-013-a | IMG-885eba7aec24, IMG-b3d3ac69437f | Missed the drop; all green prints at the bottom | "very quick bounce $1"; half sold 46.20, half cut at the day low | "because the capi , and the strong bounce, i think it can bounce higher so that i hold half let it stop ... but just part of the game": decision judged sound |
| 2025-04-02 | QSG | TRD-20250402-QSG-01; EV-R-20250403-005-a, EV-R-20250403-001-a | none | Capitulation bounce, waited for the real break of 5; spread looked small | "i got 5.36 huge size and stop out" | "that 5 breakout is my big loss"; "Classic over trading day" |
| 2025-07-17 | NAK | TRD-20250717-NAK-01; EV-R-20250718-014-a, EV-R-20250718-016-a, EV-R-20250718-024-a, EV-R-20250718-026-a | IMG-bd927bbd5595, IMG-d113d04f38ab | Daily area near 1.4 looked like a potential turn | 2,400 shares at 1.45; flash to 1.25; "一下輸400幾" (lost 400-odd at once); the real x2 bar came later | Tried it "好stupid" (very stupidly) and sat hoping; wait for vol x2 next time |
| 2025-10-09 | GPUS | TRD-20251009-GPUS-02; EV-R-20251010-017-a, EV-R-20251010-020-a, EV-R-20251010-025-a | IMG-901703d6c333 | First big drop bar through 0.55 with volume about 2.5x | Next bar volume doubled again, flush to about 0.456; about 1k lost in a second | "呢個就係lacne 既right side of the V concept" (this is Lance's right side of the V concept) |
| 2025-10-21 | UAMY | TRD-20251021-UAMY-01; EV-R-20251022-002-a, EV-R-20251022-005-a | IMG-278496c134f4, IMG-974bc90047ea | Over-extended into daily support (15-minute support 11-11.30); long bias | Loss | "I lost in this one, but worth study"; "over extended 唔等於Capitulation" |

## 22. Similar-looking counterexamples
| Case | Looked like | Separating feature | Evidence |
|---|---|---|---|
| UAMY 2025-10-21, FMC 2025-10-30 | Waterfall into support | No price x2 or volume x2 (see the parent entry) | EV-R-20251022-005-a, EV-R-20251031-006-a |
| CODX 2025-10-28 (hypothetical) | Flush to about 0.70 that "looks like" a capitulation bounce | A registered direct offering: read the news first | EV-R-20251029-020-a, EV-R-20251029-038-a |
| ACHR 2025-02-28 | Labelled "capi bounce" | He shorted the bounce in a bad-news stock and lost; a bounce short, not a capitulation long | EV-R-20250301-012-a |
| NIO 2024-09-12 | Bounce to the EMA/VWAP | "no capitulation": a three-push down-move | EV-R-20240913-004-a |
| UPS 2025-01-30 after the turn | Low at a level | Tiny bars under EMA/VWAP form a bouncy ball that can keep dropping | EV-R-20250131-034-a |
| BYND 2025-09-29 | "dip buy" | A pullback to the 2-minute bar low at the MA after a push to 1.6: a with-trend pullback, see SET-PULLBACK-LONG | EV-R-20250930-012-a |
| CE 2025-02-19 | Capi into the opening and premarket low | Expect one bounce "before it really drop"; not a reversal of the trend | EV-R-20250220-002-a |

## 23. Missed opportunities
| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-12-17 | TNYA | TRD-20241217-TNYA-01; EV-R-20241218-004-a, EV-R-20241218-012-a, EV-R-20241218-018-a | IMG-1225513ceeb9, IMG-7bfe98ded154 | Missed; fall from about 3.4 premarket to 1.00 (about 71%; about 50% from the 09:30 area near 2.0); bid crushed, price held 0.99 on green prints | Bounce | "this is A+ long"; best play of the day |
| 2025-01-08 | ARBE | TRD-20250108-ARBE-01; EV-R-20250109-029-a | IMG-0d66132d1024 | Already broken down and over-extended when he looked | Bounce to about 3.52 on the chart | "i wait for the capi long" |
| 2025-02-26 | FLYW | TRD-20250226-FLYW-01; EV-R-20250227-019-a | IMG-97bdd3c4a48f | Gap down about 37%, open flush to about 9.0 on heavy volume | Rebound to about 10.5 | "I playback, i love flyw capitulation long ... but i missed ... never mind" |
| 2025-06-20 | NCNA | TRD-20250620-NCNA-01; EV-R-20250621-013-a | IMG-ba3ea948e496 | Capitulation in a 0.07 stock | Not stated | "my capi trade idea didn't filter 0.07 stock" |
| 2025-07-09 | BTCS | TRD-20250709-BTCS-01; EV-R-20250710-037-a, EV-R-20250710-038-a | IMG-82d697fd7339 | Open-drive sell-off from about 5.3 to 4.0; largest volume at the low, about x2; 20 EMA almost 10% away | Bounce | "BTCS also missed this one price and vol capi" |
| 2025-07-17 | NAK | TRD-20250717-NAK-02; EV-R-20250718-026-a, EV-R-20250718-028-a | IMG-d113d04f38ab | The real x2 bar: about 1.43 to 1.10 on about 7.8M shares | Bounce | "如果只打最best capitulation, 可以等到vol x2 之後先嘗試出手" (if I only play the best capitulations, I can wait for vol x2 before trying) |
| 2025-09-17 | QBTS | TRD-20250917-QBTS-01; EV-R-20250918-004-a, EV-R-20250918-008-a | IMG-acee29a078c2, IMG-d7acf740f2dd | His labels, posted the day after: daily capitulation plus an intraday one | The daily bar closed about 9.5% up (chart record) | "they only risk little and reward huge"; "I didn't take this, just as a notes" |
| 2025-10-14 | BURU | TRD-20251014-BURU-02; EV-R-20251015-009-a, EV-R-20251015-014-a | IMG-8fef271d0dd9, IMG-b6f3f387de71 | After the 0.43 breakdown, a flush to about 0.38 on a 9.4M-share bar (chart record) | Reversal bar back to about 0.41 at about 09:38 (chart record) | "wtf missed the bottom" |
| 2025-10-14 | ELBM | TRD-20251014-ELBM-01; EV-R-20251015-022-a, EV-R-20251015-026-a | IMG-9a53276ed5e5 | Strong daily; intraday capi down from about 6.2 to 4.21; a big bid at the low | V-bounce; his simulator replay made "over 20k" ("sim is just sim") | "this is also I like pattern" |

## 24. Exceptions and discretionary variations
- **Dip buy as a variation:** CAN and OPEN (2025-07-15) were dips into day-1 support in a super-strong stock, a with-trend context, yet he calls them "capitulation trade 既一種變化 ... 買入點打法差唔多, 不過緊加微觀" (a variation of the capitulation trade ... about the same entry approach, but more micro). The shared part is the entry (speed into support, buy the turn); the context differs. This matches taxonomy CON-003, ‘EXPLAINED in part’. [EXPLICIT · MEDIUM] EV-R-20250716-029-a, EV-R-20250716-015-a, EV-R-20250716-032-a
- **Failed opening-drive capitulation on a daily over-extended stock** (PONY rule, ALTS, KDP), a bridge to [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md). [EXPLICIT · MEDIUM] EV-R-20250605-026-a, EV-R-20250905-014-a, EV-R-20250828-008-a
- **Index version:** SPY flushes bounce more reliably than single stocks. [EXPLICIT · MEDIUM] EV-R-20250221-009-a
- **Over-extension-only bottoms** (RGTI, QBTS, QUBT, 2024-12-19) worked "just by luck" in his own words: not a template. [EXPLICIT · MEDIUM] EV-R-20241220-030-a
- **A level-break entry** after the flush (SERV, QBTS) instead of the turn bar. [EXPLICIT · MEDIUM] EV-R-20250218-018-a, EV-R-20241212-009-a

## 25. Evolution over time
- First and last in the archive: CLF (2024-11-05, "this CLF 係最on9", the most idiotic one) to FMC (rejected, 2025-10-30); child-digest Oliver items by month: 2024-11 1, 2024-12 9, 2025-01 5, 2025-02 8, 2025-03 1, 2025-04 4, 2025-05 1, 2025-06 1, 2025-07 8, 2025-09 4, 2025-10 10. The parent's monthly long-trade counts peak in 2025-07 (9), 2025-09 (7) and 2025-10 (13). [EXPLICIT · HIGH] EV-R-20241106-031-a, EV-R-20251031-004-a
- December 2024 to February 2025: tape-based bottoms and level breaks (TNYA, EDU, UPS, SOUN, SERV, HIMS, ABR). 2025-04-01: the CORT study fixes the failed-break trigger and the EMA/VWAP targets. 2025-07: volume x2 becomes the signal, the ANNX/NFE common points, and the dip-buy variation. 2025-09 to 2025-10: a stated long-only bias after vol x2, the "capi era", and losses that sharpen the right-side-of-the-V rule (GPUS, UAMY). New principles, plus a regime effect from the 2025 long-biased market. [INFERRED · MEDIUM] EV-R-20250402-018-a, EV-R-20250715-016-a, EV-R-20250711-033-a, EV-R-20251030-008-a, EV-R-20251010-045-a

## 26. Supporting evidence references
- EV-R-20250402-018-a: failed break of the 2-minute prior bar low, then buy the turn.
- EV-R-20250402-014-a: targets: 10 EMA, then 20 EMA and VWAP.
- EV-R-20250711-033-a: bull market, daily support, far from EMA with vol capi, strong fast bounce.
- EV-R-20250715-016-a: 2x volume as the entry signal.
- EV-R-20250108-016-a: daily support makes the bounce more attractive.
- EV-R-20250131-026-a: speed of the drop.
- EV-R-20251015-022-a: strong daily plus intraday capitulation down.
- EV-R-20250122-006-a: green prints at the bottom.
- EV-R-20250221-012-a: long the bottom with a day-low stop.
- EV-R-20251030-008-a: after vol x2, long bias only.
- EV-R-20251010-025-a: GPUS lesson, right side of the V.
- EV-R-20250718-026-a: the real capitulation volume comes later.
- EV-R-20250716-029-a: dip buy as a variation.
- EV-R-20250212-011-a: no daily support, low EV.

## 27. Confidence and limitations
- Definition and conditions: HIGH. Several separate dates (2025-01-07, 2025-01-30, 2025-04-01, 2025-07-10, 2025-07-14, 2025-10-13), with 19 of 52 child-digest items describing decisions during execution, though most were posted in after-session reviews; the in-session plan of 2025-09-24 (EV-S-20250924-011-a) is the clearest item posted live.
- Entries: MEDIUM. Several trigger variants coexist (exact low on tape, failed 2-minute break, level break, prior-bar-high break); which one he used is stated for perhaps a dozen trades.
- Exits: HIGH for the target lines; MEDIUM for holding rules.
- Examples: MEDIUM. 19 of 60 classified trades have a documented result (14 win, 4 loss, 1 mixed); amounts are mostly unstated and self-reported; the share of wins says nothing reliable about the edge.
- Classification of trades into this child is the researcher's (INFERRED); one "dip buy" pullback was excluded and FLNC's direction is inferred.

<!-- later-evidence:start setup -->
## 28. Later evidence (December 2025 to June 2026)

Sections 1 to 27 rest on evidence up to 30 November 2025. This section adds what came after the framework was frozen. Some stock-days below are replay cases, so do the [blind replays](../../04_Manual_Mastery/Replay_Exercises/README.md) first.

**The conditions of section 9, compared with the later months** (full table: [Holdout_Rule_Check.md](../../06_Validation/Holdout_Rule_Check.md)):

| No. | Condition, first words | Later | What was seen | Evidence |
|---|---|---|---|---|
| 1 | As in the parent entry (real price capitulation; volume x2 for full size; known news that does … | held and extended, on three or more dates | Price and volume capitulation then a turn or reclaim appear on RERE, ORBS and DVLT. IBRX was bought on news-driven selling; he wrote that news makes capitulation hard. New: The news condition does not hold as a gate (IBRX), and a no-bounce fall can be scalped without a capitulation (JOBY). | EV-R-20260312-004-a, EV-R-20260414-002-a, EV-R-20260311-009-a, EV-R-20260325-015-a, EV-S-20260130-007-a |
| 2 | A floor beneath: daily support is a ‘common point’ of the good cases and its absence makes the … | held, on three or more dates | Daily support is named under IBM (221-223.5), DCH, DVLT (23 December) and the first IBRX try. Cases without it (RERE, LITE) fit the grade reading. No statement about downtrends with fresh bad news. | EV-R-20260424-008-a, EV-R-20260214-012-a, EV-R-20251224-007-a |
| 3 | Do not buy before the turn shows: the breakdown 2 min prior bar low, can't push lower alert … | held and extended, on three or more dates | He usually waits for the turn (GPUS, RERE, IBM). DVLT (12 January) and IBRX (24 March) were bought early, as the rule's own default-not-gate wording allows; on IBRX two 400-share starters had no stop until the doubled-volume bar. New: Buying before the turn is tied to a small starter size that can sit through a further 1-2 dollars; the day-low stop comes only after the doubled-volume bar. | EV-R-20260106-002-a, EV-R-20260312-009-a, EV-R-20260424-010-a |

**Later rules that bear on it:** KR-1301 A fast leg into a held level favours the bounce ([Support_After_a_Fall.md](../Support_After_a_Fall.md)); KR-1304 He prefers a turn sign, yet often buys into the fall ([Support_After_a_Fall.md](../Support_After_a_Fall.md)); KR-1305 Volume climax: strongest buy sign, most needed without a level ([Support_After_a_Fall.md](../Support_After_a_Fall.md)); KR-1324 Halts: the bounce after the third down-halt, and little held into the next ([Later_Evidence.md](../Later_Evidence.md)); KR-1325 Measured move: an area where the fall may end ([Later_Evidence.md](../Later_Evidence.md)); KR-1326 Capitulation in stages, with an easy and a hard mode ([Later_Evidence.md](../Later_Evidence.md)); KR-1327 Stop width follows the reward still open ([Later_Evidence.md](../Later_Evidence.md)).

**Later trades with a label of this setup:** 2 (unclear 1, hypothetical 1). Results are what he posted, not a sample of all his trades.

| Date | Stock | Side | Status | Result | Trade | Charts |
|---|---|---|---|---|---|---|
| 2026-03-20 | DVLT | long | unclear | – | TRD-20260320-DVLT-04 | IMG-dcd16ad95a42 |
| 2026-04-20 | SIDU | long | hypothetical | – | TRD-20260420-SIDU-02 | IMG-512635b2931b |
<!-- later-evidence:end setup -->

## Contradictions

### CON-208 · Buy the exact bottom versus wait for the right side of the V
- **Position A:** exact-low entries: CLF "I long exaxtly this bar bottom" (2024-11-05); SOUN "I long exactly the bottom 10.42" (2025-02-14); HIMS "I long the bottom and set day low stop" (2025-02-20); PLRX "down to 2.80 area I long 10k" (2025-02-10); ATYR "I long huge size at bottom" (2025-09-15); ABSI ‘long the exactly bottom’ (TRD-20250725-ABSI-02). EV-R-20241106-031-a, EV-R-20250218-028-a, EV-R-20250221-012-a, EV-R-20250211-009-a, EV-R-20250916-008-a
- **Position B:** "even want to take capi, still have to wait for the V turn" (2024-11-12); "buy the turn" after a failed 2-minute break (2025-04-01); after the GPUS loss, "right side of the V" (2025-10-09); FMC "No reason to play long until it make right side of V" (2025-10-30). EV-R-20241113-012-a, EV-R-20250402-018-a, EV-R-20251010-025-a, EV-R-20251031-006-a
- **Possible explanation:** exact-low entries come with tape evidence at the low (a holding bid, green prints) and a day-low stop a few cents away, in liquid names; the right-side rule is the default without that tape read and is stressed for low-float sub-$1 names. Documented results of exact-low entries are mixed: HIMS won; CLF he called "最on9"; IOVA "both didn't hold well"; NFE "just didn't go"; SOUN, PLRX, ATYR and ABSI have no separate result.
- **Status:** OPEN (context-dependent; no stated rule for when the tape justifies the low)
- **Later evidence:** still open. Both orders appear again. On IBRX two small lots came before the bottom volume bar and more after the turn; the small first size is the one reason he gives. DVLT and PSTG were bought at the low, ORBS after the reclaim. EV-R-20260325-031-a, EV-R-20260325-032-a, EV-R-20260311-009-a, EV-R-20251224-004-a

## Open questions and evidence gaps
- When does the tape justify buying the exact low rather than the turn bar (CON-208)?
- Whether a news gap with daily support (HUMA) is a regular exception to "no news" (parent CON-204).
- The SSR variant ("SSR Capi Bounce", DELL 2024-11-27): rules UNKNOWN.
- INDO 2025-06-16 "failed and eat near 4.13": best read as a small profit taken after the 4.30 target failed, because "eat" means taking profit in his other posts (ESC-TB-R-2025-06-a-01, MEDIUM). He states no result, so the record keeps it as unknown.

## Related documents
- Parent: [SET-CAPITULATION](SET-CAPITULATION.md); sibling: [SET-CAPITULATION-SHORT](SET-CAPITULATION-SHORT.md).
- Neighbours: [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md), [SET-ANTI](SET-ANTI.md), [SET-BOUNCE-SHORT](SET-BOUNCE-SHORT.md).
- [Risk_Management.md](../Risk_Management.md) (KR-0609, KR-0628), [Stock_Selection.md](../Stock_Selection.md) (KR-0217), [Market_Context.md](../Market_Context.md), [Setup_Taxonomy.md](../Setup_Taxonomy.md) (CON-003).
- Working notes: [P5-ENC-A notes](../../08_Intermediate/Synthesis/P5-ENC-A/notes.md).
