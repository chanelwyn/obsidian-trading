---
title: Day low breakdown
type: setup
setup_id: SET-DAY-LOW-BREAKDOWN
direction: short
family: continuation_break
task_id: P5-ENC-C2
generated_by: methodology-researcher
status: final
version: 1.0
phase: 5
holdout_status: pre_freeze
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
confidence: MEDIUM
tags: [oliver-research, setup]
---

# Day low breakdown (SET-DAY-LOW-BREAKDOWN)

This is the [breakdown short](SET-BREAKDOWN-SHORT.md) in which the broken level is the session's day low, usually the low printed in the opening flush. Oliver shorts the first break of that low after a failed bounce, and in a weak or back-side stock he shorts every later break as well. He says he likes the trade ("我本身都係鐘意short day low breakout", ‘I myself like shorting day-low break[down]s’). In the same breath he warns that stocks which break the day low several times, get green prints and cannot fall are often bottoming. He also insists that it only works on the right stock: "don't stupid try short every day low ... in ramdom stock". Everything not listed here is as in the [parent entry](SET-BREAKDOWN-SHORT.md).

| Field | Value |
|---|---|
| Direction | short |
| Family | continuation_break |
| Parent / children | Parent [SET-BREAKDOWN-SHORT](SET-BREAKDOWN-SHORT.md); no children. Shares the day-low base with [SET-BOUNCY-BALL](SET-BOUNCY-BALL.md) (section 22) |
| Period seen | Trading dates 2024-08-20 to 2025-10-03. The last concrete case is NUAI on 2025-09-30; the general rule was posted on 2025-10-04 ET |
| Evidence (Oliver / all) | 18 / 21 records (3 student) on 16 trading dates. 5 decision-time accounts (DURING_EXECUTION), 13 retrospective |
| Trades | 13 on 12 trading dates: taken 6, unclear 3, watched 2, missed 1, hypothetical 1. All short |
| Trades with a documented result | 2 of 13 (LUNR and MNSO, wins). 11 have no documented result |
| Chart records | 20: 2-minute 15, 2-minute plus daily 3, daily 1, hand-drawn schematic 1. Platform DAS 13 |
| Overall confidence | MEDIUM. Named on many dates and used during the session, but only two documented results, and most day-low-specific conditions are retrospective |

Counts come from a script run over `08_Intermediate/Synthesis/setup_DAY-LOW-BREAKDOWN.tsv`. Several day-low statements found by text search are cited below but sit outside that digest (for example EV-R-20250401-030-a, EV-R-20241220-027-a, EV-R-20250504-008-a). The parent digest also holds day-low records that the child's label pattern misses, such as EV-R-20250111-007-a.

## 1. Setup name

- Day low breakdown: short the break of the regular session's day low. Oliver's labels:
  - "Day low breakdown";
  - "Breakdown day low";
  - "just short the day low";
  - "short every break day of low".

  [EXPLICIT · HIGH] EV-R-20240821-002-a, EV-R-20240924-003-a, EV-R-20241114-026-a, EV-R-20251005-049-a
- **Other lows belong to the parent.** The prior day's low ("day1 low breakdown", JBLU) and the premarket low are parent forms, not this one. [OBSERVED · HIGH] EV-R-20241031-004-a, EV-R-20241008-018-a

## 2. Alternative terminology

- **Labels by ticker:**
  - "Easiest Play: VIPS Short Day low breakdown";
  - "Breakdown Day low Short" (LI);
  - "Short the breakdown day low" (LUNR);
  - "Day 2, Breakdown day low, Bouncy ball short again" (MNSO);
  - "then 4.20 day low breakdown" (QBTS);
  - "LAES; breakdown day low".

  [EXPLICIT · HIGH] EV-R-20240821-002-a, EV-R-20240829-003-b, EV-R-20240924-003-a, EV-R-20240925-002-a, EV-R-20241212-011-a, EV-R-20250116-046-a
