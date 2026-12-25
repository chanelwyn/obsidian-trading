---
title: Capitulation (intraday exhaustion reversal)
type: setup
setup_id: SET-CAPITULATION
direction: either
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
# Capitulation (intraday exhaustion reversal) (SET-CAPITULATION)

A capitulation, in Oliver's usage, is a move that accelerates into exhaustion: each bar is bigger than the last, volume roughly doubles ("price x2, vol x2"), and price stretches far from the 10/20 EMA and VWAP, ideally into a daily level. The trade is the reversal after the exhaustion: short after an upside capitulation ([SET-CAPITULATION-SHORT](SET-CAPITULATION-SHORT.md)), long after a downside one ([SET-CAPITULATION-LONG](SET-CAPITULATION-LONG.md)). The thesis is that the last buyers or sellers are used up, so price snaps back towards the moving averages. Oliver separates a capitulation from mere over-extension (a stretched move made of steady, small bars is "price acceptance"), and from mid-2025 he says he waits for the volume x2 bar before acting. Short-side use dominated autumn 2024; long-side use dominated 2025, which he called "the capi era".

This is a research reconstruction of a documented discretionary method, not advice. Facts below were counted by script (`/tmp/oliver/P5-ENC-A/counts.py`, `union.py`) from the setup digests built from `01_Data` (training data only).

| Field | Value |
|---|---|
| Direction | either (children: short, long) |
| Family | reversal |
| Parent / children | parent of [SET-CAPITULATION-SHORT](SET-CAPITULATION-SHORT.md) and [SET-CAPITULATION-LONG](SET-CAPITULATION-LONG.md) |
| Period seen | evidence trading dates 2024-08-20 to 2025-11-12 (90 dates in the parent digest); Oliver's case list (posted 2024-12-14) also cites cases from 2019-10 and 2024-05 (EV-S-20241214-002-b to -e) |
| Oliver evidence / all evidence | parent digest 214 / 219 (5 student items); family union incl. child-only label matches 229 / 234 |
| Trades by status | parent digest 121: taken 72, unclear 23, missed 17, hypothetical 6, rejected 2, student 1. Family union 136: taken 86, unclear 24, missed 17, hypothetical 6, rejected 2, student 1 |
| Trades with a documented result | parent digest 35 of 121 (win 25, loss 8, mixed 2); family union 36 of 136 (win 26, loss 8, mixed 2). 50 taken trades in the union have no documented result; amounts are mostly unstated |
| Direction of trades (union) | long 61, short 51, unclear/unknown 23, both 1; several "short" trades are bounce or breakdown shorts after a downside capitulation, not upside-capitulation shorts (see the child entries) |
| Chart records | 204 (parent digest); 225 (family union) |
| Support timing (Oliver items, parent digest) | retrospective 163, during execution 36, pre-decision 9, post-outcome 6 (temporal class; most during-execution items were written in after-session reviews; truly in-session posts are few, e.g. EV-S-20250923-006-a, EV-S-20250924-011-a, EV-S-20241231-001-a) |
| Overall confidence | HIGH for the definition and the disqualifiers; MEDIUM for entries, exits and examples; LOW for any statement about how often it works |

The parent digest is not a strict superset of the child digests: child-only patterns ("short the top", "bottom long", "dip buy", ‘flush long’) add 15 evidence items, 15 trades and 21 chart records. Counts above give both views.

## 1. Setup name
- Canonical: Capitulation (intraday exhaustion reversal), `SET-CAPITULATION`. Oliver's own labels: "Capitulation", "Capitulation Trade", "capi". [EXPLICIT · HIGH] EV-S-20241214-002-b, EV-R-20241114-036-a
- In August 2024 it was one of his two bounce setups: "我打反彈通常有兩個setup 1 Capitulation 2 Form Higher lower" (when I trade bounces I usually have two setups). [EXPLICIT · MEDIUM] EV-R-20240827-006-a
- His December 2024 teaching deck lists exactly two setup families, "Capitulation" and "Bouncy ball", each with his own and Lance's examples. [OBSERVED · HIGH] EV-S-20241214-002-a, EV-S-20241214-002-e
- Children: [SET-CAPITULATION-SHORT](SET-CAPITULATION-SHORT.md) (upside capitulation, then short) and [SET-CAPITULATION-LONG](SET-CAPITULATION-LONG.md) (downside capitulation, then long). The bare label carries no direction. [INFERRED · HIGH] EV-R-20250730-004-a, EV-S-20241231-001-a

## 2. Alternative terminology
- "capi" is his everyday abbreviation ("Best opp BTDR capi"; "every time you see price capi, and vol x2"). [EXPLICIT · HIGH] EV-R-20241114-036-a, EV-R-20251015-014-a
- Two components are named separately: "price capi" / "price capitulation" and "vol capi" / "Vol Capitulation" / "vol capitulate". [EXPLICIT · HIGH] EV-R-20241218-018-a, EV-R-20241205-019-a, EV-R-20250212-045-a, EV-R-20251030-005-a
- "Capitulation upside" / "capitulation down side" name the direction of the capitulating move, not the trade ("capitulation upside and then turn down ... then become capitulaiton down side ... into daily support"). [EXPLICIT · MEDIUM] EV-R-20250730-004-a
- Scanner windows carry the same names: "Capitulation Upside", "Capitulation Downside", "Capitulation Mid cap", "Small Capi upside", "Small Capi downside". [OBSERVED · HIGH] EV-S-20241231-001-a, EV-S-20241231-001-l
- Other forms: "capitulation turn", "capi bounce" / "capitulation bounce", "capi leg", "opening drive capitulation", "capitulatory move". [EXPLICIT · MEDIUM] EV-R-20241113-002-a, EV-R-20250312-006-a, EV-R-20251113-002-a, EV-R-20250605-026-a, EV-R-20251031-006-a
- "daily capi" / "daily capitulation" usually names the multi-day playbook in [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md); he combines the two levels ("CAPR daily capitulation and intrday capitulation"). [EXPLICIT · HIGH] EV-R-20241002-001-a, EV-R-20250918-004-a
- Borrowed vocabulary from Lance (a third-party educator he follows): "price capitulation", "price acceptance", "right side of the V"; he calls capitulation "lance top number one pnl playbook" and TLRY's pattern "lance 至愛" (Lance's favourite). [EXPLICIT · MEDIUM] EV-R-20250212-048-a, EV-R-20241113-012-a, EV-R-20250725-015-a, EV-R-20250730-008-a

## 3. Underlying trading thesis
- Exhaustion: "如果capitulation 之所以反彈, 係因為最後既seller exhuasted" (if a capitulation bounces, it is because the last seller is exhausted). The short side is the mirror for buyers (inferred from how he grades upside capitulations). [EXPLICIT · MEDIUM] EV-R-20251022-020-a; mirror [INFERRED · MEDIUM] EV-R-20250123-017-a, EV-R-20250619-007-a
- Reversion to the averages: the target is the 10 EMA, then the 20 EMA and VWAP; ‘every time a big vol x2 bar prints, price goes back to the EMA’. [EXPLICIT · HIGH] EV-R-20250402-014-a, EV-R-20251009-022-a, EV-R-20251014-006-a, EV-R-20250925-011-a
- Expected value shifts at the climax: "after vol x2 happen, don't chase short ... only focus on long bias ... have a sense that the EV shift". In the review of 2025-01-29: "no point for me to chase short in over extended trend ... I like this vol capi". [EXPLICIT · HIGH] EV-R-20251030-008-a, EV-R-20251030-010-a, EV-R-20250130-036-a, EV-R-20250130-038-a
- The deeper the panic, the stronger the turn: "if you pick the Good capitulation stock which is far away from ema, and panic the turn should be more powerful and keep bouncing well". [EXPLICIT · MEDIUM] EV-R-20250402-025-a
- Large reward, few repetitions: "capitulation 難既點係, 佢唔係成日發生 ... 但個reward 好撚大" (the hard part is that it does not happen often ... but the reward is damn big). [EXPLICIT · MEDIUM] EV-R-20250725-013-a

