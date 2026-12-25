---
title: Capitulation short (upside capitulation, short the top or the turn)
type: setup
setup_id: SET-CAPITULATION-SHORT
direction: short
family: reversal
task_id: P5-ENC-A
generated_by: methodology-researcher
status: draft
version: 0.2
phase: 5
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
confidence: MEDIUM
tags: [oliver-research, setup]
---
# Capitulation short (upside capitulation, short the top or the turn) (SET-CAPITULATION-SHORT)

The short side of [SET-CAPITULATION](SET-CAPITULATION.md): a stock that has run hard, often daily over-extended into daily resistance, makes a final burst with bigger bars and heavier volume, and Oliver shorts either the top, when the tape shows a seller, or the first turn, on the break of a 1-minute bar low, targeting the EMA or VWAP. The thesis is that the last buyers are used up. Documented use is densest from September 2024 to January 2025. His own record is mixed: the shorts that lost were placed before the exhaustion ("front side"), and by October 2025 he said he could not short the top and pointed to later entries ([SET-ANTI](SET-ANTI.md), [SET-BOUNCE-SHORT](SET-BOUNCE-SHORT.md)). Everything not stated here is as in the parent entry.

| Field | Value |
|---|---|
| Direction | short |
| Family | reversal |
| Parent / children | parent [SET-CAPITULATION](SET-CAPITULATION.md); no children |
| Period seen | child digest: evidence trading dates 2024-08-29 to 2025-10-20 (18 dates); classified trades 2024-08-29 to 2025-09-23; case list adds NVAX 2024-05-13 "Capitulation to last day pre market high" (EV-S-20241214-002-b) |
| Oliver evidence / all evidence | child digest 28 / 28 (retrospective 14, during execution 9, pre-decision 4, post-outcome 1); most short-side statements carry the bare "capitulation" label and sit in the parent digest |
| Trades by status | child digest 15: taken 11, unclear 3, hypothetical 1. Researcher-classified upside-capitulation shorts across the family (bounce and breakdown shorts after a downside flush, ANTI shorts and a student idea removed; list in `07_Scripts/doc_counts.py`): 39: taken 27, unclear 7, missed 3, hypothetical 1, rejected 1 |
| Trades with a documented result | child digest 5 of 15 (win 4, loss 1); classified set 11 of 39 (win 8, loss 3). One more front-side loss, TRD-20240930-TAL-01, carries no capitulation label |
| Chart records | 39 (child digest) |
| Overall confidence | MEDIUM: definition and trigger HIGH; timing contested (CON-206); few documented results |

## 1. Setup name
- Capitulation short, `SET-CAPITULATION-SHORT`. Oliver's labels: "capitulation Short" (PAGS), "capi short" (GEO, KULR), "short the top" (IREN, HOND), "keep shorting the top" (RXRX, ABSI), "short the turn" (QUBT, RGTI), "top capi short", "capi upmove short" (RR), "short this capi" (MLGO). [EXPLICIT · HIGH] EV-R-20240906-001-a, EV-R-20241227-006-a, EV-R-20240830-007-a, EV-R-20250123-014-a, EV-R-20250220-006-a, EV-R-20251021-016-a, EV-R-20250116-026-a, EV-R-20250619-007-a

## 2. Alternative terminology
- As in the parent entry, plus "capitulation upside" for the move (TLRY) and "Capitulation to pre market high" / "capi to resistance level" for a capitulation into a drawn level. [EXPLICIT · MEDIUM] EV-R-20250730-004-a, EV-R-20241115-015-a, EV-R-20250111-003-a
- "Fast upmove short" (SERV): a near-relative he describes as "some how 少少似capitulation" (somehow a bit like capitulation) although it rose only two bars. [EXPLICIT · HIGH] EV-R-20250116-002-a
- In the case list: "Capitulation to last day pre market high" (NVAX, 2024-05-13). [EXPLICIT · MEDIUM] EV-S-20241214-002-b

## 3. Underlying trading thesis
- As in the parent entry (exhaustion, reversion to the EMAs), applied to buyers.
- The more it runs without a pullback, the better the short: "A+ capitulation should be running higher, more vol, move more"; "the EV become better and better when it can't pullback and keep going up". [EXPLICIT · HIGH] EV-R-20250123-017-a, EV-R-20250307-021-a
- Weak stocks that spike intraday are preferred candidates: "I like weak stock, and intraday capi upmove" (RR). [EXPLICIT · HIGH] EV-R-20250116-023-a
- After a daily capitulation and a pullback, a fresh intraday capitulation back near the day high "好多時都好好short" (is very often a very good short). [EXPLICIT · HIGH] EV-R-20250101-009-a