- **Lance's wording, as Oliver reports it:**
  - "just short 9 the day low breakdown" ("9" is a Cantonese intensifier, roughly ‘just, blindly’, R-20250130-023);
  - "daily capi + intraday breakdown day low" (PONY);
  - for over-extended stocks Lance shorts the failed capitulation or the bouncy-ball breakdown, "or even any day low he will try".

  [EXPLICIT · MEDIUM] EV-R-20250130-023-a, EV-R-20250514-009-a, EV-R-20250111-007-a
- **Variant wordings:**
  - In Cantonese text he writes "short day low breakout" for the downside break (R-20241127-016).
  - His deck label "Daily over extended Breakdown Day low 13 Short A+" (TIGR, 2024-10-07) means the day-low break at the $13 level: "The Second one is breakdown TIGR 13 short / when kweb is weak" (R-20241008-026 to R-20241008-028).

  [EXPLICIT · MEDIUM] EV-R-20241127-016-a, EV-S-20241214-002-f, EV-R-20241008-026-a

## 3. Underlying trading thesis

As in the [parent entry](SET-BREAKDOWN-SHORT.md), plus:

- **A personal preference, with a caveat attached:** "我本身都係鐘意short day low breakout" (‘I myself like shorting day-low break[down]s’), followed at once by the bottoming warning in section 13. [EXPLICIT · MEDIUM] EV-R-20241127-016-a
- **The back-side reading (case 3):** a gap up that does not run means the "back side is on", so every break of the day low is a short. [EXPLICIT · MEDIUM] EV-R-20251005-049-a, EV-R-20251005-069-a

## 4. Suitable market environment

As in the [parent entry](SET-BREAKDOWN-SHORT.md), plus:

- **A leader's day low can be the market signal.** On 2025-01-27 he wrote during the session: ‘Otherwise my mindset is mainly to wait for NVDA bouncy ball to break day low, then short everything I can’. The level was the "123 area pre market low, open price low, intraday support". See KR-0107 in [Market_Context.md](../Market_Context.md). [EXPLICIT · HIGH] EV-R-20250128-016-a, EV-R-20250128-020-a

## 5. Stock selection requirements

As in the [parent entry](SET-BREAKDOWN-SHORT.md) (KR-0214 in [Stock_Selection.md](../Stock_Selection.md)), plus:

- **The right stock comes first, stated for day lows in particular:**
  - "just short 9 the day low breakdown / don't make it complex / but 前題 of course you need to find the Right stock" ("前題" = premise, 2025-01-28);
  - "don't stupid try short every day low or long every day high in ramdom stock this is stupid" (2025-03-31).

  Both checked in the original messages. [EXPLICIT · HIGH] EV-R-20250130-023-a, EV-R-20250401-030-a
- **Contexts in his documented cases:**
  - Day 2 (MNSO);
  - a daily capitulation (PONY);
  - a daily gap up that held below $5 (LAES, "i expect may be can come back to 4");
  - a gap up with no run (BITF, NUAI, case 3);
  - Lance's examples of a daily rollover and gap down (AOS, CORT, GE).

  [EXPLICIT · MEDIUM] EV-R-20240925-002-a, EV-R-20250514-009-a, EV-R-20250116-046-a, EV-R-20251005-057-a, EV-R-20250130-017-a
- **The VIPS selection notes are a student's.** The ‘gap down through daily support, lowered guidance’ reasoning in the VIPS write-up was written by a student, not by Oliver (EV-S-20250226-001-e, UNVERIFIED). Oliver's own VIPS line is the label only. See the escalation answer for ESC-DB-S-05-01. [UNVERIFIED · LOW] EV-S-20250226-001-e, EV-R-20240821-002-a

## 6. Higher-timeframe context

As in the [parent entry](SET-BREAKDOWN-SHORT.md), plus:

- **Daily failure plus intraday day low.** PONY (2025-05-13): the daily bar opened above the 18.98 line, failed back below it, and the intraday day low (about 18.43) then broke. These are Lance's terms, used by Oliver in hindsight. [EXPLICIT · MEDIUM] EV-R-20250514-009-a, IMG-5ed96f319431, IMG-4dea6c7085f6
- **Multi-day lows reinforce the day low.** QBTS on its back side opened near the two-day bar low at 8.5, with the prior close near its day low: "if today open and breakdown this area, may be down trend day". The posting time leaves the session date uncertain. [EXPLICIT · MEDIUM] EV-R-20250106-004-a

## 7. Intraday structure

- **First break after a failed bounce.** An opening flush sets the first low. A bounce then fails below VWAP or the EMA, price returns to the low and breaks it:
  - VIPS: low about 12.17, bounce to about 12.6, break around 10:28-10:32 ET;
  - QBTS: flush to about 4.2, bounce to about 4.45, break of the 4.21 base (chart record);
  - PONY: break of about 18.43 around 09:46-09:48 ET.

  [OBSERVED · MEDIUM] IMG-e68100da775b, IMG-2aa47aefd2e7, IMG-4dea6c7085f6
- **A base at the day low,** which is the bouncy-ball form: MNSO "Breakdown day low, Bouncy ball short again"; TIGR's flat base just above the day low (2024-10-14). [EXPLICIT · MEDIUM] EV-R-20240925-002-a, EV-R-20241015-007-a
- **Case 3.** Gap up, then a choppy sideways top with no further run, then successive day-low breaks. His schematic marks "short" at two breaks. The BITF and NUAI charts carry two red circles each at step breaks (chart records). [EXPLICIT · MEDIUM] EV-R-20251005-049-a, IMG-a8900e6e4e7b, IMG-c5d457faac00, IMG-5d875ac8b630
- **The grind.** RGTI (2024-12-19): "this downmove 有D難.. / 因為佢呢個period不斷breakdown day low然後bounce little bit then drop" (‘this down-move is somewhat hard, because in this period it kept breaking the day low, bouncing a little, then dropping’). [EXPLICIT · MEDIUM] EV-R-20241220-027-a

## 8. Visual recognition characteristics

As in the [parent entry](SET-BREAKDOWN-SHORT.md). I opened VIPS (IMG-e68100da775b), PONY (IMG-4dea6c7085f6) and the case-3 schematic (IMG-a8900e6e4e7b).

