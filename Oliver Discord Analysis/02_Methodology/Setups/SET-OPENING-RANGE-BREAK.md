---
title: Opening range breakout / breakdown
type: setup
setup_id: SET-OPENING-RANGE-BREAK
direction: either
family: opening
task_id: P5-ENC-F
generated_by: methodology-researcher
status: final
version: 1.0
phase: 5
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
confidence: MEDIUM
tags: [oliver-research, setup]
---
# Opening range breakout / breakdown (SET-OPENING-RANGE-BREAK)

The opening-range break trades the break of the range a stock builds in its first minutes. That range is sometimes merged with the premarket range and once stretched to 30 minutes. The short side sells the break of the opening-range low in a weak or daily-capitulated stock (SNOW, TGT, BEKE, FUBO, OGN, NFE, BURU). The long side buys the break of the opening-range high in a strong stock (SMR, TSLA, PONY, UNCY, BURU on Day 2). Oliver himself folds the short side into "just short every intraday support breakdown", and once calls a planned opening-range break "more like bouncy ball". The opening range is also information: a range that will not fall when it should ("this opening range tell me fubo so strong!!!") reverses his bias.

| Field | Value |
|---|---|
| Direction | Either. Trades: 9 short, 5 long, 1 unclear (of 15) |
| Family | opening |
| Parent / children | None / none. Oliver folds the short side into [SET-BREAKDOWN-SHORT](SET-BREAKDOWN-SHORT.md) (section 22, CON-276) |
| Related | [SET-BREAKDOWN-SHORT](SET-BREAKDOWN-SHORT.md), [SET-BREAKOUT-LONG](SET-BREAKOUT-LONG.md), [SET-OPENING-DRIVE](SET-OPENING-DRIVE.md), [SET-OPENING-DRIVE-FAILED](SET-OPENING-DRIVE-FAILED.md), [SET-BOUNCY-BALL](SET-BOUNCY-BALL.md), [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md) |
| Period seen | 2024-08-22 to 2025-10-15 (19 trading dates, plus one undated deck item) |
| Oliver evidence / all evidence | 22 / 22 |
| When the evidence was posted | 0 during the session, 7 the same day after the close, 15 on later days |
| Trades by status | taken 6, unclear 7, missed 1, hypothetical 1 (15 in total) |
| Trades with a documented result | 4 of 15, all wins (SNOW, TSLA, OGN, UNCY); 11 unknown |
| Chart records | 27 (24 intraday, 1 daily, 1 multi-timeframe, 1 text screenshot) |
| Overall confidence | MEDIUM |

## 1. Setup name

- Opening-range breakdown (short) and opening-range breakout (long). The first use is "SNOW opening range breakdown Short 120" (2024-08-22), and SMR's "opening range Breakout can try" (2024-10-16) is the long form. [EXPLICIT · HIGH] EV-R-20240823-003-a, EV-R-20241017-012-a

## 2. Alternative terminology

- "breakdown opening range low", "Breakdown pre market / opening range low", "opening range support breakdown", "opening range low", "opening range high", ‘tight opening range breakout’, "30min opening range", "this is some kind of opening range for me". [EXPLICIT · HIGH] EV-R-20241003-006-a, EV-R-20241122-001-a, EV-R-20250111-003-a, EV-R-20250502-025-a, EV-R-20250312-023-a, EV-R-20251016-043-a, EV-R-20250917-007-a, EV-R-20250405-008-a
- Deck label: "2-Oct-2024 TIGR Daily Capitulation Opening range breakdown Short A+". [EXPLICIT · HIGH] EV-S-20241214-002-f
- "ORB" does not appear in Oliver's words (the alias comes from the taxonomy's patterns).

## 3. Underlying trading thesis