## 4. Suitable market environment
- As in the parent entry. Short-side use concentrated in September 2024 to January 2025; in November 2024 the election and hot money made "capi 個頂好撚難捉" (the capi top damn hard to catch). [CONTEXT_DEPENDENT · MEDIUM] EV-R-20241113-033-a, EV-R-20241113-036-a
- Peer context: TAL and TME stayed at the top while other Chinese stocks had already topped and dropped; he shorted them as capitulations (small size for TAL). [EXPLICIT · MEDIUM] EV-R-20240927-001-a, EV-R-20240927-011-a
- In the 2025 long-biased regime ("the long, capi opp market", "capi era") short-side cases became rare (section 25). [INFERRED · MEDIUM] EV-R-20250710-048-a, EV-R-20251015-018-a

## 5. Stock selection requirements
- As in the parent entry. Upside scanners: "Capitulation Upside" (5-day rise of at least 10%, float at least 1M) and the "Capitulation Mid cap" alert, which surfaced HOND at 09:33 and 09:37. [OBSERVED · HIGH] EV-S-20241231-001-c, EV-S-20250923-007-a
- Daily capitulation stocks: KULR, "daily capi" after a vertical daily run, was "最易" (the easiest) play of the day; QSI after a daily capitulation and pullback. [EXPLICIT · MEDIUM] EV-R-20241227-006-a, EV-R-20250101-009-a
- News skipped or punished on the short side: MCRB not shorted because of news; GEO shorted on an election-news day 1 and lost. [EXPLICIT · MEDIUM] EV-R-20240909-013-b, EV-R-20241107-015-a
- Low volume or a wide spread allow only small size (WRD). [EXPLICIT · MEDIUM] EV-R-20250410-010-a

## 6. Higher-timeframe context
- Daily resistance at the top: ‘daily capitulate into daily resistance area’ (the first of the four must-have points, ESPR); RGTI "over extended spike to daily resistance"; WRD "capi to daily day 1 high"; WULF at daily resistance. [EXPLICIT · HIGH] EV-R-20250725-005-a, EV-R-20250307-026-a, EV-R-20250410-007-a, EV-R-20241022-020-a
- The one short plan recorded as made before the decision (described in the next-day review) is daily-led: FUBO "daily 決定了Short every possible setup" (the daily decided it: short every possible setup), including "short either capi to resistance level or" the opening-range support breakdown, on a daily back side. This bridges to [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md). [EXPLICIT · HIGH] EV-R-20250111-003-a, EV-R-20250111-005-a
- A pattern he likes, shown as a sketch: "when something capi upside ... and pullback huge". [EXPLICIT · HIGH] EV-R-20250107-002-a