- **The level and the break bar.** A red horizontal line at the first low and a red circle on the break bar. The break bar is long and red, and volume rises into it (VIPS's largest late-morning volume bar sits at the break). Price is below VWAP and the 10 EMA. [OBSERVED · MEDIUM] IMG-e68100da775b, IMG-4dea6c7085f6
- **Outcome visible.** The captures were taken after the move: the status lines read 12:26 ET (VIPS) and 11:12 ET (PONY). Among the 20 chart records, 16 show the outcome. [OBSERVED · HIGH] IMG-e68100da775b, IMG-4dea6c7085f6
- **The case-3 schematic.** A rise, then "Gap", a choppy flat top, "short" at the first break, a small base, and "short" at the next break. [OBSERVED · HIGH] IMG-a8900e6e4e7b

## 9. Mandatory conditions

As in the [parent entry](SET-BREAKDOWN-SHORT.md): a short bias formed first, the right stock, and an actual break of the level, here the day low. The right-stock condition is stated twice for day lows specifically (section 5). [EXPLICIT · HIGH] EV-R-20250130-023-a, EV-R-20250401-030-a

## 10. Optional confirmation

- **A tight base at the low** (bouncy ball) or a lower-high bounce before the break: NVDA "lower high bouncy ball"; MNSO. [EXPLICIT · MEDIUM] EV-R-20250128-020-a, EV-R-20240925-002-a
- **The day low coinciding with other lows:** NVDA's "123 area" of premarket low, open price low and intraday support. [EXPLICIT · MEDIUM] EV-R-20250128-020-a
- **A daily-chart reason** (PONY daily capitulation; LAES's daily gap held below $5). [EXPLICIT · MEDIUM] EV-R-20250514-009-a, EV-R-20250116-046-a

## 11. Entry triggers

- **The first break of the day low:**
  - "Short the breakdown day low" (LUNR, during the session);
  - "just short the day low" (ZI);
  - "breakdown day low 10.80 area" (SOUN).

  [EXPLICIT · HIGH] EV-R-20240924-003-a, EV-R-20241114-026-a, EV-R-20250218-024-a
- **Every later break:** JBLU "also day low breakdown short again" after a bounce (circle near 5.93 at about 09:54); MNSO "Bouncy ball short again"; case 3 "short every break day of low". [EXPLICIT · MEDIUM] EV-R-20241031-007-a, EV-R-20240925-002-a, EV-R-20251005-049-a
- **Variant: into the bounce near the low.** ZI "I remember I also short so many around 10.68 bounce area / but i take profit near 10.50" (R-20241114-032, R-20241114-033). This is closer to a bounce short. [EXPLICIT · MEDIUM] EV-R-20241114-029-a

## 12. Entry timing

- **Mostly early in the session:** PONY about 09:46, VIPS about 10:28, LUNR's marked leg about 10:28, and SOUN's red bars through the line at about 09:36-09:38 (chart records and my own reading). [OBSERVED · MEDIUM] IMG-4dea6c7085f6, IMG-e68100da775b, IMG-19ff05c8d856, IMG-ede3539759c1
- **All day in case 3:** BITF trended down into the afternoon; NUAI stepped down to about 12:40 (chart records). [OBSERVED · MEDIUM] IMG-c5d457faac00, IMG-5d875ac8b630
- **The real break can be the hardest to fill.** ZI: "the only problem is so tough to fill share / second breakout, I can't get fill / most make from the first breakdown". [EXPLICIT · MEDIUM] EV-R-20241114-029-a

## 13. Invalidation conditions

As in the [parent entry](SET-BREAKDOWN-SHORT.md), plus two rules specific to the day low:

- **Repeated breaks that cannot fall are a bottoming sign.**
  - "有D股票再breakdown day low幾次都換黎green print跌唔落, 好多時都見底" (‘some stocks break the day low several times, get green prints in return and cannot fall; often that is the bottom’).
  - On KSS, two breaks of 14.25 and 14.24 failed before he took the bar-high-break long idea.

  [EXPLICIT · MEDIUM] EV-R-20241127-016-a, EV-R-20241127-022-a, IMG-1b82df226adb
- **After a failed day-low break, the response decides.** "Failed breakout not the most important to notes ... most important point is after it failed to breakdown price action":
  - "bounce a little, and bouncy near day low -> expect the stock still weak and drop";
  - "very strong price rejection -> telling me that this stock is fucking strong at this area" (XYZ, 2025-05-02).

  [EXPLICIT · MEDIUM] EV-R-20250504-006-a, EV-R-20250504-008-a

## 14. Stop placement

UNKNOWN for the day-low form specifically. No stop is stated in the child's 21 evidence records or 13 trades (searched: the stop fields of the child digest, and "stop" near "day low" in Oliver's evidence). The parent's stop practice (bar high, a reclaim of the level) is the closest documented guide. See the [parent entry](SET-BREAKDOWN-SHORT.md), section 14.

## 15. Risk considerations

As in the [parent entry](SET-BREAKDOWN-SHORT.md), plus:

- **Liquidity decides size.**
  - LUNR: "actually this area, 2 min vol 270k, I think it is easy to short 20k-50k share for ideal size ( not for me, I mean ideal is for the liquity this stock provided)" (R-20240924-005).
  - ZI fills were the binding limit.

  [EXPLICIT · MEDIUM] EV-R-20240924-003-a, EV-R-20241114-029-a
- **Small size when the drop into the low was fast:** SOUN "I only short small, since i consider it as over extended and eat so fast". [EXPLICIT · MEDIUM] EV-R-20250218-024-a

## 16. Profit-taking logic

As in the [parent entry](SET-BREAKDOWN-SHORT.md), plus:

- **Quick, modest targets in his own day-low trades:**
  - ZI took profit near 10.50 after shorts near 10.68;
  - LUNR "not a very big move";
  - SOUN "eat so fast", followed by a long at the 10.42 bottom.

  [EXPLICIT · MEDIUM] EV-R-20241114-029-a, EV-R-20240924-003-a, EV-R-20250218-024-a

## 17. Trade management

As in the [parent entry](SET-BREAKDOWN-SHORT.md), plus:

- **Re-short each new day-low break** while the back side holds (JBLU, MNSO, case 3). [EXPLICIT · MEDIUM] EV-R-20241031-007-a, EV-R-20251005-049-a
- **Stop re-shorting, and consider the bar-high-break long,** when the breaks keep failing with green prints. KSS: "而唔係不斷9 long 博反彈" (‘rather than blindly going long again and again to gamble on a bounce’). [EXPLICIT · MEDIUM] EV-R-20241127-016-a

## 18. Disqualifying conditions

As in the [parent entry](SET-BREAKDOWN-SHORT.md), plus:

- **A random stock** (no short thesis). [EXPLICIT · HIGH] EV-R-20250401-030-a
- **Several day-low breaks already failed** with green prints (section 13). [EXPLICIT · MEDIUM] EV-R-20241127-016-a
- **A strong rejection after a failed break.** [EXPLICIT · MEDIUM] EV-R-20250504-008-a

## 19. Common execution mistakes

As in the [parent entry](SET-BREAKDOWN-SHORT.md), plus:

- **Late or unfilled orders on the real day-low break** (ZI's second break). [EXPLICIT · MEDIUM] EV-R-20241114-029-a
- **Scalping slippage** after a day-low short and a bottom long (SOUN: "I keep losing it from scalping, the slippage not kidding", R-20250218-031). [EXPLICIT · MEDIUM] EV-R-20250218-024-a

## 20. Successful historical examples

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-09-23 | LUNR | TRD-20240923-LUNR-01; EV-R-20240924-003-a | IMG-19ff05c8d856 | Drifted at about 8.8-9.25 in extended hours, sold off from 09:30 and stepped down to a low of about 8.23-8.25 (chart) | Shorted the break of that low (about 8.24, about 10:29) with 6k shares: "enough for me to win 1k" | "not a very big move"; the ideal size for the stock's liquidity was 20k-50k shares |
| 2024-09-24 | MNSO | TRD-20240924-MNSO-01; EV-R-20240925-002-a, EV-R-20240925-003-a | IMG-6ca4108f9054 | Day 2; premarket spike near 13.65, sell-off from the open to about 12.82, weak bounce to about 13.0 (chart record) | Broke the day low about 10:06; sold about 12.79, covered about 12.63 on the same bar (fill marks on his chart; no amount stated) | "Breakdown day low, Bouncy ball short again" |

Four taken trades (LI 2024-08-28, JBLU 2024-10-30, ZI 2024-11-13, SOUN 2025-02-14) and three unclear trades have no documented result. They are not listed.

## 21. Failed historical examples

No taken day-low trade has a documented loss. Two documented failures of the pattern itself, without a trade:

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-11-26 | KSS | EV-R-20241127-016-a, EV-R-20241127-022-a | IMG-1b82df226adb | Day low broken at 14.25 and 14.24; a big-volume break bar | Green prints; price "跌唔落" ("could not fall") | "好多時都見底" (‘often that is the bottom’) |
| 2025-05-02 | XYZ | EV-R-20250504-006-a, EV-R-20250504-008-a | IMG-cf9c08e88e6e | Attempted day-low break after the opening drive | "the attempt to breakdown day low ... but failed" | What matters is the price action after the failure (section 13) |

## 22. Similar-looking counterexamples

- **Boundary with the bouncy ball ([SET-BOUNCY-BALL](SET-BOUNCY-BALL.md)).**
  - A tight, weak base pinned to the day low ("TIGR Bouncy ball at day low, breakdown short"; MNSO) is a bouncy ball whose trigger is the day-low break. Those records sit in both entries: 4 of the 21 evidence records and 2 of the 13 trades here carry a bouncy-ball label.
  - Without such a base, a plain day-low break after a failed bounce (VIPS, PONY, QBTS) or a case-3 step break belongs here.
  - Bouncy-ball-specific selection (gap down or daily over-extended uptrend only) is documented in that entry.

  [EXPLICIT · MEDIUM] EV-R-20241015-007-a, EV-R-20240925-002-a, EV-R-20240821-002-a, EV-R-20251005-049-a
- **Premarket-low and prior-day-low breaks** (BEKE at the open; JBLU's "day1 low $6") look the same on a chart but use a different level. They are [parent](SET-BREAKDOWN-SHORT.md) forms. [EXPLICIT · HIGH] EV-R-20241008-018-a, EV-R-20241031-004-a
- **Support that held: NU 2024-11-14.**
  - He expected "bouncy ball short below 14" at a support near the low; it "failed to breakdown".
  - The right trade was long 14.01.
  - The separating feature was the failed break; see [SET-SUPPORT-LONG](SET-SUPPORT-LONG.md).

  [EXPLICIT · MEDIUM] EV-R-20241115-017-a
- **Repeated failed breaks:** KSS and XYZ (section 21). The separating feature is green prints, or a strong rejection, after the break. [EXPLICIT · MEDIUM] EV-R-20241127-016-a, EV-R-20250504-008-a

## 23. Missed opportunities

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-11-13 | ZI | TRD-20241113-ZI-02; EV-R-20241114-029-a | IMG-314690fd11e5 | The second, "real" day-low break after a first profitable breakdown | No fill | "second breakout, I can't get fill / most make from the first breakdown" |

The parent entry lists TIGR 2024-10-14 ("Bouncy ball at day low, breakdown short", missed) under the parent and bouncy-ball labels.

## 24. Exceptions and discretionary variations

- **The leader's day low as a signal** to short other names (NVDA, 2025-01-27; status watched). [EXPLICIT · HIGH] EV-R-20250128-016-a
- **Lance-style day-low shorts on daily-capitulation names.** PONY is hypothetical for Oliver; AOS, CORT and GE are third-party charts. [EXPLICIT · MEDIUM] EV-R-20250514-009-a, EV-R-20250130-017-a
- **Shorting the bounce area near the day low** rather than the break (ZI). [EXPLICIT · MEDIUM] EV-R-20241114-029-a

## 25. Evolution over time

Oliver evidence records by month: 2024-08 2, 09 2, 10 1, 11 2, 12 1, 2025-01 4, 02 1, 05 1, 09 2, 10 1. None in March, April, June, July or August 2025.

- **2024-08 to 2024-11: his own trades.** VIPS ("Easiest Play"), LI, LUNR, MNSO, JBLU, ZI. On 2024-11-26 he added the KSS warning. EV-R-20240821-002-a, EV-R-20240924-003-a, EV-R-20241114-026-a, EV-R-20241127-016-a
- **2025-01: Lance's framing.** "just short 9 the day low breakdown ... you need to find the Right stock", and NVDA's day low used as a market signal. EV-R-20250130-023-a, EV-R-20250128-016-a
- **2025-02 to 2025-05:**
  - SOUN shorted small because over-extended;
  - "don't ... short every day low ... in ramdom stock" (2025-03-31);
  - the failed day-low break rule (XYZ, 2025-05-02);
  - PONY in Lance's terms.

  EV-R-20250218-024-a, EV-R-20250401-030-a, EV-R-20250504-008-a, EV-R-20250514-009-a
- **2025-09 to 2025-10: the gap framework.** Case 3 (gap up, no run, short every break of the day low) was posted on 2025-10-04 ET with BITF (2025-09-18) and NUAI (2025-09-30) as examples. This is the only stated entry condition specific to the day low, and it looks like a new formalisation of older practice (JBLU "short again", 2024-10-30). EV-R-20251005-049-a, EV-R-20251005-057-a, EV-R-20251005-069-a
- **The record is thin:** at most 4 Oliver records in any month. The gaps (March-April and June-August 2025) coincide with the parent's quieter months and the strong-market remarks there; they are better read as thin evidence than as a change of method. [INFERRED · LOW]

## 26. Supporting evidence references

- EV-R-20240821-002-a: "Easiest Play: VIPS Short Day low breakdown" (first use)
- EV-R-20240924-003-a: LUNR day-low short, the only result he states
- EV-R-20241114-026-a and EV-R-20241114-029-a: ZI, "just short the day low"; fills; profit near 10.50
- EV-R-20241127-016-a and EV-R-20241127-022-a: KSS, repeated breaks that cannot fall
- EV-R-20250130-023-a: "just short 9 the day low breakdown ... find the Right stock"
- EV-R-20250401-030-a: not every day low in a random stock
- EV-R-20250128-016-a and EV-R-20250128-020-a: NVDA day low as the signal
- EV-R-20250504-008-a: response after a failed day-low break
- EV-R-20251005-049-a: case 3, short every break of the day low
- EV-R-20251005-069-a: NUAI, "back side is on"
- EV-R-20250514-009-a: PONY, daily capitulation plus intraday day-low break
- EV-R-20241220-027-a: RGTI grind, repeated day-low breaks that are hard to trade

## 27. Confidence and limitations

| Area | Confidence | Reason |
|---|---|---|
| Definition | HIGH | Named on 16 trading dates from 2024-08-20 to 2025-09-30, five times during the session |
| Conditions | MEDIUM | The right-stock premise is stated twice for day lows; the other conditions come from the parent or from retrospective statements; case 3 rests on one post |
| Entries | MEDIUM | First break and repeat breaks are both documented; timing rests on a few charts |
| Stops | UNKNOWN | Nothing stated for this form |
| Exits | LOW | Three short remarks (ZI, LUNR, SOUN) |
| Examples and outcomes | LOW | 2 of 13 trades have a documented result; failures are pattern observations, not trades |

Limitations:

- 13 of 18 Oliver records are retrospective.
- Three of the 21 records are student material; the VIPS reasons are not Oliver's.
- Lance's examples are third-party.
- The child's label pattern misses some day-low statements, which are cited from text search instead.

## Contradictions

### CON-241 · Repeated day-low breaks: continuation or bottom?

- **Position A, continuation:**
  - "short every break day of low" (case 3, posted 2025-10-04; BITF, NUAI);
  - JBLU "day low breakdown short again" (2024-10-30);
  - ENVX's staircase of breaks (parent).

  EV-R-20251005-049-a, EV-R-20251005-069-a, EV-R-20241031-007-a
- **Position B, bottoming:**
  - ‘some stocks break the day low several times, get green prints and cannot fall; often that is the bottom’ (KSS, 2024-11-26);
  - RGTI's run of day-low breaks with small bounces was "有D難" (‘somewhat hard’) to trade (2024-12-19).

  EV-R-20241127-016-a, EV-R-20241220-027-a
- **Possible explanation:**
  - Oliver's own rule separates the two: what matters is the response to each break (XYZ, 2025-05-02, EV-R-20250504-008-a).
  - Each break followed by a weak bounce near the low and then a further drop keeps the short valid (case 3).
  - Breaks met by green prints, a big-volume bar that cannot fall, or a strong rejection signal exhaustion (KSS).
  - Case 3 also requires a back-side context (a gap up that did not run).
- **Status:** EXPLAINED.

## Related documents

- [SET-BREAKDOWN-SHORT](SET-BREAKDOWN-SHORT.md) (parent)
- [SET-BOUNCY-BALL](SET-BOUNCY-BALL.md)
- [SET-SUPPORT-LONG](SET-SUPPORT-LONG.md)
- [Setup_Taxonomy.md](../Setup_Taxonomy.md)
- [Market_Context.md](../Market_Context.md)
- [Stock_Selection.md](../Stock_Selection.md)
- [Risk_Management.md](../Risk_Management.md)