## 4. Suitable market environment
- Hot, theme-driven markets bring waves of capitulations. July 2025: "the long, capi opp market"; October 2025: "now is the capi era". See KR-0104 in [Market_Context.md](../Market_Context.md). [EXPLICIT · MEDIUM] EV-R-20250710-048-a, EV-R-20250710-046-a, EV-R-20251015-018-a
- A bull market makes a downside capitulation easy to bounce (point 1 of the ANNX/NFE "共通點", common points). A strong SPY made gap-down stocks bounce in November 2024. [EXPLICIT · MEDIUM] EV-R-20250711-033-a; [CONTEXT_DEPENDENT · MEDIUM] EV-R-20241107-009-a
- Index flushes: for SPY, "愈急跌, 反彈既機會愈大 ... 因為佢唔係個股" (the faster it drops, the bigger the chance of a bounce, because it is not a single stock); he bought HIMS at the bottom of the SPY-led flush. [EXPLICIT · MEDIUM] EV-R-20250221-009-a, EV-R-20250221-012-a
- News-driven, hot-money markets make tops hard to catch: in November 2024 the capitulations were "跟選舉有關" (election-related), not the earlier no-news kind, "令到capi 個頂好撚難捉" (making the capi top damn hard to catch); capitulation trades cost him about 5k that month. [CONTEXT_DEPENDENT · MEDIUM] EV-R-20241113-033-a, EV-R-20241113-036-a
- Crowded names rarely give a clean capitulation ("this open too crowded, very tough to have this capi"), and in crowded or large stocks volume x2 has to be judged relatively. [EXPLICIT · MEDIUM] EV-R-20250722-014-a, EV-R-20251015-037-a
- The balance between the short and long children follows the regime (short side autumn 2024, long side 2025); see section 25 and KR-0102 in [Market_Context.md](../Market_Context.md). [INFERRED · MEDIUM] EV-R-20241113-008-a, EV-R-20250710-048-a

## 5. Stock selection requirements
- No stock-specific news is preferred, and he wants to know the news first: "capitulation is not good , if stock have news"; "我覺得打capi 有必要知道個news ... 如果無news, 更加想打" (to trade capi you need to know the news ... with no news I want to trade it even more). See KR-0212 in [Stock_Selection.md](../Stock_Selection.md). [EXPLICIT · HIGH] EV-R-20240918-005-a, EV-R-20250711-027-a, EV-R-20250725-005-a, EV-R-20251029-038-a. Exception: HUMA, a news gap (CON-204).
- Size-friendly liquidity: "Big float, not a low float, avol ok for you to play big, tape etc" (stated once, as detail beyond the four musts). Many traded cases were low-priced small floats (GPUS ~0.5, SES ~0.8, BURU ~0.4), so this is a preference. [EXPLICIT · MEDIUM] EV-R-20250725-007-a; practice [OBSERVED · MEDIUM] EV-R-20251010-017-a, EV-R-20250708-016-a
- Fundamentals shape the long side's expected value: a profitable large company that falls on weaker EPS "at least 佢會有底" (will at least find a floor); a loss-maker's "capi EV 會減少" (capi EV is lower). [EXPLICIT · MEDIUM] EV-R-20250212-037-a, EV-R-20251031-004-a
- Scanners (Trade Ideas layout shared 2024-12-30, during RTH): "Capitulation Downside" lists stocks down at least 10% over 5 days (float ≥ 10M, price ≥ 1, 5-day volume ≥ 2M); "Capitulation Upside" mirrors it (≥ 10% 5-day rise, float ≥ 1M); the alert windows "Capitulation Mid cap" (±3% in 2 minutes at a new high or low, relative volume ≥ 2, float ≥ 20M) and "Small Capi upside/downside" (±5% in 10 minutes and ±2% in 2 minutes, price ≥ 5) catch the intraday move. See KR-0225 in [Stock_Selection.md](../Stock_Selection.md). [OBSERVED · HIGH] EV-S-20241231-001-b, EV-S-20241231-001-c, EV-S-20241231-001-l
- Live alerts are the main discovery route: "today my winning not from pre market ... from 即市trade idea capitulation call out" (from the intraday Trade Ideas capitulation call-outs); CORT and ELBM came from capi alerts; NCNA at 0.07 slipped past his filter and TNGX was a missed alert. See KR-0226 and KR-0238. [EXPLICIT · MEDIUM] EV-S-20250923-009-a, EV-R-20250402-008-a, EV-R-20251016-051-a, EV-R-20250621-013-a, EV-R-20251023-032-a
- Wide spreads do not exclude a stock but force patience or small size (CORT, SMMT, WRD). [EXPLICIT · MEDIUM] EV-R-20250402-008-a, EV-R-20250603-017-a, EV-R-20250410-010-a

## 6. Higher-timeframe context
- A daily level at the extreme is part of a good capitulation: for the upside, ‘daily capitulate into daily resistance area’ is the first of the four must-have points; for the downside, "capitulation down move exactly to daily support area". [EXPLICIT · HIGH] EV-R-20250725-005-a, EV-R-20250711-033-a, EV-R-20250307-026-a, EV-R-20250108-016-a
- Long-side examples with daily support: SES (~1.85), SMMT, GPUS (five red daily bars, "第5日capi into daily support", on the fifth day capi into daily support). [EXPLICIT · HIGH] EV-R-20250108-016-a, EV-R-20250603-014-a, EV-R-20251014-006-a
- No daily support below means low expected value ("Daily chart no any support... the EV of capitulation is so low", FLNC). [EXPLICIT · MEDIUM] EV-R-20250212-011-a
- Daily strength decides how strong the bounce can be: "Strong daily , and capi intraday down, then play the long ... if they bounce, and they can bounce so strong"; BULL's EV ranked far above DVLT's "consider the daily". See KR-0117 in [Market_Context.md](../Market_Context.md). [EXPLICIT · MEDIUM] EV-R-20251015-022-a, EV-R-20251009-002-a, EV-R-20251009-013-a
- Daily and intraday capitulation on the same day are the strongest combination (CAPR "Best opp"; QBTS); not weighing the daily capitulation was his MVST lesson. [EXPLICIT · MEDIUM] EV-R-20241002-001-a, EV-R-20250918-004-a, EV-R-20241205-025-a
- A long-term daily downtrend with bad fundamentals and fresh news rules out the long ("Don't Fight the Trend Until it Really Really Capitulatory", FMC). [EXPLICIT · MEDIUM] EV-R-20251031-004-a
- A daily over-extended stock whose opening-drive capitulation fails "should be really good opp" (a bridge to the daily playbook). [EXPLICIT · MEDIUM] EV-R-20250605-026-a, EV-R-20250828-008-a
- See KR-0115 (room to the next daily level sets the expected value) in [Market_Context.md](../Market_Context.md).

## 7. Intraday structure
- Most documented cases happen at the open or in the first hour (KULR ~09:43, QSI ~09:38, DVLT ~09:37, PROK ~10:00, HOND 09:30-09:37), but not all: QUBT/RGTI spiked at about 11:00, ESPR at about 13:30, and OPEN was still judged "not capitulate" at about 11:32. [OBSERVED · MEDIUM] IMG-cd58cfa1a16b, IMG-eddd056ad029, IMG-f35355b35d23, IMG-1e15ad3c93e0, IMG-575087a4e832, IMG-0446382a69d9; EV-R-20250220-006-a, EV-R-20250722-007-a
- A run of legs ends in the climactic bar: "3 leg run, And Vol Capitulation !"; ‘last drop, already 3 leg’. [EXPLICIT · MEDIUM] EV-R-20241205-019-a, EV-R-20250925-011-a
- The same stock can capitulate both ways: within one session ("APLD Capitulation up and down") or across days, where an upside capitulation turns into a downside one ("由capi upside 變capi down side", from capi upside to capi downside). [EXPLICIT · MEDIUM] EV-R-20241011-001-a, EV-R-20250730-004-a, EV-R-20251021-016-a
- Gap cases: "case 2: gap up and capi more and then short the turn"; a gap-down flush into the opening low and premarket low "normally ... can bounce once before it really drop". [EXPLICIT · MEDIUM] EV-R-20251005-047-a, EV-R-20250220-002-a