## 7. Intraday structure
- As in the parent entry. Typical short cases are open spikes (KULR, QSI, HOND, IREN's opening drive) or a gap that keeps going: "case 2: gap up and capi more and then short the turn". [EXPLICIT · MEDIUM] EV-R-20251005-047-a, EV-S-20250923-006-a; IMG-cd58cfa1a16b, IMG-eddd056ad029
- Later-session spikes also qualify (QUBT and RGTI after the 11:00 spike; ESPR at about 13:30). [EXPLICIT · MEDIUM] EV-R-20250220-006-a, EV-R-20250725-001-a
- On over-extended stocks he names three spots in order: the top capitulation short, then the opening-drive long after a fast 2-3 day drop, then the bounce short on the back side. [EXPLICIT · MEDIUM] EV-R-20251021-016-a

## 8. Visual recognition characteristics
- KULR (viewed): a vertical 2-minute run from about 3.5 to about 4.45 on the day's heaviest volume bars, a sell marker at the high of that first leg and buy markers just below within the same minutes; the stock later made new highs near 4.9. The "top" short was a quick scalp, not a call on the final top. [OBSERVED · MEDIUM] IMG-cd58cfa1a16b; EV-R-20241227-011-a
- QSI (viewed): the open spike to about 4.60 is a long upper wick on the heaviest bar; Oliver marks S at the wick top, ST at a bar high and T below. [OBSERVED · MEDIUM] IMG-eddd056ad029; EV-R-20250107-044-a, EV-R-20250107-047-a
- ESPR (viewed): accelerating green bars into a roughly 3.5M-share bar marked "2x"/"3x" with a long upper wick, then a drop he brackets as "20%". [OBSERVED · MEDIUM] IMG-0446382a69d9
- MLGO: "short this capi , see this vol bar x3". HOND (chart record): spike to about 16.45 at the open, then a fade through VWAP. [EXPLICIT · MEDIUM] EV-R-20250619-007-a; [OBSERVED · MEDIUM] IMG-575087a4e832

## 9. Mandatory conditions
- As in the parent entry, plus the following.
- **For an A-grade or full-size short of the top, the stock must actually have capitulated.** RXRX and ABSI were shorted on 2025-01-22 without enough capitulation (see ‘Grade, not gate’ below). "My lesson is that last day I keep shorting front side lost a lot ... because the stock did't capitulate"; TAL: shorting while it was rising (translated) lost big. [EXPLICIT · HIGH] EV-R-20241001-014-a, EV-R-20241001-024-a, EV-R-20241113-005-a, EV-R-20250123-015-a, EV-R-20250123-024-a
- **Above VWAP, no short without a real capitulation:** "as lance said, if above vwap, don't short it unless it really capitulate". [EXPLICIT · MEDIUM] EV-R-20250722-006-a
- **Grade, not gate:** "this also not my A setup ... because capitulation not enough"; he still scalped RXRX and ABSI for small amounts that day. Insufficient capitulation lowers size and grade rather than banning the trade. [EXPLICIT · HIGH] EV-R-20250123-015-a, EV-R-20250123-017-a, EV-R-20250123-024-a

## 10. Optional confirmation
- A seller visible at the top on the tape. [EXPLICIT · MEDIUM] EV-R-20241227-009-a, EV-R-20240909-013-b
- A daily level above (resistance, day-1 high, premarket high). [EXPLICIT · MEDIUM] EV-R-20250307-026-a, EV-R-20250410-007-a, EV-R-20241115-015-a
- A weak daily chart under the intraday spike (RR). [EXPLICIT · HIGH] EV-R-20250116-023-a
- Peers already rolled over (TAL, TME). [EXPLICIT · MEDIUM] EV-R-20240927-011-a
- A volume bar of x3 at the spike (MLGO, ESPR). [EXPLICIT · MEDIUM] EV-R-20250619-007-a, EV-R-20250725-005-a

## 11. Entry triggers
- **Tape at the top:** "I short 4.43 area because 4.45 have seller" (KULR); "I short the seller come at top" (MCRB, not taken because of news). [EXPLICIT · HIGH] EV-R-20241227-009-a, EV-R-20240909-013-b
- **1-minute bar low break, for those who cannot read the tape:** "if something capi, breakdown 1 min bar low always is my entry"; CPRI's second, successful attempt was "another 1min bar break around 20.8x". IONQ's winning short came at "the real turn". [EXPLICIT · HIGH] EV-R-20241114-048-a, EV-R-20241114-036-a, EV-R-20241115-006-a, EV-R-20241113-005-a
- **At the spike extreme:** QSI "at this moment 4.60 area, this is more over extended, more capi than in area 4.30 ... I shorted 4.60, 4.55 area"; HOND "short the top" at about 16.41. [EXPLICIT · HIGH] EV-R-20250107-044-a, EV-S-20250923-006-a
- **Under a drawn level:** NU "Capitulation to pre market high 14.60, I short so near 14.58/14.59, stop 14.61". [EXPLICIT · MEDIUM] EV-R-20241115-015-a
- **"Short the turn"** after a vertical spike (QUBT/RGTI, small size; gap case 2). [EXPLICIT · MEDIUM] EV-R-20250220-006-a, EV-R-20251005-047-a

## 12. Entry timing
- Contested between the top and the turn; see CON-206. The documented working rule: at the top only on visible exhaustion (tape seller, x3 volume, wick at a level) and with a quick exit; otherwise the 1-minute bar-low break after the turn; never on the front side while the stock is still steadily rising. [CONTEXT_DEPENDENT · MEDIUM] EV-R-20241227-009-a, EV-R-20241114-036-a, EV-R-20241001-014-a
- By January 2025 he noted "so many time i only try to short the top ... and i missed this drop" and introduced ANTI, which waits for the first lower high; in October 2025: "就好似我咁miss 左, 唔識short 個頂" (like me, missed it, I cannot short the top). [EXPLICIT · HIGH] EV-R-20250122-019-a, EV-R-20251021-016-a

## 13. Invalidation conditions
- A new high above the spike: "First I try 20.40 area short ... and stop out at top" (CPRI). [EXPLICIT · MEDIUM] EV-R-20241115-004-a
- The drop is not smooth: LAC "個頂捉完, 跌得唔順, 我都係好快食左" (after catching the top it did not fall smoothly, so I took profit quickly). [EXPLICIT · MEDIUM] EV-R-20241030-020-a
- The 1-minute bar high is the bar-break version's stop and invalidation. [EXPLICIT · HIGH] EV-R-20241114-036-a

## 14. Stop placement
- 1-minute bar high (bar-break entry); QSI "ST= true stop for position(bar high)"; NU 14.61, one cent above the 14.60 premarket high; CPRI held 50% "by 2min bar high". [EXPLICIT · HIGH] EV-R-20241114-036-a, EV-R-20250107-047-a, EV-R-20241115-015-a, EV-R-20241115-009-a

## 15. Risk considerations
- As in the parent entry, plus: shorting a strong runner before exhaustion is where the large short-side losses came from (TAL, GEO, the November 2024 capi losses). [EXPLICIT · MEDIUM] EV-R-20241001-023-a, EV-R-20241107-015-a, EV-R-20241113-036-a
- Size is cut when the trade is "tough" (QUBT/RGTI "only small size"; TAL "short small size"; WRD "only can play small size"). [EXPLICIT · MEDIUM] EV-R-20250220-006-a, EV-R-20240927-001-a, EV-R-20250410-010-a
- See KR-0629 (fighting the trend at full size) in [Risk_Management.md](../Risk_Management.md).

## 16. Profit-taking logic
- EMA or VWAP targets: RR "Short and target ema"; MLGO "only target EMA bar 0.71 eat"; IONQ closed "near the ema 24.50"; HTZ caught "the little leg" to VWAP. [EXPLICIT · HIGH] EV-R-20250116-026-a, EV-R-20250619-008-a, EV-R-20241113-005-a, EV-R-20241114-044-a
- Quick covers are typical: KULR covered within about 39 seconds for "very quick 800 usd"; IREN covered in four steps (9.00, 8.80, 8.70, 8.65). [EXPLICIT · HIGH] EV-R-20241227-011-a, EV-R-20240830-007-a
- He criticises himself for not holding: CAPR "I short 18, but can't hold ... this is my main problem"; RGTI "short at the top , and out all at .60". See KR-0628 and CON-205 in the parent entry. [EXPLICIT · MEDIUM] EV-R-20241002-004-a, EV-R-20250307-018-a

## 17. Trade management
- Adds on structure: CPRI "hold and added when breakdown the higher low 20.53 area". [EXPLICIT · MEDIUM] EV-R-20241115-006-a
- Repeated small attempts on a non-A day: RXRX "I keep shorting the top", several small short-and-cover clusters. [EXPLICIT · HIGH] EV-R-20250123-014-a
- Earlier stops cut the hold on the real turn (IONQ). [EXPLICIT · MEDIUM] EV-R-20241113-005-a

## 18. Disqualifying conditions
- As in the parent entry, plus: a front-side stock that has not capitulated; price above VWAP without a real capitulation; news driving the move; crowding ("this open too crowded, very tough to have this capi"). [EXPLICIT · MEDIUM] EV-R-20241001-014-a, EV-R-20250722-006-a, EV-R-20240909-013-b, EV-R-20250722-014-a
- Not enough capitulation: WULF waited, then shorted small; PSKY rejected. Not absolute: RXRX and ABSI were traded on 2025-01-22. [EXPLICIT · HIGH] EV-R-20241022-020-a, EV-R-20250814-018-a

## 19. Common execution mistakes
- Shorting the front side while the stock is still rising (TAL, 2024-09-30). [EXPLICIT · MEDIUM] EV-R-20241001-024-a
- Full size against the trend on a news day ("capi 逆勢咁short 仲要full size 真係好on9", shorting a capi against the trend at full size is really idiotic; GEO). [EXPLICIT · MEDIUM] EV-R-20241107-015-a
- Trying only the top and missing the drop (RGTI, 2025-01-21). [EXPLICIT · HIGH] EV-R-20250122-019-a
- Not holding the winner (CAPR, RGTI). [EXPLICIT · MEDIUM] EV-R-20241002-004-a, EV-R-20250307-018-a

## 20. Successful historical examples
Upside-capitulation shorts with a documented win (8). All results are Oliver's own statements or chart and statement reads; amounts mostly unstated.

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-08-29 | IREN | TRD-20240829-IREN-02; EV-R-20240830-007-a | IMG-527ad2c65f24 | Top of an opening drive (label "short the top"); whether it was a capitulation is not stated | Covered at 9.00, 8.80, 8.70, 8.65 below a 9.10 entry | No grade given |
| 2024-09-05 | PAGS | TRD-20240905-PAGS-01; EV-R-20240906-001-a, EV-R-20240906-001-b | IMG-d16d3fc5b9c5 | "capitulate from price 9.30 to pre market Resistance 9.90 ! and the difference between EMA !" | Chart marks: sells near 9.88-9.91, buys about 0.2 lower | "not easy trade compared to bouncy ball But I really like to take the turn" |
| 2024-10-29 | LAC | TRD-20241029-LAC-01; EV-R-20241030-020-a | IMG-ea2b24df6bd6 | Near-vertical rise to about 5.10 | Fell unevenly; profit taken quickly | "跌得唔順, 我都係好快食左" (it did not fall smoothly, so I took profit quickly) |
| 2024-12-26 | KULR | TRD-20241226-KULR-01; EV-R-20241227-006-a, EV-R-20241227-009-a, EV-R-20241227-011-a | IMG-cd58cfa1a16b, IMG-ccc868c4bdc9 | Daily capi (vertical daily run); seller at 4.45 on the tape | Short 4.43 area, covered within about 39 seconds; the stock later made new highs | "最易係KULR capi short" (the easiest was KULR capi short); "very quick 800 usd save my day" |
| 2025-01-06 | QSI | TRD-20250106-QSI-01; EV-R-20250107-044-a, EV-R-20250107-047-a | IMG-eddd056ad029 | A daily-capitulation name after a pullback (QSI was his example of that pattern on 2024-12-31, EV-R-20250101-009-a); open spike to about 4.60 judged "more over extended, more capi than in area 4.30" | Faded to the T level; about 90% of the day's profit | Planned add at 4.27 failed when the bid held; he shorted the higher spike instead |
| 2025-04-09 | WRD | TRD-20250409-WRD-01; EV-R-20250410-007-a, EV-R-20250410-010-a | IMG-709a2444123f | "capi to daily day 1 high"; low volume, big spread | "lucky short and go down huge" | "only can play small size"; "nothing I think above is A trade" |
| 2025-06-04 | NIO | TRD-20250604-NIO-02; EV-R-20250605-010-a, EV-R-20250605-011-a | IMG-5c11a6c8201f | Exited his long "when capitulate in price and vol" at 3.90/3.89 | Short 3.89, took profit at 3.84 | No grade given |
| 2025-09-23 | HOND | TRD-20250923-HOND-01; EV-S-20250923-006-a, EV-S-20250923-007-a | IMG-575087a4e832, IMG-258d6411e60c | "Capitulation Mid cap" alert rows at 09:33 and 09:37; open spike to about 16.45 | Sold about 16.40-16.41; fade through VWAP; position statement crop shows a HOND figure of 510.01 (header cut off), recorded as a win | "short the top, didn't expect drop so much"; the day's winnings came from the capitulation call-outs |

## 21. Failed historical examples
| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-09-30 | TAL | TRD-20240930-TAL-01; EV-R-20241001-023-a, EV-R-20241001-024-a, EV-R-20241001-014-a | none cited | Stock still rising on the daily-capitulation theme (that it had not yet capitulated is his later diagnosis) | "最頂個圈圈係我lost big 既位置" (the top circle is where I lost big) | Lesson: shorted it like crazy while it was rising; wait for the turn, then the breakdown short is easy |
| 2024-11-06 | GEO | TRD-20241106-GEO-01; EV-R-20241107-013-a, EV-R-20241107-015-a | IMG-6573ac7bf267 | Spike on an election-news day 1 (‘against the trend’ is his later verdict) | Loss ("I killed my self") | "capi 逆勢咁short 仲要full size 真係好on9 ... 純粹輸on9" (shorting capi against the trend at full size is idiotic ... lost purely through stupidity) |
| 2024-11-12 | IONQ | TRD-20241112-IONQ-01; EV-R-20241113-005-a, EV-R-20241113-036-a | none | Gap-and-run straight up from about 22 at the open | Several capi shorts before the turn lost "600幾" (600-odd); the later turn short won (TRD-20241112-IONQ-02, day total positive) | "I lost so many before the real turn" |
| 2024-11-14 | CPRI | TRD-20241114-CPRI-01; EV-R-20241115-004-a | IMG-cdf2e2044148 | Long stair-step rally to about 20.5, far above VWAP | First short at 20.40 was stopped and price ran on to about 20.97; the second, on a 1-minute bar break, worked (TRD-20241114-CPRI-02) | No grade given; the sequence illustrates top versus turn |

## 22. Similar-looking counterexamples
| Case | Looked like | Separating feature | Evidence |
|---|---|---|---|
| SERV 2025-01-14 | Spike short | Only two bars up; "呢種pattern 係好易fail" (this pattern fails easily); named "Fast upmove short" | EV-R-20250116-002-a |
| PSKY 2025-08-13 (rejected) | Parabolic climb | No super-big green bars, no x2-x3 volume | EV-R-20250814-016-a, EV-R-20250814-018-a |
| WULF 2024-10-21 | Ramp into daily resistance | "唔夠capitulate" (not capitulating enough): he waited, then shorted small after SPY turned | EV-R-20241022-020-a |
| OPEN 2025-07-21 | A+ daily capi stock | "even at this point , OPEN still not capitulate"; crowded; the winning short came later as a bouncy-ball break | EV-R-20250722-007-a, EV-R-20250722-020-a |
| RXRX 2025-01-22 | Opening spike top | "capitulation not enough": traded small, not an A setup | EV-R-20250123-015-a |
| RGTI 2025-01-21 | Capitulation top | He missed the drop shorting the top; [SET-ANTI](SET-ANTI.md) shorts the first lower high instead | EV-R-20250122-019-a, EV-R-20250122-027-a |
| CPNG 2024-11-06, FL 2024-08-28, ACHR 2025-02-28 | "capitulation bounce" shorts | Short a bounce after a downside capitulation: [SET-BOUNCE-SHORT](SET-BOUNCE-SHORT.md) territory (ACHR lost) | EV-R-20241107-004-a, EV-R-20240829-005-a, EV-R-20250301-012-a |
| RZLV 2025-09-11 | Daily capitulation short | Short of a failed opening drive under a daily capitulation: [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md) | EV-R-20250912-020-a |

## 23. Missed opportunities
| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-09-04 | SERV | TRD-20240904-SERV-01; EV-R-20240905-001-b | IMG-99b686e4fa0a | Spike to about 8.97 | Drop to about 8.07 | "SERV Capitulataion for me is Free money" (hindsight) |
| 2024-09-06 | MCRB | TRD-20240906-MCRB-01; EV-R-20240909-011-a, EV-R-20240909-013-b | IMG-b30e9c8e17c5 | Vertical blow-off to about 1.32; seller at the top; news present | Full round trip in about 15 minutes | "Missed Best opp"; skipped because "I scared to trade capitulation with news" |
| 2024-12-04 | MVST | TRD-20241204-MVST-01; EV-R-20241205-019-a, EV-R-20241205-022-a, EV-R-20241205-025-a | IMG-451132af4daa, IMG-e454aa15a765 | Daily run from 0.2 to 2; three-leg intraday run with a volume climax at the top | Turned at about 1.90 | "I mis think the EV.. i think this thing no way to turn back"; lesson: weigh daily and volume capitulation |
| 2025-01-21 | RGTI | TRD-20250121-RGTI-01 (later ANTI short); EV-R-20250122-019-a | IMG-5765deec44aa, IMG-3668f4cf7fb0 | Capitulation top | First drop from about 12.5 to 11.95 missed | "so many time i only try to short the top ... and i missed this drop" |
| 2025-10-20 | (over-extended group) | EV-R-20251021-016-a | IMG-55077d54cbd3 | Top capitulation on over-extended stocks | He missed the top | "就好似我咁miss 左, 唔識short 個頂" (like me, missed it, I cannot short the top) |

## 24. Exceptions and discretionary variations
- A capitulation into a drawn level (premarket high, premarket resistance) after a sell-off is also called a capitulation short (PAGS, NU); the boundary with bounce shorts is CON-207. [EXPLICIT · MEDIUM] EV-R-20240906-001-b, EV-R-20241115-015-a
- A flip: exiting a long on the upside capitulation, then shorting back (NIO). [EXPLICIT · MEDIUM] EV-R-20250605-010-a, EV-R-20250605-011-a
- An options version on a daily capitulation (BIDU short call). [EXPLICIT · MEDIUM] EV-S-20250923-014-a
- Scalping a sub-A capitulation for small money (RXRX, ABSI: ‘all these trades about 300-400’). [EXPLICIT · MEDIUM] EV-R-20250123-024-a, EV-R-20250123-021-a

## 25. Evolution over time
- First and last in the archive: IREN "short the top" (2024-08-29) to HOND (2025-09-23); the last statement is "唔識short 個頂" (2025-10-20). [EXPLICIT · HIGH] EV-R-20240830-007-a, EV-S-20250923-006-a, EV-R-20251021-016-a
- Child-digest Oliver items by month: 2024-08 1, 2024-09 1, 2024-11 2, 2024-12 7, 2025-01 9, 2025-02 1, 2025-06 2, 2025-07 1, 2025-09 2, 2025-10 2; the parent's monthly short-trade counts peak in 2024-09 (7), 2024-11 (11) and 2025-01 (9) (see the parent's section 25).
- Sequence of lessons: news (2024-09-16), front side (2024-09-30), right side of the V and the 1-minute bar-low trigger (2024-11-12/13), A+ definition (2025-01-22), ANTI as the alternative (2025-01-21), above-VWAP rule (2025-07-21), four-point checklist framed on the upside (2025-07-24). This reads as learning from losses, compounded by a regime shift towards longs in 2025. [INFERRED · MEDIUM] EV-R-20240918-005-a, EV-R-20241001-014-a, EV-R-20241114-048-a, EV-R-20250123-017-a, EV-R-20250722-006-a, EV-R-20250725-005-a

