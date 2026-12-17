---
title: P5-NOTRADE working notes
task_id: P5-NOTRADE
status: complete
---
# P5-NOTRADE working notes

Fresh run started 2026-12-17 (notes folder was empty). KR range KR-0700..0799, CON-180..199.

## Inputs read
- topic_no_trade.tsv: 182 rows (read in full, compact).
- Trades: 655 total; status rejected 7, watched 11, missed 94 (dump in /tmp/oliver/P5-NOTRADE/trades_nt.txt).
- Sessions with no_trade occurred/reason: 17.

## Candidate themes (leads; verify originals)

### Market / day conditions
- "Boring"/few-opp days -> size down, wait, defence, breakeven acceptable: EV-R-20241120-010-a (size down and wait), EV-R-20241112-013-a (test lots 400-600, "defense day"), EV-R-20250219-001-a (premarket nothing interesting, play safe day), EV-R-20250709-013-a (few-opp day breakeven fine), EV-R-20251028-001-a (Monday no news no good daily, not a day to be aggressive, protect), EV-R-20250626-007-a (if no news stands out, wait for another good period), EV-R-20240916-003-a (1-2 captures enough; none -> flat at worst), EV-R-20251111-017-a (wait for easy money).
- Boring-day labels: EV-R-20241212-002-a, EV-R-20250410-001-a, EV-R-20250708-002-a, EV-R-20250714-001-a, EV-R-20250716-022-a, EV-R-20250524-002-a, EV-R-20250619-002-a, EV-R-20240831-001-a, EV-R-20241108-001-a, EV-R-20250214-001-a, EV-R-20250910-002-a, EV-R-20250920-002-a, EV-R-20251031-008-a, EV-R-20251125-006-a.
- But on boring days he still traded something: EV-R-20241212-002-a (looked around, QBTS bb long), EV-R-20241108-022-a (APPS/NIO "nothing to do, just play"), EV-R-20240822-004-a (kept scalping JD), EV-S-20250708-003-a (boring but played SES WULF WOLF big) -> counterexample to "no trade on boring day"; it is "trade less / smaller", not abstain.
- Slow/range market before news: EV-R-20250410-003-a (wait trade ideas, keep changing stock); news day approach EV-R-20250410-018-a (slow small-spread stock, consolidation at high breakout).
- Platform lag days: EV-R-20250709-002-a, EV-R-20250714-001-a.
- Premarket nothing -> wait for Trade Ideas: EV-R-20240916-011-a, EV-R-20250402-005-a, EV-R-20250410-002-a; counter: EV-R-20251023-031-a/032-a (premarket "no opp" must adapt to trade idea) -> missing caused by over-reliance on premarket view.

### Stock disqualifiers
- Not in play / daily no man land: EV-R-20241227-002-a; Chinese stocks no man land ignore EV-R-20241010-001-c; CODX after offering price "no man land" EV-R-20251031-026-a.
- Wide spread -> very patient / accept missing: EV-R-20250402-008-a (CORT crazy spread wait), SERV EV-R-20250218-006-a (lesson accepts missing fast wide-spread stocks?) - verify.
- News: MCRB "scared to trade capitulation with news" (EV-R-20240909-011..013); NAK bankruptcy news hesitation (EV-R-20250718-026..031); CLF offering price spoils chart (EV-R-20251031-022-a); FMC fresh news, bad fundamentals, long-term downtrend -> no bounce long (EV-R-20251031-004-a).
- Broker restriction (cannot short): TIGR TD (EV-R-20241015-004-a), CRCL Schwab (EV-R-20250703-008-a), OP Schwab ban (EV-R-20250722-034-a), YYAI TD unknown (EV-R-20251010-054-a), ALTS SSR fill (EV-R-20250903-012-a).
- Personal dislike/history: SOUN (EV-S-20241224-001-a).
- Wrong side of daily: PONY uptrend background no interest shorting (EV-R-20250429-006-a); daily capi gap-up not breakout long; gap-down not breakdown short unless very clear bouncy ball (EV-R-20250312-012-a; counter EV-R-20250320-004-a); JOBY daily bar "nobody scared" bouncy ball useless (EV-S-20251001-008-a); gap too much no longer over-extended no chase (EV-R-20251005-075-a); EA far extended premarket weakness (EV-R-20250124-018-a); QBTS/RGTI drop too much for me (EV-R-20250109-002-a); DFLI gap to target (EV-R-20251007-020-a).
- Above VWAP don't short unless really capitulates (EV-R-20250722-006-a lance attribution).