## 8. Visual recognition characteristics
- Bars get bigger and bigger; steady small bars mean acceptance, not capitulation: "每一支bar應該愈來愈大 ... 而唔係small, small = price acceptance" (each bar should get bigger ... not small). His sketch shows three brackets growing left to right. [EXPLICIT · HIGH] EV-R-20250212-048-a, EV-R-20250212-045-a, EV-R-20251031-006-a; IMG-1693fe784e4f
- "price x2, vol x2": the last bar roughly doubles in range and in volume, normally on the same bar. [EXPLICIT · HIGH] EV-R-20251022-005-a, EV-R-20251030-002-a, EV-R-20251009-022-a, EV-R-20250722-013-a, EV-S-20251014-013-a
- What the charts show (viewed for this entry): DVLT has three or four consecutive red 2-minute bars, the last about twice the size of the earlier ones, with the circled last volume bar the largest and price far below the EMA and VWAP; PROK slides steadily, then prints two huge red bars on roughly three to four times the earlier volume; ESPR accelerates upward into a 13:30 bar of about 3.5M shares marked "2x"/"3x", with a long upper wick; QSI's open spike is a long upper wick on the heaviest bar. [OBSERVED · MEDIUM] IMG-f35355b35d23, IMG-1e15ad3c93e0, IMG-0446382a69d9, IMG-eddd056ad029
- The counter-picture: UAMY's seven or eight similar-sized red bars with flat volume (Oliver drew a horizontal line across the volume bars) were "over extended 唔等於Capitulation" (over-extended does not equal capitulation). [EXPLICIT · HIGH] EV-R-20251022-005-a; IMG-278496c134f4
- Distance from the averages: "Price really capi , far away from ema vwap"; SMMT "16.10, when 10 and 20 ema still 17.75"; BTCS "20 EMA almost 10% away"; CORT "the ema 10 $4 dollar away". [EXPLICIT · HIGH] EV-R-20250725-005-a, EV-R-20250603-011-a, EV-R-20250710-038-a, EV-R-20250402-011-a
- The turn's shape: he endorsed a schematic where a sharp V is BEST, a V with choppy higher lows is GOOD, and a rounded drop with chop is NOT GOOD. [EXPLICIT · MEDIUM] EV-R-20250402-023-a; IMG-232352238f18
- Tape at the extreme: all-green prints at the bottom, a bid that holds, or a seller appearing at the top. [EXPLICIT · MEDIUM] EV-R-20250122-006-a, EV-R-20250916-008-a, EV-R-20241227-009-a, EV-R-20240909-013-b

## 9. Mandatory conditions
- **A real price capitulation, not just distance.** "you have to make sure the stock really panic and capitulate" (2025-04-01); over-extension alone is not enough (2025-10-21, 2025-10-30). Stated on four dates, all in reviews. [EXPLICIT · HIGH] EV-R-20250402-026-a, EV-R-20250725-005-a, EV-R-20251022-005-a, EV-R-20251031-006-a
- **A volume capitulation (about x2-x3), for a full-size or A-grade trade.** "Capitulation must look at Vol !! ... now i only wait the vol spike x2 x3 , then i play the turn ... no vol, no turn" (2025-09-02); "now i trade capitualtion , always look for the 2x vol as a signal" (2025-07-14); PSKY rejected for lack of it. Live support: on 2025-09-24, posted in the room during the session, "now im waiting asst nrgv to capi ... waiting vol bar x2 ... then i will find spot to long". Strictness varies with liquidity and size (CON-202). [EXPLICIT · HIGH] EV-R-20250903-004-a, EV-R-20250715-016-a, EV-R-20250814-017-a, EV-S-20250924-011-a
- **No stock-specific news, or at least known news that does not drive the trend.** A must in the 2025-07-24 list and a lesson from 2024-09-16 onward; HUMA, a news gap with daily support, is the documented exception (CON-204). [EXPLICIT · HIGH] EV-R-20250725-005-a, EV-R-20240918-005-a, EV-R-20251029-038-a
- **A daily level at the extreme (resistance for upside, support for downside), stated as a must for a "good" capitulation.** "一個好既capitulation 我發現一定一定要哂呢4點" (a good capitulation, I find, must have all these 4 points). In practice several taken trades name no daily level (ABR, CORT, HUMA's intraday entry, KULR), so this works as a grade condition rather than a gate. [CONTEXT_DEPENDENT · MEDIUM] EV-R-20250725-005-a, EV-R-20250711-033-a; practice EV-R-20250226-004-a, EV-R-20250402-018-a
- **A turn signal before entry.** "even want to take capi, still have to wait for the V turn ... right side of the V concept !!!" (2024-11-12), restated after the GPUS loss (2025-10-09) and for FMC (2025-10-30). The signal may be the tape at the extreme for a tape reader or a bar break for everyone else (section 11; CON-206 in the short entry). [EXPLICIT · HIGH] EV-R-20241113-012-a, EV-R-20251010-025-a, EV-R-20251031-006-a, EV-R-20241114-036-a

## 10. Optional confirmation
- Confluence with a daily level makes the trade "more attractive to bounce". [EXPLICIT · HIGH] EV-R-20250108-016-a, EV-R-20250603-014-a
- A bull market or a rebounding SPY. [EXPLICIT · MEDIUM] EV-R-20250711-033-a, EV-R-20250221-009-a
- Tape: green prints or a holding bid at the low; a seller at the high. [EXPLICIT · MEDIUM] EV-R-20250122-006-a, EV-R-20241218-012-a, EV-R-20250131-023-a, EV-R-20241227-009-a
- A three-leg structure into the climax. [EXPLICIT · MEDIUM] EV-R-20241205-019-a, EV-R-20250925-011-a
- Two immediate failed breakdowns at the low as an alternative sign of seller exhaustion when there is no clean capitulation (UAMY "123 low"). [EXPLICIT · MEDIUM] EV-R-20251022-020-a, EV-R-20251022-022-a
- A fast, strong first bounce "to prove you are right"; "the good trade should run in your favor right away". [EXPLICIT · MEDIUM] EV-R-20250711-033-a, EV-R-20250402-020-a
- A large distance to the 10 EMA, which defines a worthwhile target. [EXPLICIT · MEDIUM] EV-R-20250402-011-a

## 11. Entry triggers
- **Tape at the extreme (tape readers).** Short where "4.45 have seller" (KULR) or when "the seller come at top" (MCRB); long where "all green print at bottom" (EDU), where the 1.00 bid was crushed but price only fell to 0.99 "with all green print" (TNYA), or where "1 bid hold" (ATYR). [EXPLICIT · MEDIUM] EV-R-20241227-009-a, EV-R-20240909-013-b, EV-R-20250122-006-a, EV-R-20241218-012-a, EV-R-20250916-008-a
- **Bar-break turn (everyone else).** Short: "if you don't know how to catch from tape ... just read 1 min bar low break as entry ... and 1 min bar high for stop" (2024-11-13). Long: "the breakdown 2 min prior bar low, can't push lower alert me to long and buy the turn" (2025-04-01); a break above the prior bar high (VFF, KDP). [EXPLICIT · HIGH] EV-R-20241114-036-a, EV-R-20241114-048-a, EV-R-20250402-018-a, EV-R-20250905-042-a, EV-R-20250828-008-a
- **The volume x2 bar as the signal to start looking.** "always look for the 2x vol as a signal for me to get in"; ‘Vol x2 is so important ... a huge signal for me’ (RR). [EXPLICIT · HIGH] EV-R-20250715-016-a, EV-R-20250925-008-a, EV-R-20250903-004-a
- **A level break after the flush** (SERV 13.30, QBTS 4.25, QSG 5, INDO 4), with mixed results: SERV won, QSG was "my big loss", INDO failed. [EXPLICIT · MEDIUM] EV-R-20250218-018-a, EV-R-20241212-009-a, EV-R-20250403-005-a, EV-R-20250617-009-a
- Fast and late entry points: "the fastest buy point is 0.99 ... the late buy point is break 1.02" (TNYA). [EXPLICIT · MEDIUM] EV-R-20241218-018-a

## 12. Entry timing
- After the climax bar, not during the slide: ‘if volume and price have not yet gone x2 in a capitulation, wait’; entering earlier means taking the most painful part, and ‘the real capitulation volume always comes later’ (NAK). [EXPLICIT · MEDIUM] EV-R-20250718-035-a, EV-R-20250718-026-a
- The window is short. Citing Lance: "Best opp 可以比你買入既時間點, 係好撚短 ... 如果你買完, 個價都仲係到, 就9成都係錯既位" (the best opportunity gives you a damn short time to buy ... if the price is still there after you buy, it is the wrong spot 90% of the time); "if you buy the turn , and the stock just slow and doesn't move. 90% of time , you are wrong". Stated on 2025-04-01 and 2025-07-17; applied to ELBM in the review of 2025-10-15 ("not so fast so strong, then i know"). See KR-0613 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · HIGH] EV-R-20250718-021-a, EV-R-20250402-024-a, EV-R-20251016-054-a
- Do not anticipate: "don't fucking stupid buying every turn". [EXPLICIT · MEDIUM] EV-R-20250402-026-a
- Opening timing: see section 7; for gaps, enter on "the turn" after the extra capitulation leg. [EXPLICIT · MEDIUM] EV-R-20251005-047-a