## 26. Supporting evidence references
- EV-R-20250123-017-a: A+ = running higher, more volume, bigger move.
- EV-R-20250123-015-a: "capitulation not enough" means not an A setup.
- EV-R-20241114-048-a / EV-R-20241114-036-a: 1-minute bar-low entry, 1-minute bar-high stop.
- EV-R-20241227-009-a: short where the tape shows a seller (KULR).
- EV-R-20250107-044-a / EV-R-20250107-047-a: QSI short at the more extreme spike; S/ST/T legend.
- EV-R-20241001-014-a / EV-R-20241001-024-a: front-side shorting lost; wait for the turn.
- EV-R-20250122-019-a: only shorting the top missed the drop, leading to ANTI.
- EV-R-20251021-016-a: three spots; ‘cannot short the top’.
- EV-R-20250101-009-a: daily capi, pullback, intraday capi near the day high.
- EV-R-20250722-006-a: above VWAP, no short unless real capitulation.
- EV-R-20250307-021-a: short EV rises the longer it cannot pull back.
- EV-R-20251005-047-a: gap case 2.
- EV-R-20241107-015-a: GEO, news and full size against the trend.

## 27. Confidence and limitations
- Definition: HIGH (parent definition plus the A+ statement, checked in the original messages).
- Conditions: MEDIUM. The front-side lesson and the above-VWAP rule rest on one or two dates each; the four-point checklist comes from one study post.
- Entries: MEDIUM. Two trigger families documented (tape top; 1-minute bar-low break) on separate dates, but the trigger actually used is recorded for few trades.
- Exits: MEDIUM. EMA/VWAP targets and quick covers are consistent; holding remains a stated weakness.
- Examples: LOW to MEDIUM. 11 of 39 classified trades have a documented result (8 win, 3 loss, plus one unlabelled front-side loss); KULR and IREN are scalps; selection of what he reviewed is unknown.
- Classification of trades into this child is the researcher's (INFERRED); the child digest itself captures only 15 trades.

