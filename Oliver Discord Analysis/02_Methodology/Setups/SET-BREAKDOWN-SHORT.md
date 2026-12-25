---
title: Breakdown short (short the break of a support level)
type: setup
setup_id: SET-BREAKDOWN-SHORT
direction: short
family: continuation_break
task_id: P5-ENC-C2
generated_by: methodology-researcher
status: final
version: 1.0
phase: 5
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
confidence: HIGH
tags: [oliver-research, setup]
---

# Breakdown short (SET-BREAKDOWN-SHORT)

Oliver shorts a stock when price breaks a support level that traders are watching: the premarket low or premarket support, the opening-range low, the day low, a flat base or range low, the prior bar low, or a daily support. The thesis is continuation. A weak stock that loses a watched level should fall fast, because falls are quicker than rises and trapped buyers' stops add supply. He requires the short bias first. The stock must be weak with "huge potential", either a daily over-extended stock that has turned or "bad news, with bad daily chart, break down important support day 1". Once that bias is set, he follows Lance (the third-party trader he cites) and will "short every possible break". The label appears in all fifteen training months and is most frequent in October-November 2024, January 2025 and September-October 2025.

| Field | Value |
|---|---|
| Direction | short |
| Family | continuation_break |
| Parent / children | Parent of [SET-DAY-LOW-BREAKDOWN](SET-DAY-LOW-BREAKDOWN.md). Shares its trigger with [SET-BOUNCY-BALL](SET-BOUNCY-BALL.md) (short form) and [SET-OPENING-RANGE-BREAK](SET-OPENING-RANGE-BREAK.md) (boundary in section 22) |
| Period seen | Trading dates 2024-08-20 to 2025-10-23 |
| Evidence (Oliver / all) | 127 / 134 records (7 student) on 80 Oliver trading dates. 34 of the 127 are decision-time accounts (PRE_DECISION 9, DURING_EXECUTION 25); 93 are after the fact (RETROSPECTIVE 88, POST_OUTCOME 5) |
| Trades | 108 on 73 trading dates: taken 44, unclear 39, missed 11, hypothetical 7, student 3, rejected 2, watched 2. Direction: short 104, long 2 (failed-breakdown cases), unclear 2 |
| Trades with a documented result | 26 of 108. Taken: 17 win, 2 loss, 2 scratch, 1 mixed, 22 unknown. Unclear: 1 win. Student: 2 win, 1 loss. 82 of 108 have no documented result |
| Chart records | 188: 2-minute 124, daily 19, 2-minute plus daily 20, 1-minute 6, other 19. Platform DAS 144 |
| Overall confidence | HIGH for the definition, the short-bias requirement and the trigger. MEDIUM for exits and management. LOW for outcome frequencies |

Counts come from a script run over `08_Intermediate/Synthesis/setup_BREAKDOWN-SHORT.tsv`, which includes the child setup's records. Counts show how often the label was used. They do not measure how well the setup works.

## 1. Setup name

- Breakdown short: short the break of a support level in a stock that already carries a short bias. Oliver's own wording includes "breakdown short", "short the breakdown" and "short every breakdown". [EXPLICIT · HIGH] EV-R-20241023-002-a, EV-R-20241101-003-a, EV-R-20250108-008-a, EV-R-20250814-029-a
- Child entry: [SET-DAY-LOW-BREAKDOWN](SET-DAY-LOW-BREAKDOWN.md), where the level is the session's day low. The other level variants (section 2) are not split into their own entries, because Oliver treats them as one idea: "these are kind of opening range breakdown / but actullay just short every intraday support breakdown" (R-20250320-007, R-20250320-008). [EXPLICIT · MEDIUM] EV-R-20250320-007-a

## 2. Alternative terminology