- The first minutes set the first intraday support and resistance. A break in the direction of the daily bias continues the move. Short side: "these are kind of opening range breakdown / but actullay just short every intraday support breakdown" (QBTS, RGTI). [EXPLICIT · MEDIUM] EV-R-20250320-007-a
- In the daily-capitulation playbook it is plan 2: "2 opening range , and breakdown range short". On FUBO's backside, "short either capi to resistance level or short opening range support breakdown". [EXPLICIT · HIGH] EV-R-20250515-005-a, EV-R-20250111-003-a
- Long side: "Strong daily , strong news -> good / Intraday find way to long / opening range Breakout can try" (SMR). [EXPLICIT · MEDIUM] EV-R-20241017-012-a
- The range's behaviour tests the bias: "all dropping, and fubo just breakdown prior daily bar low, and it can't drop anymore? / this tell me : if something should go down , but not going down -> strong". See KR-0122 in [Market_Context.md](../Market_Context.md). [EXPLICIT · HIGH] EV-R-20250109-011-a

## 4. Suitable market environment

- A signal ticker's opening range can arm the trade in related names: "this is some kind of opening range for me / im waiting to breakdown low (every low as support, e.g day low, pre market low ) / to signal me to really ready to hit chinese short" (FXI). "at that moment fxi panic, you can short whatever you want to short in chinese stock". [EXPLICIT · MEDIUM] EV-R-20250405-008-a, EV-R-20250405-019-a · Charts: IMG-79fdfda3e1d1
- The index's opening range as context: "當時個spy 已經break opening range high and run higher" (by then SPY had already broken its opening-range high and was running higher), which argued against shorting the AI names. [EXPLICIT · HIGH] EV-R-20250128-005-a (one date)
- Regime background: KR-0104 and KR-0110 in [Market_Context.md](../Market_Context.md).

## 5. Stock selection requirements

- Short side: a weak daily with nothing below.
  - NFE: "Weak daily, down trend, gap down below dailyl support, now no any support in the daily ... then you just need" to short every possible setup.
  - OGN gapped below daily support.
  - BURU 2025-10-14 broke recent support with "huge room".

  [EXPLICIT · MEDIUM] EV-R-20250909-009-a, EV-R-20250502-009-a, EV-R-20251015-006-a; see KR-0114 in [Market_Context.md](../Market_Context.md)
- Daily-capitulation or over-extended names (TIGR "A+", CTMX, QBTS, RGTI "learn from lance"). [EXPLICIT · MEDIUM] EV-S-20241214-002-f, EV-R-20250515-005-a, EV-R-20250320-004-a
- Long side: a strong daily with strong news (SMR); BURU on Day 2 of a big daily drop that "didn't run lower but form tight opening range". [EXPLICIT · MEDIUM] EV-R-20241017-012-a, EV-R-20251016-043-a
- Selection mechanics: KR-0221 and KR-0222 in [Stock_Selection.md](../Stock_Selection.md).

## 6. Higher-timeframe context

