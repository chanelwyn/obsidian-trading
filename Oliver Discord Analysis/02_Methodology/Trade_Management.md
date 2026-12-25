---
title: Trade Management
type: methodology
status: draft
version: 0.2
phase: 5
task_id: P5-EXIT
generated_by: methodology-researcher
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology]
---
# Trade Management

## Purpose and scope

This document covers how Oliver manages an open position: building it (adds and scale-ins), reducing it, moving stops in practice, re-entries and flips, short-sale restriction (SSR), borrow and fills, holding into the close or overnight, swing versus intraday, what changes a plan mid-trade, and the management mistakes he documents.

Where profit is taken and what ends a trade is in [Exit_Logic.md](Exit_Logic.md). Stop placement, the trailing rule, adds, averaging down, split exits and sizing are in [Risk_Management.md](Risk_Management.md) (KR-0604, KR-0607 to KR-0616, KR-0619, KR-0628, KR-0630) and are cited, not repeated. The behavioural side (fear, prior losses, not holding winners) is in [Psychology.md](Psychology.md). Setup-specific management is in section 17 of each entry in [Setups/](Setups/).

Training material only (US Eastern trading dates before 2025-12-01). This is a research reconstruction of a documented discretionary method, not advice.

**Data limits.** Of the 288 taken trades in `01_Data/Trades.jsonl`, 104 carry a management note and 24 have two or more recorded entries. Oliver declined to publish his real execution markers because "每個出入點都有唔同既size, 有D 係open position, 有D 係add / reduce size" (‘every entry and exit has a different size; some open a position, some add or reduce size’), and said even he could not read them (QSI, 2025-01-06). Management is therefore reconstructed mostly from his words.

**Support timing** counts the cited evidence items by extraction temporal class, as in [Exit_Logic.md](Exit_Logic.md): decision-time accounts = `PRE_DECISION` or `DURING_EXECUTION` (mostly review accounts of execution), "after the fact" = `POST_OUTCOME` or `RETROSPECTIVE`. *Posted live* counts messages posted in the premarket or regular session of the trading day.

## Summary

- The position is usually built in steps: a first entry, then the main size at a second trigger that proves the stock; planned adds are dropped when the trigger does not come (KR-0500). In flushes he scales in, reduces when wrong and adds back when right (KR-0501).
- Reducing size gets opposite verdicts: endorsed when a trade stalls or the size is too heavy, criticised when he trims on every favourable leg before the target (KR-0502, CON-163).
- Stops move by structure (2-minute bar, prior bar low after the first target, day low for a held half, the higher low of a base); a break-even stop appears once in his own trades (KR-0503).
- Re-entries are routine when the thesis survives and a new trigger prints, often at smaller size after a loss (KR-0504). Repetition stops when breaks keep failing or the move is old, as on Day 3 (KR-0505, CON-164).
- Flips are common, and some are written down before or during the trade ("but if break, then long") (KR-0506).
- Short-side constraints (SSR fills, broker blocks on re-shorting, no shares) limit adds and re-entries on shorts and pushed him towards longs from August 2025 (KR-0507).
- His exits go at market, and the liquidity available at the exit, not the stop price, sets the result (KR-0508).
- Positions are intraday by default and no close-of-day rule is documented (KR-0509). Swing and overnight holds move from a stated intention (December 2024 to October 2025) to practice only in November 2025 (KR-0510).
- Mid-trade changes follow a running EV check driven by the next level's reaction, speed, tape, the index, a stock that refuses to move, new volume and halts (KR-0511).
- He grades entry and management separately; full early exits dominate his list of management mistakes, and the remedies he names had not visibly taken hold by the end of the period (KR-0512 to KR-0514).

## Principles

### A. Building and reducing the position

### KR-0500 · The position is built in steps: a first entry, then the main size at a second trigger
- **Statement:** The documented adds (KR-0614 in [Risk_Management.md](Risk_Management.md)) mostly follow one sequence: a first entry that is a test or "ok size", then the larger size at a second trigger that confirms the thesis.
  - WOLF (2025-06-24): "ok size" on the 0.63 break, a wait after the first volume burst, then "this break 0.66 i go huge" when the stock could not pull back.
  - TLRY (2025-07-09): after "一個假突破輸700 usd" (‘a fake breakout lost 700 USD’), re-entry at about half size on the second break of 0.6200, an add on the retest of 0.6200 as support, held to near the day high.
  - PONY Day 2 (2025-05-07): buys on the 14.40 and 14.80 breaks and an add at 14.98-14.99 for 15.00, ‘because strong stocks normally break whole numbers easily’.
  - GPUS (2025-10-09): 20k on the first leg and 50k on the second pullback; here the small first size was, in his words, because he was still shaken (KR-0807), not a plan.

  Single adds on the next trigger: FUBO "break $5 add more"; CPRI added on the break of the higher low at 20.53; M "final add breakdown 15.90"; NFE "1.60 bouncy ball add"; ATYR ‘added into the 1.1 break’. Planned adds are dropped when the trigger does not come: QSI's planned full-size add near 4.27 broke the other way; on ASML the planned add at 72x was not needed because "佢呢下就已經彈左" (‘it had already bounced’).
