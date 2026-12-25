# P5-RISK working notes

Started fresh (no prior notes/output). Inputs: topic_risk.tsv (526 records: 485 oliver, 41 student; RETRO 311, DURING 114, POST 78, PRE 23), keyword search of evidence_digest.tsv and topic_psychology.tsv, Trades.jsonl.

## Trade documentation statistics (Trades.jsonl, 655 trades; 282 status=taken, all with Oliver-authored evidence)
Script: /tmp/oliver/P5-RISK/tstats2.py
- taken 282: entry price numeric 120; exit price numeric 59; stop rule or level documented ~53 (lenient regex, excludes "not stated"); stop numeric level 20; size mentioned 104 (numeric 58); pnl note with a number 118; result known 131 (win 97, loss 26, mixed 6, scratch 2; unknown 151).
- r_multiple filled: 0 of 655.
- entry + numeric stop + numeric size + result: 1 (TRD-20241111-CLSK-01, and its stop is the break-even stop on the remainder, not the initial stop).
- Conclusion: no win rate / R multiple computable. Known results skew to wins (97 vs 26): reporting bias likely (reviews highlight good trades; losses often given as day aggregates).

## Candidate principles (to verify)
(see sections below as filled)

## Verification log (originals opened with show.py)
- Stops: S-20250925-006 (all tight stop, split exit), S-20250927-002/003 (avg loss 0.03-0.04; 9600 @2.51 risk 2.49 best case 200 USD), S-20250927-015 (bid drop 1.50 stop), R-20241111-028..030 (tight stop as usual; 1-min breakout bar low; a few cents), R-20241017-019/020 (2-min bar low sit whole trend), R-20250408-009/012, R-20250507-039..046 (cut if no momentum; win rate 3x%), R-20250522-037..045 (long side likes 1-min bar), R-20250607-010 says "min bar low" (extraction summary says 2-minute: summary error, cite carefully), R-20250911-003/004 (2min bar low close; 5.70 bid), R-20241210-013..024 (FUTU: cut size so day-low risk acceptable, 200 sh = 300 USD, 100 = 150; hold with day low on strong news; posted RTH), R-20250131-014..016 (UPS >$1 risk -> fast profit), R-20250405-021/022, R-20251016-017/018 (stop at 28 "not my style"), R-20241119-042, R-20241127-004, R-20250401-046..050 (WOLF lose ~35 vs win ~600; "cut 0.01 with my skill").
- Sizing: R-20250212-023..028 (base 1800 after A setup, tiers 4k/7k/14k after EV check; exponential), S-20250724-005..007 (heavy 4 tier -> cut to 1-2), R-20240913-001/015/016, R-20250307-015/022, R-20241212-030..042 (cut size if slow; EV highest at entry; skill 80%; win x4 loss x2), R-20241101-020..032, R-20250305-002..005 (liquidity check; 1.2k first minute; matters at 7k-10k shares), R-20250220-007..017 (BMBL 2x20k shorts -1k, -1.8k; need standard for huge size), R-20250830-009/010, R-20251113-011..015 (loss within % of account), R-20241022-002..004, R-20241112-013, R-20241120-010, R-20251028-001..004, R-20240916-002..005, R-20250709-012/013, R-20241105-008, R-20250715-016..018, S-20251014-013..016, R-20250219-015..017 (10:40 normally size down a lot).
- Max stop: IMG-b07c81557104 viewed myself (C ~ give up after 300, A ~700-800; boring-day 200 vs 800 compounding). R-20250501-003..006 (max stop C -> 200-400), R-20250522-003..007 (rare max stop A = go big), R-20251125-008 (max day-trading loss ~200 USD).
- Scaling: RXRX executions IMG-5b8c6896ea74 viewed myself (2x2400 buys 10 s apart; sells 1200/1200/600/1800). R-20241016-018..024 (ASML 20 sh, add 72x, stop 71x), R-20250716-024 (buy buy buy, cut, add back), R-20250301-010..021 (ACHR keep shorting, -1k), R-20250718-016..025 (NAK hoping), R-20241112-010..012 (CLSK 600, 400 out, 200 breakeven), R-20241119-017/018, R-20250122-010..014, R-20251008-031..041, R-20241212-015..018, R-20241115-005..010, R-20250625-012/013, R-20250710-023, R-20250909-003, R-20250728-014..021, R-20250814-036..038, R-20241116-018..020, R-20250504-029/030.
- Stopping: R-20250614-001..009 (3 losing days; day 1 -400 at 10:30, kept trading to 11:30, -1000; day 3 -300 and left; bad days 200-300), R-20241116-001..007 (stop early on good days, trade to 11:30-12 on poor days = very bad), R-20250714-011..013 (normally limits to 10:30; experiment to 1:30), R-20240822-008 (habit to trade until 12:00), R-20251113-001..015 (drawdown 1.5k->500, turned off computer), R-20250521-008..010 (tired days).
- Overtrading stated on 5 dates: 2024-10-09 (R-20241010-001), 2025-04-02, 2025-05-16, 2025-05-20, 2025-11-12; tape makes him overtrade (S-20250925-020).
- Win rate: Oliver says 3x% (2025-05-06); later says selectivity raised it to 40-50% with journal cards (S-20250927-005..010). Stated, not computed.
- R vocabulary: only "RR 1:5" (hindsight, 2024-09-12) and "Risk Reward" (2025-09-19). No R-multiple sizing found.
- Averaging down: searched "average|溝|add more|加注|加倉|add again"; no general rule found.

## Escalations touched
- ESC-TB-R-2025-05-b-01 (1-min vs 2-min bar stop): both in use; only stated preference "for the long side, i like to use 1 min bar" (2025-05-21); 2-min bar low for NIO long 2025-09-10. No stated condition -> UNRESOLVED (logged as CON-041).
- ESC-TB-R-2025-02-a-02 (SOUN 18-Feb): R-20250219-004..006 "this day finally save my day" + R-20250219-015..017 suggests traded at reduced size, but -008/009 may attribute the save to the 11.90 short. UNRESOLVED; size-down-after-10:40 rule itself is explicit.
- ESC-TB-R-2025-07-b-02 (IXHL 'yesterday'): no 22-Jul review messages in the archive. UNRESOLVED.

## KR plan (KR-0600..KR-0630), CON-040..CON-044 — evidence map in /tmp/oliver/P5-RISK/kr_map.py; 223 distinct EV cited; all IDs exist.
Support timing: almost all evidence is post-session review (RETROSPECTIVE/POST); DURING/PRE tags are mostly review accounts of execution. Live-posted (ET PRE/RTH) items: FUTU R-20241210, R-20250429-019, S-20250930-013, S-20250821-001, S-20251014-013, LUNR R-20240924, R-20250523-003..006.

## Output status
- Wrote 02_Methodology/Risk_Management.md: KR-0600..KR-0630 (31 principles), CON-040..CON-044 (5), mistake catalogue of 32 dated items, documentation-statistics table. 252 distinct EV IDs and 32 IMG IDs cited; all exist; none holdout-dated.
- Wrote escalations.md (3 rows, all UNRESOLVED).
- Mistake category counts: SIZE 8, UNDER 8, OVER 5, FIGHT 5, CHASE 3, PLAT 3, HOPE 1, CONT 1, unclassified 1 (3 items double-categorised).
