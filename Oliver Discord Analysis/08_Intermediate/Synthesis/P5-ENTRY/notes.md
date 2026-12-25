# P5-ENTRY working notes (methodology-researcher)

Run started 2026-12-17. Fresh run (no prior notes/output). KR-0300..0399, CON-140..159.

## Inputs read
- setup_sections_entry.md (all 22 setups, sections 9-12) - full.
- Risk_Management KR-0603/0608/0612/0614/0615/0624/0629; Market_Context KR-0123/0124/0126/0128; Psychology KR-0801, CON-061; No_Trade KR-0712..0715, KR-0720.
- Setup CONs: 202/203/206/208/230/231/236/239/240/252/254/262.
- NOTE for coordinator: Market_Context.md KR-0123 has a leftover "Support timing: {{T}}" placeholder.

## Data checks (scripts in /tmp/oliver/P5-ENTRY/)
- Trades.jsonl: 655 trades; 282 taken; 219 taken with >=1 entry record; 120 with an entry price; 24 with >1 entry; 33 with a first-entry time (most approximate, read from charts).
  Time buckets of those 33: <09:30 1 (CHPT ~09:29 chart), 09:30-09:39 12, 09:40-09:59 7, 10:00-10:29 6, 10:30-11:59 4, 12:00-15:59 3.
- Oliver mentions of 1-min vs 2-min bars (show.py --search, training only, 68 msgs): 1m 23 (2024H2 11, 2025H1 7, 2025H2 5); 2m 45 (18/17/10). 1-min tied to capitulation turn entries ("1min bar low break is the best timing" R-20241113-004; R-20241114-038/049); "for the long side, i like to use 1 min bar" (R-20250522-037, WOLF review, context = reading/holding the leg, ambiguous). 2-min tied to bases/breaks (SES 2.35 2-min highs; CORT 2-min prior bar low; KDP; WULF; NIO stop).
- PRE-phase Oliver messages containing long/short: all are next-day reviews posted 04:00-09:00 ET (R-20240924-003.., R-20250130-.., R-20250523-003..). No documented premarket execution. QBTS 2025-03-20 "i still missed it in pre market" (EV-R-20250321-002-a).

## Verified originals (show.py)
- Chart first: S-20250925-016/019 (via KR-0801), S-20250926-009..013 (live room 10:35 ET: trade-idea gap list -> flat line -> tape hold ask -> main watch).
- Tape vs bar-break substitutes: R-20241114-037/038/039, R-20241114-048/049, R-20241113-004 ("1min bar low break is the best timing"), R-20251030-005/006 (DVLT: if you don't know tape, bottom already in).
- Tape needed for knife-catch: R-20250716-024..026 (CAN).
- Tape timeframe-free: S-20251005-001..005 (answer to STU-034).
- Tape overrides: SNAP R-20250501-052..056 (big ask 2.49 but tape buy buy -> all in long); QSI R-20250107-041/042 (hold bid -> no add); QBTS R-20241213-012..028 (short 4.19 under 4.20 hold ask; pullback not reaching 4.10, fights ask again, only to 4.16-4.17 -> "help to attack" 4.20; "this is where I made most money"); KSS R-20241127-015..026 (repeat day-low breaks with green prints -> bounce long "new area").
- SFIX R-20240926-007/008: weak tape still failed -> give up or smaller; not a reason to go long unless capi.
- Fake ECN: R-20250114-007/008/013/014.
- SPY red bar as stand-in: R-20250123-028..030 ("無乜盤睇, 但都係等到spy 真係出red bar").
- Early shorts with SPY dumping: R-20250507-007..012 (OGN/RGTI "short very very earily ... huge size", "far before the breakdown").
- Anticipation: PONY R-20250508-010..012 (add 14.98/14.99 expecting 15.00 break), R-20250508-027/028; PDD R-20250528-010/011 ("should be long and risk prior bar low before breakout"); R-20241226-011 (often bought 2 s before the break; practice measuring prints before the break).
- RZLV R-20251005-062..065: "如果唔預期呢下, miss左就Gg" = scenario must be prepared in the plan (planning anticipation, not early execution).
- Orders/fills: QUBT "I put ask 2.51 qubt short" R-20241120-014/015 (spiked to 2.54); FUTU R-20241210-012..014 (posted 10:20 ET live: mkt long filled 94.5, cut in a second; later: EV positive even at 94.5); ZI R-20241114-028..034 (can't fill second break / real break); APLD R-20250416-005; ALTS SSR R-20250903-009..011; VSAT R-20250212-004/005.
- Speed: VKTX R-20241105-005..007; NAK R-20250718-031/032 (seconds at 1.00); TNYA R-20241218-017..019 (late 1.02 vs fastest 0.99); ATYR R-20250917-016/017 (chase 1.14 -> 4,800 only).
- Size/adds/re-entry: TLRY R-20250710-018..024 (70k on first 0.62 break; second break half, 38k); GPUS R-20251010-040 (first leg 20k due to "陰影", then 50k); SES R-20250708-016/017 (0.81 out, re-long 0.80, "not good setup").
- Lowest risk: XPEV R-20241210-032 (live 10:24 ET); NIO R-20250605-006..008.
- Vol x2: R-20250925-008/009; breakout vol EV R-20250607-016.
- Hold bid live answer: S-20250821-001..008 (10:21-10:24 ET): "If win, don't sell early / If lose, 30 bid 穿, cut immediately / Unusual hold mean 10 times vol than average / buyer unusually bigger / hold until reason to sell". Student question S-20250819-011 (bid-hold support entry long).

## Escalations touched
- ESC-DB-S-02-01 (hold bid definition): RESOLVED in part - see escalations.md.
- ESC-TB-S-2025-01-a-03 / ESC-VB-S-2025-01-a-01: already UNRESOLVED by another task; nothing new found.
- ESC-DB-S-02-02, ESC-DB-S-01-01 (student checklist): searched "fight for price|long term setup|short term setup|management grade|tape confirm" - only student hits. Not my topic beyond noting; leave to P5-DH.

## Principle plan
KR-0300 chart first; 0301 trigger families; 0302 tape vs bar substitutes; 0303 1m vs 2m; 0304 volume dial; 0305 VWAP/EMA; 0306 index stand-in; 0307 conflict order; 0308 failed expected reaction overrides/flip; 0309 tape fallible; 0310 hold bid/ask;
0311 premarket; 0312 open; 0313 timed entries; 0314 after 10:30; 0315 wait default; 0316 anticipation conditions; 0317 speed;
0318 order price/type; 0319 fills; 0320 lowest-risk location; 0321 starter/adds; 0322 re-entry; 0323 family table; 0324 chain; 0325 hierarchy change.
CON-140 tape required vs bar substitute; CON-141 wait for break vs before it; CON-142 1m vs 2m.

## Status (end of run)
- Entry_Logic.md written: KR-0300..KR-0325 (26), CON-140..142 (3). check_methodology PASS; check_links 0 broken.
- Support timing filled by /tmp/oliver/P5-ENTRY/fill_timing.py from Evidence.jsonl temporal_class (+ in-session posting from Messages.jsonl for cited IDs only).
- Corrections after first check: FUTU (EV-R-20241210-013-a) and XPEV (EV-R-20241210-032-a) were posted during the NEXT day's session (trading date 2024-12-09), not during their own session; KR-0317 lowered to MEDIUM (reviews only); KR-0302 gained the CPRI and KULR in-trade accounts.
- escalations.md: ESC-DB-S-02-01 RESOLVED; ESC-TB-S-2025-01-a-03 and ESC-DB-S-02-02 UNRESOLVED.