## 13. Invalidation conditions
- No quick follow-through: a slow or absent bounce after entry means the read is probably wrong (time invalidation). [EXPLICIT · HIGH] EV-R-20250402-024-a, EV-R-20250718-021-a, EV-R-20251016-054-a
- Longs: a new low beyond the capitulation low (day-low stop). Shorts: a break of the 1-minute bar high (stated on one date). [EXPLICIT · HIGH] EV-R-20250221-012-a, EV-R-20250122-013-a, EV-R-20241114-036-a
- Another volume x2 bar in the original direction: the capitulation was not finished (GPUS "仆街 vol 再x2", damn, vol x2 again; NAK). [EXPLICIT · MEDIUM] EV-R-20251010-020-a, EV-R-20250718-026-a
- For a trade in the original trend direction, the volume climax itself is the invalidation ("after vol x2 happen, don't chase short"); see section 24 for its use as an exit signal. [EXPLICIT · MEDIUM] EV-R-20251030-008-a, EV-R-20250605-010-a

## 14. Stop placement
- Short side: the 1-minute bar high in the bar-break version; on QSI, "ST= true stop for position(bar high)"; on CPRI he held half against the 2-minute bar high. [EXPLICIT · HIGH] EV-R-20241114-036-a, EV-R-20250107-047-a, EV-R-20241115-009-a
- Long side: the day low (HIMS "I long the bottom and set day low stop"; SMMT "stop loss = day low", a plan described in the review; EDU's second half), the bar low (SERV) or the prior bar low (BULL, after the target). After a right side of the V: "risk low of the day". See KR-0609 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · HIGH] EV-R-20250221-012-a, EV-R-20250603-016-a, EV-R-20250122-013-a, EV-R-20250218-018-a, EV-R-20251009-009-a, EV-R-20251031-006-a
- Stop distance: UNKNOWN as a rule. No fixed cents or percentage is documented (searched: digests and evidence for "stop", "risk", "bar high", "day low" with capi labels).

## 15. Risk considerations
- "this setup is not for beginner as lance said ... this dangerous if you lose, you can lose huge also." [EXPLICIT · MEDIUM] EV-R-20250402-029-a
- Losses cluster when he trades before exhaustion or against news: November 2024 cost about 5k in capi trades, which he covered with bouncy balls; GEO was shorted "逆勢 ... 仲要full size" (against the trend, at full size, on a news day). See KR-0629 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · MEDIUM] EV-R-20241113-036-a, EV-R-20241113-008-a, EV-R-20241107-015-a
- Size follows confirmation: "with vol capitulation, i can size up bigger than just normal rubbish turn"; if price and volume do not expand on the same bar, "睇情況sizing adjust" (adjust sizing to the situation). See KR-0624. [EXPLICIT · HIGH] EV-R-20250903-008-a, EV-S-20251014-013-a
- His A+ grade means size and holding power: "what I mean A+ ... is by can I Size very aggressively and hold longer". [EXPLICIT · MEDIUM] EV-R-20250307-015-a
- Spread and slippage cap size (SMMT "small size because this stock spread and slippage"; WRD "only can play small size"). [EXPLICIT · MEDIUM] EV-R-20250603-017-a, EV-R-20250410-010-a
- Low-float sub-$1 stocks can keep diving with no bid; on GPUS he could not exit at all ("一野炸落去無bid", it dumped with no bid). [EXPLICIT · MEDIUM] EV-R-20251010-025-a, EV-R-20251010-045-a
- Liquidity at the turn can be large: on QBTS he estimated that, if fast enough, he could have taken 40k shares within seconds. [EXPLICIT · MEDIUM] EV-R-20241226-017-a

## 16. Profit-taking logic
- Targets are the averages: "純粹係10 ema, 20 ema, VWAP 3條線 ... 10 EMA 係最近既target ... 之後就20 ema 同vwap" (purely three lines ... the 10 EMA is the nearest target, then the 20 EMA and VWAP). He previously used Bollinger Bands following Lance and switched to his own lines (2025-04-01). See KR-0124 in [Market_Context.md](../Market_Context.md). [EXPLICIT · HIGH] EV-R-20250402-014-a, EV-R-20250402-012-a
- The same targets recur across dates and both directions: ASTS EMA (2025-01-29), SOUN VWAP and EMA (2025-02-14), SMMT 17.1 "just because of ema" (plan described in the review, 2025-06-02), MLGO "only target EMA bar 0.71" (2025-06-18), DVLT "target ema 20" (2025-10-08), GPUS "target ema and vwap" (2025-10-13), HUMA 20 EMA plus prior bar low = 1.78 (2025-10-07). [EXPLICIT · HIGH] EV-R-20250130-041-a, EV-R-20250218-028-a, EV-R-20250603-016-a, EV-R-20250619-008-a, EV-R-20251009-022-a, EV-R-20251014-006-a, EV-R-20251008-027-a
- Scaling out is common: HIMS cut 3/4 at 61.5 and the last 1/4 at 62.8; EDU sold half at 46.20 and left half on the day-low stop; IREN covered in four steps; HUMA half at 1.64, rest at 1.70. [EXPLICIT · HIGH] EV-R-20250221-014-a, EV-R-20250122-013-a, EV-R-20240830-007-a, EV-R-20251008-036-a
- Momentum exit: "I try to catch the bottom and bounce with first momentum, if momentum gone, then i take profit". [EXPLICIT · MEDIUM] EV-R-20251016-067-a
- Repeated self-criticism for taking too little: VWAP was the wrong target on VFF ("I should consider the dailly and give it more room"); on BULL, "may be i should hold some for swing?"; on ELBM, "should really hold some"; on the RGTI short, "the EV become better and better when it can't pullback and keep going up"; on CAPR, "I short 18, but can't hold ... this is my main problem". See KR-0628 and KR-0630 in [Risk_Management.md](../Risk_Management.md) and CON-205. [EXPLICIT · MEDIUM] EV-R-20250905-044-a, EV-R-20251009-009-a, EV-R-20251016-067-a, EV-R-20250307-021-a, EV-R-20241002-004-a

## 17. Trade management
- Re-entries and adds are part of the method: SES re-long at 0.80 after exiting 0.81-0.82; CAN bought several times, cut when not right and added back; CPRI added on the break of the higher low; ATYR added into the 1.1 break; GPUS second attempt with bigger size. [EXPLICIT · MEDIUM] EV-R-20250708-016-a, EV-R-20250716-024-a, EV-R-20241115-006-a, EV-R-20250916-008-a, EV-R-20251010-040-a
- Part of the position is often left on the structural stop (EDU half on the day low; HUMA "only give half for the day low stop"). [EXPLICIT · MEDIUM] EV-R-20250122-013-a, EV-R-20251008-036-a
- Earlier losses shorten holding: IONQ "if i didn't lose so many before this turn , I will hold longer". See [Psychology.md](../Psychology.md). [EXPLICIT · MEDIUM] EV-R-20241113-005-a
- Trailing rules beyond these examples: UNKNOWN (searched: "trail", "bar low", "bar high", "hold" with capi labels; only the prior-bar-low exit on BULL and the 2-minute bar high on CPRI are documented).