- The daily sets the side and the opening range supplies the level. FUBO, 2025-01-10: "FUBO daily 決定了Short every possible setup" (FUBO's daily decided it: short every possible setup). See KR-0110. [EXPLICIT · HIGH] EV-R-20250111-003-a
- **Later evidence:** he also plans both sides and takes the one that breaks, so the daily's side is a preference (section 28). EV-R-20260130-008-a, EV-R-20260310-010-a
- Short: daily capitulation or turn (TIGR, CTMX, FUBO backside); daily breakdown (NFE, OGN, BURU). [EXPLICIT · MEDIUM] EV-S-20241214-002-f, EV-R-20250515-005-a, EV-R-20250909-009-a
- Long: strong daily with news (SMR); daily over-extended turn, where "buy every breakout" (TSLA). [EXPLICIT · MEDIUM] EV-R-20241017-012-a, EV-R-20250312-019-a

## 7. Intraday structure

- Oliver never defines the opening range's length. What the cases show:
  - SNOW: a base at 120 after an opening spike, broken at about 09:46 (viewed).
  - TGT: a 126-131 range from premarket into the open, broken at about 09:36; the premarket and opening ranges merged.
  - BURU 2025-10-14: "breakdown 0.43 level =pre market support= opening range low".
  - BURU 2025-10-15: "that high 0.38 so flat at pre market and open".
  - FUBO 2025-01-08: a range of about 4.6-4.97.
  - ATYR: "form 30min opening range".

  [OBSERVED · MEDIUM] IMG-4c5db26629be, IMG-8e038f4dbadb, EV-R-20251015-006-a, EV-R-20251016-043-a, IMG-51ce659ecd45, EV-R-20250917-007-a
- UNKNOWN: a fixed duration (5, 15 or 30 minutes) is not stated (searched the digest and the open-related evidence).
- The opening-range edge can matter late in the day: DJT "finally end up breakout the range low" (the opening-flush low line) at about 14:30, "lance like to short this one". [EXPLICIT · MEDIUM] EV-R-20241016-039-a
- Timeframe: 2-minute (22 of 27 chart records). [OBSERVED · HIGH] charts digest count

## 8. Visual recognition characteristics

Viewed for this entry: SNOW (IMG-4c5db26629be), BURU 2025-10-15 (IMG-f3b5ba03e994), SMR (IMG-f1e95786874b); OGN (IMG-2a00fb8d3a25) is described in [SET-OPENING-DRIVE](SET-OPENING-DRIVE.md).

- **SNOW 2024-08-22 (2-minute).** Premarket drift at about 121-122.8. The open spikes to about 124 (wick), then drops to about 120.1-120.2, where small bars base for about ten minutes. A red bar breaks through the drawn 120 line (circled) at about 09:46 and runs to about 118.5. Volume is heavy at the open and again on the break bar. [OBSERVED · HIGH] IMG-4c5db26629be, EV-R-20240823-003-a
- **BURU 2025-10-15 (2-minute, DAS).** A premarket drift from about 0.44 to about 0.36, then at the open a tight range of about 0.375-0.385. A red stroke marks the opening-range high at about 0.385, with a "T" (take profit, per his legend in R-20250107-024) at about 0.40. The status line reads 10:34, later than the last drawn bar, so the image was captured after the decision. A follow-up chart shows the 0.40 target reached. [OBSERVED · HIGH] IMG-f3b5ba03e994, EV-R-20251016-043-a, EV-R-20251016-049-a
- **SMR 2024-10-16 (2-minute, full session).** A premarket run to about 15 on news, then a range of about 14.4-15.1 from 09:30 to about 09:56. The first of four unlabelled circles sits at about 10:00 on the first bar above that range. The others follow up-legs (about 10:06, 10:46) and the midday range (about 15:00). That the first circle is his "opening range Breakout" follows from its shape and from the order of his list, not from a label (ESC-VB-R-2024-10-b-01, resolved). [INFERRED · MEDIUM] IMG-f1e95786874b, EV-R-20241017-012-a
- Common features: a short horizontal base right after the opening move, often at a level that is also a premarket level or round number (120, 126, 0.43, 10.0), broken by a large bar on rising volume. [INFERRED · MEDIUM]

## 9. Mandatory conditions

- An opening range with a clear edge, and a break of that edge. [EXPLICIT · HIGH] EV-R-20240823-003-a, EV-R-20250515-005-a, EV-R-20251016-043-a
- **No longer a condition, a preference since the later evidence (section 28).** A daily bias that the break agrees with. When the range contradicted the daily (FUBO 2025-01-08), he did not short. One documented trade does not follow the daily trend: BURU 2025-10-15, long after the daily "drop a lot" (section 24). [EXPLICIT · MEDIUM] EV-R-20250111-003-a, EV-R-20250109-011-a, EV-R-20251016-043-a

## 10. Optional confirmation

- The opening-range edge coincides with a premarket level: TGT "pre market / opening range low", OGN "opening range low, and pre market low", BURU "pre market support= opening range low". [EXPLICIT · MEDIUM] EV-R-20241122-001-a, EV-R-20250502-025-a, EV-R-20251015-006-a
- Volume rising on the breakout: "when breakout, then we saw the vol increase, we should sit and hold" (SMR). [EXPLICIT · MEDIUM] EV-R-20241017-019-a
- A signal ticker breaking its own low (FXI for Chinese names). [EXPLICIT · MEDIUM] EV-R-20250405-008-a

## 11. Entry triggers

- **Short:** the break of the opening-range low: SNOW "Short 120", TGT "126 short", NFE "opening range breakdown 1.68", BURU "breakdown 0.43", OGN. [EXPLICIT · HIGH] EV-R-20240823-003-a, EV-R-20241122-001-a, EV-R-20250909-003-a, EV-R-20251015-006-a, EV-R-20250502-025-a
- **Long:** the break of the opening-range high:
  - TSLA "just on9 long opening range high" (on9, slang for daft);
  - UNCY "i long the opening range breakout";
  - BURU "play the breakout and target 0.4";
  - PONY "pre market resistance breakout + opening range breakout" (7.62).

  [EXPLICIT · HIGH] EV-R-20250312-023-a, EV-R-20250611-007-a, EV-R-20251016-043-a, EV-R-20250429-013-a
- **Two-sided reading of a 30-minute range** (hindsight): ATYR, ‘if seller win 1.06, then short ... if buyer win 1.11 1.10, long’. [EXPLICIT · MEDIUM] EV-R-20250917-007-a

## 12. Entry timing

- From the first few bars up to about 30 minutes after the open:
  - TGT and OGN about 09:36;
  - SNOW about 09:46;
  - NFE: a third-party room alerted ‘trigger 1.68 stop 1.76 at 9:34’;
  - ATYR: after a 30-minute range.

  [OBSERVED · MEDIUM] IMG-8e038f4dbadb, IMG-2a00fb8d3a25, IMG-4c5db26629be, EV-R-20250909-016-a, EV-R-20250917-007-a
- The first-part-of-session window: KR-0123 in [Market_Context.md](../Market_Context.md).

## 13. Invalidation conditions

- An opening range that refuses to move in the daily's direction cancels the plan. FUBO 2025-01-08: no short; instead "i still need to wait $5 key level for signal ... if really stand above $5 ... this is daily false breakdown". [EXPLICIT · MEDIUM] EV-R-20250109-011-a, EV-R-20250109-014-a · Charts: IMG-51ce659ecd45
- UNKNOWN: no reclaim rule after the break (for example, out if price returns inside the range) is stated (searched the digest's 22 items and 15 trades).

## 14. Stop placement

- UNKNOWN for Oliver's own initial stop: none of the 15 trades records one.
- The only stop figure is a third-party room's alert for the same NFE short: ‘trigger 1.68 stop 1.76’. [EXPLICIT · LOW] EV-R-20250909-016-a
- After a long breakout, the stated hold rule is the 2-minute bar low ("just stop at 2min bar low, can sit whole trend", SMR). UNCY shows the trail he did not use: "2min bar low holding very well, until 0.7100". [EXPLICIT · MEDIUM] EV-R-20241017-019-a, EV-R-20250611-008-a

## 15. Risk considerations

- Test size when unsure: TSLA, "i just play very small size to test it", and still "1.5k im happy !". See KR-0603 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · HIGH] EV-R-20250312-023-a, EV-R-20250312-025-a
- Very short holds on the short side: SNOW, "this one short, may be 30 second , I earn around 600 usd", the only winner on a day when "all other trade I lost". [EXPLICIT · MEDIUM] EV-R-20240823-004-a, EV-R-20240823-005-a
- General sizing and loss limits: KR-0602, KR-0617 in [Risk_Management.md](../Risk_Management.md).

## 16. Profit-taking logic

- A fixed target at the next level: BURU, target 0.40, reached. [EXPLICIT · MEDIUM] EV-R-20251016-043-a, EV-R-20251016-049-a
- A quick exit on the first thrust: SNOW (about 30 seconds); UNCY "eat the same bar at the spike", which he regretted. [EXPLICIT · MEDIUM] EV-R-20240823-004-a, EV-R-20250611-007-a
- Hold while volume expands and the 2-minute bar low holds (SMR rule). [EXPLICIT · MEDIUM] EV-R-20241017-019-a

## 17. Trade management

- Add on the next trigger in the trade's favour: NFE "1.60 bouncy ball add"; TSLA "flag breakout add". See KR-0614 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · HIGH] EV-R-20250909-003-a, EV-R-20250312-023-a
- Several short entries on the same bias: FUBO's three circled areas (spike into resistance, opening-range support breakdown, second leg). [EXPLICIT · MEDIUM] EV-R-20250111-005-a · Charts: IMG-6ea0348017ca

## 18. Disqualifying conditions

- An opening range that shows strength against the short bias (FUBO 2025-01-08). [EXPLICIT · HIGH] EV-R-20250109-011-a
- A market leader breaking its opening-range high argues against shorts (SPY, 2025-01-27). [EXPLICIT · MEDIUM] EV-R-20250128-005-a

## 19. Common execution mistakes

- **Taking profit into the first spike instead of trailing the 2-minute bar low:** UNCY, "the sad thing is i long the opening range breakout, then eat the same bar at the spike and pullback z.z ... 2min bar low holding very well, until 0.7100 ... Crazy..". [EXPLICIT · MEDIUM] EV-R-20250611-007-a, EV-R-20250611-008-a
- No other mistake is documented under this label (searched the digest).

## 20. Successful historical examples

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-08-22 | SNOW (short) | TRD-20240822-SNOW-01; EV-R-20240823-003-a, EV-R-20240823-004-a | IMG-4c5db26629be | Opening spike, then a base at 120 | Short the 120 break; about 30 seconds; "I earn around 600 usd" | "the easiest trade I take yesterday"; every other trade that day lost |
| 2025-03-11 | TSLA (long) | TRD-20250311-TSLA-01; EV-R-20250312-023-a, EV-R-20250312-025-a | IMG-18ba7bbf956c | Daily over-extended turn: "buy every breakout" | Long the opening-range high, added on a flag breakout, test size; "1.5k" | "just on9 long ... 1.5k im happy !" |
| 2025-05-01 | OGN (short) | TRD-20250501-OGN-01; EV-R-20250502-025-a | IMG-2a00fb8d3a25 | Gap below daily support; opening-range low and premarket low at about 10.05 | Broke at about 09:36; win, no amount | "this is WHY OGN opening drive Win" |
| 2025-06-10 | UNCY (long) | TRD-20250610-UNCY-01; EV-R-20250611-004-a, EV-R-20250611-007-a | IMG-ed27406425eb | Minor news; "if it really breakout, then i long"; small-bar base at 0.5 | Long the break of about 0.5; took profit on the spike bar; stock ran to about 0.73 | "the sad thing": he exited too early |

## 21. Failed historical examples

No losing trade under this label is documented (searched the digest's 15 trades: 4 wins, 11 unknown). This says nothing about how often the setup works; the reviews favour winners and missed trades.

## 22. Similar-looking counterexamples

- **Breakdown short** ([SET-BREAKDOWN-SHORT](SET-BREAKDOWN-SHORT.md)): for QBTS and RGTI (2025-03-19), "these are kind of opening range breakdown / but actullay just short every intraday support breakdown". The opening-range breakdown is a support breakdown whose level happens to be the opening range. That entry holds the shared stop and management logic. [EXPLICIT · MEDIUM] EV-R-20250320-007-a
- **Bouncy ball** ([SET-BOUNCY-BALL](SET-BOUNCY-BALL.md)): UPS plan 2, "opening range , then break -> more like bouncy ball". If the range is a small-bar base pinned to the low, he names it the bouncy ball. NFE's add is a "bouncy ball add" inside an opening-range short. [EXPLICIT · MEDIUM] EV-R-20250131-007-a, EV-R-20250909-003-a
- **FUBO, same stock two days apart:** on 2025-01-08 the opening range would not fall ("so strong"), so no short; on 2025-01-10 the daily had turned to the backside and the opening-range support breakdown was one of three short areas. Our reading (INFERRED): the separating feature was the open's response to the daily level. [EXPLICIT · HIGH] EV-R-20250109-011-a, EV-R-20250111-003-a, EV-R-20250111-005-a
- **Failed opening drive** ([SET-OPENING-DRIVE-FAILED](SET-OPENING-DRIVE-FAILED.md)): BEKE offered "2 spot to short / opening drive failed and breakdown opening range low"; the two setups chain on one stock. [EXPLICIT · MEDIUM] EV-R-20241003-006-a
- **Opening drive** ([SET-OPENING-DRIVE](SET-OPENING-DRIVE.md)): the drive breaks a premarket level at once; the opening-range trade waits for a range to form (UPS plans 2 and 3). [EXPLICIT · MEDIUM] EV-R-20250131-007-a, EV-R-20250131-008-a
- **Range low broken late in the day** (DJT, about 14:30): the same edge, but a much later break, which he credits to Lance's style. [EXPLICIT · MEDIUM] EV-R-20241016-039-a

## 23. Missed opportunities

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-10-16 | SMR (long) | TRD-20241016-SMR-01; EV-R-20241017-012-a, EV-R-20241017-019-a | IMG-f1e95786874b | Amazon partnership news (R-20241017-009), "Strong daily , strong news -> good" | Breakouts at about 10:00 (first circle), then on up-legs and from the midday range; about 14.4 to about 19.4 | "opening range Breakout can try"; hold with the 2-minute bar low while volume rises |

## 24. Exceptions and discretionary variations

- **Premarket range used as the opening range** (FXI "some kind of opening range for me"; TGT). [EXPLICIT · MEDIUM] EV-R-20250405-008-a, EV-R-20241122-001-a
- **A 30-minute range** (ATYR, hindsight). [EXPLICIT · MEDIUM] EV-R-20250917-007-a
- **A tight opening range on Day 2 after a big daily drop, played long with a fixed target** (BURU), chosen as an "easy spot" after losses elsewhere. [EXPLICIT · MEDIUM] EV-R-20251016-043-a
- **The opening range as information only** (FUBO). [EXPLICIT · HIGH] EV-R-20250109-011-a
- **Test size on a large-cap** (TSLA). [EXPLICIT · HIGH] EV-R-20250312-023-a

## 25. Evolution over time

- First use 2024-08-22 (SNOW); last 2025-10-15 (BURU). Evidence by month:

  | Months | Items |
  |---|---|
  | 2024-08 to 2024-11 | 1, 0, 2, 1 |
  | 2025-01 to 2025-06 | 4, 0, 2, 3, 2, 1 |
  | 2025-09 to 2025-10 | 2, 3 |

  [OBSERVED · HIGH] digest count
- **March 2025:** the folding statement ("just short every intraday support breakdown").
- **January 2025:** the FUBO pair establishes the range as a test of the daily.
- **September 2025:** a third-party room alerts the same NFE opening-range short he took, and he says he could find it without the alert. [EXPLICIT · MEDIUM] EV-R-20250909-016-a, EV-R-20250909-020-a
- Reading: a stable, low-frequency label that stays a level variant of his breakdown and breakout trades. There are no signs of a changed rule.

## 26. Supporting evidence references

- EV-R-20240823-003-a: SNOW "opening range breakdown Short 120", the first use.
- EV-R-20241017-012-a: SMR "opening range Breakout can try" on a strong daily with news.
- EV-R-20241122-001-a: TGT premarket and opening-range low at 126.
- EV-R-20250109-011-a: FUBO, the opening range "tell me fubo so strong".
- EV-R-20250111-003-a: FUBO, the daily decides; "short opening range support breakdown".
- EV-R-20250131-007-a: UPS, "opening range, then break -> more like bouncy ball".
- EV-R-20250312-023-a: TSLA opening-range-high long, test size, flag add.
- EV-R-20250320-007-a: ‘actually just short every intraday support breakdown’.
- EV-R-20250405-008-a: FXI's range as a signal for Chinese shorts.
- EV-R-20250515-005-a: daily-capitulation plan 2.
- EV-R-20250611-007-a: UNCY exit into the spike, regretted.
- EV-R-20250909-003-a: NFE opening-range breakdown with a bouncy-ball add.
- EV-R-20251015-006-a: BURU premarket support equal to the opening-range low.
- EV-R-20251016-043-a: BURU tight opening range on Day 2, target 0.4.
- EV-S-20241214-002-f: TIGR "Daily Capitulation Opening range breakdown Short A+".

## 27. Confidence and limitations

| Area | Confidence | Basis |
|---|---|---|
| Definition | MEDIUM | Named on 19 dates, but the range's length is never defined and Oliver folds the short side into breakdowns |
| Conditions | HIGH (daily bias) / MEDIUM (rest) | The daily-first rule is stated on several dates; the confirmations rest on few cases |
| Entries | MEDIUM | Clear level breaks, timing from charts |
| Stops and exits | LOW | No own stop documented; exits from single cases |
| Examples | MEDIUM | Four wins with results, no documented loss |

- No evidence item was posted during the session. Items tagged `DURING_EXECUTION` are review accounts written after the close.
- 11 of 15 trades have no documented result. The deck item (TIGR) is a slide label without execution details.
- Overlap: OGN, BEKE and CTMX also sit in the opening-drive entries, so the counts here are not independent of them.

<!-- later-evidence:start setup -->
## 28. Later evidence (December 2025 to June 2026)

Sections 1 to 27 rest on evidence up to 30 November 2025. This section adds what came after the framework was frozen. Some stock-days below are replay cases, so do the [blind replays](../../04_Manual_Mastery/Replay_Exercises/README.md) first.

**The conditions of section 9, compared with the later months** (full table: [Holdout_Rule_Check.md](../../06_Validation/Holdout_Rule_Check.md)):

| No. | Condition, first words | Later | What was seen | Evidence |
|---|---|---|---|---|
| 1 | An opening range with a clear edge, and a break of that edge. | held, on three or more dates | He trades a marked range edge: SERV day-2 opening range high, ASST 0.99, OLMA "clean opening range" through 14, SMPL opening range breakout. | EV-R-20251205-019-a, EV-R-20260115-014-a, EV-R-20260310-014-a |
| 2 | A daily bias that the break agrees with. When the range contradicted the daily (FUBO … | contradicted, on three or more dates | GUTS (29 January): "long above the range or short below the range ... thats it". OLMA (9 March): "we should plan for both side", then bought despite "OLMA daily gap down huge". TPET (5 March): long break planned after a one-day collapse. New: Both sides can be planned and the side that breaks is traded. After a collapse, a stable premarket and an opening-range break is a long because shorts must cover. | EV-S-20260131-033-a, EV-R-20251205-019-a, EV-R-20260130-008-a, EV-R-20260310-010-a, EV-R-20260310-023-a |

**Later rules that bear on it:** KR-1308 Massive gap: let the open decide ([Support_After_a_Fall.md](../Support_After_a_Fall.md)); KR-1321 Trapped shorts: a hold after a collapse, or a break above the pullback ([Later_Evidence.md](../Later_Evidence.md)).

**Later trades with a label of this setup:** 5 (taken 3, student trade 1, unclear 1). Results of the trades taken: unknown 2, win 1. Results are what he posted, not a sample of all his trades.

| Date | Stock | Side | Status | Result | Trade | Charts |
|---|---|---|---|---|---|---|
| 2026-01-14 | ASST | long | taken | win | TRD-20260114-ASST-02 | IMG-b3f57bf56b09 |
| 2026-01-30 | UAMY | long | student trade | – | TRD-20260130-UAMY-01 | IMG-6eb076545dbd, IMG-88ac81090ccc, IMG-442a8f917c90 |
| 2026-03-05 | TPET | long | unclear | – | TRD-20260305-TPET-01 | IMG-ffdcc88ff9d8, IMG-8550791bfeb3 |
| 2026-03-09 | OLMA | long | taken | unknown | TRD-20260309-OLMA-01 | IMG-e41206685fc9, IMG-a1d4076d4b42, IMG-5d040d2a39a8 |
| 2026-04-09 | SMPL | long | taken | unknown | TRD-20260409-SMPL-01 | IMG-0eb73511fd7f |
<!-- later-evidence:end setup -->

## Contradictions

### CON-276 · Opening-range breakdown: a named A+ setup vs ‘actually just short every intraday support breakdown’

- **Position A:** Oliver names it as its own trade. "SNOW opening range breakdown Short 120" (2024-08-22); the deck slide "TIGR Daily Capitulation Opening range breakdown Short A+"; plan 2 of the daily-capitulation playbook (2025-05-14); NFE "opening range breakdown 1.68" (2025-09-08). EV-R-20240823-003-a, EV-S-20241214-002-f, EV-R-20250515-005-a, EV-R-20250909-003-a
- **Position B:** "these are kind of opening range breakdown / but actullay just short every intraday support breakdown" (2025-03-19). For UPS, "opening range , then break -> more like bouncy ball" (2025-01-30). EV-R-20250320-007-a, EV-R-20250131-007-a
- **Possible explanation:** the label names the level, not a separate method. The trigger, stop and management are those of the breakdown short (or the bouncy ball when the range is a small-bar base). He keeps the name when the opening range is the cleanest level of the day. A taxonomy matter, not a change of practice.
- **Status:** EXPLAINED.