<!-- later-evidence:start setup -->
## 28. Later evidence (December 2025 to June 2026)

Sections 1 to 27 rest on evidence up to 30 November 2025. This section adds what came after the framework was frozen. Some stock-days below are replay cases, so do the [blind replays](../../04_Manual_Mastery/Replay_Exercises/README.md) first.

**The conditions of section 9, compared with the later months** (full table: [Holdout_Rule_Check.md](../../06_Validation/Holdout_Rule_Check.md)):

| No. | Condition, first words | Later | What was seen | Evidence |
|---|---|---|---|---|
| 1 | As in the parent entry, plus the following. | held, on one date | Only the turn-wait part is visible: on WVE's "daily capitulation backside short" (11 December) he waits until the daily bar breaks the prior low. No intraday capitulation short appears in the holdout. | EV-R-20251212-002-a, EV-R-20251212-004-a |
| 2 | For an A-grade or full-size short of the top, the stock must actually have capitulated. RXRX … | not seen | No short of a top is documented. WVE (11 December), labelled "daily capitulation backside short", is a different trade: after a huge run he waits until the daily bar breaks the prior daily low, then shorts breakdowns. The IRBT "A+ short" (17 December) names over-extension, not capitulation. | – |
| 3 | Above VWAP, no short without a real capitulation: as lance said, if above vwap, don't short … | not seen | Nothing states or tests the above-VWAP ban on shorting without a capitulation. | – |
| 4 | Grade, not gate: "this also not my A setup ... because capitulation not enough"; he still … | not seen | No holdout case of an insufficient upside capitulation being graded down or scalped short. | – |