## 18. Disqualifying conditions
- Stock-specific news that drives the trend: MCRB skipped ("I scared to trade capitulation with news"); CODX offering ("Read the fucking news ... especially for capitulation"); GEO election news. See KR-0212 in [Stock_Selection.md](../Stock_Selection.md). [EXPLICIT · HIGH] EV-R-20240909-013-b, EV-R-20251029-038-a, EV-R-20241107-015-a, EV-R-20240918-005-a
- Over-extension without price x2 and volume x2 (price acceptance): UAMY lost; PSKY was rejected ("price 沒有super big green", no super-big green bars; "vol 亦都沒有x2x3", volume did not rise x2 or x3; "so I didn't short any capitulation"). [EXPLICIT · HIGH] EV-R-20251022-005-a, EV-R-20250814-016-a, EV-R-20250814-017-a, EV-R-20250814-018-a
- No daily support under a downside capitulation, especially in a loss-making company (low EV, "not zero"). [EXPLICIT · MEDIUM] EV-R-20250212-011-a, EV-R-20250212-037-a
- Long-term daily downtrend, bad fundamentals, fresh news and a first-day gap down (FMC). [EXPLICIT · MEDIUM] EV-R-20251031-004-a
- Price above VWAP without a real capitulation, for shorts ("as lance said, if above vwap, don't short it unless it really capitulate"). [EXPLICIT · MEDIUM] EV-R-20250722-006-a
- ‘Not capitulate enough’: WULF ("等short 佢又唔夠capitulate", waiting to short but it was not capitulating enough); RXRX "not my A setup ... because capitulation not enough". [EXPLICIT · MEDIUM] EV-R-20241022-020-a, EV-R-20250123-015-a

## 19. Common execution mistakes
- Entering before exhaustion or on the front side: IONQ "I lost so many before the real turn"; CPRI first short "stop out at top"; TAL "lesson 就係我見佢升緊時係9咁short 佢" (the lesson: I shorted it like crazy while it was still rising). [EXPLICIT · MEDIUM] EV-R-20241113-005-a, EV-R-20241115-004-a, EV-R-20241001-024-a, EV-R-20241001-014-a
- Entering on the first big-volume bar when the real climax came later (NAK, GPUS). [EXPLICIT · MEDIUM] EV-R-20250718-026-a, EV-R-20251010-020-a
- Sitting in a position that does not move ("我呢到1.45 買完仲on99 咁坐係到希望佢會反彈", after buying at 1.45 I sat there like an idiot hoping it would bounce). [EXPLICIT · MEDIUM] EV-R-20250718-024-a
- Skipping the details: "好多人打capi 唔追求細節" (many people trade capi without pursuing the details): no price capi, no volume capi, or obvious news. [EXPLICIT · MEDIUM] EV-R-20250725-009-a, EV-R-20250725-011-a
- Exiting too early or under-sizing A-grade trades (RGTI, CAPR, HIMS "so on9"). See KR-0628. [EXPLICIT · MEDIUM] EV-R-20250307-018-a, EV-R-20241002-004-a, EV-R-20250221-014-a
- Distraction: he missed APLD because he was "too exited ... then talk in discord". [EXPLICIT · MEDIUM] EV-R-20240909-013-a
- Over-trading around the setup (QSG day: "Classic over trading day ... watch too much tape"). [EXPLICIT · MEDIUM] EV-R-20250403-001-a

## 20. Successful historical examples
Directional successes are tabled in the child entries: 8 upside-capitulation shorts and 14 downside-capitulation longs with documented wins (see [SET-CAPITULATION-SHORT](SET-CAPITULATION-SHORT.md) and [SET-CAPITULATION-LONG](SET-CAPITULATION-LONG.md)). Wins whose direction is not stated:

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2025-09-23 | ASST | TRD-20250923-ASST-01; EV-S-20250923-008-a, EV-S-20250923-009-a | IMG-fd153e4a4dfa | "Small Capi downside" alert at 09:56 (ASST 3.47, -3.3% over 2 minutes) | Position statement crop shows an ASST figure of 369.73 (header cut off) | "today my winning not from pre market ... from 即市trade idea capitulation call out" |
| 2025-11-12 | PSNY | TRD-20251112-PSNY-01; EV-R-20251113-002-a, EV-R-20251113-002-b | none | Not stated | "very fast earn 1.5k" | "I catch the psny capi leg with size"; later over-trading cut the day's P&L |

## 21. Failed historical examples
Directional failures are tabled in the child entries (shorts: GEO, IONQ, CPRI, TAL; longs: QSG, NAK, GPUS, UAMY, plus EDU mixed). The one failure with an unstated direction:

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2025-02-11 | FLNC | TRD-20250211-FLNC-01; EV-R-20250212-008-a, EV-R-20250212-011-a, EV-R-20250212-045-a | IMG-66fb0331aff7, IMG-38be4c4c410e, IMG-e58705cedf37 | Open-bar waterfall on bad earnings ("營收比預期少50%", revenue 50% below expectations); daily chart with no support beneath (named only after the loss) | "this lost from capitulation"; FLNC overall still "win over 1k" (mixed) | "this is the lesson I also know"; "the EV of capitulation is so low"; by Lance's standard "唔夠好既price capitulate" (not a good enough price capitulation) because the moves shrank. Direction read as a long bounce attempt (INFERRED · MEDIUM; see escalation notes) |

## 22. Similar-looking counterexamples
| Case | Looked like | Separating feature | Evidence |
|---|---|---|---|
| UAMY 2025-10-21 (taken long, lost) | Over-extended waterfall into daily support | No price x2 and no volume x2; "over extended 唔等於Capitulation" | EV-R-20251022-005-a, EV-R-20251022-002-a; IMG-278496c134f4 |
| FMC 2025-10-30 (rejected long) | Big 2-minute drop | Steady red bars, no volume x2, daily downtrend with fresh bad news; wait for the right side of the V | EV-R-20251031-004-a, EV-R-20251031-006-a; IMG-a5b49eeb714f |
| PSKY 2025-08-13 (rejected short) | Parabolic intraday climb | No super-big green bars, no x2-x3 volume | EV-R-20250814-016-a, EV-R-20250814-017-a, EV-R-20250814-018-a |
| FLNC 2025-02-11 | Open waterfall | Moves got smaller (price acceptance); no daily support | EV-R-20250212-045-a, EV-R-20250212-011-a; IMG-e58705cedf37 |
| NIO 2024-09-12 | Bounce trade to EMA/VWAP | "no capitulation", a three-push down-move: same target, different name | EV-R-20240913-004-a |
| Flat tiny bars after a flush (UPS, 2025-01-30) | Capitulation low at a level | Tiny bars under EMA/VWAP are a bouncy ball that can keep dropping, not a capitulation turn | EV-R-20250131-034-a |
| RGTI 2025-01-21 | Capitulation top short | He missed the drop shorting the top and moved to [SET-ANTI](SET-ANTI.md): wait for the first lower high on low volume | EV-R-20250122-019-a, EV-R-20250122-027-a |
| Daily over-extended stocks | Vertical daily run | Multi-day playbook: wait for the daily turn (prior daily bar low) and trade failed drives or breakdowns; see [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md) | EV-R-20250515-005-a, EV-R-20241001-012-a |
| TEM, HIMS 2025-02-25 | Gap down after a hard fall | Read as a daily "exhaustion gap", a daily-chart idea | EV-R-20250226-011-a |

## 23. Missed opportunities
Directional misses are tabled in the child entries. Misses whose direction is not stated:

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-08-20 | UPC | TRD-20240820-UPC-01; EV-R-20240821-004-a | IMG-df69ed8d8fb9 | About 50% flush on rising volume | V bounce on the chart | "Most powerful Play: UPC Capitulation"; whether traded is not stated |
| 2024-09-06 | APLD | TRD-20240906-APLD-02; EV-R-20240909-008-a, EV-R-20240909-013-a | IMG-d3156b9d2688 | Waterfall to ~4.34 on the heaviest volume near the day-1 low | Bounce to ~4.7 ("T" on the chart) | "Missed Best Opp"; missed "because Im too exited"; "this missed trade will become my database" |
| 2024-11-15 | OKLO | TRD-20241115-OKLO-03; EV-R-20241116-013-a | IMG-61953e915b78 | Premarket slide, drop at the open, base under ~20, break of 19.5 | Drop of about 2 points to a low near 17.3 | "easy bouncy ball and capitulation that I missed ... this can be easy 3k" |
| 2025-06-20 | GNS | TRD-20250620-GNS-01; EV-R-20250621-015-a | IMG-70c5136705d1 | Spike top circled | Not stated | "GNS capi" (label only) |
| 2025-10-23 | TNGX | TRD-20251023-TNGX-01; EV-R-20251023-032-a | IMG-049723090fa7 | "Small Capi downside" alerts at 09:30-09:32 (-8.7% in 2 minutes) | Not stated | "if i can watch the TNGX at 9:31 ... then this is whole different story today" |