### Timing / over-extension / waiting for confirmation
- Over-extended intraday move -> don't chase, wait for bouncy ball / bounce: ASTS EV-R-20250130-036-a; SERV EV-R-20250218-006-a; APLD EV-R-20250416-009-a; NFE EV-R-20250516-018-a; ARBE EV-R-20250109-029-a; GPUS over-extended upleg into 5 EV-R-20250506-027-a; WULF vertical ramp no chase long EV-R-20241022-016-a; PDD lows no interest shorting EV-R-20240827-004-a.
- Capitulation not yet -> wait: WULF EV-R-20241022-020-a; OPEN EV-R-20250722-007/010/012-a; PSKY EV-R-20250814-015/018-a; NAK vol & price x2 EV-R-20250718-035-a; FMC EV-R-20251031-006-a; ASST/NRGV EV-S-20250924-011-a; RR EV-R-20250925-004-a.
- Confirmation waits: OKLO 2-min bar high EV-R-20241119-008-a; APPS 2-min bar high EV-R-20241108-016-a; PSKY lower high EV-R-20250814-025-a; CAN buyer to hold EV-R-20250716-009-a; UNCY "if really breakout" EV-R-20250611-004-a; if-then EV-R-20250624-025-a, EV-R-20250624-027-a; PONY if-then EV-R-20250429-007-a.
- Too late: ASTS alert after flush (EV-R-20250130-031/036-a); open drive normally missed, prefers midday range EV-R-20250506-023-a; Day-1 turn hard, wait day 2 EV-R-20250925-031-a; premarket "no need to get in early/guess" EV-R-20250329-006-a.
- Choppy levels -> no entry: RGTI EV-R-20250717-027-a / 029-a.

### Personal
- Out all day, doesn't want to trade -> rest: EV-R-20250131-030-a.
- After 2 losing days premarket mindset: EV-R-20250307-004-a (psychology - cite Psychology.md KR).
- Computer off -> missed: NIO EV-R-20241002-009-b; 11:00 switch-off TIGR/DJT EV-R-20241015-002/004-a; GME EV-R-20250613-001-a; PLUG EV-R-20251008-057-a; UNCY EV-R-20250611-010-a; PDD 11:30 (TRD-20240912-PDD-02); WOLF 0.95 (TRD-20250521-WOLF-03); UPS stopped too early (TRD-20250130-UPS-03).
- Not interested after 1.1k (TRD-20241115-NU-01).

### Missed: attitude
- "never mind" FLYW EV-R-20250227-019-a; "5 extra setups a month is bonus" EV-R-20250506-008-a; database material APLD (EV-R-20240909-008..010); "it is what it is" EV-R-20241112-013-a; GME lesson don't give up EV-R-20250613-002-a; PONY missing due to first-hour only EV-R-20250507-032-a; watchlist structure EV-R-20250507-029-a; CTMX capi watchlist EV-R-20250515-010-a; replay missed in sim (TRD-20251014-ELBM-01).
- Missed due to bias: NU short bias (TRD-20241114-NU-01/04), VRT short bias (TRD-20241023-VRT-01), BURU thought long (TRD-20251014-BURU-03).
- Missed due to hesitation/execution: VKTX looked twice (TRD-20241104-VKTX-01), ZI fill (TRD-20241113-ZI-02), TNYA L2 decimals (TRD-20241217-TNYA-01), OTLK slow switch (TRD-20250828-OTLK-01), NAK news hesitation.

## Sessions with no_trade
SES-20240904, 20241104, 20241206, 20250213, 20250505, 20250625(F), 20250827, 20250909, 20250917, 20250919, 20251016(?), 20251027, 20251028(?), 20251029(?), 20251030, 20251031(?), 20251124.

## TODO
- grep Setups/ sections 18 and 23; Risk_Management.md and Psychology.md KR IDs (stop for day, discipline).
- Escalations.jsonl for no_trade/waiting topics.
- searches: holiday, low volume, choppy, cold market, half day, FOMC/CPI, earnings, spread, liquidity, too early, first 2 min bar, 9:30 no trade.
- verify originals for HIGH claims.