**Later rules that bear on it:** KR-1338 Back side: confirmed only when the prior daily bar low breaks ([Later_Evidence.md](../Later_Evidence.md)); KR-1341 Three-leg run into yesterday's high ([Later_Evidence.md](../Later_Evidence.md)).

**Later trades:** none carries a label of this setup.
<!-- later-evidence:end setup -->

## Contradictions

### CON-206 · Short the top versus wait for the turn (tests taxonomy CON-004)
- **Position A, short the top:** IREN "Second I short the top" (2024-08-29); KULR short at 4.43 under a 4.45 seller (2024-12-26); RXRX/ABSI "my method yesterday is just keep shorting the top" (2025-01-22); QSI shorted the 4.60 spike (2025-01-06); HOND "short the top" (2025-09-23); "第1 , 當然係一開始既top capi short the top" (first, of course, the top capi, short the top; 2025-10-20). EV-R-20240830-007-a, EV-R-20241227-009-a, EV-R-20250123-024-a, EV-R-20250107-044-a, EV-S-20250923-006-a, EV-R-20251021-016-a
- **Position B, wait for the turn:** "I keep shorting front side lost a lot ... I should wait for the trend turn" (2024-09-30); IONQ "I lost so many before the real turn" (2024-11-12); "even want to take capi, still have to wait for the V turn" (2024-11-12); "so many time i only try to short the top ... and i missed this drop" (2025-01-21), the reason for introducing ANTI; Lance's "if above vwap, don't short it unless it really capitulate" (2025-07-21). EV-R-20241001-014-a, EV-R-20241113-005-a, EV-R-20241113-012-a, EV-R-20250122-019-a, EV-R-20250722-006-a
- **Test against the evidence:** every documented short-side loss (TAL, GEO, IONQ-01, CPRI-01) was placed before visible exhaustion, on the front side, against news, or before the turn. Every documented "top" win came with a visible exhaustion sign at the moment of entry (seller on the tape at KULR, the wick on the heaviest bar at QSI, the alert-flagged opening spike at HOND) and a quick exit. The bar-break turn is given explicitly as the version for traders who cannot read the tape (2024-11-13).
- **Conclusion:** the two positions are compatible once "top" means the exhaustion extreme confirmed on the tape, not an anticipated top. Shorting before exhaustion is the error both positions condemn. A residual tension remains: Oliver himself kept missing the drop by trying the top (2025-01-21) and later said he cannot short the top (2025-10-20), so in his practice the top entry is a skill he does not consistently have, and later entries (ANTI, bounce short) took over.
- **Status:** EXPLAINED (context-dependent: tape skill and visible exhaustion)