## 24. Exceptions and discretionary variations
- Dip buys are "capitulation trade 既一種變化 ... 買入點打法差唔多, 不過緊加微觀" (a variation of the capitulation trade ... the entry approach is about the same but more micro); see the long entry and taxonomy CON-003. [EXPLICIT · MEDIUM] EV-R-20250716-029-a
- Capitulation as an exit signal for a with-trend position: on a NIO long he sold at 3.90/3.89 "when capitulate in price and vol" instead of waiting for the far-away bar-low stop, then shorted back. [EXPLICIT · MEDIUM] EV-R-20250605-010-a, EV-R-20250605-012-a, EV-R-20250605-011-a
- Applied to options: a BIDU short call after a daily vertical run and gap down, "呢個係capitulation idea , 運用係option 到既例子" (a capitulation idea applied to options). [EXPLICIT · MEDIUM] EV-S-20250923-014-a
- Without a clean capitulation, two failed breakdowns at the low can play the same role (UAMY "123 low", target 20 EMA or VWAP). [EXPLICIT · MEDIUM] EV-R-20251022-020-a, EV-R-20251022-022-a
- Volume x2 is relative in crowded or large stocks ("if you wait vol x2, then you will miss ... for beginner can just only focus vol x2 capi"). [CONTEXT_DEPENDENT · MEDIUM] EV-R-20251015-042-a, EV-R-20251015-037-a
- Small size when the trade is "tough" or the spread is wide (QUBT/RGTI, VFF, WRD). [EXPLICIT · MEDIUM] EV-R-20250220-006-a, EV-R-20250905-039-a, EV-R-20250410-010-a
- "SSR Capi Bounce" (DELL, 2024-11-27) appears only as a label in the case list; its rules are UNKNOWN. [OBSERVED · LOW] EV-S-20241214-002-d
- "opening drive capitulation difficult but can do target EMA" (BBAI): a difficult variant he still rates tradeable. [EXPLICIT · LOW] EV-R-20250813-006-a

## 25. Evolution over time
Oliver evidence items and trades in the parent digest by month (trading date; trades exclude the pre-archive case list). "Short" includes bounce and breakdown shorts after a downside capitulation.

| Month | Oliver evidence | Short trades | Long trades | Other trades |
|---|---|---|---|---|
| 2024-08 | 3 | 1 | 0 | 1 |
| 2024-09 | 14 | 7 | 0 | 1 |
| 2024-10 | 4 | 3 | 0 | 1 |
| 2024-11 | 21 | 11 | 2 | 4 |
| 2024-12 | 21 | 3 | 2 | 0 |
| 2025-01 | 21 | 9 | 5 | 0 |
| 2025-02 | 17 | 2 | 5 | 2 |
| 2025-03 | 4 | 1 | 1 | 0 |
| 2025-04 | 10 | 1 | 2 | 0 |
| 2025-05 | 1 | 0 | 0 | 0 |
| 2025-06 | 13 | 2 | 3 | 1 |
| 2025-07 | 30 | 2 | 9 | 0 |
| 2025-08 | 5 | 2 | 1 | 0 |
| 2025-09 | 17 | 2 | 7 | 1 |
| 2025-10 | 32 | 1 | 13 | 2 |
| 2025-11 | 1 | 0 | 0 | 1 |