## Search results (2026-12-17, query.py find --author oliver)
- Holidays/half days: only EV-R-20250524-009-a (holiday Monday, nothing special planned), EV-R-20241226-001-a (holiday reflection, not trading rule), EV-S-20250618-003-a (watch video on holiday). -> NO documented holiday trading rule. Gap.
- FOMC/CPI/Fed/NFP: none. Election: EV-R-20241105-008-a (PRE, "be safe today again"), but EV-R-20241106-001-a (5-Nov easy day, many gappers, MQ easiest trade); GEO election news capi short loss EV-R-20241107-015-a; election/hot money tops hard EV-R-20241113-033-a. Tariff news wait EV-R-20250410-001/003/018-a.
- Low volume (market level): none. Stock-level: WRD low vol big spread -> small size EV-R-20250410-010-a; capi needs vol x2 EV-R-20250903-004-a, EV-R-20251022-005-a; crowded stocks vol x2 relative EV-R-20251015-037/042-a.
- Choppy: stock character TIGR EV-R-20241008-032-a; TSHA chok wicks EV-S-20251003-001-a; MQ lost 500 in choppy area after open EV-R-20241106-013-a (traded chop, lost); RGTI choppy support/resistance no entry EV-R-20250717-027/029-a; capi shape rounded with chop = not good EV-R-20250402-023-a; BBY after loss scalped easy chop small EV-R-20250305-025-a; OPEN afternoon chop scalp +4k EV-R-20250714-008-a (counter: chop traded profitably).
- Opening: no "sit out first N minutes" rule by Oliver found. Student only: "not comfortable to trade 1st 2min bar" EV-S-20250115-010-p (UNVERIFIED). OPEN too crowded capi EV-R-20250722-014-a. Breakouts mostly after 10:30 EV-R-20250520-016-a. Normally misses opening drive, prefers midday range EV-R-20250506-023-a. NIO room 1-min bar break if first bar range/red EV-R-20250912-014-a. HIMS late open standoff EV-R-20250226-023-a.
- Late: size down after 10:40 (SOUN) EV-R-20250219-015-a (ESC-TB-R-2025-02-a-02 unresolved re taken/missed). PONY breakouts any time EV-R-20250507-032-a.
- Spread: CORT wait patiently EV-R-20250402-008-a; SERV accept miss fast wide-spread EV-R-20250218-012-a; WRD small EV-R-20250410-010-a; SMMT small EV-R-20250603-017-a; GRPN no size up EV-R-20241114-040-a; PGY not for beginners EV-R-20241113-017-a; XYZ tough not for beginners EV-R-20250504-025-a; ENPH big spread 20k could major loss EV-R-20250523-004-a; QSG underestimated spread EV-R-20250403-009-a; lag -> no wide spread EV-R-20250128-036-a; small spread picks EV-R-20250405-017-a, EV-R-20250408-007-a; RXRX easy because slow, no spread EV-R-20250607-014-a.
- Broker/short: TIGR TD EV-R-20241015-004-a; TVGN TD re-short not allowed EV-R-20241022-033-a; WOLF TD blocked EV-R-20250522-008-a (INFERRED/LOW); CRCL Schwab EV-R-20250703-008-a; OP Schwab ban EV-R-20250722-034-a; SSR fills EV-R-20250830-009-a, EV-R-20250903-009-a; YYAI TD unknown EV-R-20251010-054-a; DVLT A+ long because not SSR limited EV-R-20251030-015-a.

## Existing KRs to cite (not repeat)
- Risk: KR-0602 (liquidity caps size), KR-0603 (test size), KR-0617 (max stop), KR-0620 (size down boring days, HIGH), KR-0621 (size down later), KR-0622, KR-0623 (lag), KR-0624 (aggression needs x2 vol), KR-0625 (stop conditions), KR-0627 (overtrading boring/lag), KR-0629 (chasing), CON-040.
- Psychology: KR-0801 (no chart no trade), KR-0802 (breakeven fine, HIGH), KR-0803 (no chase, HIGH), KR-0804, KR-0805 (missed acceptance, CONTEXT_DEPENDENT MED), KR-0810, KR-0811 (hesitation), KR-0813 (if-then), KR-0814, KR-0816 (bias), KR-0817 (fatigue), KR-0818, KR-0819 (absence 9 dates), KR-0820, KR-0821 (dull periods step away), KR-0822, CON-060.
- Market: KR-0105 (opportunity set grades day), KR-0106 (index veto), KR-0110, KR-0111 (back side), KR-0113, KR-0116 (too far too fast), KR-0121, KR-0123 (time of day), KR-0232? (Stock_Selection), CON-101.
- Selection: KR-0203 (no man land), KR-0204 (liquidity), KR-0209 (broker), KR-0212 (capi no news), KR-0216 (offering), KR-0223 (premarket over-extension), KR-0224 (empty premarket wait, HIGH), KR-0227, KR-0232, KR-0235 (rejection catalogue), KR-0238 (misses feed tools), CON-120.
- Setups s18/s23 read: SET-ANTI, BOUNCE-SHORT, BOUNCY-BALL(+LONG/SHORT), BREAKDOWN-SHORT, CAPITULATION(+LONG/SHORT), DAILY-OVEREXTENDED-TURN, DAY-LOW-BREAKDOWN, REVERSAL-PATTERN.

## Escalations bearing on topic
- ESC-TB-R-2025-02-a-02 (SOUN 11.40 taken vs missed; size down after 10:40) UNRESOLVED.
- ESC-TB-R-2025-05-a-02 (CEP in R-20250506-008: 2 May miss or 5 May idea) OPEN.
- ESC-TB-R-2025-07-a-01 (CRCL review date 2025-06-24) UNRESOLVED.
- ESC-TB-R-2024-11-a-01 (NU trade numbering, missed Trade?) OPEN.