### CON-207 · Capitulation short label on a fast bounce into resistance
- **Position A:** a capitulation short is an upside exhaustion after a run (KULR, QSI, HOND). EV-R-20241227-006-a, EV-R-20250107-044-a
- **Position B:** PAGS "capitulate from price 9.30 to pre market Resistance 9.90" and NU "Capitulation to pre market high 14.60" use the label for a fast up-move off a low into a drawn level, which the bounce-short setup also covers. EV-R-20240906-001-b, EV-R-20241115-015-a, EV-R-20240906-001-c
- **Possible explanation:** Oliver defines capitulation by bar behaviour and distance from the EMA ("and the difference between EMA !"), not by the prior trend, so a fast, stretched bounce into resistance qualifies by his own terms. [SET-BOUNCE-SHORT](SET-BOUNCE-SHORT.md) expects a stock that has already turned down and enters a lower high at resistance. Where the two overlap, the label decides; there is no documented rule.
- **Status:** OPEN (taxonomy boundary)
- **Later evidence:** no new evidence. No later case tests the capitulation label on a fast bounce into resistance.

## Open questions and evidence gaps
- Whether the intended ESPR short entry was at the peak or after the first drop: no entry mark on the chart (ESC-VB-R-2025-07-d-01; viewed IMG-0446382a69d9).
- How the TAL and TME shorts of 2024-09-26 ended: UNKNOWN.
- Minimum size of the run before an upside capitulation qualifies (percentage, legs): UNKNOWN beyond "running higher, more vol, move more".

## Related documents
- Parent: [SET-CAPITULATION](SET-CAPITULATION.md); sibling: [SET-CAPITULATION-LONG](SET-CAPITULATION-LONG.md).
- Neighbours: [SET-ANTI](SET-ANTI.md), [SET-BOUNCE-SHORT](SET-BOUNCE-SHORT.md), [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md).
- [Risk_Management.md](../Risk_Management.md) (KR-0628, KR-0629), [Market_Context.md](../Market_Context.md), [Stock_Selection.md](../Stock_Selection.md), [Setup_Taxonomy.md](../Setup_Taxonomy.md).
- Working notes: [P5-ENC-A notes](../../08_Intermediate/Synthesis/P5-ENC-A/notes.md).