- **Type:** practice
- **Classification:** OBSERVED · **Confidence:** HIGH — adds on at least eleven dates (KR-0614); the small-then-large sequence on four.
- **Applies when:** a level or bar break in the trade's direction after entry; **Does not apply / limits:** add sizes are rarely numeric; adds against the move are KR-0615 and KR-0501.
- **Evidence:** EV-R-20250625-008-a, EV-R-20250625-013-a, EV-R-20250710-021-a, EV-R-20250710-019-a, EV-R-20250710-023-a, EV-R-20250710-026-a, EV-R-20250508-011-a, EV-R-20251010-040-a, EV-R-20250109-022-a, EV-R-20241115-006-a, EV-R-20241212-016-a, EV-R-20250909-003-a, EV-R-20250916-008-a, EV-R-20250107-041-a, EV-R-20241016-023-a · **Charts:** IMG-d7f34d2ed606, IMG-920d6b667123
- **Counterexamples / exceptions:** adds against a strengthening move (ACHR, PLRX), which he calls errors (KR-0615).
- **Support timing:** decision-time accounts 9, after the fact 6, posted live 0, on 11 dates · **Period:** 2024-10-15 to 2025-10-09

### KR-0501 · In a flush: scale in, reduce when wrong, add back when right
- **Statement:** In capitulation and dip-buy trades the position is built and cut in small pieces. CAN (2025-07-15): "唔對路, 減減減, 最後一野見對路又再加返" (‘not right, reduce, reduce, reduce; in the end, when it looked right, add back’). SES (2025-07-07): "long 0.81, 0.82 唔對路就走哂, 再急跌去到0.80 再long, 0.81 食哂" (‘at 0.82, not going right, sold everything; after another sharp drop to 0.80, long again, took it all at 0.81’). ASML (2024-10-15): a planned ‘catch 20 here, catch again if it falls to 72x, maybe stop at 71x’ (translation). QSI: spike shorts at 4.60 and 4.55. These scale-ins are small or test size with a predefined stop; no general averaging-down rule exists (KR-0615).
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — his own words on four dates, all in flush or spike trades.
- **Applies when:** capitulation and over-extension entries; **Does not apply / limits:** trend-continuation trades, where adds come only in the trade's favour (KR-0500).
- **Evidence:** EV-R-20250716-024-a, EV-R-20250708-016-a, EV-S-20250708-004-b, EV-R-20241016-020-a, EV-R-20250107-044-a · **Charts:** IMG-c3c464d42de7
- **Counterexamples / exceptions:** NAK (2025-07-17), bought at 1.45 and held without a plan as it flashed lower (EV-R-20250718-024-a).
- **Support timing:** decision-time accounts 4, after the fact 1, posted live 0, on 4 dates · **Period:** 2024-10-15 to 2025-07-15

### KR-0502 · Reduce when the trade stalls or the size is too heavy; do not trim on every favourable leg
- **Statement:** Two kinds of reduction get opposite verdicts.
  - **Endorsed:** cut size when the trade does not go: RUN "short the breakdown 10k, but didn't go immediately, i cut down to 3.6k and eat 7.05"; after IBRX, "if something slow and didn't go right away in you favour, then need to consider cuting size". When heavy but the daily and intraday picture still look good, trim tiers instead of exiting: ‘like 4 tier, can cut to 1 tier or 2’ (answer to a student, 2025-07-24).
  - **Criticised:** trimming on each favourable leg before the target. PONY (2025-04-25): the target was the prior daily bar high 7.7, but "every run down i cut size, finally eat all near 8.00 / i management so badly..."; ABSI (2025-07-25): "i cut my size very quick to underperformance" and "my trade management very very bad"; PSKY (2025-08-13): the second short was closed early because the size felt too big and the profit came too fast (KR-0807).
- **Type:** practice (endorsed form) and disqualifier (criticised form)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — both sides in his words on separate dates; all retrospective; PONY checked in R-20250426-011 to R-20250426-015.
- **Applies when:** any position larger than a test size; **Does not apply / limits:** the split exit at a planned first target (KR-0616, [Exit_Logic.md](Exit_Logic.md) KR-0407) is not ‘trimming on every leg’.
- **Evidence:** EV-R-20250301-030-a, EV-R-20241212-032-a, EV-S-20250724-002-a, EV-S-20250724-005-a, EV-R-20250426-013-a, EV-R-20250426-015-a, EV-R-20250728-011-a, EV-R-20250728-020-a, EV-R-20250814-037-a
- **Counterexamples / exceptions:** see CON-163.
- **Support timing:** decision-time accounts 0, after the fact 9, posted live 0, on 6 dates · **Period:** 2024-12-11 to 2025-08-13

### B. Moving the stop

### KR-0503 · Stops move by structure in practice; a break-even stop is rare
- **Statement:** The trailing rule is KR-0611 in [Risk_Management.md](Risk_Management.md). In his own documented trades the stop moves are:
  - to the 2-minute bar: CPRI held 50% "by 2min bar high"; XYZ "hold 1/3 2min bar low stop"; FUBO and SNOW left the remainder to a 2-minute bar break;
  - to the prior bar low once the first target is reached: BULL;
  - to the day low for a held half: EDU; HUMA "only give half for the day low stop";
  - to the higher low of a base: GPUS (hypothetical) "set stop higher low 4.9x ... or let the 2min bar move the stop".

  A break-even stop appears once in his own trades (CLSK, 200 shares ‘left at breakeven’); IREN's "breakeven" was a scratch exit, and "50% breakeven, 50% stop by 2min bar high" was another trader's plan. A fast move away from the entry removes the question: "luckily bounce very well, so that i don't need to risk $ from the beginning of the trade" (CORT). Strong-news trades keep the day low rather than the minute bar ("don't stop all using min bar low", FUTU; KR-0609). A third-party playbook slide trails 0.20 below the 9-EMA (ORCL); Oliver calls it "the same pattern", but no EMA trail appears in his own trades.
