---
title: P5-PSY working notes
task_id: P5-PSY
status: complete
---
# P5-PSY working notes

Run: first run (directory empty at start). Output: `02_Methodology/Psychology.md`. KR-0800..0899, CON-060..079.

## Inputs read
- `topic_psychology.tsv` (545 records: 487 Oliver, 58 student; temporal 398 RETRO, 88 POST, 45 DURING, 14 PRE) - read in full (summary column).
- `topic_review.tsv` filtered with grep for fomo|chas|revenge|over-?trad|tilt|emotion|scared|fear|hesitat|greed|patien|discipl|out of control|stubborn|tired|追|怕|貪|心態|情緒|衝動|忍|紀律|驚|嬲|失控|攰 -> 112 hits, 10 not already in the psychology slice (read).
- `query.py find --text` for chase/FOMO (44 hits), overtrading/out of control/revenge/force (16 hits), hold/sit/too early (137 hits, 120 read).
- `Trades.jsonl` (training only): 655 trades; 282 `taken`; 86 taken trades carry a `mistakes` entry, 138 carry `lessons`; 94 `missed`.
- Denominator for date counts: 217 distinct trading dates with Oliver review-channel evidence (2024-08-19 to 2025-11-24).
- `QA_Pairs.jsonl` psych-related: QA-S-20250105-021, QA-S-20250115-002, QA-S-20250213-001, QA-S-20250925-015.
- Escalations: only ESC-VB-R-2025-10-e-01 (CRML chart marks / alert level 26.2 vs 26.5) touches a psychology case; it is a chart-reading question, not answered here -> no escalations.md.
- `02_Methodology/Risk_Management.md` did not exist at start (P5-RISK writing it); linked by filename only.

## Original messages opened (verification)
R-20241010-001 (overtrading, rule broken 2 days, "I don't need to make money"), R-20250403-001..003, R-20250517-001..007, R-20250521-001/002/008/010, R-20251113-002..014, S-20250925-019/020, R-20250614-001..009, R-20241116-001..028, R-20240909-013, R-20240822-001/008, R-20241114-002..016 + IMG-a503f8522b82 (looked at image: grading table C/A/C/C), R-20251016-012..041, R-20241018-012..014, R-20250222-002..022, R-20250307-002..006, R-20250212-002..006, R-20241002-003..006, R-20250715-006..013, R-20250728-011..021, R-20241113-004..008, R-20240922-012..015, R-20250516-010..012, R-20250718-040..044, R-20250724-038..041, R-20241008-001..003, R-20250114-009..011, R-20241112-012..014, R-20241022-001..003, R-20250305-024/025, R-20250218-011..013, R-20240916-002..004, R-20251114-014..016, R-20251125-007..009, R-20251125-017..023, R-20250405-024/026, R-20241107-013..016, R-20250128-012, R-20250220-009..017, R-20250814-035..038, R-20241024-001..008/025/026, R-20250208-024..029, R-20250528-022, R-20250710-014..016, R-20250626-001..008, R-20251028-001..003, R-20251111-015..019, S-20250927-005..012, R-20241212-034..038, R-20240827-011..014, R-20241119-035, R-20250301-020..025, R-20240914-001, R-20241009-001, R-20250207-001/002, R-20251015-028..031, R-20241226-001..016, R-20250501-001..007, R-20240913-009, R-20241015-002/003, R-20250611-009/010, R-20250613-001/002, R-20251008-057, R-20250619-008..010, R-20250211-011, R-20250218-030/031, R-20241108-019..022, R-20241023-015, R-20250708-010, R-20250714-005..014, R-20250522-023..027, R-20241111-033, R-20250131-007..009/028..031/037/038, R-20250805-010, R-20251010-010..012, R-20250416-009, S-20250212-001..003, S-20251002-005, S-20251103-001..004, S-20250106-004.

Extraction corrections noted:
- EV-S-20250925-019-a: the "overtrade" wording is in the next message S-20250925-020 ("the tape just make me easily over trading"); same EV covers both.
- EV-R-20250714-012-a: original R-20250714-012 says he *normally limits himself to 10:30*; R-20250714-013 says he now tries to trade until 1:30 while chatting with others.
- EV-R-20251113-002-c: "because I lost 3 days in a row" attaches to the drawdown-control decision as much as to the overtrading; causal reading ambiguous - not used as a revenge-trading example.
- Personal details in R-20241008-001, R-20250521-001, R-20251023-002 paraphrased as "personal reasons/commitments". Third-party trader names (R-20251113-007, R-20251125-017) not reproduced.