- **Named by the level (Oliver's words):**
  - "breakdown pre market low": EV-R-20241008-018-a, EV-R-20241218-002-a, EV-R-20250201-003-a
  - "short the pre market support breakdown": EV-R-20240922-001-b
  - ‘premarket support breakdown short’: EV-R-20251021-031-a
  - "opening range breakdown" / "breakdown opening range low": EV-R-20240823-003-a, EV-R-20241003-006-a, EV-R-20250909-003-a
  - "opening breakdown": EV-R-20241220-014-a
  - "opening drive breakdown pre market low": EV-R-20241116-016-a, EV-R-20250131-008-a, EV-R-20250530-002-a
  - "day low breakdown" (child) and "day1 low breakdown" (the prior day's low): EV-R-20240821-002-a, EV-R-20241031-004-a
  - "intraday support breakdown" / "support breakdown": EV-R-20241101-012-a, EV-R-20241030-017-a
  - ‘flat support breakdown short’: EV-R-20250916-006-a
  - "breakdown range low": EV-R-20250911-006-a
  - "1min bar low breakdown", "2 bar low": EV-R-20241114-040-a, EV-R-20250501-044-a
  - "prior bar breakdown" / "breakdown prior bar low": EV-R-20250912-025-a, EV-R-20251021-042-a
  - "daily prior bar low breakdown", "breakdown daily support", "daily breakdown": EV-R-20250109-033-a, EV-R-20241119-024-a, EV-R-20241119-027-a
  - "gap down breakdown": EV-R-20251015-003-a
  - "lower high breakdown short": EV-R-20241108-025-a
  - "Capitulation breakdown": EV-R-20241122-003-a
  - ‘first breakdown ... second breakdown’: EV-R-20251023-012-a

  [EXPLICIT · HIGH]
- **Repeat-entry wording borrowed from Lance:** "short every possible break" (EV-R-20250108-008-a), "stupid lance short every breakdown setup" (EV-R-20250130-009-a), "short every possible breakdown" (EV-R-20250320-004-a), "just stupidly short every breakdown" (EV-R-20250814-042-a). [EXPLICIT · HIGH]
- **"Breakout" used for a downside break.** Oliver sometimes writes "breakout" when he means a breakdown: TIGR "breakout short" (EV-R-20241003-015-a), DJT "breakout the range low" (EV-R-20241016-039-a), KSS "我本身都係鐘意short day low breakout" (‘I myself like shorting day-low breakouts’, R-20241127-016). Searches for this setup must include these forms. [OBSERVED · HIGH] EV-R-20241003-015-a, EV-R-20241016-039-a, EV-R-20241127-016-a
- **Grades he attaches:**
  - "Easiest Play": EV-R-20240821-002-a
  - "most easiest": EV-R-20241023-002-a
  - "easy money": EV-R-20241212-019-a, EV-R-20241218-002-a
  - "A+": EV-R-20241016-042-a
  - "A++++": EV-R-20241220-020-a
  - "Tough Short": EV-R-20240909-003-a
  - "B- trade": R-20241119-034

  [EXPLICIT · HIGH]
- **Cantonese terms:**
  - "just short 9 the day low breakdown" (R-20250130-023). "9" is a vulgar Cantonese intensifier, roughly ‘just, blindly’.
  - "跌唔落" (‘cannot fall’, R-20241127-017).
  - "總之down trend breakdown support" (‘in short: in a downtrend, short the break of support’, R-20241003-004).

  [EXPLICIT · MEDIUM] EV-R-20250130-023-a, EV-R-20241127-016-a, EV-R-20241003-004-a

## 3. Underlying trading thesis

- He prefers downside patterns because price falls faster than it rises and stop-loss selling is fiercer than buying. He therefore believes breakdown shorts have a higher win rate: "跌既speed會比升快 / 同埋D人止損係會狠過買入 / that why short breakdown I think higher win rate" (‘the falling speed is faster than rising / and people's stop-losses are fiercer than their buying’, R-20240925-018 to R-20240925-020). This is an opinion with no statistics behind it (CON-237). [EXPLICIT · MEDIUM] EV-R-20240925-018-a
- A support area matters because both sides watch it. Buyers wait there to buy. Shorts hope for a breakdown and may add or hold longer, and they treat a false breakdown as the signal to cover. [EXPLICIT · MEDIUM] EV-R-20250117-024-a
- The edge lies in the stock, not the pattern:
  - "this big picture and choosing the right stock is the key" (R-20250130-013);
  - "just short 9 the day low breakdown / don't make it complex / but 前題 of course you need to find the Right stock" ("前題" = premise, R-20250130-023 to R-20250130-025);
  - "you have to pick the right stock", written eight times on 2025-03-31 (R-20250401-030 to R-20250401-036).

  Stated on two dates and checked in the original messages. [EXPLICIT · HIGH] EV-R-20250130-009-a, EV-R-20250130-023-a, EV-R-20250401-030-a
- It is the short side of the with-trend entry: "lance entry for with trend, is only Breakout / no matter short or long / just breakout high and low" (R-20250401-027 to R-20250401-029). [EXPLICIT · MEDIUM] EV-R-20250401-030-a
- He expects an immediate move. On UPS: "if really breakdown 117.00, I hope it really go down and don't look back". Case 1 of his gap framework: "expect momentum come in and drive down". [EXPLICIT · MEDIUM] EV-R-20250131-017-a, EV-R-20251005-043-a
- In his October 2025 stage model, an over-extended stock that has turned can be shorted on its back side with bounce shorts or breakdown shorts, and "the reward" is a return to the 20 EMA. This was read from a screenshot of his post. [EXPLICIT · MEDIUM] EV-R-20251024-004-a

## 4. Suitable market environment

- **Sector weakness helps.**
  - TIGR 13 short "when kweb is weak / all dropping" (R-20241008-026 to R-20241008-029).
  - "considering all chinese dropping, breakdown short any chinese stock is good option" (said in hindsight).

  [EXPLICIT · MEDIUM] EV-R-20241008-026-a, EV-R-20241008-036-a
- **A signal ticker can open the window.**
  - In the April 2025 sell-off he waited for FXI to "breakdown low (every low as support, e.g day low, pre market low)" before he was "really ready to hit chinese short".
  - He then searched many Chinese names "to find some clean support to play breakdown".
  - On 2025-01-27 NVDA's day-low break played the same role ([child entry](SET-DAY-LOW-BREAKDOWN.md)). See KR-0107 in [Market_Context.md](../Market_Context.md).

  [EXPLICIT · MEDIUM] EV-R-20250405-008-a, EV-R-20250405-012-a, EV-R-20250128-016-a
- **Index momentum can bring the entry earlier and the size up.**
  - On 2025-05-06: "keep watching the spy dropping huge / i short very very earily and expect to breakdown / so i got huge size".
  - Also: "who is the on99 will buy when spy panic like this?" ("on99" = Cantonese slang for idiot).
  - See KR-0106 and CON-104 in [Market_Context.md](../Market_Context.md).

  [EXPLICIT · MEDIUM] EV-R-20250507-008-a
- **A strong market works against the setup.**
  - On 2025-02-07: "recent days the market so strong ... bouncy ball not work ... long is easier than short".
  - On 2025-02-10: "i saw so many failed bouncy ball recent day".
  - In July 2025 he called the market "the long, capi opp market" and warned that insisting on short selling would be painful. He expected a later return to a breakdown and bounce-short market.
  - Breakdown labels fall to one to three Oliver records a month in June-August 2025 (section 25).
  - See KR-0102 in [Market_Context.md](../Market_Context.md).

  [EXPLICIT · HIGH] EV-R-20250208-024-a, EV-R-20250211-006-a; [EXPLICIT · MEDIUM] EV-R-20250710-016-a, EV-R-20250710-048-a
- A weak market is not required. Most taken trades rest on stock-specific weakness (news, a daily turn), and market context acts as a gate and a dial rather than the trigger (KR-0128 in [Market_Context.md](../Market_Context.md)). [INFERRED · MEDIUM] EV-R-20241101-003-a, EV-R-20250912-025-a, EV-R-20251021-031-a

## 5. Stock selection requirements

- **Mandatory premise: a weak stock with "huge potential".** Two forms qualify:
  - "over extedned daily and turn";
  - "bad news, with bad daily chart, break down important support day 1" (R-20250130-010 to R-20250130-012).

  The full selection principle is KR-0214 in [Stock_Selection.md](../Stock_Selection.md). [EXPLICIT · HIGH] EV-R-20250130-009-a, EV-R-20250130-023-a
- **Not on random stocks:** "don't stupid try short every day low or long every day high in ramdom stock this is stupid" (R-20250401-037, checked). [EXPLICIT · HIGH] EV-R-20250401-030-a
- **The APLS checklist (2024-09-20, retrospective, one date):**
  1. a gap up or down that breaks a daily support or resistance;
  2. it follows the daily trend ("this case daily down trend and gap down");
  3. the premarket "show weakness, can't make any bounce, and consolidation near day low";
  4. "Short the pre market support breakdown".

  [EXPLICIT · MEDIUM] EV-R-20240922-001-b
- **Prior-day weakness:** "Anything super weak in last day, and today pre market just range near yesterday day low, we should highly alert for later breakdown short" (LCID, 2025-09-04). Whether he took that LCID trade is open (ESC-TB-R-2025-09-a-01). [EXPLICIT · MEDIUM] EV-R-20250905-037-a
- **Liquidity and spread limit the size:**
  - GRPN ‘dare not play big, spread and slippage is crazy’;
  - LUNR "2 min vol 270k, I think it is easy to short 20k-50k share for ideal size" (R-20240924-005);
  - ZI was "so tough to fill share";
  - FIG "can spike into 55.50 in 1 second ... so the real RR is not that good".

  [EXPLICIT · MEDIUM] EV-R-20241114-040-a, EV-R-20241114-029-a, EV-R-20250905-011-a
- **Exclusions he stated:**
  - Over-extended names that gap further down (KR-0113, CON-101);
  - a stock that is neither a gap down nor a daily over-extended uptrend, for the bouncy-ball form (JOBY);
  - daily levels where he did not expect "good bouncy ball and breakdown and down trend" (SBUX, SNAP).

  See section 18. [EXPLICIT · MEDIUM] EV-R-20250312-010-a, EV-S-20251001-006-a, EV-R-20250501-008-a

## 6. Higher-timeframe context

- **The daily chart sets the bias.**
  - ‘FUBO daily decided it: short every possible setup’.
  - The first break of the prior daily bar low marks the back side: QBTS "daily Turn already when it break down daily prior bar low ... this is how lance define back side"; ARBE.
  - FUBO "just little bit below the prior bar low ... i expect it still has room to go down".
  - See KR-0110 and KR-0111 in [Market_Context.md](../Market_Context.md).

  Plans were stated before the open on 2025-01-02, 2025-01-08 and 2025-01-10. [EXPLICIT · HIGH] EV-R-20250106-001-a, EV-R-20250109-005-a, EV-R-20250109-033-a, EV-R-20250111-003-a
- **Daily over-extended stocks that turn:**
  - Daily-capitulation plan 2: "lower high lower low, then breakdown any support short (can be day low, pre market low, bouncy ball low)" (2024-10-02).
  - "the turn day, he will short every ..." (TSLA, 2025-03-11).
  - "if you spot stock over extended, and turn, you can just stupidly short every breakdown" (PSKY, 2025-08-13).

  Stated on three dates. [EXPLICIT · HIGH] EV-R-20241003-004-a, EV-R-20250312-019-a, EV-R-20250814-042-a
- **Daily and intraday breaking together is his strongest case:** QBTS "breakdown 9.5 is also insane opp / because it is daily breakdown with intraday breakdown / all are align". See KR-0125 in [Market_Context.md](../Market_Context.md). [EXPLICIT · MEDIUM] EV-R-20250321-010-a
- **Room to the next daily level sets the expected move:**
  - ENVX "when i consider the daily, i think it can go down to 8.2-8.5 area" (R-20241101-005);
  - LAES "the daily gap up and hold below $5, i expect may be can come back to 4";
  - BURU "huge room to go ->0.3".
  - See KR-0115 in [Market_Context.md](../Market_Context.md).

  [EXPLICIT · MEDIUM] EV-R-20241101-003-a, EV-R-20250116-046-a, EV-R-20251015-003-a
- **Day count shapes the level:**
  - Day 2: the break of the day-1 low (IQ "Second day Breakdown, Trend continuation"; JBLU "short the breakdown day1 low $6 level"; LCID "Day 2 bouncy ball at Day 1 low breakdown").
  - Day 3: consolidation near the day-1 and day-2 lows (CPRI).
  - Against chasing late: "don't chase shorting in day 3 over extended down move ... consider the big picture" (RR, 2025-09-25).
  - Which day to attack after a daily turn is unsettled; see CON-005 in [Setup_Taxonomy.md](../Setup_Taxonomy.md).

  [EXPLICIT · MEDIUM] EV-R-20240826-007-a, EV-R-20241031-004-a, EV-R-20250904-002-a, EV-R-20241030-003-a, EV-R-20250926-019-a
- **Daily support below is where he gets out.** RGTI: "9.2 take all profit and turn to long because a) 9.2 is the daily support b) that moment spy turn". [EXPLICIT · MEDIUM] EV-R-20250507-007-a

## 7. Intraday structure

- **The premarket supplies the level and confirms the weakness:**
  - premarket consolidation near the low (APLS);
  - a premarket range near the prior day's low (LCID);
  - XRX "pre market form little support 8.5 ... then opening range 8.5 support also ... then breakdown";
  - BURU "breakdown 0.43 level =pre market support= opening range low";
  - HIVE "pre market before open, give me 6.12 support".

  Levels that coincide count for more. On NVDA: "123 area pre market low, open price low, intraday support". [EXPLICIT · MEDIUM] EV-R-20240922-001-b, EV-R-20241030-017-a, EV-R-20251015-006-a, EV-R-20251021-031-a, EV-R-20250128-020-a
- **Lower highs before the break:**
  - BEKE, LI and TAL after their turn: "You see wait it form LH (lower high)".
  - LYFT: ‘these gap-ups, then backside forming lower highs, breakdown short is a trade Lance likes to do’.

  [EXPLICIT · MEDIUM] EV-R-20241001-019-a, EV-R-20241108-025-a
- **A small, weak bounce at the level before the break.** IQ: "So good 2.50 form a small bounce ... So I can play the Breakdown Short". The tight-base version is the bouncy ball (section 22). [EXPLICIT · MEDIUM] EV-R-20240826-009-a
- **Staircase.** Once the bias holds, each new small flat base becomes the next level:
  - ENVX: five circled breaks from the open to about 12:15 ET on IMG-d75ac0d09e2d, which I inspected;
  - FIG "breakdown 113, 111, 110";
  - WOLF day 2 "I scalp all breakdown range low".

  [OBSERVED · MEDIUM] EV-R-20241101-003-a, EV-R-20250805-015-a, EV-R-20250911-006-a
- **Opening forms in his October 2025 gap framework:**
  - Case 1: "gap up even higher, then pre market uptrend and form higher low, then 9:30 opening drive breakdown that higher low short".
  - Case 3: "gap up, and no run higher, then short every break day of low" ([child entry](SET-DAY-LOW-BREAKDOWN.md)).

  [EXPLICIT · MEDIUM] EV-R-20251005-043-a, EV-R-20251005-049-a
- **Opening scenarios for a gap-down signal ticker (FXI, 2025-04-04):** "Gap down huge, bounce well all day / Bounce, and hold and breakdown intraday support turn to down trend / Opening range and breakdown and down trend / opening drive down and keep dropping" (R-20250405-006). Three of the four scenarios end in a support breakdown. [EXPLICIT · MEDIUM] EV-R-20250405-008-a

## 8. Visual recognition characteristics

The bullets below rest on charts I opened myself (ENVX IMG-d75ac0d09e2d, UPS IMG-c6eda1960a33, KSS IMG-1b82df226adb, VIPS IMG-e68100da775b, PONY IMG-4dea6c7085f6) and on the chart records.

- **Platform and timeframe.** Usually a DAS 2-minute chart with VWAP, one or two EMAs and a volume pane. Of 188 chart records, 144 are DAS and 124 are 2-minute only. A daily chart is often posted beside the intraday one (20 records). [OBSERVED · HIGH] IMG-d75ac0d09e2d, IMG-e68100da775b, IMG-4dea6c7085f6
- **Marking.** Oliver draws a red horizontal line at the level and a red circle on the bar that breaks it. ENVX carries five such line-and-circle pairs stepping down from about 9.15 to about 8.4 (prices read from the axis). VIPS and PONY carry one each, at about 12.17 and about 18.43. [OBSERVED · HIGH] IMG-d75ac0d09e2d, IMG-e68100da775b, IMG-4dea6c7085f6
- **Price below VWAP and the EMA.** At the break, price sits below both, and the preceding bounce stalls under them: VIPS's bounce to about 12.6 stays under VWAP, and PONY's bounce fails back below the 18.98 daily line (printed label). [OBSERVED · MEDIUM] IMG-e68100da775b, IMG-4dea6c7085f6
- **The break bar.** Typically a long red bar on rising volume. VIPS's largest volume bar of the late morning sits at the break around 10:28-10:32 ET. PONY's volume climbs into the flush to about 16.95. [OBSERVED · MEDIUM] IMG-e68100da775b, IMG-4dea6c7085f6
- **What a failure looks like.** On KSS the circled big-volume bar breaks the drawn line near 14.27 at about 10:08 ET, and the next bar is green with no follow-through. Oliver wrote "Big Vol Breakdown / 但都跌唔落" (‘but still could not fall’). [OBSERVED · MEDIUM] IMG-1b82df226adb, EV-R-20241127-022-a
- **Turn-breakdown form.** UPS has drawn premarket lines with printed labels 120.37, 118.15, 116.91 and 113.24. The 09:30 bar spikes towards 118.15 on very heavy volume, and the circle sits on the turn back through 116.91. The chart ends at the decision bar. [OBSERVED · MEDIUM] IMG-c6eda1960a33, EV-R-20250131-014-a
- **Third-party charts he posted** (AOS, CORT, GE) show a daily rollover, a gap down, a 2-minute range and the short at the range or day-low break. These rest on chart records only; I did not open these images. [OBSERVED · MEDIUM] IMG-4984c40e9360, IMG-780bb151fd0a, IMG-a7236f0e1aea

## 9. Mandatory conditions

- **A short bias formed before the break,** from the daily chart, news or the premarket:
  - "when you form the short bias / then the breakdown support is easy to spot / just as lance, short every possible break" (2025-01-07);
  - "if you spot a weak stock, with a huge potential" (2025-01-28);
  - HIVE "that make me think Short bias, i will short any look like short opp" (R-20251021-030);
  - in the APLS checklist, steps 1-3 come before step 4.

  [EXPLICIT · HIGH] EV-R-20250108-008-a, EV-R-20250130-009-a, EV-R-20240922-001-b
- **The right stock** (section 5; KR-0214 in [Stock_Selection.md](../Stock_Selection.md)). Stated on 2025-01-28 and 2025-03-31. [EXPLICIT · HIGH] EV-R-20250130-023-a, EV-R-20250401-030-a
- **A defined support level and an actual break of it.** The entry comes on the break, unlike the bounce short, which enters into the bounce:
  - "breakdown any support short (can be day low, pre market low, bouncy ball low, 總之down trend breakdown support)";
  - "every low as support, e.g day low, pre market low";
  - "short every intraday support breakdown".

  [EXPLICIT · HIGH] EV-R-20241003-004-a, EV-R-20250405-008-a, EV-R-20250320-007-a

## 10. Optional confirmation

- **Volume and momentum at the break:**
  - CRCL: "tape support this idea to breakdown short ... plus the vol spike when breaking out and momentum come in";
  - LYFT: "if you break down 12 with vol, then i go for short mindset";
  - a volume spike is one of his reasons to keep holding (S-20250724-004).

  Volume alone is not enough (CON-240). [EXPLICIT · MEDIUM] EV-R-20250703-005-a, EV-R-20250213-007-a, EV-S-20250724-002-a
- **Tape.** Without tape confirmation he trades smaller: HIVE "actually no tape here, i just short the break pre market 6.12 hoping the momentum come in / also that's why I only short 5k". A student asked whether tape confirmation is needed before a premarket-range breakdown (EV-S-20250105-020-a). No answer appears in the archive (R-20250106-001: "May be next time i group all the question and answer"). Whether tape is ever required is UNKNOWN. [EXPLICIT · MEDIUM] EV-R-20251021-031-a
- **Coinciding levels:**
  - premarket low = open price low = intraday support (NVDA);
  - premarket support = opening-range low (BURU);
  - daily and intraday breakdown together (QBTS).

  [EXPLICIT · MEDIUM] EV-R-20250128-020-a, EV-R-20251015-006-a, EV-R-20250321-010-a
- **Room to the next daily level** (section 6). He names a downside objective in most plans, but no rule requires one. [EXPLICIT · MEDIUM] EV-R-20250109-005-a, EV-R-20251015-003-a
- **Sector or index weakness** (section 4). [EXPLICIT · MEDIUM] EV-R-20241008-026-a, EV-R-20250507-008-a
- **A base before the break (bouncy ball).** Optional in general, but he demands it when the drop into the level was already stretched (CON-236). [EXPLICIT · MEDIUM] EV-R-20250218-006-a, EV-R-20250416-009-a

## 11. Entry triggers

- **The level breaks, and he shorts the break:**
  - BEKE ‘so I short it at open ... so I short the breakdown pre market low’ (described during the trade);
  - SNOW "opening range breakdown Short 120";
  - MSTR "try to short the breakdown 520";
  - QUBT "short breakdown 6.00";
  - UPS "I short the turn 117 breakdown";
  - HIVE "I just short breakdown 6.10" under the 6.12 premarket support.

  Taken trades on separate dates from 2024-08-22 to 2025-10-20. [EXPLICIT · HIGH] EV-R-20241008-018-a, EV-R-20240823-003-a, EV-R-20241122-011-a, EV-R-20241212-019-a, EV-R-20250131-014-a, EV-R-20251021-031-a
- **Bar-break versions** (see MOD-BAR-BREAK-TRIGGER in [Setup_Taxonomy.md](../Setup_Taxonomy.md)):
  - "if something capi, breakdown 1 min bar low always is my entry" (2024-11-13);
  - GRPN: 1-minute bar-low entry with a 1-minute bar-high stop;
  - SNAP "finally snap still breakdown that 2 bar low ... if you breakdown, ok, i short some" (2025-04-30);
  - RZLV "just learn lance short prior bar breakdown" (2025-09-11);
  - WWR "breakdown prior bar low short" (2025-10-20).

  [EXPLICIT · HIGH] EV-R-20241114-048-a, EV-R-20241114-040-a, EV-R-20250501-044-a, EV-R-20250912-025-a, EV-R-20251021-042-a
- **The break of a bouncy-ball base, after a stretched drop:**
  - APLD "set alert and wait, until it bouncy ball 4.25 breakdown / don't do stupid thing";
  - SERV "i want it form bouncy ball, hold 2-4 min near 14 / then breakdown 14 I will short".

  [EXPLICIT · MEDIUM] EV-R-20250416-009-a, EV-R-20250218-006-a
- **Repeat entries.** With the bias in place, every further break is a new entry:
  - "short every possible break";
  - ENVX "actually I just try to short every breakdown";
  - WOLF day 2 "I scalp all breakdown range low";
  - case 3 "short every break day of low".

  [EXPLICIT · HIGH] EV-R-20250108-008-a, EV-R-20241101-003-a, EV-R-20250911-006-a, EV-R-20251005-049-a
- **Alerts placed at the level in advance:**
  - IQ "so I alert 2.50 for Second day Breakdown, Trend continuation" (before the decision);
  - APLD "set alert and wait";
  - PLUG "set alert for the long time".

  See MOD-ALERT-PLAN in [Setup_Taxonomy.md](../Setup_Taxonomy.md). [EXPLICIT · MEDIUM] EV-R-20240826-007-a, EV-R-20250416-009-a, EV-R-20251008-057-a

## 12. Entry timing

- **At the open,** when the first bars break the premarket level (the opening-drive breakdown):
  - BEKE "short it at open";
  - UPS plan 3, written before the open: "opening drive breakdown pre market low chase short fast / these are my high EV play";
  - ECX "just fucking short the breakdown ... no point to think long if open and go down right away";
  - case 1 ‘short the breakdown as soon as it opens’.

  [EXPLICIT · HIGH] EV-R-20241008-018-a, EV-R-20250131-008-a, EV-R-20250329-013-a, EV-R-20251005-061-a
- **Mostly in the first hour, but not only then.**
  - "before 10:30 I only do this breakdown and made 1k" (OPEN).
  - The breaks marked on the charts I inspected sit at about 09:46 (PONY), 10:08 (KSS) and 10:28 (VIPS) ET.
  - Later breaks also occur: ENVX through about 12:15; TIGR at about 11:05 and about 12:16 (chart records); DJT at about 14:30.

  [OBSERVED · MEDIUM] EV-R-20250714-004-a, IMG-4dea6c7085f6, IMG-e68100da775b, EV-R-20241003-015-a, EV-R-20241016-039-a
- **Speed decides the fill.** VKTX: "一break就行左好遠, 我無追到 ... 唔易捉, 睇多兩眼慢左就miss左" (‘once it broke it ran far, I didn't chase it ... not easy to catch; look twice and you are slow and it is missed’). [EXPLICIT · MEDIUM] EV-R-20241105-005-a, EV-R-20241105-006-a
- **He waits for a base when the move into the level is already stretched:**
  - SERV: "drop from 15.50, drop to 14, I consider some how over extended";
  - APLD: "the move from 4.90 to 4.25, already super over extended for me / i need it bouncy".

  See CON-236. [EXPLICIT · MEDIUM] EV-R-20250218-006-a, EV-R-20250416-009-a
- **Shorting before the break is a documented variant** when the index is dumping (section 24, CON-239). [EXPLICIT · MEDIUM] EV-R-20250507-008-a

## 13. Invalidation conditions

- **No drop, no momentum.** The setup "should go right away" (KR-0613 in [Risk_Management.md](../Risk_Management.md)):
  - ROKU "for every breakdown, if no momentum I just cut it so fast" (R-20241101-021);
  - IREN "when i short, it didn't drop, i breakeven";
  - RUN "didn't go immediately, i cut down to 3.6k".

  Three dates. [EXPLICIT · HIGH] EV-R-20241101-015-a, EV-R-20240830-006-a, EV-R-20250301-030-a
- **Back above the breakdown level:**
  - "i will hold until it come back above breakdown price" (S-20250724-003);
  - QUBT "雖然佢最後都係唔Work 彈返上6.00 above" (‘although in the end it didn't work and bounced back above 6.00’) stopped out the small remainder;
  - LI "then reclaim 25 take profit".

  [EXPLICIT · MEDIUM] EV-S-20250724-002-a, EV-R-20241212-021-a, EV-R-20241101-012-a
- **Breaks that cannot fall.**
  - KSS: "有D股票再breakdown day low幾次都換黎green print跌唔落, 好多時都見底" (‘some stocks break the day low several times, get green prints in return and cannot fall; often that is the bottom’). The big-volume break bar "但都跌唔落" (‘still could not fall’).
  - A false breakdown is the shorts' signal to cover.
  - After a failed break, "it can be bounce a little, and bouncy near day low -> expect the stock still weak and drop ... or it has very strong price rejection -> telling me that this stock is fucking strong at this area" (XYZ).

  [EXPLICIT · MEDIUM] EV-R-20241127-016-a, EV-R-20241127-022-a, EV-R-20250117-024-a, EV-R-20250504-008-a
- **The stock refuses to fall while everything else drops.** FUBO on 2025-01-08: "all dropping, and fubo just breakdown prior daily bar low, and it can't drop anymore? / this tell me : if something should go down, but not going down -> strong". He then waited for the $5 key level: "if really stand above $5 / this is daily false breakdown, support play". This was reasoned during the session and checked in the original messages. [EXPLICIT · HIGH] EV-R-20250109-011-a, EV-R-20250109-014-a
- **A held bid at the level.** On RR (2025-01-16), per his own screenshot, he shorted the 2.78 breakdown many times and was stopped at 2.80 each time into a "crazy hold bid". The ideal trade was long 2.79, then flip short at 2.77. The screenshot is read from a chart record; he never defines "hold bid" in the archive; how he trades one is in KR-0310 ([Entry_Logic.md](../Entry_Logic.md), ESC-DB-S-02-01). [OBSERVED · MEDIUM] EV-R-20250117-001-b
- **The index turns at a daily support.** RGTI: all profit taken and a long opened at 9.2 when "that moment spy turn". [EXPLICIT · MEDIUM] EV-R-20250507-007-a

## 14. Stop placement

- **Capitulation-type breakdowns:** "1 min bar low break as entry and 1 min bar high for stop" (GRPN, HTZ). See KR-0608 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · MEDIUM] EV-R-20241114-040-a, EV-R-20241114-048-a
- **Just above the broken level:**
  - RR: shorts at 2.78 were stopped at 2.80;
  - QUBT: the remainder was left with "6.00打stop" (‘stop at 6.00’, the breakdown level).

  [OBSERVED · MEDIUM] EV-R-20250117-001-b, EV-R-20241212-021-a
- **At the high of the turn,** for a turn breakdown. UPS: "quite bad fill so i take profit very fast / because if i risk the proper stop at high 118, that risk me more than $1". The fill decides whether the structural stop is affordable (KR-0612 in [Risk_Management.md](../Risk_Management.md)). [EXPLICIT · MEDIUM] EV-R-20250131-014-a
- **A wider hold for high-conviction cases:**
  - "if something look very good daily + intraday, then i will hold until it come back above breakdown price";
  - when heavy ("like 4 tier"), "can cut to 1 tier or 2" instead of exiting (S-20250724-003 to S-20250724-007).

  One answer to a student question. [EXPLICIT · MEDIUM] EV-S-20250724-002-a
- **Trailing:**
  - APLD "ride with 2 min bar high" (R-20250416-016);
  - M took profit when the 2-minute bar high broke.

  [EXPLICIT · MEDIUM] EV-R-20250416-009-a, EV-R-20241212-016-a
- **When no tight stop is realistic:**
  - FIG at 55 "can spike into 55.50 in 1 second";
  - CRML: chasing a short with a close stop "基本上都輸9硬" (‘basically loses for sure’) ‘unless you put the stop at 28, which is not my style’.

  He treats both as poor reward-to-risk rather than widening the stop. [EXPLICIT · MEDIUM] EV-R-20250905-011-a, EV-R-20251016-017-a

## 15. Risk considerations

- **Size follows conviction and confirmation:**
  - SOUN "I only short small, since i consider it as over extended and eat so fast";
  - HIVE "no tape here ... that's why I only short 5k";
  - HIMS "this short just for pre market breakdown short ... not much size";
  - large size when SPY was dumping ("so i got huge size");
  - regret at small size on a clean set-up (RZLV "the sad thing is, i didn't play big enough", R-20250912-026).

  [EXPLICIT · MEDIUM] EV-R-20250218-024-a, EV-R-20251021-031-a, EV-R-20241106-028-a, EV-R-20250507-008-a, EV-R-20250912-025-a
- **Liquidity and fills:**
  - GRPN spread and slippage;
  - ZI "second breakout, I can't get fill";
  - APLD "cant fill, and hit the lowest bid, then stop loss";
  - SOUN "I keep losing it from scalping, the slippage not kidding" (R-20250218-031).

  Stated on four dates. [EXPLICIT · HIGH] EV-R-20241114-040-a, EV-R-20241114-029-a, EV-R-20250416-004-a, EV-R-20250218-024-a
- **Squeeze risk in fast names:**
  - FIG's one-second spike;
  - a fast pullback leaves shorts with unbanked profit and exposed to a squeeze.

  [EXPLICIT · MEDIUM] EV-R-20250905-011-a, EV-R-20250117-022-a
- **Losses stay small when cut fast:**
  - WOLF "never mind, not hurt at all / only can't win big";
  - ROKU "some breakeven, some payoff ... then overall become ok".

  [EXPLICIT · MEDIUM] EV-R-20250329-021-a, EV-R-20241101-015-a
- **Repeated re-entries into a held level** stack small losses (RR: "no winning trade" that day). [OBSERVED · MEDIUM] EV-R-20250117-001-b

## 16. Profit-taking logic

- **Into the flush:**
  - QUBT "我一炸落去5.85 area已經take大部分proft" (‘when it flushed to the 5.85 area I had already taken most of the profit’);
  - HIVE "too fast too dip, eat all near 5.8" (R-20251021-037);
  - WWR "i eat all near 1.94".

  [EXPLICIT · MEDIUM] EV-R-20241212-021-a, EV-R-20251021-031-a, EV-R-20251021-042-a
- **At the next level:**
  - BURU "my target really not big, around 0.32 ... which is pre market level and 15min chart level";
  - UPS covered towards the prior-day support 114.25 (TRD-20250131-UPS-01);
  - RGTI at the 9.2 daily support;
  - ZI "take profit near 10.50" after shorting the 10.68 bounce area.

  [EXPLICIT · MEDIUM] EV-R-20251023-012-a, EV-R-20250201-003-a, EV-R-20250507-007-a, EV-R-20241114-029-a
- **When the trade turns against him:**
  - LI took profit when price reclaimed 25;
  - M took profit when the 2-minute bar high broke;
  - shorts treat a false breakdown as the cover signal.

  [EXPLICIT · MEDIUM] EV-R-20241101-012-a, EV-R-20241212-016-a, EV-R-20250117-024-a
- **The bigger target is the moving average.** On over-extended names the stage model puts the reward at the 20 EMA. In hindsight on RGTI, holding to the 10 EMA would have been "another easy 100k" for that trader, and "lance level may be just short big at 10 and hold the end". This is hindsight and describes another trader's style. [EXPLICIT · MEDIUM] EV-R-20251024-004-a, EV-R-20241220-022-a, EV-R-20241220-020-a
- **He regrets early exits:**
  - SMR "I should not close it so randomly.." (R-20241023-006);
  - HIMS "take profit so fast ... actually I didn't expect it drop so much";
  - PSKY "if second short can hold, that would be 35k" (TRD-20250813-PSKY-03).

  No rule for when to hold longer is documented. [EXPLICIT · MEDIUM] EV-R-20241023-002-a, EV-R-20241106-021-a, EV-R-20250814-029-a

## 17. Trade management

- **Cut or reduce at once** when the break does not follow through: ROKU, IREN, RUN (section 13; KR-0613 in [Risk_Management.md](../Risk_Management.md)). [EXPLICIT · HIGH] EV-R-20241101-015-a, EV-R-20240830-006-a, EV-R-20250301-030-a
- **Trim tiers rather than exit** when the position is heavy and the daily and intraday picture is still good (S-20250724-005 to S-20250724-007). [EXPLICIT · MEDIUM] EV-S-20250724-002-a
- **Add on the next break or base:**
  - M "final add breakdown 15.90" (R-20241212-017);
  - NFE "opening range breakdown 1.68, and 1.60 bouncy ball add".

  See KR-0614 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · MEDIUM] EV-R-20241212-016-a, EV-R-20250909-003-a
- **Re-short each new break while the bias holds** (ENVX, WOLF day 2, case 3). Stop re-shorting when breaks keep failing: ROKU's best trade "may be 64 double top / because so many breakdown turn out failed". [EXPLICIT · MEDIUM] EV-R-20241101-003-a, EV-R-20250911-006-a, EV-R-20241101-019-a
- **Flip when the break fails:**
  - KSS: a bar-high-break long "而唔係不斷9 long 博反彈" (‘rather than blindly going long again and again to gamble on a bounce’);
  - UPS ‘breakdown premarket low short, at the previous day's support flip (反手)’;
  - SNAP: after shorting the 2-minute bar-low break he went long on the failed breakdown and buying tape (TRD-20250430-SNAP-02, "2.5-3k");
  - RGTI: turned long at 9.2.

  Four dates. [EXPLICIT · HIGH] EV-R-20241127-016-a, EV-R-20250201-003-a, EV-R-20250501-055-a, EV-R-20250507-007-a

## 18. Disqualifying conditions

- **A random stock with no short thesis:** "don't stupid try short every day low ... in ramdom stock". [EXPLICIT · HIGH] EV-R-20250401-030-a
- **Down-extended names that gap down further:** "they gap down, but i don't want to trade breakdown already" (R-20250312-015), "unless, they form really really bouncy ball at low" (R-20250312-016). See KR-0113 and CON-101 in [Market_Context.md](../Market_Context.md). [EXPLICIT · HIGH] EV-R-20250312-010-a, EV-R-20250312-012-a, EV-R-20250926-019-a
- **Signs of strength:**
  - the stock will not fall while the market drops (FUBO);
  - all-green tape at the level: LYFT "lyft fucking strong... the tape are all green print almost / I long every dip pullback" (R-20250213-010, R-20250213-011).

  [EXPLICIT · HIGH] EV-R-20250109-011-a, EV-R-20250213-007-a
- **A strong market regime** (February and July 2025, section 4). [EXPLICIT · HIGH] EV-R-20250208-024-a, EV-R-20250710-048-a
- **The move is already spent:**
  - NFE "4.3 去到2.5 都無彈過一次... 一次都無" (‘from 4.3 down to 2.5 without bouncing once... not once’), after which he did not chase the short;
  - day 3 of an over-extended down move.

  See KR-0803 in [Psychology.md](../Psychology.md) and KR-0116 in [Market_Context.md](../Market_Context.md). [EXPLICIT · MEDIUM] EV-R-20250516-018-a, EV-R-20250926-019-a
- **For the bouncy-ball form only:** ‘If it is not a gap down, or a daily over-extended uptrend, I won't look for a bouncy ball breakdown’ (JOBY). [EXPLICIT · MEDIUM] EV-S-20251001-006-a
- **Spread or spike risk too large for a tight stop** (GRPN, FIG, CRML; section 14). [EXPLICIT · MEDIUM] EV-R-20241114-040-a, EV-R-20250905-011-a
- **Daily support directly below.** It is documented only as an exit reason (RGTI 9.2). Whether it blocks an entry is UNKNOWN (searched: "daily support", "room", "support below" together with breakdown labels). [INFERRED · LOW] EV-R-20250507-007-a

## 19. Common execution mistakes

- **Hesitating at the break** (VKTX: ‘look twice and you are slow and it is missed’). [EXPLICIT · MEDIUM] EV-R-20241105-006-a
- **Chasing after the move,** or chasing with a close stop (CRML; NFE at 2.5). Distinct from a planned fast entry on a fresh break; see CON-061 in [Psychology.md](../Psychology.md). [EXPLICIT · MEDIUM] EV-R-20251016-017-a, EV-R-20250516-018-a
- **Shorting a held bid again and again** (RR, 2025-01-16). [OBSERVED · MEDIUM] EV-R-20250117-001-b
- **Expecting a breakdown at a support that holds.** NU (2024-11-14): "I expected bouncy ball short below 14 ... clearly my mistake, I should hit 14.01 long.. when it failed to breakdown". [EXPLICIT · MEDIUM] EV-R-20241115-017-a
- **Closing at random or too early** (SMR, HIMS, PSKY; section 16). [EXPLICIT · MEDIUM] EV-R-20241023-002-a, EV-R-20241106-021-a
- **Poor fills and slippage:** APLD unfilled and then stopped; GRPN; SOUN scalping slippage. [EXPLICIT · HIGH] EV-R-20250416-004-a, EV-R-20241114-040-a, EV-R-20250218-024-a
- **Too small on a clean set-up** (RZLV). [EXPLICIT · MEDIUM] EV-R-20250912-025-a
- **Away from the screen when the alert hit:** PLUG "i turn off my computer already when plug breakdown". [EXPLICIT · MEDIUM] EV-R-20251008-057-a

## 20. Successful historical examples

This table lists Oliver's trades with a documented favourable result. Student trades with results (MRNA 2025-01-13 win, NNOX 2025-02-14 win, HOOD 2025-02-13 loss) are counted in the facts table but not listed, because they are not evidence of Oliver's method. The SNAP win of 2025-04-30 (TRD-20250430-SNAP-02) is counted too, but it was the long on the failed breakdown (section 17). 22 taken trades and 38 unclear trades have no documented result and are not listed.

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-08-22 | SNOW | TRD-20240822-SNOW-01; EV-R-20240823-003-a | IMG-4c5db26629be | Opening range; level 120 | "short, may be 30 second, I earn around 600 usd" (R-20240823-004) | "the easiest trade I take yesterday"; every other trade that day lost (R-20240823-001, R-20240823-005) |
| 2024-09-06 | APLD | TRD-20240906-APLD-01; EV-R-20240909-003-a | IMG-7f00000319c6 | Over-extended stock; first big red bars; entry about 4.81 | "this short around 600 usd" | "Tough Short ... (I didn't expect drop so much)"; "these two trade made my day" |
| 2024-09-23 | LUNR | TRD-20240923-LUNR-01; EV-R-20240924-003-a | IMG-19ff05c8d856 | Day low (child setup) | 6k shares, "enough for me to win 1k" | "not a very big move"; the liquidity allowed 20k-50k shares (R-20240924-005) |
| 2024-09-24 | MNSO | TRD-20240924-MNSO-01; EV-R-20240925-002-a, EV-R-20240925-003-a | IMG-6ca4108f9054 | Day 2; day low (child setup) after a sell-off from the open and a weak bounce (chart record) | Broke about 10:06; sold about 12.79, covered about 12.63 on the same bar (fill marks on his chart; no amount stated) | "MNSO Day 2, Breakdown day low, Bouncy ball short again" |
| 2024-10-31 | ENVX | TRD-20241031-ENVX-01; EV-R-20241101-003-a | IMG-d75ac0d09e2d | Gap down; daily room to 8.2-8.5 | Shorted every bouncy ball and breakdown down a staircase to about 8.2 | "luckily it very weak and work" (R-20241101-007) |
| 2024-10-31 | LI | TRD-20241031-LI-01; EV-R-20241101-012-a | IMG-f51e83677d2a | "Same logic" as ENVX; daily room to 25-24.80 | Shorted the clear intraday support breakdown; took profit at the reclaim of 25 | No grade |
| 2024-11-15 | OKLO | TRD-20241115-OKLO-01; EV-R-20241116-016-a | IMG-8a2f5095fb82 | Premarket low | "easy opening drive breakdown pre market low short", then a capitulation long to 20 | Listed under "What I earned yesterday"; amount not stated |
| 2024-11-18 | IONQ (status unclear) | TRD-20241118-IONQ-01; EV-R-20241119-027-a | IMG-4e78ef1210d4 | Daily breakdown, but the stock was "already over extended" | "lunkily it work" | "just B- trade but result randomly good": he separates the result from the decision quality |
| 2024-12-11 | QUBT | TRD-20241211-QUBT-01; EV-R-20241212-019-a, EV-R-20241212-021-a | IMG-b6071ebe16a0 | Level 6.00 | Most profit taken at the 5.85 flush; the remainder was stopped at 6.00 when price bounced back | "easy 350 usd scalp", although "最後都係唔Work" (‘in the end it didn't work’) |
| 2025-01-30 | UPS | TRD-20250130-UPS-01; EV-R-20250131-008-a, EV-R-20250131-014-a | IMG-c6eda1960a33 | Three written plans before the open; premarket lines 118.15 and 116.91 | Shorted the turn 117 breakdown with a bad fill; covered at 116 | "luckily this is the case" (R-20250131-018); took profit fast because the proper stop at 118 risked more than $1 |
| 2025-02-28 | RUN | TRD-20250228-RUN-01; EV-R-20250301-030-a | IMG-0487b134dff2 | Breakdown; 10k shares | "didn't go immediately, i cut down to 3.6k and eat 7.05" | No grade; reduced size on slow follow-through |
| 2025-05-06 | RGTI | TRD-20250506-RGTI-01; EV-R-20250507-008-a, EV-R-20250507-007-a | IMG-a7be7ba28d34 | SPY falling hard; "i don't think the support can hold" (R-20250507-014) | Shorted early with huge size; took all profit at the 9.2 daily support as SPY turned; then went long | "today bigger pnl" while doing "same thing as normal day" (trade record) |
| 2025-07-11 | OPEN | TRD-20250711-OPEN-01; EV-R-20250714-004-a | IMG-b3248715ae31 | Not stated | "before 10:30 I only do this breakdown and made 1k" | None |
| 2025-08-13 | PSKY | TRD-20250813-PSKY-03; EV-R-20250814-029-a, EV-R-20250814-042-a | IMG-7fb4fbf43641 | Over-extended and turned | "ok, this time is short the breakdown"; two shorts, near 16.8 and near 16.0 by his chart marks (no fills stated; ESC-TB-R-2025-08-a-01) | "if second short can hold, that would be 35k"; "if you spot stock over extended, and turn, you can just stupidly short every breakdown" |
| 2025-09-11 | RZLV | TRD-20250911-RZLV-01; EV-R-20250912-025-a | IMG-09ae66e0658c | Daily over-extended, three big green days closing at the high, gap up and opening drive up | Short on the prior-bar break at about 7.30; covered 7.08 and 6.74; "only play 2400 and earn 1k" | "pecfect picture daily capi + opening drive failed short"; "the sad thing is, i didn't play big enough" |
| 2025-10-14 | BURU | TRD-20251014-BURU-01; EV-R-20251015-003-a, EV-R-20251015-006-a | IMG-673a9699e394, IMG-1503fd7b6902 | Daily spike to about 0.85 on 8 October, then lower highs; gap down; 0.43 was both premarket support and the opening-range low | Broke 0.43 and flushed to about 0.38, then a long green bar back to about 0.41 (chart record) | Result inferred: he speaks of "my win again" right after describing this break (R-20251015-012) |
| 2025-10-20 | HIVE | TRD-20251020-HIVE-01; EV-R-20251021-031-a | IMG-aeacb7811e53 | Short bias; 6.12 premarket support; no tape | Shorted 6.10 with 5k shares; "too fast too dip, eat all near 5.8" | Size kept small because there was no tape |

## 21. Failed historical examples

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-08-29 | IREN | TRD-20240829-IREN-01; EV-R-20240830-005-a, EV-R-20240830-006-a | IMG-527ad2c65f24 | Level 8.80 | "when i short, it didn't drop, i breakeven" | Moved on to "short the top" instead |
| 2024-10-22 | SMR | TRD-20241022-SMR-01; EV-R-20241023-002-a | IMG-3ecf165debad | 17.00 line | Scratch: covered at 17.01 against fills of about 17.00 (fill table) | "today most easiest" yet "I should not close it so randomly.." (R-20241023-006). The set-up was good; the execution failed |
| 2024-10-31 | ROKU | TRD-20241031-ROKU-01; EV-R-20241101-015-a, EV-R-20241101-019-a | IMG-7645a00a69c5 | Not stated | Shorted every breakdown: "some breakeven, some payoff ... then overall become ok" | "so many breakdown turn out failed"; the best trade was perhaps the 64 double top |
| 2024-11-26 | KSS (setup failure; no trade documented) | EV-R-20241127-016-a, EV-R-20241127-022-a | IMG-1b82df226adb | Day low broken at 14.25 and 14.24 | Green prints; the big-volume break bar could not fall | "好多時都見底" (‘often that is the bottom’); only then did he consider a bar-high-break long |
| 2025-01-16 | RR | TRD-20250116-RR-01; EV-R-20250117-001-b | IMG-6af71b8d3de0 | SPY down; RR daily weak; level 2.78 | Many shorts on the 2.78 break, each stopped at 2.80; "no winning trade" that day (R-20250117-002) | "crazy hold bid"; the ideal was long 2.79, then flip short at 2.77 |
| 2025-03-28 | WOLF | TRD-20250328-WOLF-01; EV-R-20250329-021-a | IMG-605d7a771e89 | Not stated | Shorted every breakdown: "almost every breakdown with some kind of failness" | "never mind, not hurt at all / only can't win big"; later went long on the 1.52 break (R-20250329-019) |
| 2025-04-15 | APLD | TRD-20250415-APLD-01; EV-R-20250416-004-a | IMG-f8f026c5ce84 | Opening-drive breakdown | "cant fill, and hit the lowest bid, then stop loss" | "but the idea is good / just this time so bad" (R-20250416-006, R-20250416-007): a sound decision with a bad execution |

## 22. Similar-looking counterexamples

**Boundary with the bouncy ball ([SET-BOUNCY-BALL](SET-BOUNCY-BALL.md), short form).**

- **Shared trigger.** Both setups enter on the break of support. A bouncy ball is defined by what comes before the break: a tight base of small bars pinned to the level after a drop, with a weak bounce that cannot get away from the low. Examples: TIGR "Bouncy ball at day low, breakdown short"; SERV "hold 2-4 min near 14". [EXPLICIT · HIGH] EV-R-20241015-007-a, EV-R-20250218-006-a
- **No base needed for a breakdown short.** The opening-drive break of a premarket low (BEKE), a turn breakdown (UPS) and a prior-bar break (RZLV) all trigger without one. [EXPLICIT · HIGH] EV-R-20241008-018-a, EV-R-20250131-014-a, EV-R-20250912-025-a
- **Labels that name both.** In "bouncy ball breakdown short" (HE, DJT, NFE), the bouncy ball names the set-up and the breakdown names the trigger. Such records sit in both digests: 19 evidence records and 15 trades in this setup's digest carry a bouncy-ball label. [OBSERVED · HIGH] EV-R-20240925-006-a, EV-R-20241030-033-a, EV-R-20250909-003-a
- **Division of content.** Conditions specific to the base belong to [SET-BOUNCY-BALL](SET-BOUNCY-BALL.md):
  - gap down or daily over-extended uptrend only (EV-S-20251001-006-a);
  - failures in a strong market (EV-R-20250208-024-a).

  This entry covers the break, the stop and the management that both share.
- **When he wants the base.** He prefers the bouncy-ball form when the drop into the level is stretched (SERV, APLD). He accepts a plain break when the level gives way fresh and with momentum (case 1). See CON-236. [EXPLICIT · MEDIUM] EV-R-20250416-009-a, EV-R-20251005-043-a

**Other look-alikes:**

| Case | Looked like | Feature that separated it | Evidence |
|---|---|---|---|
| UPS plan 1 (2025-01-30): bounce into premarket resistance, then short | Breakdown short | Entry into the bounce at resistance with the stop at the high is the [bounce short](SET-BOUNCE-SHORT.md); the trade he actually took was the 117 turn breakdown | EV-R-20250131-008-a, EV-R-20250131-014-a |
| FUBO 2025-01-10: "capi to resistance" or "opening range support breakdown" | Breakdown short | One short bias, two entries: into resistance (bounce short) or on the break (breakdown) | EV-R-20250111-003-a, EV-R-20250111-005-a |
| KSS 2024-11-26; NU 2024-11-14; SNAP 2025-04-30; XYZ 2025-05-02 | Day-low or support breakdown | The break failed: green prints, no follow-through, strong rejection. The trade became the long ([SET-SUPPORT-LONG](SET-SUPPORT-LONG.md)) | EV-R-20241127-016-a, EV-R-20241115-017-a, EV-R-20250501-055-a, EV-R-20250504-008-a |
| FUBO 2025-01-08: first break of the prior daily bar low | Daily breakdown short | It would not fall while the market dropped; his signal was a reclaim of $5, a "daily false breakdown, support play" | EV-R-20250109-011-a, EV-R-20250109-014-a |
| UAMY 2025-10-21: ‘first breakdown ... second breakdown’ | Repeated breakdown shorts | Both breaks failed at once, so the sellers were exhausted: a 123 low long ([SET-REVERSAL-PATTERN](SET-REVERSAL-PATTERN.md)) | EV-R-20251022-013-a, EV-R-20251022-020-a |
| BURU 2025-10-22 | Second breakdown short | False breakdown near 0.32, so he went long and was out on a one-second spike; the result is not stated (ESC-TB-R-2025-10-b-01) | EV-R-20251023-019-a |
| QBTS and RGTI 2025-03-19: opening-range breakdowns | [Opening range breakdown](SET-OPENING-RANGE-BREAK.md) | Oliver folds it in: ‘actually just short every intraday support breakdown’ | EV-R-20250320-007-a |
| HTZ 2024-11-13, ZETA 2024-11-20: capitulation then a bar-low break | Breakdown short | The move before was a capitulation spike: a short at the turn of the [capitulation short](SET-CAPITULATION-SHORT.md), using the same 1-minute bar-low entry | EV-R-20241114-048-a, EV-R-20241122-003-a |
| Over-extended gap-down names (March 2025) | Gap-down breakdown short | Down-extended before the gap, so read as exhaustion and a reversal candidate unless "really really bouncy ball at low" (CON-101) | EV-R-20250312-010-a |
| LYFT 2025-02-12, level 12 | Support breakdown | A two-sided plan: a break with volume would mean short; it held above 12 on all-green tape, so he went long on every dip | EV-R-20250213-007-a |
| JOBY 2025-09-30 (rejected); SBUX and SNAP 2025-04-30 | Bouncy-ball breakdown | Not a gap down or a daily over-extended uptrend; no good base expected | EV-S-20251001-006-a, EV-R-20250501-008-a |
| RR 2025-09-25, day 3 | Short in a down-move | Day 3 of an over-extended down move: "don't chase shorting" | EV-R-20250926-019-a |

## 23. Missed opportunities

All 11 trades with status `missed` are listed. Results are as described by Oliver or the chart record; none has a P&L.

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-10-02 | TIGR | TRD-20241002-TIGR-01; EV-R-20241003-015-a | IMG-6b7668209570 | Daily capitulation; consolidation low about 7.9 (chart record) | Consolidation low broke at about 11:05 (chart record) | "this is what I missed" |
| 2024-10-14 | TIGR | TRD-20241014-TIGR-01; EV-R-20241015-007-a | IMG-02e91462366b | Flat base just above the day low | Base broke at about 12:16 (chart record) | "Bouncy ball at day low, breakdown short ... this is super easy..." |
| 2024-10-22 | OKLO | TRD-20241022-OKLO-01; EV-R-20241023-011-a | IMG-31483262db73 | Daily over-extended; premarket range | Breakdown of the premarket range | "good but outside my normal easy money playbook" |
| 2024-10-29 | DJT | TRD-20241029-DJT-01; EV-R-20241030-033-a | IMG-f90f65d8e357 | Bouncy ball | "this breakdown very powerful ... $4 move" | "very classic bouncy ball breakdown" |
| 2024-10-29 | CPRI | TRD-20241029-CPRI-01; EV-R-20241030-003-a | - | Day 3 still consolidating near the day-1 and day-2 lows | Not stated in the records read | A Day-3 rule: look for the breakdown |
| 2024-11-04 | VKTX | TRD-20241104-VKTX-01; EV-R-20241105-005-a | IMG-4a5fd595aaf2 | Flat area after a gap up (chart record) | "一break就行左好遠" (‘once it broke it went very far’) | "算係我平時打開既breakdown short" (‘counts as the breakdown short I normally play’); he did not chase |
| 2024-11-07 | LYFT | TRD-20241107-LYFT-01; EV-R-20241108-025-a | IMG-e5e4560a3c00 | Gap up, then lower highs on the back side | Many lower-high breakdowns | ‘Instead I missed LYFT's many lower-high breakdowns’ |
| 2024-11-13 | ZI | TRD-20241113-ZI-02; EV-R-20241114-029-a | IMG-314690fd11e5 | The second, real day-low break | Could not get a fill | "the only problem is so tough to fill share" |
| 2024-11-18 | NU | TRD-20241118-NU-01; EV-R-20241119-024-a | IMG-47df616305aa | $14 daily support on his watchlist | Broke $14 | "Easy play that i missesd ... (watchlist called)" |
| 2025-02-14 | SERV | TRD-20250214-SERV-01; EV-R-20250218-006-a | IMG-cbfb928559c8 | Drop from 15.50 to 14 judged over-extended; he wanted a 2-4 minute base | "this one just breakdown 14, and i missed that one" | "i don't mind if i wont chase and the stock keep going / it was what it was" |
| 2025-10-07 | PLUG | TRD-20251007-PLUG-01; EV-R-20251008-057-a | IMG-8e0f6a140f06 | Alert set for a long time | Broke down after he had switched off | Statement only |

## 24. Exceptions and discretionary variations

- **Anticipating the break.** On 2025-05-06, with SPY dumping, he shorted OGN and RGTI "far before the breakdown" (R-20250507-012) with huge size (CON-239). [EXPLICIT · MEDIUM] EV-R-20250507-008-a
- **"Chase short fast" as a planned play at the open** (UPS plan 3). This differs from chasing an extended move; see CON-061 in [Psychology.md](../Psychology.md). [EXPLICIT · MEDIUM] EV-R-20250131-008-a
- **Shorting a premarket-support break without tape confirmation,** with reduced size (HIVE). [EXPLICIT · MEDIUM] EV-R-20251021-031-a
- **A smaller position when the move is stretched,** instead of waiting for a base (SOUN; IONQ graded B-). [EXPLICIT · MEDIUM] EV-R-20250218-024-a, EV-R-20241119-027-a
- **Day-2 scalps of every range-low break** (WOLF 2025-09-10). [EXPLICIT · MEDIUM] EV-R-20250911-006-a
- **"Short every possible setup" in a one-sided daily state.** Bounce shorts and breakdown shorts are mixed on the same stock (FUBO 2025-01-10; NFE 2025-09-08 "either pullback or breakdown"). See KR-0112 in [Market_Context.md](../Market_Context.md). [EXPLICIT · MEDIUM] EV-R-20250111-003-a, EV-R-20250909-009-a
- **Using a signal ticker** (FXI, NVDA) to decide when to start shorting a group. [EXPLICIT · MEDIUM] EV-R-20250405-008-a, EV-R-20250128-016-a
- **Lance's hold-to-the-end style** ("short big at 10 and hold the end") is described, not practised. Oliver's own exits are mostly quick (section 16). [EXPLICIT · MEDIUM] EV-R-20241220-020-a
- **Provenance.** "Short every breakdown" is borrowed from Lance: he calls it a "lance" setup and posts Lance's charts. It is also Oliver's own practice, in his own trades on ENVX (2024-10-31), ROKU, QBTS and RGTI (2025-03-19), WOLF and PSKY. This answers ESC-TB-R-2025-01-b-01. [EXPLICIT · HIGH] EV-R-20250130-009-a, EV-R-20241101-003-a, EV-R-20250320-004-a, EV-R-20250329-021-a

## 25. Evolution over time

Oliver evidence records by month: 2024-08 6, 09 9, 10 18, 11 16, 12 5, 2025-01 17, 02 4, 03 7, 04 6, 05 5, 06 2, 07 1, 08 3, 09 15, 10 11. Trades (all statuses) by month: 5, 8, 21, 12, 4, 10, 5, 5, 9, 5, 4, 1, 2, 8, 8.

- **August-September 2024: first uses.**
  - "Easiest Play: VIPS Short Day low breakdown" (trading date 2024-08-20) and SNOW's opening-range breakdown.
  - The APLS four-step premarket-support checklist (2024-09-20).
  - His opinion that breakdowns win more often (2024-09-24).

  EV-R-20240821-002-a, EV-R-20240823-003-a, EV-R-20240922-001-b, EV-R-20240925-018-a
- **October-November 2024: the busiest period.**
  - Chinese names broke down during the sector slide.
  - "short every breakdown" first appears in his own trades (ENVX, ROKU).
  - A daily over-extended breakdown was still "outside my normal easy money playbook" (OKLO, 2024-10-22).
  - The 1-minute bar-low entry on capitulations (2024-11-13) and the KSS warning (2024-11-26).

  EV-R-20241008-036-a, EV-R-20241101-003-a, EV-R-20241023-011-a, EV-R-20241114-048-a, EV-R-20241127-016-a
- **January 2025: the daily framework.**
  - The back side is defined by the prior daily bar low (Lance), with "short every possible break" once biased.
  - "stupid lance short every breakdown setup" plus the right-stock premise.
  - The daily over-extended breakdown, outside his playbook in October, is now central. A new principle, learned from Lance.

  EV-R-20250106-001-a, EV-R-20250108-008-a, EV-R-20250130-009-a
- **February-March 2025: restraint.**
  - Wait for a base when stretched (SERV).
  - A strong market made shorts harder.
  - Down-extended gap-down names were dropped (CON-101).
  - The rule was restated for daily over-extended names (QBTS, RGTI), and WOLF's breakdowns kept failing.

  EV-R-20250218-006-a, EV-R-20250208-024-a, EV-R-20250312-010-a, EV-R-20250320-004-a, EV-R-20250329-021-a
- **April-May 2025.**
  - The FXI-led Chinese sell-off.
  - "pick the right stock" repeated eight times, with "don't ... short every day low ... in ramdom stock".
  - SNAP's failed breakdown flipped long.
  - SPY-driven early shorts.

  EV-R-20250405-008-a, EV-R-20250401-030-a, EV-R-20250501-055-a, EV-R-20250507-008-a
- **June-August 2025: few records** (2, 1 and 3). This matches his July reading of a "long, capi opp market". The gap looks like a regime effect rather than a change of method. EV-R-20250710-048-a
- **September-October 2025: back to frequent use, with more structure.**
  - Prior-bar breakdowns (RZLV, WWR).
  - "short every possible short setup" on a weak daily (NFE).
  - The gap framework, cases 1 and 3 (posted 2025-10-04).
  - The stage model.
  - The 123 low as the reversal after two failed breakdowns.

  EV-R-20250912-025-a, EV-R-20250909-009-a, EV-R-20251005-043-a, EV-R-20251005-049-a, EV-R-20251024-004-a, EV-R-20251022-013-a
- **Overall.** The core (short bias first, then the break of support) is stable from August 2024 to October 2025. The selection premise and the daily turn framework were stated explicitly from January 2025. The over-extension restraint appears from November 2024 (IONQ) and is explicit in February-April 2025. [INFERRED · MEDIUM]

## 26. Supporting evidence references

- EV-R-20250108-008-a: short bias first, then "short every possible break" (2025-01-07)
- EV-R-20250130-009-a: weak stock with huge potential; "stupid lance short every breakdown setup"
- EV-R-20250130-023-a: "just short 9 the day low breakdown ... you need to find the Right stock"
- EV-R-20250401-030-a: "pick the right stock"; not every day low in a random stock
- EV-R-20241003-004-a: daily capitulation plan 2, "breakdown any support"
- EV-R-20240922-001-b: APLS four-step premarket-support checklist
- EV-R-20241114-048-a: 1-minute bar-low entry on capitulations
- EV-R-20250320-007-a: an opening-range breakdown is "just short every intraday support breakdown"
- EV-R-20250321-010-a: daily plus intraday breakdown "all are align"
- EV-R-20240925-018-a: thesis; falls are faster than rises (opinion)
- EV-R-20241127-016-a and EV-R-20241127-022-a: repeated day-low breaks that cannot fall
- EV-R-20250109-011-a: "should go down, but not going down -> strong"
- EV-R-20241101-015-a: "if no momentum I just cut it so fast" (R-20241101-021)
- EV-S-20250724-002-a: hold until price comes back above the breakdown price; trim tiers
- EV-R-20250218-006-a and EV-R-20250416-009-a: wait for a base after a stretched drop
- EV-R-20250312-010-a: no breakdown on down-extended gap-down names
- EV-R-20250329-021-a: WOLF, every breakdown failed at small cost
- EV-R-20250131-014-a: UPS turn breakdown, the fill and the 118 stop
- EV-R-20251005-043-a: gap case 1
- EV-R-20250117-024-a: a false breakdown is the shorts' cover signal

## 27. Confidence and limitations

| Area | Confidence | Reason |
|---|---|---|
| Definition and levels | HIGH | Named on 80 trading dates; direct statements checked in the original messages |
| Mandatory conditions (bias, right stock, level break) | HIGH | Stated on 2025-01-07, 2025-01-28 and 2025-03-31, with the earlier APLS checklist; plans described from decision time (UPS, QBTS, FUBO) |
| Optional confirmation (volume, tape, alignment) | MEDIUM | Several explicit remarks, but no fixed rule; the tape question went unanswered |
| Entry trigger and timing | HIGH | Many taken trades with decision-time descriptions (BEKE, MSTR, UPS, HIVE, SNAP) |
| Invalidation and stops | MEDIUM | Consistent ‘cut if no momentum’ across three dates; stop placement varies by form (CON-238) |
| Profit-taking and management | MEDIUM | Examples are consistent but few; no rule for when to hold longer |
| Examples and outcomes | LOW | 26 of 108 trades have a documented result; reviews select memorable cases; no P&L statistics |

Limitations:

- 93 of 127 Oliver records are after the fact.
- Many records are hindsight lists of "easy money", which overweight successes.
- Lance's charts are teaching material, not Oliver's trades.
- Some reconstructions rest on marks on his charts, not on stated prices: MNSO on his fill marks (ESC-VB-R-2024-09-b-01), PSKY on his hand-drawn letters (ESC-TB-R-2025-08-a-01).
- Records shared with the bouncy-ball digest are counted in both.

<!-- later-evidence:start setup -->
## 28. Later evidence (December 2025 to June 2026)

Sections 1 to 27 rest on evidence up to 30 November 2025. This section adds what came after the framework was frozen. Some stock-days below are replay cases, so do the [blind replays](../../04_Manual_Mastery/Replay_Exercises/README.md) first.

**The conditions of section 9, compared with the later months** (full table: [Holdout_Rule_Check.md](../../06_Validation/Holdout_Rule_Check.md)):

| No. | Condition, first words | Later | What was seen | Evidence |
|---|---|---|---|---|
| 1 | A short bias formed before the break, from the daily chart, news or the premarket: - when you … | held and extended, on three or more dates | Bias is formed first from the daily chart and gap, then he trades breaks: "short every possible setup" (TPET, 4 March, credited to Lance). New: Bias can also come from modelling trapped breakout buyers' stops (TME, DVLT) or from SPY breaking down intraday and daily together. | EV-R-20260305-013-a, EV-R-20260305-019-a, EV-R-20260318-009-a |
| 2 | The right stock (section 5; KR-0214 in Stock_Selection.md). Stated on 2025-01-28 and … | held, on three or more dates | Name choice matters: IRBT was A+ because bankrupt, TPET had failed repeatedly, and after SPY breaks he looks for stocks to chase down. | EV-R-20251217-002-a, EV-R-20260305-003-a, EV-R-20260213-009-a |
| 3 | A defined support level and an actual break of it. The entry comes on the break, unlike the … | held, on three or more dates | Breaks of defined levels: GUTS premarket range, SIDU 4.8 premarket low, DVLT 0.78 flat support, IRBT premarket low, MVIS 0.68 range low, SIDU day low. | EV-R-20260130-008-a, EV-R-20260421-006-a, EV-R-20260320-010-a |

**Later rules that bear on it:** KR-1300 Place first: level held, or air below ([Support_After_a_Fall.md](../Support_After_a_Fall.md)); KR-1302 No new short into a fast leg ([Support_After_a_Fall.md](../Support_After_a_Fall.md)); KR-1306 Room: short towards the next level, not at it ([Support_After_a_Fall.md](../Support_After_a_Fall.md)); KR-1307 Weak premarket at the low: short the opening break ([Support_After_a_Fall.md](../Support_After_a_Fall.md)); KR-1339 When the index breaks down, search for bases that break ([Later_Evidence.md](../Later_Evidence.md)).

**Later trades with a label of this setup:** 16 (unclear 11, taken 2, missed 1, watched 1, rejected 1). Results of the trades taken: win 2. Results are what he posted, not a sample of all his trades.

| Date | Stock | Side | Status | Result | Trade | Charts |
|---|---|---|---|---|---|---|
| 2025-12-11 | WVE | short | unclear | – | TRD-20251211-WVE-01 | IMG-c4b0114232ab |
| 2025-12-22 | DVLT | short | unclear | – | TRD-20251222-DVLT-01 | IMG-35c6acea0854 |
| 2026-01-29 | GUTS | short | taken | win | TRD-20260129-GUTS-01 | IMG-868a1d6874ab, IMG-5d580f303b7c, IMG-624217c8cdac |
| 2026-02-04 | ASST | short | unclear | – | TRD-20260204-ASST-01 | IMG-db0cb596982a |
| 2026-02-05 | FFAI | short | unclear | – | TRD-20260205-FFAI-01 | IMG-b12f322315f2, IMG-9491e7938dce |
| 2026-02-06 | COTY | short | unclear | – | TRD-20260206-COTY-01 | IMG-f0ab2c2e02fe |
| 2026-02-10 | UPWK | short | unclear | – | TRD-20260210-UPWK-01 | IMG-5e4b19cc3662 |
| 2026-02-12 | INFY | short | unclear | – | TRD-20260212-INFY-01 | IMG-99612865ca23 |
| 2026-03-04 | TPET | short | unclear | – | TRD-20260304-TPET-01 | IMG-e7cf9ab3b6f4, IMG-f30b7a9b7387, IMG-814c5c228000 |
| 2026-03-05 | MVIS | short | missed | – | TRD-20260305-MVIS-02 | IMG-58280f3cba37 |
| 2026-03-09 | OLMA | short | watched | – | TRD-20260309-OLMA-02 | IMG-d1df3fb4179e, IMG-bfc79d425327 |
| 2026-03-10 | ORBS | short | rejected | – | TRD-20260310-ORBS-01 | IMG-ee8c8561e393 |
| 2026-03-19 | DVLT | short | taken | win | TRD-20260319-DVLT-01 | IMG-fc118e2ca69d, IMG-054af257477e, IMG-c449bed42654 |
| 2026-04-17 | NFLX | short | unclear | – | TRD-20260417-NFLX-01 | IMG-18b59471a5bb, IMG-e83812389c7d |
| 2026-04-20 | SIDU | short | unclear | – | TRD-20260420-SIDU-01 | IMG-958dfa0df1a7 |
| 2026-04-22 | FFAI | short | unclear | – | TRD-20260422-FFAI-01 | IMG-e2a27fca76dc, IMG-5d2914e7a97e |
<!-- later-evidence:end setup -->

## Contradictions

### CON-236 · "Short every possible break" versus waiting for a base after a stretched drop

- **Position A:** "when you form the short bias ... just as lance, short every possible break" (SERV, 2025-01-07). "if you spot stock over extended, and turn, you can just stupidly short every breakdown" (2025-08-13). EV-R-20250108-008-a, EV-R-20250814-042-a
- **Position B:** on the same stock, SERV (2025-02-14), "this drop from 15.50, drop to 14, I consider some how over extended / i want it form bouncy ball, hold 2-4 min near 14". On APLD (2025-04-15), "already super over extended for me / i need it bouncy ... don't do stupid thing". SOUN was shorted only small for the same reason. EV-R-20250218-006-a, EV-R-20250416-009-a, EV-R-20250218-024-a
- **Possible explanation:** the two positions answer different questions (a setup difference). Position A is the daily-bias dial, the stance of shorting every break once the stock has turned. Position B is an intraday quality gate: when the last leg into the level is already stretched, he wants a base first or trades smaller. IONQ's "already over extended ... B- trade" (2024-11-18) shows the gate before it was stated. EV-R-20241119-027-a
- **Status:** EXPLAINED.

### CON-237 · ‘Short breakdown higher win rate’ versus a record of failed breakdowns

- **Position A:** "that why short breakdown I think higher win rate" (2024-09-24), as an opinion. EV-R-20240925-018-a
- **Position B:** documented failures:
  - ROKU "so many breakdown turn out failed" (2024-10-31);
  - KSS repeated breaks that cannot fall (2024-11-26);
  - RR stopped repeatedly (2025-01-16);
  - WOLF "almost every breakdown with some kind of failness" (2025-03-28);
  - IREN breakeven (2024-08-29).

  EV-R-20241101-019-a, EV-R-20241127-016-a, EV-R-20250117-001-b, EV-R-20250329-021-a, EV-R-20240830-006-a
- **Possible explanation:**
  - The win-rate claim cannot be tested: 82 of 108 trades have no documented result, and reviews select their cases.
  - His later insistence that the stock matters more than the pattern (2025-01-28, 2025-03-31) suggests he no longer relied on the pattern alone.
- **Status:** OPEN.
- **Later evidence:** still open. Later reviews show both clean breakdowns and false ones. They are selected cases, so the win-rate claim remains untested. EV-R-20260319-014-a, EV-R-20251217-027-a, EV-R-20260418-010-a

### CON-238 · Stop on the bar high versus holding until the level is reclaimed

- **Position A:** tight bar stops. "1 min bar high for stop" (GRPN, 2024-11-13). "ride with 2 min bar high" (APLD, 2025-04-15). "if no momentum I just cut it so fast" (ROKU). EV-R-20241114-040-a, EV-R-20250416-009-a, EV-R-20241101-015-a
- **Position B:** "if something look very good daily + intraday, then i will hold until it come back above breakdown price" (2025-07-23 Q&A). QUBT's remainder was stopped only at the 6.00 level. EV-S-20250724-002-a, EV-R-20241212-021-a
- **Possible explanation:**
  - Oliver names the condition himself: a level-reclaim stop applies when the daily and intraday picture is strong, and to a small remainder after profit is banked.
  - Bar stops apply to the initial position and to capitulation-type breaks.
  - This matches the split in KR-0608 and KR-0609 in [Risk_Management.md](../Risk_Management.md).
- **Status:** EXPLAINED.

### CON-239 · Short the confirmed break versus short before the break

- **Position A:** wait for the break.
  - UPS "if really breakdown 117.00, I hope it really go down and don't look back" (2025-01-30).
  - ECX "just fucking short the breakdown" (2025-03-28).
  - HIVE shorted the break of 6.12 "hoping the momentum come in" (2025-10-20).

  EV-R-20250131-017-a, EV-R-20250329-013-a, EV-R-20251021-031-a
- **Position B:** "i short very very earily and expect to breakdown / so i got huge size", "far before the breakdown" (OGN and RGTI, 2025-05-06). EV-R-20250507-008-a
- **Possible explanation:**
  - Index momentum (SPY panic) is the documented reason for anticipating.
  - It appears on one date as a discretionary variation, not a new rule.
  - The index-turn exit in the same session is logged as CON-104 in [Market_Context.md](../Market_Context.md).
- **Status:** EXPLAINED.

### CON-240 · Volume at the break: confirmation or warning

- **Position A:** a volume spike at the break supports the short and the hold:
  - LYFT "if you break down 12 with vol, then i go for short mindset" (2025-02-12);
  - CRCL "the vol spike when breaking out and momentum come in" (2025-06-24);
  - "also, if the vol spike when breaking out" (2025-07-23).

  EV-R-20250213-007-a, EV-R-20250703-005-a, EV-S-20250724-002-a
- **Position B:** KSS "Big Vol Breakdown / 但都跌唔落" (‘but still could not fall’, 2024-11-26), the bar that told him the stock was bottoming. EV-R-20241127-022-a, IMG-1b82df226adb
- **Possible explanation:**
  - Volume counts only together with the response that follows. Heavy volume with follow-through confirms the break.
  - Heavy volume met by green prints and no further drop shows absorption.
  - This fits his post-failure rule: a weak bounce near the low means still weak; a strong rejection means strong (EV-R-20250504-008-a).
- **Status:** EXPLAINED.

Related contradictions logged elsewhere, not repeated here:

- CON-101: gap-down breakdowns; answers ESC-TB-R-2025-03-a-01.
- CON-104: index drop.
- CON-061: chasing.
- CON-005: which day to attack after a daily turn.

## Related documents

- [SET-DAY-LOW-BREAKDOWN](SET-DAY-LOW-BREAKDOWN.md) (child)
- [SET-BOUNCY-BALL](SET-BOUNCY-BALL.md)
- [SET-BOUNCE-SHORT](SET-BOUNCE-SHORT.md)
- [SET-OPENING-RANGE-BREAK](SET-OPENING-RANGE-BREAK.md)
- [SET-SUPPORT-LONG](SET-SUPPORT-LONG.md)
- [SET-CAPITULATION-SHORT](SET-CAPITULATION-SHORT.md)
- [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md)
- [SET-REVERSAL-PATTERN](SET-REVERSAL-PATTERN.md)
- [Setup_Taxonomy.md](../Setup_Taxonomy.md)
- [Market_Context.md](../Market_Context.md)
- [Stock_Selection.md](../Stock_Selection.md)
- [Risk_Management.md](../Risk_Management.md)
- [Psychology.md](../Psychology.md)