- First and last use in the archive: 2024-08-20 (UPC "Most powerful Play") to 2025-11-12 (PSNY "capi leg"); the case list reaches back to 2019 (Lance's examples) and May 2024 (Oliver's). [EXPLICIT · HIGH] EV-R-20240821-004-a, EV-R-20251113-002-a, EV-S-20241214-002-e
- 2024-08 to 2024-11: short-side heavy; the news lesson (2024-09-16), the front-side lesson (2024-09-30), heavy capi losses and "之前打開既capi 有少少變形" (the capi I used to play has changed shape) in November, then "right side of the V" and the 1-minute bar-low trigger (2024-11-12/13). Reads as learning plus a regime effect (election hot money). [EXPLICIT · MEDIUM] EV-R-20240918-005-a, EV-R-20241001-014-a, EV-R-20241113-031-a, EV-R-20241113-012-a, EV-R-20241114-036-a
- 2024-12 to 2025-02: the long side grows (TNYA, SES, EDU, ASTS, UPS, SERV, SOUN, HIMS, ABR); the A+ definition for the short side (2025-01-22); Lance's price-capitulation and price-acceptance standard (2025-02-11); daily support and fundamentals for the long side (FLNC). [EXPLICIT · MEDIUM] EV-R-20250123-017-a, EV-R-20250212-048-a, EV-R-20250212-011-a
- 2025-04: the CORT study sets the long-side mechanics (2-minute failed-break trigger, 10/20 EMA and VWAP targets replacing Bollinger Bands, ‘don't buy every turn’, "not for beginner"). A new principle. [EXPLICIT · HIGH] EV-R-20250402-018-a, EV-R-20250402-012-a, EV-R-20250402-014-a
- 2025-07: volume becomes the explicit trigger ("now i trade capitualtion , always look for the 2x vol", 2025-07-14), the "Capitulation Study" (2025-07-17) and the four-point checklist (2025-07-24), in what he called "the long, capi opp market". A new principle plus a regime effect. [EXPLICIT · HIGH] EV-R-20250715-016-a, EV-R-20250718-002-a, EV-R-20250725-005-a, EV-R-20250710-048-a
- 2025-09 to 2025-10: "no vol, no turn" (2025-09-02), relative volume for crowded stocks (2025-10-14), "capi era" (2025-10-14), "over extended 唔等於Capitulation" (2025-10-21), the EV shift (2025-10-29) and the news database (2025-10-30). Refinement, not reversal. [EXPLICIT · HIGH] EV-R-20250903-004-a, EV-R-20251015-042-a, EV-R-20251015-018-a, EV-R-20251022-005-a, EV-R-20251030-010-a, EV-R-20251031-009-a
- Thin months (2025-03, 2025-05, 2025-08, 2025-11) say nothing about use; extraction coverage and posting frequency vary. [INFERRED · LOW] (counts above)

## 26. Supporting evidence references
- EV-R-20250212-048-a: bars bigger and bigger; small = price acceptance (Lance's standard).
- EV-R-20251022-005-a: over-extended is not capitulation; no price x2, no vol x2 (UAMY loss).
- EV-R-20250725-005-a: four must-have points (daily level, no news, price far from EMA/VWAP, vol x2-x3).
- EV-R-20250725-007-a: extra detail: big float, volume to play big, tape.
- EV-R-20250711-033-a: ANNX/NFE common points for the downside.
- EV-R-20250715-016-a: "always look for the 2x vol as a signal" (2025-07-14).
- EV-R-20250903-004-a: "no vol, no turn".
- EV-S-20251014-013-a: price and volume normally on the same bar; a probability game; adjust size.
- EV-R-20251015-042-a: crowded stocks; waiting for vol x2 can miss; beginners use strict vol x2.
- EV-R-20241113-012-a: right side of the V even for capitulation.
- EV-R-20250402-014-a: targets: 10 EMA, then 20 EMA and VWAP.
- EV-R-20250402-024-a: a slow turn is wrong 90% of the time.
- EV-R-20250718-021-a: the best opportunity gives a very short buying window.
- EV-R-20240918-005-a: capitulation is not good with news.
- EV-R-20251029-038-a: read the news, especially for capitulation.
- EV-R-20251030-010-a: the EV shifts after the volume climax.
- EV-R-20251022-020-a: capitulation bounces because the last seller is exhausted.
- EV-S-20241231-001-l: capitulation alert windows (Mid cap, Small Capi upside/downside).
- EV-R-20250402-029-a: not for beginners; losses can be huge.
- EV-R-20241113-036-a: capi trades cost about 5k in November 2024.

## 27. Confidence and limitations
- Definition (price x2, vol x2, bigger bars, distance from EMA/VWAP, not mere over-extension): HIGH. Stated directly on 2025-02-11, 2025-07-21, 2025-07-24, 2025-10-21 and 2025-10-30, checked in the original messages, and consistent with the charts viewed (DVLT, PROK, ESPR versus UAMY).
- Mandatory conditions: HIGH for real price capitulation and the turn; HIGH but context-dependent for volume x2 (strictness varies, CON-202); MEDIUM for "no news" (one documented exception, CON-204) and for the daily level (a grade condition in practice).
- Entries: MEDIUM. Two documented trigger families (tape at the extreme; bar break), stated on 2024-11-13 and 2025-04-01, but few trades record the trigger actually used.
- Exits: MEDIUM. Targets are stated often and consistently; how much to hold beyond them is unresolved (CON-205).
- Examples and outcomes: LOW for any rate. 36 of 136 family trades have a documented result, almost all self-reported, mostly without amounts; losses are documented too, but selection in what he chose to review is unknown.
- Share of retrospective evidence: 163 of 214 Oliver items in the parent digest are retrospective (review posts), 36 during execution, 9 pre-decision (temporal classes; nearly all were posted after the session, so in-session evidence is a small minority).
- Extraction uncertainty: several directions are inferred (FLNC, BBAI, APLD); some "short" trades are bounce shorts after a downside flush; scanner thresholds rest on an XML read of one shared layout (2024-12-30).
- Much of the vocabulary is borrowed from Lance; what Oliver adds (the specific targets, the vol x2 trigger, the four-point list) is stated in his own words, but the boundary is not always clear.

<!-- later-evidence:start setup -->
## 28. Later evidence (December 2025 to June 2026)

Sections 1 to 27 rest on evidence up to 30 November 2025. This section adds what came after the framework was frozen. Some stock-days below are replay cases, so do the [blind replays](../../04_Manual_Mastery/Replay_Exercises/README.md) first.

**The conditions of section 9, compared with the later months** (full table: [Holdout_Rule_Check.md](../../06_Validation/Holdout_Rule_Check.md)):

| No. | Condition, first words | Later | What was seen | Evidence |
|---|---|---|---|---|
| 1 | A real price capitulation, not just distance. you have to make sure the stock really panic … | held and extended, on three or more dates | RERE, LITE, NFE and IBRX show real price capitulation. But on IBM (23 April) he wrote "over extended enough", and JOBY (29 January) was a bounce scalp although there was no capitulation. New: Over-extension without a true capitulation can justify a small bounce trade, in a very large company (IBM) or a scalp after a fall with no bounce (JOBY). | EV-R-20260312-004-a, EV-R-20260414-002-a, EV-R-20260319-014-a, EV-R-20260424-005-a, EV-S-20260130-007-a |
| 2 | A volume capitulation (about x2-x3), for a full-size or A-grade trade. Capitulation must look … | held and extended, on three or more dates | He waits for volume: "i must wait for vol capi to signal me to entry" (RERE, 11 March); "vol x2 , price x2" (LITE, 13 April); after learning the IBRX news he waited for a 2x volume bar. New: The doubled-volume bar's low then anchors the stop. On IBRX (24 March) two small starter lots went in before that bar, without a stop. | EV-R-20260312-004-a, EV-R-20260414-002-a, EV-R-20260325-015-a |
| 3 | No stock-specific news, or at least known news that does not drive the trend. A must in the … | held and extended, on two dates | He keeps the preference: no news is "easy mode", news is hard unless its impact can be judged (24 March). Yet he bought IBRX knowing the FDA warning, and the 4 February sheet waits for a U long after news. New: News is a difficulty grade rather than a bar: he waits for a doubled-volume bar instead of buying a fast drop, and needs confidence in the news impact. | EV-R-20260325-051-a, EV-R-20260325-043-a, EV-R-20260325-015-a, EV-S-20260205-003-c |
| 4 | A daily level at the extreme (resistance for upside, support for downside), stated as a must … | held and extended, on three or more dates | Daily support is named for IBM, DCH and NFE; LITE and RERE name none, fitting grade not gate. On IBRX, below broken 7.79 support, he used the two legs to estimate about 6.6. New: A measured move (second leg about equal to the first) can mark the extreme when the daily level has already broken (IBRX). | EV-R-20260424-008-a, EV-R-20260319-004-a, EV-R-20260214-012-a |
| 5 | A turn signal before entry. even want to take capi, still have to wait for the V turn ... … | held and extended, on three or more dates | Turn signals precede RERE, GPUS, IBM and ORBS entries. IBRX's first two lots had no turn or stop (24 March), and DVLT was bought "最低點" (at the lowest point, 12 January). New: A small starter may go in before any turn, sized to survive further fall without a stop; larger adds wait for bar or big-ask breaks. | EV-R-20260312-009-a, EV-R-20260106-002-a, EV-R-20260424-010-a, EV-R-20260325-031-a, EV-R-20260113-034-a |

**Later rules that bear on it:** KR-1301 A fast leg into a held level favours the bounce ([Support_After_a_Fall.md](../Support_After_a_Fall.md)); KR-1305 Volume climax: strongest buy sign, most needed without a level ([Support_After_a_Fall.md](../Support_After_a_Fall.md)); KR-1325 Measured move: an area where the fall may end ([Later_Evidence.md](../Later_Evidence.md)); KR-1326 Capitulation in stages, with an easy and a hard mode ([Later_Evidence.md](../Later_Evidence.md)); KR-1327 Stop width follows the reward still open ([Later_Evidence.md](../Later_Evidence.md)).

**Later trades with a label of this setup:** 17 (taken 8, unclear 7, missed 1, hypothetical 1). Results of the trades taken: win 5, unknown 2, loss 1. Results are what he posted, not a sample of all his trades.

| Date | Stock | Side | Status | Result | Trade | Charts |
|---|---|---|---|---|---|---|
| 2025-12-15 | MIST | unclear | missed | – | TRD-20251215-MIST-01 | – |
| 2026-01-09 | DVLT | long | unclear | – | TRD-20260109-DVLT-02 | IMG-8df9a4f6bb9b |
| 2026-01-12 | DVLT | long | taken | win | TRD-20260112-DVLT-02 | IMG-f67cd4b14953, IMG-e1d125c7c826, IMG-6bd39776c599 |
| 2026-02-04 | U | long | unclear | – | TRD-20260204-U-01 | IMG-db0cb596982a |
| 2026-03-10 | ORBS | long | taken | win | TRD-20260310-ORBS-02 | IMG-25a7d9a5c994, IMG-f01cb98e36ac |
| 2026-03-11 | RERE | long | taken | win | TRD-20260311-RERE-01 | IMG-cc1770782e7a, IMG-d061a81fd8cc |
| 2026-03-12 | NTSK | long | taken | unknown | TRD-20260312-NTSK-01 | IMG-f451820d66e3, IMG-b73afd5f9d33 |
| 2026-03-18 | NFE | long | unclear | – | TRD-20260318-NFE-02 | IMG-77c7e5abec9d, IMG-a48b28a31671 |
| 2026-03-19 | HUMA | long | unclear | – | TRD-20260319-HUMA-01 | IMG-9666689dbf19 |
| 2026-03-20 | DVLT | long | unclear | – | TRD-20260320-DVLT-04 | IMG-dcd16ad95a42 |
| 2026-03-20 | HUMA | long | taken | loss | TRD-20260320-HUMA-01 | IMG-7ea5eb4a8edd |
| 2026-03-24 | IBRX | long | taken | unknown | TRD-20260324-IBRX-01 | IMG-b84909cab17f, IMG-59e34088b9ca, IMG-5d6d7eecf7ed |
| 2026-03-24 | IBRX | long | taken | win | TRD-20260324-IBRX-02 | IMG-5d6d7eecf7ed, IMG-6a87c19d6d41, IMG-430fa9f50632 |
| 2026-04-13 | LITE | long | unclear | – | TRD-20260413-LITE-01 | IMG-d024675855a3, IMG-2f0fa11a7ca1 |
| 2026-04-20 | SIDU | long | hypothetical | – | TRD-20260420-SIDU-02 | IMG-512635b2931b |
| 2026-04-23 | IBM | long | taken | win | TRD-20260423-IBM-01 | IMG-adb7d5e6bd90, IMG-8a8bae730c6f, IMG-d237a15466b3 |
| 2026-04-23 | RDW | long | unclear | – | TRD-20260423-RDW-01 | IMG-0bf1fc64143d, IMG-0ac52be8f559 |
<!-- later-evidence:end setup -->

## Contradictions

### CON-200 · Over-extended versus capitulation (tests taxonomy CON-002)
- **Position A:** over-extension is not capitulation. "But over extended 唔等於Capitulation ... price 沒有x2" (UAMY, 2025-10-21); small bars = price acceptance (2025-02-11); FMC's steady drop was not capitulatory (2025-10-30). EV-R-20251022-005-a, EV-R-20250212-048-a, EV-R-20251031-006-a, EV-R-20250814-016-a
- **Position B:** the words travel together or interchangeably: QSI "more over extended, more capi than in area 4.30" (2025-01-06); MVST "Capitulation long price over extended( price from ema) , vol spike x2" (2025-08-12); RGTI/QBTS/QUBT ‘over-extended bottom long’ (2024-12-19); the daily playbook is named both "daily over extended" and "daily capitulation". EV-R-20250107-044-a, EV-R-20250813-003-a, EV-R-20241220-030-a, EV-R-20250408-001-a
- **Explanation:** at the intraday level, over-extension is the price-distance component (far from EMA/VWAP, steep angle) and capitulation is over-extension plus acceleration (bars x2) plus a volume climax (vol x2). Every capitulation is over-extended; not every over-extension is a capitulation. The December 2024 over-extended bottom longs, taken on distance alone, he put down to luck ("i think just by luck"), which fits the later rule. On the daily chart the two words name the same playbook. The taxonomy entry was OPEN; on the intraday definition this conflict is resolved, and the remaining difference is naming.
- **Status:** EXPLAINED

### CON-201 · How often capitulations occur
- **Position A:** "最緊每日都有capitualtion opp ... 每個都可以賺極多" (there are capitulation opportunities every day ... each can earn a great deal), 2025-07-17; "now is the capi era", 2025-10-14. EV-R-20250718-002-a, EV-R-20251015-018-a, EV-R-20250711-034-a
- **Position B:** "佢唔係成日發生, 所以練習同做既次數相對會少" (it does not happen often, so practice reps are relatively few), 2025-07-24. EV-R-20250725-013-a
- **Explanation:** the first statement counts raw opportunities in a hot market and is followed by "不過我捉唔到" (but I can't catch them); the second comes with the strict four-point checklist, a week later. The likely reading is many raw capitulations, few good ones, and a regime effect (July and October 2025 were hot). No frequency counts exist in the archive.
- **Status:** EXPLAINED (quality threshold and regime); actual frequency UNKNOWN

### CON-202 · Volume x2: strict requirement or relative judgement
- **Position A:** "Capitulation must look at Vol !! ... no vol, no turn" (2025-09-02); "always look for the 2x vol as a signal" (2025-07-14); ‘if only play best capitulation, can wait until vol x2’ (2025-07-17). EV-R-20250903-004-a, EV-R-20250715-016-a, EV-R-20250718-028-a
- **Position B:** "BITF 又係very crowded ... if you wait vol x2, then you will miss"; in crowded or large stocks volume x2 is "almost impossible" and must be judged relatively; when price and volume do not expand on the same bar it is "a prob game", so adjust size (2025-10-14). EV-R-20251015-042-a, EV-R-20251015-037-a, EV-S-20251014-013-a
- **Explanation:** strict vol x2 is the rule for the best trades, for full size and for beginners; experienced traders in crowded names judge volume relative to the stock and cut size when it is missing. Both positions come from Oliver, and the second refines the first.
- **Status:** EXPLAINED

### CON-203 · Volume x2 as the entry signal versus ‘the real capitulation volume comes later’
- **Position A:** the first x2 volume bar is the signal to look for the entry (PROK, ABVE, RR ‘a huge signal for me’, GPUS "我留意到vol x2 ... 開始打反彈"). EV-R-20250715-016-a, EV-R-20250925-008-a, EV-R-20251010-017-a
- **Position B:** on NAK the volume looked big but ‘the real capitulation volume always comes later’; on GPUS the next bar printed "vol 再x2" (vol x2 again) and cost him about 1k in a second. EV-R-20250718-026-a, EV-R-20251010-020-a
- **Explanation:** his fix is the right side of the V: let the turn show before acting. No rule is documented for telling the final x2 bar from an earlier one.
- **Status:** OPEN
- **Later evidence:** leans to one side (Volume x2 arms the trade; a turn confirms). RERE, ORBS and the later IBRX lots pair doubled volume with a turn trigger; the first two small IBRX lots came before both. IBRX shows another x2 bar can follow and that the low can be pierced first. EV-R-20260312-009-a, EV-R-20260311-009-a, EV-R-20260325-031-a, EV-R-20260325-046-a

### CON-204 · "No news" as a must versus a winning capitulation long on a news gap
- **Position A:** "no news" is one of the four must-haves (2025-07-24); "capitulation is not good , if stock have news" (2024-09-16); CODX and GEO lost or were avoided because of news. EV-R-20250725-005-a, EV-R-20240918-005-a, EV-R-20251029-038-a, EV-R-20241107-015-a
- **Position B:** HUMA (2025-10-07) "also is a Tier 1 gap" (a fresh-news gap down, about -32%), yet he took and won the capitulation long, noting "the daily support 1.5-1.6". EV-R-20251008-019-a, EV-R-20251008-024-a, EV-R-20251008-036-a
- **Explanation:** possibly the type of news matters: news fully priced into a large opening gap, with daily support below, versus news that keeps driving the trend intraday (CODX offering). He also says the point is to know the news ("有必要知道個news"), not only to avoid it. This explanation is INFERRED; Oliver does not state it.
- **Status:** OPEN
- **Later evidence:** settled (No news is preferred, not a must). News makes capitulation hard mode, to be played only if the impact can be judged. He bought IBRX on the day of an FDA warning, which he had not seen when he first looked. He speaks of waiting for doubled volume, but by his own list the first two of four lots came before it. EV-R-20260325-051-a, EV-R-20260325-031-a, EV-R-20260325-015-a, EV-R-20260325-043-a

### CON-205 · Quick EMA/VWAP targets versus holding for more
- **Position A:** targets are the 10 EMA, then the 20 EMA and VWAP; he takes profit at the first momentum loss. EV-R-20250402-014-a, EV-R-20251016-067-a, EV-R-20250619-008-a
- **Position B:** VWAP was "wrong" on VFF given the daily; "should hold some" (ELBM, BULL); on an A+ short "the EV become better and better when it can't pullback". EV-R-20250905-044-a, EV-R-20251009-009-a, EV-R-20251016-067-a, EV-R-20250307-021-a
- **Explanation:** the targets set the base exit; the daily context (room to the next daily level, strong daily structure) argues for holding a remainder. He states the lesson repeatedly but no rule for the size of the remainder; see KR-0628 and KR-0630 in [Risk_Management.md](../Risk_Management.md).
- **Status:** OPEN
- **Later evidence:** leans to one side (Scale out at EMA and VWAP, keep a runner). PSTG and IBM plans sell parts at the 10 EMA, 20 EMA and VWAP, IBM's last part on the prior bar low. He calls management an art; no remainder size is fixed. EV-R-20251204-025-a, EV-R-20260424-011-a, EV-R-20260113-043-a

## Open questions and evidence gaps
- How to tell the final volume climax from an earlier x2 bar (CON-203).
- Which kinds of news disqualify and which do not (CON-204); Oliver started a news database on 2025-10-30 (EV-R-20251031-009-a).
- Stop distance, maximum risk per capitulation trade, and the size of the remainder held beyond the targets: UNKNOWN.
- Meaning of "hold ask at bottom" (IOVA) and "SSR Capi Bounce" (DELL) in the case list: UNKNOWN (EV-S-20241214-002-b, EV-S-20241214-002-d).
- Outcome rates: not computable (36 of 136 trades with any documented result).

## Related documents
- Children: [SET-CAPITULATION-SHORT](SET-CAPITULATION-SHORT.md), [SET-CAPITULATION-LONG](SET-CAPITULATION-LONG.md).
- Neighbours: [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md), [SET-ANTI](SET-ANTI.md), [SET-BOUNCE-SHORT](SET-BOUNCE-SHORT.md).
- [Setup_Taxonomy.md](../Setup_Taxonomy.md) (CON-002, CON-003, CON-004), [Risk_Management.md](../Risk_Management.md), [Psychology.md](../Psychology.md), [Market_Context.md](../Market_Context.md), [Stock_Selection.md](../Stock_Selection.md).
- Working notes: [P5-ENC-A notes](../../08_Intermediate/Synthesis/P5-ENC-A/notes.md).