## Mistake categories (trade-level, from 86 taken trades with a recorded mistake; regex + manual cleanup)
- Not holding winners / exiting or cutting too early: 32 trades on 29 dates. Dates: 2024-10-01 CAPR, 10-03 TIGR, 10-17 PRQR, 10-22 SMR, 11-05 CLF, 11-12 IONQ-02, 11-21 MSTR, 12-04 U, 12-09 FUTU; 2025-02-07 BILL+ELF, 02-12 LYFT-02, 02-20 HIMS, 02-25 HIMS+TEM, 03-06 RGTI, 04-25 PONY, 05-15 NFE, 05-21 WOLF-01, 06-10 UNCY, 07-10 ANNX, 07-14 CAN, 07-15 OPEN, 07-25 ABSI-01+02, 08-13 PSKY-03, 08-29 OPAD, 09-04 VFF, 09-16 NAKA, 10-07 HUMA, 10-15 ELBM-03, 11-24 CYPH. (Removed regex false hits RR 01-16, ACHR 02-28, IBRX 12-11.)
- Counter-trend / premature / repeated entries against strength: 13 trades on 13 dates (TAL 2024-09-30, MQ 11-05, GEO 11-06, IONQ 11-12, CPRI 11-14, RR 2025-01-16, RXRX 01-22, PLRX 02-10, ACHR 02-28, PONY 05-07, NAK 07-17, GPUS 10-09, UAMY 10-21).
- Chase / FOMO (his word "chase"/"fomo"): 5 trades on 4 dates (VSAT 2025-02-11, ALLY 04-04, RR 09-25, CRML+BITF 10-15). Related: RGTI 2025-01-21 (entered extended leg), ATYR 09-16 / BYND 09-29 (chased a few cents -> smaller size).
- Oversize vs liquidity / full size without confirmation: 9 trades on 9 dates (GEO, ZETA, FUTU, IBRX, AVGO, BMBL, QSG, ENPH, ZONE) - mechanics belong to Risk_Management.md.
- Under-sizing / lack of aggression: 7 trades on 7 dates (OKLO 2024-11-15, NFE 2025-05-15, MLGO 05-22, RZLV 09-11, ATYR 09-16, BYND 09-29, WWR 10-20) + IXHL 2025-07-23 statement (EV-R-20250724-040-a).
- Rushing / not checking daily, news, premarket signals: HIMS 2024-11-05, SMR 2025-01-27, ACHR 2025-02-28, RR 2025-09-25, ZONE 2025-11-10.

## Session/day-level patterns (from Oliver statements)
- Overtrading (his word): 2024-10-08/09, 2025-04-02, 2025-05-16, 2025-11-12 (4 occasions); general S-20250925-020. Related without the word: 2025-05-20 "out of control", 2025-02-14 SOUN give-back by scalping, June-2025 losing day 1 (kept trading to 11:30).
- Stopping early / computer off, then missed: 2024-08-21, 2024-09-12, 2024-10-14, 2024-11-15, 2025-01-30, 2025-05-21, 2025-06-10, 2025-06-12, 2025-10-07 (9 dates).
- Laziness / slow to switch / gave up watching: 2024-09-25, 2024-10-07, 2024-10-22, 2025-01-30, 2025-07-07, 2025-08-28 (6 dates).
- Giving back early gains: 2025-02-10 PLRX, 2025-02-14 SOUN, 2025-06-18, 2025-11-12 (4 dates).
- Fear / hesitation / prior-loss carry-over: 2024-09-06 MCRB, 2024-11-12 IONQ, 2025-05-15 NFE ("我怕左"), 2025-07-17 NAK (猶豫), 2025-07-23 IXHL, 2025-08-13 PSKY (size felt too big), 2025-10-09 GPUS (still shaken) (7 dates).
- Directional bias not switched: 2024-10-23, 2024-11-08, 2024-11-14, 2025-02-07, 2025-05-27, 2025-10-15 (6 dates own) + teaching 2025-07-09.
- Fatigue / poor state: 2024-10-07, 2024-11-07, 2025-01-30, 2025-05-20, 2025-05-21, 2025-10-22, statement 2025-11-12.
- Distraction by chat: 2024-09-06 (cost); counter 2025-05-21 and 2025-07-11 (chat kept him at the screen / scalped profitably).
- No "revenge" wording found anywhere in Oliver's training text (searched revenge|tilt|報仇|翻本). Nearest: 2025-02-21 aimed for breakeven after a lag loss and "chase back all lost" (graded A for patience); 2025-04-04 "because i missed hood ... so that I chase ALLY".

## Contradictions
- CON-060 trading-hours: "trade until 12:00" (2024-08-21), criticises stopping early on good days (2024-11-15, 2025-01-30), misses after switching off (9 dates) vs normal 10:30 self-limit (2025-07-11) and leaving at 10:30 on no-opportunity days (2025-06-13), shut early to control drawdown (2025-11-12). EXPLAINED (condition: opportunity set; his own 2024-11-15 statement).
- CON-061 chasing: "don't chase" vs "chase short fast" as planned high-EV play. EXPLAINED (two meanings).
- CON-062 sizing down after losses: endorsed (2024-10-21, 2025-03-04, 2025-06-13) vs criticised (2024-11-12, 2025-07-23, 2025-10-09). EXPLAINED partially -> OPEN on where the line is.
- CON-063 process-over-P&L vs opportunity-set P&L shortfall self-criticism. EXPLAINED.

## Final output check
- Psychology.md: 30 principles (KR-0800..KR-0829), 4 contradictions (CON-060..063), 15-row mistake catalogue.
- 226 distinct EV IDs cited, all present in 01_Data/Evidence.jsonl, none with trading date >= 2025-12-01; 28 IMG IDs, all present in Chart_Records.jsonl.
- No escalation answered (ESC-VB-R-2025-10-e-01 stays OPEN), so no escalations.md.