## Verification log (show.py originals opened)
R-20240905-001 (fragment "唔係香港" unclear; keep reason UNKNOWN), R-20250131-026..034 (UPS: take rest, out all day; then 113 bouncy ball missed), R-20250814-014..018 (PSKY), R-20250722-002..014 (OPEN), R-20251031-004/006 (FMC), R-20250718-035 (NAK wait x2), R-20250506-004..012 (CEP/PONY/TSLA bonus; "琴日pre market"), R-20250219-003..018 (SOUN: "this day finally save my day" + "should have longed very heavy size ... 10:40 size down"), R-20250703-004..011 (CRCL "chart is the chart"), R-20250227-015..023 (FLYW never mind), R-20240909-007..015 (APLD/MCRB database, news fear, next time still do it), R-20250912-013..021 (NIO room long; watching RZLV), R-20250918-004..009 (QBTS/RGTI notes), R-20251028-001..004, R-20250130-032..040 (ASTS), R-20250218-008..016 (SERV), R-20250109-001..006, R-20241119-006..010, R-20250416-007..011, R-20250426-018..022, S-20250924-009..013 (contemporaneous, 10:08 ET), R-20241015-002..006, R-20250722-032..036 (OP), R-20250903-007..011 (ALTS SSR), R-20241022-018..022 (WULF), R-20251031-020..028 (CLF, CODX), R-20241112-011..015, R-20241212-001..004, R-20240822-002..006 ("my work is if I can spot breakeven point. I go for it"), R-20250429-004..008, S-20251001-004..008, R-20250124-016..020, R-20251023-030..034 (TNGX), R-20251125-004..008, R-20250410-001..005, R-20241105-006..R-20241106-002 (election "be safe" then "today is easy, many gappers"), R-20241024-020..022, R-20250522-031..033, R-20250516-017..022, R-20250402-007..009, R-20251008-049..051, R-20250613-001..002, S-20241224-001..002 (contemporaneous RTH 11:19 ET), R-20241002-008..010.
- Bankruptcy: WOLF watchlist "A!! bankruptcy" EV-R-20250522-004-a (bankruptcy news not a disqualifier per se); NAK hesitation because could not find news EV-R-20250718-043-a.

## Escalations
- ESC-TB-R-2025-02-a-02 -> RESOLVED: SOUN 11.40 breakout taken (R-20250219-004..006 "this day finally save my day") but under-sized (R-20250219-015..017, 10:40 size-down habit).
- ESC-TB-R-2025-05-a-02 -> RESOLVED (MEDIUM): R-20250506-008 refers to names flagged in the 5-May premarket ("琴日pre market", posted 2025-05-05 23:38 ET), separate from the 2-May CEP miss (R-20250504-034); EV-R-20250514-003-a mentions the 5-May alert screenshot.
- ESC-TB-R-2025-07-a-01 -> UNRESOLVED (chart date not checked; does not change the no-trade reading).

## Missed records coding (keyword, researcher)
94 missed; 43 with no cause recorded in the extracted record; absent (switched off/stopped early) 9 records: RILY 0821, PDD-02 0912, NIO 1001, DJT+TIGR 1014, UPS-03 2025-0130, WOLF-03 0521, GME 0612, PLUG 1007.

## Plan: KR-0700..0720 (21), CON-180..182, waited table (31 rows), miss-cause table, disqualifier quick reference.

## Build and outcome (2026-12-17)
- Document generated by /tmp/oliver/P5-NOTRADE/build.py from content.py (validates EV/TRD/IMG IDs, KR/CON ranges, holdout dates; computes support timing from posting time: contemporaneous = posted before 16:00 ET of the trading date).
- Result: 21 principles KR-0700..KR-0720 (HIGH 5: 0706, 0709, 0712, 0713, 0714; MEDIUM 13; LOW 3: 0702, 0704, 0715); CON-180..182; 237 distinct EV IDs, 69 TRD, 12 IMG; Table 1 waits 31 (13 awaited trigger, 4 other trigger, 4 missed, 1 passed, 1 chase, 8 not documented).
- Corrections during build: EV-R-20250106-010-a is retrospective (posted 2025-01-06 about 2025-01-02 premarket); KR-0707 and KR-0720 lowered to MEDIUM (no contemporaneous items).
- Images inspected: IMG-cb304b3e2e81 (PSKY: ~13.7 at noon to ~17.5 by 13:10; afternoon volume bars well below the 09:50 bar; status line 13:38 C 15.46 leaks later price), IMG-962a06adf297 (OPEN: three legs ~2.6 -> >4.2 by ~11:32; status line 12:12 C 3.89).
- Escalations answered: escalations.md (2 RESOLVED, 1 UNRESOLVED).
- records.jsonl: 21 candidate KB records (pre_freeze).