- **Type:** practice
- **Classification:** OBSERVED · **Confidence:** MEDIUM — eight trades on eight dates, mostly retrospective accounts; the rarity of break-even stops is a search result.
- **Applies when:** a position that has started working; **Does not apply / limits:** the 1- versus 2-minute choice is unresolved (CON-041).
- **Evidence:** EV-R-20241115-009-a, EV-R-20250504-030-a, EV-R-20250109-022-a, EV-R-20240926-014-a, EV-R-20251009-009-a, EV-R-20250122-013-a, EV-R-20251008-036-a, EV-R-20250506-035-a, EV-R-20241112-011-a, EV-R-20240830-006-a, EV-R-20240906-002-c, EV-R-20250402-019-a, EV-R-20241210-022-a, EV-R-20240925-021-a
- **Counterexamples / exceptions:** none in which he moves a stop to break-even and comments on it. Searched ‘move (the|my) stop|raise stop|stop to|break ?even|保本|trail’ in Oliver's evidence (23 records).
- **Support timing:** decision-time accounts 6, after the fact 8, posted live 0, on 14 dates · **Period:** 2024-08-29 to 2025-10-08

### C. Re-entries and flips

### KR-0504 · Re-enter after an exit when the thesis survives and a new trigger prints
- **Statement:** Re-entries are routine:
  - SES (2025-07-07): sold all at 0.82 when "唔對路" (‘not right’), re-bought the next flush at 0.80, out at 0.81;
  - TLRY (2025-07-09): re-entered at about half size on the second break after the fake first break;
  - FUBO (2025-01-08): after the failed $5 break, "important to observe how it pullback"; the pullback held above 4.90, so he bought near its low;
  - PSKY (2025-08-13): flat on the prior-bar-high break, then re-shorted the renewed breakdown;
  - PONY (2025-05-07): shorted again at the lower high near 15.00 with risk at 15.01;
  - WOLF (2025-05-21): bought again on the flat breakout near 0.98;
  - ELBM (2025-10-15): "after break 3, no strong momentum follow, I re buy it 3";
  - NIO (2025-06-04): sold the long and "short some back 3.89 and eat 3.84".

  What a re-entry needs, from these cases: the structure still intact (FUBO's pullback held above 4.90), a fresh trigger, and often a smaller size after a loss (TLRY). For re-shorts after an over-extended move he first wants a pullback and a bounce ("bouncy ball", ELBM).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — at least eight dates; several described as executed during the session.
- **Applies when:** the original thesis is unchanged; **Does not apply / limits:** blocked re-entries (TVGN's broker, KR-0507) and moves that have already run without a bounce (NFE).
- **Evidence:** EV-R-20250708-016-a, EV-R-20250710-023-a, EV-R-20250109-019-a, EV-R-20250109-022-a, EV-R-20250814-034-a, EV-R-20250508-024-a, EV-R-20250522-025-a, EV-R-20251016-060-a, EV-R-20250605-013-a, EV-R-20251016-076-a
- **Counterexamples / exceptions:** TVGN, "after I close, TD not allow to short again" (EV-R-20241022-033-a); UNCY, the computer was already off (EV-R-20250611-010-a); NFE, he did not want to chase the short again at 2.5 after a fall with no bounce (EV-R-20250516-018-a).
- **Support timing:** decision-time accounts 9, after the fact 1, posted live 0, on 8 dates · **Period:** 2025-01-08 to 2025-10-15

### KR-0505 · Stop repeating the entry when breaks keep failing or the move is old
- **Statement:** Repetition ends on evidence:
  - ROKU: the best trade "may be 64 double top / because so many breakdown turn out failed";
  - WOLF (2025-03-28): "i did short every breakdown, but almost every breakdown with some kind of failness ... never mind, not hurt at all ... only can't win big";
  - KSS: day-low breaks that "換黎green print跌唔落" (‘get green prints in return and cannot fall’), so a bar-high-break long "而唔係不斷9 long 博反彈" (‘rather than blindly going long again and again to gamble on a bounce’);
  - RR (2025-01-16): stopped at 2.80 many times into a "crazy hold bid";
  - PDD: scalps of a "stupid seller" repeated "until it won't work anymore";
  - ACHR (2025-02-28): "at that moment i realize im fucking wrong, and give up and move on", after about 1k lost;
  - RR (2025-09-25, posted at 11:56 ET during the session): "今日既問題係day 3 再gap down / 其實好唔應該再short" (‘today's problem: Day 3 gapped down again; I really should not have shorted again’);
  - XYZ: after a strong rejection, "not interested shorting near 44.30 now, unless it form longer term range at low".
- **Type:** disqualifier
- **Classification:** EXPLICIT · **Confidence:** HIGH — on at least seven dates, one posted live; RR and ACHR checked in the original messages.
- **Applies when:** repeated entries on the same idea; **Does not apply / limits:** one-sided daily states where he shorts "every possible short setup" (KR-0112 in [Market_Context.md](Market_Context.md)); see CON-164.
- **Evidence:** EV-R-20241101-019-a, EV-R-20250329-021-a, EV-R-20241127-016-a, EV-R-20250117-001-b, EV-R-20240913-005-a, EV-R-20250301-020-a, EV-R-20250925-039-a, EV-R-20250504-015-a
- **Counterexamples / exceptions:** NFE 2025-09-08: "Weak daily, down trend, gap down below dailyl support ... then you just need short every possible short setup" (EV-R-20250909-009-a).
- **Support timing:** decision-time accounts 1, after the fact 7, posted live 1, on 8 dates · **Period:** 2024-09-12 to 2025-09-25

### KR-0506 · Flip when the level answers decisively; some flips are planned in advance
- **Statement:** Flips are documented on at least ten dates:
  - UPS (2025-01-31): "breakdown pre market low short", then at the previous day's support "反手" (reverse) to long;
  - QBTS (2024-12-12): the pullback held 4.16-4.17 under the 4.20 hold ask, "this really make me thinking 4.20 hold ask will be break ... and when attacking 4.20, I help to attack also";
  - PONY (2025-05-07): long to short when the 15.00 break failed against a "really big seller";
  - RGTI (2025-05-06): all short profit taken at the 9.2 daily support as SPY turned, then long;
  - SNAP (2025-04-30): long on the failed breakdown; NIO (2025-06-04): long out, short "back 3.89";
  - IXHL (2025-07-23): "long short long ... eat all leg";
  - opening-drive shorts turned into bottom longs: CHPT, OKLO, ABSI ("I exactly short the open, and long the exact bottom");
  - RR (2025-01-16): the ideal trade would have been long 2.79 and flip short at 2.77.

  Some flips are written down before or during the trade: ORCL's two-branch plan (2024-09-13); AIIO in the student room during the session, "1.95 hold ask ... but if break, then long" (2025-09-24) and "i change my mind, short below 2.5 / long above 2.5 / my bias" (2025-09-26). When the read is unclear he has held "5050 both side long and short" (SNAP).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — ten-plus dates; the two AIIO items were posted live (read from screenshot crops, so OBSERVED for those two).
- **Applies when:** a level where the tape or index gives a clear answer; **Does not apply / limits:** before late November 2024 he usually did not take the bounce side ("normally I short them, and let it bounce ... but actually can catch the bounce also", KSS).
- **Evidence:** EV-R-20250201-003-a, EV-R-20241213-021-a, EV-R-20250508-020-a, EV-R-20250507-007-a, EV-R-20250501-055-a, EV-R-20250605-013-a, EV-R-20250724-037-a, EV-R-20240909-001-a, EV-R-20241116-016-a, EV-R-20250728-010-a, EV-R-20250117-001-b, EV-R-20240914-010-a, EV-S-20250924-006-a, EV-S-20250926-018-b, EV-R-20250501-034-a
- **Counterexamples / exceptions:** KSS (EV-R-20241127-027-a), as above.
- **Support timing:** decision-time accounts 9, after the fact 6, posted live 2, on 14 dates · **Period:** 2024-09-06 to 2025-09-26

### D. Short-sale restriction, borrow and fills

### KR-0507 · Short-side constraints limit adds and re-entries on shorts
- **Statement:** After a broker "ban issue" in August 2025 he found it "almost impossible to get enough share in SSR mode", so "now i more like long than short ... long no limit, that make the EV much higher for me" (checked in R-20250830-009 and R-20250830-010). ALTS's 6.10 bouncy ball could not be filled in SSR mode; on ATYR the short side ‘often cannot fill or the broker has no shares’; DVLT was graded an "A+ long trade" partly because SSR would not limit the size; his watchlist notes carry entries such as "C, if ssr". Management consequences: a covered short may not be re-established (TVGN, "after I close, TD not allow to short again", 2024-10-21); adds to a short depend on getting shares; the second break may not fill at all (ZI: on the second breakdown ‘he could not fill any shares’). The sizing side is KR-0606 in [Risk_Management.md](Risk_Management.md) and the selection side KR-0209 in [Stock_Selection.md](Stock_Selection.md).
- **Type:** context-dependent
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — six dates, all retrospective; the SSR fill problem dates from August 2025, the broker block from 2024.
- **Applies when:** shorts in SSR mode or hard-to-borrow names; **Does not apply / limits:** how an open short is managed differently under SSR (for example fewer re-shorts) is inferred, not stated.
- **Evidence:** EV-R-20250830-009-a, EV-R-20250903-009-a, EV-R-20250916-011-a, EV-R-20251030-015-a, EV-S-20250930-013-a, EV-R-20241022-033-a, EV-R-20241114-029-a · **Charts:** IMG-916be6af9c07
- **Counterexamples / exceptions:** none found; searched ‘ssr|short sale|uptick|locate|borrow|htb|hard to borrow|not allow|can't short’ in Oliver's evidence (13 records).
- **Support timing:** decision-time accounts 1, after the fact 6, posted live 1, on 7 dates · **Period:** 2024-10-21 to 2025-10-29

### KR-0508 · Exits go at market, and the liquidity at the exit sets the real result
- **Statement:** His exit fills are market orders: a student asked about the RR trade, "using market order in this trade?", and he answered "yes"; every visible fill on his RR, HOND and AIIO execution crops is marked MKT. What he can actually get out at decides the outcome: ZONE (2025-11-10), "0.50 short if can exit 0.501x-0.5050 I think totally fine / but this stock no liq for me to exit until 0.5150-0.5200 / not a very big regret trade. but have room for improvement"; QUBT (2024-11-19), "luckily i m fast, so that I can exit 2.54" in a spike that hit his order. A poor entry fill shortens the hold (UPS, KR-0612), and platform lag reduces trading (XPEV and TAL, "the das still crazy lag, i didn't play much") and widens losses (KR-0619, KR-0623).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — five dates; the market-order habit is shown on three execution crops in one week (2025-09-23 to 2025-09-26).
- **Applies when:** fast or thin stocks; **Does not apply / limits:** range scalps, where he rests orders at the edges (PDD "just put bid on bottom and ask on top of the range").
- **Evidence:** EV-S-20250924-005-a, EV-S-20250924-003-a, EV-S-20250923-006-a, EV-R-20251111-013-a, EV-R-20241120-018-a, EV-R-20250131-015-a, EV-R-20250408-012-d
- **Counterexamples / exceptions:** PDD range play (EV-R-20250321-028-a).
- **Support timing:** decision-time accounts 1, after the fact 6, posted live 3, on 6 dates · **Period:** 2024-11-19 to 2025-11-10

### E. Holding beyond the session

### KR-0509 · Intraday by default; no close-of-day rule is documented
- **Statement:** Nearly all documented trades open and close inside the morning session he trades, which usually ends around 10:30 ET (CON-040 and KR-0621 in [Risk_Management.md](Risk_Management.md)). Late holds are uncommon and he judged one not worth it: waiting for APPS to break the 2-minute bar high kept him until 2:30 AM Hong Kong time. Afternoon trading does happen: on 2025-07-11 he ‘considered himself done’ but kept scalping OPEN's afternoon range for "almost another 4k". No statement about holding into the close, or flattening before it, was found. UNKNOWN: what he does with an intraday position still open near 16:00 ET.
- **Type:** context-dependent
- **Classification:** INFERRED · **Confidence:** LOW — an absence finding plus three session accounts.
- **Applies when:** day trades; **Does not apply / limits:** the November 2025 overnight holds (KR-0510).
- **Evidence:** EV-R-20241108-016-a, EV-R-20241108-019-a, EV-R-20250714-005-a, EV-R-20250714-008-a
- **Counterexamples / exceptions:** none found. Searched ‘close position|into the close|收市|end of day|until close|overnight|over night|after hour’ in Oliver's evidence (43 records; the overnight hits are in KR-0510).
- **Support timing:** decision-time accounts 0, after the fact 4, posted live 0, on 2 dates · **Period:** 2024-11-07 to 2025-07-11

### KR-0510 · Swing and overnight holds: a stated intention that becomes practice only in November 2025
- **Statement:** The training record shows a slow move from day trading towards holding:
  - **2024-12-04, U:** he ‘did not hold any of it to turn it into a swing’ although the daily supported one; a day-trade stop meant it could not become a swing.
  - **2025-08-04, JOBY:** ‘consider holding at least 30%’ as a swing, with the day low as the swing stop; his condition is "if the intraday align with daily, and win immediately so that i can sit without lossing" (KR-0630).
  - **2025-09-19:** ‘find the setup on the daily chart, enter intraday, risk the day low’; Lance's swings are ‘Multiday Strong Breakout and Daily Capitulation Turn ... only held longer’; the reason is capital efficiency as size grows; he says he does not yet know swing trading.
  - **2025-10-08 and 2025-10-20:** BULL, "may be i should hold some for swing?"; BYND, "Should I consider swing it next time...?", followed by the counter-lesson that BYND fell "from 2.7 ... down to 0.5 without any meaningful bounce ... non day trade stuff ... ok ! back to day trade".
  - **2025-11-13 to 2025-11-24:** SNDK's crash is ‘more of a swing short’; "I realize my swing trading style also very short timeframe ... but at least I over night them"; a broker screenshot after the 2025-11-21 session lists overnight positions (a 2,000-share CYPH short and a short SNDK call); a BIDU short call appears in September. He then covered the CYPH short "near 2.3x" into the next open spike: "so stupid... / if hold, this is another 1k profit".

  He frames both styles the same way: day and swing trading are ‘all about EV’.
- **Type:** context-dependent (evolving)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — stated on seven dates; the only documented overnight stock holds are in late November 2025, and option positions are involved; swing sizing is undocumented.
- **Applies when:** winners aligned with the daily chart; **Does not apply / limits:** the multi-day breakout swing question is also CON-263 in [SET-MULTIDAY-BREAKOUT](Setups/SET-MULTIDAY-BREAKOUT.md).
- **Evidence:** EV-R-20241205-011-a, EV-R-20250805-011-a, EV-R-20250805-012-a, EV-R-20250805-013-a, EV-R-20250920-007-a, EV-R-20250920-009-a, EV-R-20250920-015-a, EV-R-20250920-019-a, EV-R-20251009-009-a, EV-R-20251021-003-a, EV-R-20251021-006-a, EV-R-20251114-004-a, EV-R-20251122-002-a, EV-R-20251122-004-a, EV-R-20251125-003-a, EV-R-20251125-004-a, EV-R-20251119-002-a, EV-S-20250923-013-a · **Charts:** IMG-f03d0a028641, IMG-4f7881b82196
- **Counterexamples / exceptions:** the BYND counter-lesson (EV-R-20251021-006-a).
- **Support timing:** decision-time accounts 1, after the fact 17, posted live 2, on 10 dates · **Period:** 2024-12-04 to 2025-11-24

### F. What changes the plan mid-trade

### KR-0511 · Mid-trade changes follow a running EV check
- **Statement:** He describes mid-trade decisions as re-asking the EV question: "ask every trade, how far it can go by how much prob" (2024-11-21); EV is highest at entry and "the EV go down a lot" while a trade sits (IBRX, KR-0613); on CODX the trade was "still very high EV" at 0.70-0.65 but not once price reached 0.55; "Every concept is the same , also EV stuff only" for day and swing trades alike. The documented triggers that change a plan are:
  1. **The next level's reaction:** ALTS "when it failed really hard at $4 ... I change my plan and take proffit"; HUMA "1.65 seller holding ... then i out half 1.64".
  2. **A change of speed:** RR, fast to slow; ELBM, "no strong momentum follow".
  3. **Tape events:** NIO's 5.70 big bid dropping; LICY's repeated 1.06 offers; a QBTS pullback that did "not even touch 4.10" against the hold ask "alert me".
  4. **The index or group:** "i want nvda momentum keep dropping" (2025-01-27); RGTI flipped at 9.2 as SPY turned; SNAP held with SPY.
  5. **A stock that refuses the expected move:** "if something should go down, but not going down -> strong" (FUBO).
  6. **New volume against the position:** GPUS "仆街 vol 再x2" (‘damn, volume x2 again’).
  7. **A halt or a better opportunity:** [Exit_Logic.md](Exit_Logic.md) KR-0413 and KR-0411.
- **Type:** discretionary judgement
- **Classification:** EXPLICIT · **Confidence:** HIGH — the EV framing is stated on four dates (2024-11-21, 2024-12-11, 2025-10-28, 2025-11-18), and each trigger appears in trade accounts, several described during execution; MSTR, CODX, NVDA and ALTS checked in originals.
- **Applies when:** any open position; **Does not apply / limits:** he gives no numeric threshold for "low EV"; the judgement is discretionary.
- **Evidence:** EV-R-20241122-022-a, EV-R-20241212-034-a, EV-R-20251029-035-a, EV-R-20251119-002-a, EV-R-20250905-019-a, EV-R-20251008-036-a, EV-R-20250123-009-a, EV-R-20251016-060-a, EV-R-20250911-003-a, EV-R-20250116-045-a, EV-R-20241213-017-a, EV-R-20250128-024-a, EV-R-20250507-007-a, EV-R-20250501-060-a, EV-R-20250109-011-a, EV-R-20251010-020-a
- **Counterexamples / exceptions:** changes he regrets: ANNX, satisfied early, "so 2.40 area breakout i give up" and missed the rest (EV-R-20250711-016-a); NFE, he judged the drop over-extended, went long against it and gave back profit until about 700 remained (EV-R-20250516-005-a; reading in the escalation verdict).
- **Support timing:** decision-time accounts 6, after the fact 10, posted live 1, on 16 dates · **Period:** 2024-11-21 to 2025-11-18

### G. Reviewing management

### KR-0512 · Entry and management are judged separately
- **Statement:** His reviews grade the entry and the management of a trade separately: PRQR (2024-10-17), "After I look back my PRQR trade, I managed so Bad !!!!"; PONY (2025-04-25), "I played PONY good entry but very bad trade management"; ABSI (2025-07-25), "my trade management very very bad"; CAN (2025-07-14), "入場點令, 但坐唔到" (‘the entry is right, but I can't sit’). The standard he sets is process, not P&L: "money is not important... I just really need to manage the trade well, then the result just let the market decide" (PRQR). Student playbooks he reviewed grade "trade management" with a letter; whether that template is his own framework is open (ESC-DB-S-01-01).
- **Type:** practice
- **Classification:** EXPLICIT · **Confidence:** HIGH — direct statements on four dates; PONY checked in the original messages.
- **Applies when:** post-session reviews; **Does not apply / limits:** the grades are verbal, with no scale.
- **Evidence:** EV-R-20241018-002-a, EV-R-20241018-014-a, EV-R-20250426-003-a, EV-R-20250728-011-a, EV-R-20250715-008-a, EV-R-20250107-051-a
- **Counterexamples / exceptions:** none found; searched ‘manage|management’ in Oliver's evidence.
- **Support timing:** decision-time accounts 0, after the fact 6, posted live 0, on 5 dates · **Period:** 2024-10-17 to 2025-07-25

### KR-0513 · Documented management mistakes, by kind
- **Statement:** The management mistakes he names fall into nine kinds:

  | Kind | Cases, in his words | See also |
  |---|---|---|
  | 1. Full early exit of a working trade | CAN "out all 0.81 and missed the whole trend" (2025-07-14); LYFT "cut profit all near 13.25 without any reason"; HUMA "close all ... bad decision"; RGTI out all early on an A+ short; ELF, BILL "i eat so fast again", OPAD "I didn't hold it, fk that"; CYPH covered at the next open spike | KR-0628, KR-0806, CON-160 |
  | 2. Trimming on every favourable leg | PONY "every run down i cut size ... i management so badly"; ABSI "cut my size very quick to underperformance" | KR-0502, CON-163 |
  | 3. Scaling out instead of trailing | OKLO "if follow lance 2min bar ... all out 20.80 area.. big difference" | [Exit_Logic.md](Exit_Logic.md) KR-0407 |
  | 4. Holding a failed trade without a plan | NAK, bought 1.45 and sat hoping as it flashed to 1.25 | KR-0613 |
  | 5. Repeating entries against a strengthening move | ACHR "realize im fucking wrong"; RR Day 3 "好唔應該再short"; PLRX profit given back by repeated shorts | KR-0505, KR-0615 |
  | 6. Fighting the trend after an early profit | NFE: early profit, then longs against an "over extended" drop, down to about 700 | KR-0809 |
  | 7. Giving up on a stock too soon or not watching after the exit | ANNX "2.40 area breakout i give up"; WOLF missed "之後既whole move"; ATYR "if I keep watching this stock, and won't miss 1.12"; UNCY, computer already off | KR-0504 |
  | 8. No swing piece kept | U, BULL, CYPH | KR-0510 |
  | 9. Size discomfort cutting the hold | PSKY "too big" and "too fast" | KR-0807 |

  Denominator: 86 of the 288 taken trades record a mistake; 45 of these mention an early exit, holding, cutting, management or size (keyword count on the trade records, approximate).
- **Type:** practice (stated lessons)
- **Classification:** EXPLICIT · **Confidence:** HIGH — each kind is in his own words; kinds 1, 5 and 7 on several dates.
- **Applies when:** reviewing management; **Does not apply / limits:** counterfactual profits in these lessons are his own estimates.
- **Evidence:** EV-R-20250715-006-a, EV-R-20250213-018-a, EV-R-20251008-040-a, EV-R-20250307-018-a, EV-R-20250208-017-a, EV-R-20250208-021-a, EV-R-20250830-008-a, EV-R-20251125-004-a, EV-R-20250426-015-a, EV-R-20250728-020-a, EV-R-20241119-022-a, EV-R-20250718-024-a, EV-R-20250301-020-a, EV-R-20250925-039-a, EV-R-20250211-011-a, EV-R-20250516-005-a, EV-R-20250711-016-a, EV-S-20250708-003-b, EV-R-20250917-016-a, EV-R-20250611-010-a, EV-R-20241205-011-a, EV-R-20251009-009-a, EV-R-20250814-037-a
- **Counterexamples / exceptions:** documented good management: CAN 2025-07-15 (EV-R-20250716-020-a), SNAP (EV-R-20250501-060-a), RXRX sat on the bar low (EV-R-20250607-010-a).
- **Support timing:** decision-time accounts 4, after the fact 19, posted live 1, on 22 dates · **Period:** 2024-11-18 to 2025-11-24

### KR-0514 · The remedies he names, and whether they took hold
- **Statement:** The remedies he states for management are: check volume after every entry ("please make the habit after entry, check the Vol"); ‘hold winning position, copy Lance, trust the bar low stop’; leave the last piece to the bar stop or cut "another half" instead of closing (HUMA); keep about 30% as a swing when the daily supports it (JOBY); switch to "killer mode" on A+ setups; keep watching a stock after the exit (WOLF, ATYR); "If win, don't sell early"; and, for students, a hindsight section that writes down the ideal entry, exit and size. The late-period record (HUMA and ELBM in October 2025, CYPH in November 2025) still shows full early exits, so within the training period the remedies are stated more than practised.
- **Type:** practice (stated remedies)
- **Classification:** EXPLICIT · **Confidence:** MEDIUM — the remedies are explicit; the judgement that they had not taken hold is researcher inference from the late cases.
- **Applies when:** working positions; **Does not apply / limits:** none stated.
- **Evidence:** EV-R-20250715-009-a, EV-R-20250522-043-a, EV-R-20251008-040-a, EV-R-20250805-011-a, EV-R-20250307-022-a, EV-S-20250708-003-b, EV-R-20250917-016-a, EV-S-20250821-001-a, EV-S-20250212-004-a, EV-R-20251016-065-a, EV-R-20251125-004-a
- **Counterexamples / exceptions:** none found.
- **Support timing:** decision-time accounts 0, after the fact 11, posted live 1, on 11 dates · **Period:** 2025-02-12 to 2025-11-24

## Contradictions

### CON-163 · Scaling out endorsed versus "every run down i cut size"
- **Position A:** exit in parts, one part on momentum loss or a first target, one part on the bar stop (2025-09-24, EV-S-20250925-006-a; KR-0616); HIMS 3/4 then 1/4 (2025-02-20, EV-R-20250221-014-a); EDU half at 46.20 (2025-01-21, EV-R-20250122-013-a).
- **Position B:** PONY "every run down i cut size, finally eat all near 8.00 / i management so badly" against a 7.7 target (2025-04-25, EV-R-20250426-013-a, EV-R-20250426-015-a); ABSI "cut my size very quick to underperformance" (2025-07-25, EV-R-20250728-020-a); OKLO's scale-out cost "big difference" against a 2-minute trail (2024-11-18, EV-R-20241119-022-a).
- **Possible explanation:** scaling is endorsed when one portion is kept for the planned target or the structural stop; what he criticises is reducing on every move in his favour with no kept remainder, or before the target. The OKLO criticism is made with the later chart in view (hindsight).
- **Status:** EXPLAINED

### CON-164 · "Short every breakdown" while the bias holds versus ‘really should not short again’
- **Position A:** with a one-sided daily, "short every possible short setup" (NFE, 2025-09-08, EV-R-20250909-009-a); "if you spot stock over extended, and turn, you can just stupidly short every breakdown" (2025-08-13, EV-R-20250814-042-a); re-short each new day-low break (JBLU, EV-R-20241031-007-a).
- **Position B:** "今日既問題係day 3 再gap down / 其實好唔應該再short" (RR, 2025-09-25, EV-R-20250925-039-a); ROKU "so many breakdown turn out failed" (2024-10-31, EV-R-20241101-019-a); WOLF "almost every breakdown with some kind of failness" (2025-03-28, EV-R-20250329-021-a).
- **Possible explanation:** the repeat rule is conditional on the daily state (KR-0112 in [Market_Context.md](Market_Context.md)) and on the day count (KR-0118): Day 3 of a fall reads as late, and repeated failed breaks are evidence against the bias. The setup-level version is CON-221 in [SET-REVERSAL-PATTERN](Setups/SET-REVERSAL-PATTERN.md).
- **Status:** EXPLAINED (conditional rule)

## Open questions and evidence gaps

- **Holding into the close:** UNKNOWN; no statement either way (KR-0509).
- **Swing management:** swing size, adds and stops beyond ‘risk the day low’ are undocumented; overnight stock holds appear only in late November 2025 (KR-0510).
- **Add sizes:** rarely numeric; the first-then-main sequence is documented in four cases (KR-0500).
- **SSR and open shorts:** how the SSR fill problem changed the management of open shorts (adds, re-shorts) is inferred (KR-0507).
- **Remedies:** whether the stated remedies changed behaviour is not visible within the training period (KR-0514).
- **Live flip notes:** the two AIIO flip statements are read from screenshot crops (EV-S-20250924-006-a, EV-S-20250926-018-b).
- **Escalations:** ESC-DB-S-01-01 (is the students' management grade his framework?) stays open; ESC-TB-R-2025-01-a-04 (LICY "stop when break $1") is unresolved; verdicts on ESC-TB-R-2025-06-a-01, ESC-TB-R-2025-05-a-01 and ESC-TB-R-2024-08-a-01 are in `08_Intermediate/Synthesis/P5-EXIT/escalations.md`.

<!-- later-evidence:start topic -->
## Later evidence (December 2025 to June 2026)

The rules above were frozen on evidence up to 30 November 2025. They were compared with the later months through the 60 master rules ([Holdout_Rule_Check.md](../06_Validation/Holdout_Rule_Check.md)); a rule that is not listed here gained nothing new. New rules: [Later_Evidence.md](Later_Evidence.md), [Support_After_a_Fall.md](Support_After_a_Fall.md).

| Rules here | What the later months add | Source |
|---|---|---|
| KR-0501 | **Exception.** Small first lots may go in before the turn, sized to sit through a further fall. | KR-1326 |
| KR-0504 | **Adds.** Many orders on one idea count as one trade. | KR-1330 |
| KR-0511 | **Through KR-0070.** Fix the potential reward before entry and manage against it. EV falls near the target when the trailing stop is far; far from target it justifies holding. | EV-S-20251220-008-a, EV-S-20251220-009-a, EV-S-20260319-062-a, EV-R-20260113-043-a |
| KR-0508 | **Through KR-0071.** In a capitulation, small starter lots carried no price stop until a 2x volume bar printed, sized to sit through further fall. A one or two tick pullback is not invalidation. | EV-S-20260131-028-a, EV-R-20260113-042-a, EV-S-20260211-003-a, EV-R-20260325-031-a |
| KR-0509, KR-0510 | **Through KR-0077.** Swing was a fallback while day trading did not pay; set aside by March, to return after a big market fall with a new theme. Swings exit on the daily chart. | EV-R-20251204-030-a, EV-R-20251205-062-a, EV-R-20251204-060-a, EV-S-20260320-027-a |
| KR-0512 | **Through KR-0085.** Reviews lapsed around April 2026: he says he was too lazy about journalling and trading. In June he says he is inclined to drop the weekend review. | EV-R-20260109-002-a, EV-R-20251216-003-a, EV-R-20260410-010-a, EV-R-20260421-012-a |
| KR-0513 | **Through KR-0089.** Named errors also include a stop too tight for the reward (TTD, HUMA) and dropping a working name after one leg (DCH). | EV-R-20260107-013-a, EV-R-20260313-005-a, EV-R-20260325-036-a, EV-R-20260227-009-a |
<!-- later-evidence:end topic -->

## Related documents

- [Exit_Logic.md](Exit_Logic.md): targets, speed exits, hold signals, partial and trailing exits, invalidation, time, halts and news, the family table.
- [Risk_Management.md](Risk_Management.md): stops and trailing (KR-0607 to KR-0613), adds (KR-0614, KR-0615), split exits (KR-0616), slippage (KR-0619), session length (CON-040), swing and halt risk (KR-0630).
- [Psychology.md](Psychology.md): not holding winners (KR-0806), fear and prior losses (KR-0807), giving back gains (KR-0809), process over P&L (KR-0812).
- [Market_Context.md](Market_Context.md): one-sided daily states (KR-0112), day count (KR-0118).
- [Stock_Selection.md](Stock_Selection.md): broker constraints (KR-0209).
- [Setup_Encyclopedia.md](Setup_Encyclopedia.md) and section 17 of each entry in [Setups/](Setups/).
