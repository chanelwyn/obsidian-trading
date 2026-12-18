---
title: P5-CONTRAST working notes
type: notes
task_id: P5-CONTRAST
status: working
---
# P5-CONTRAST working notes

Run started 2026-12-17 (fresh run, no earlier notes or outputs). Source of leads: setup_sections_examples.md sections 21-22 (read in full), then 20/23 selectively. Every pair must be verified in original text (show.py) and charts viewed before writing.

## Candidate pairs (leads, not yet verified)

### Similar setups, different outcomes
- ARVN vs OGN 2025-05-01, gap-down opening-drive shorts; OGN no daily support + weak PM (win?), ARVN PM kept bouncing (lost big). EV-R-20250502-009-a, -016-a, -025-a; ARVN IMG-e434dc0b40ea.
- HIMS 2024-10-03 vs ZONE 2025-11-10: gap-down drive into PM resistance, short; ZONE wrong side because of news + -50% gap (CON-274). EV-R-20241004-002-a, EV-R-20251111-011-a; ZONE IMG-db5c78ba0dec.
- TDOC/VTRS 2025-02-27 gap into daily support vs gap-down bouncy-ball short that worked. EV-R-20250228-002-a; IMG-7b3f3136016f, IMG-4d963b5c0452.
- GPUS 0.55: 2025-10-08 support long (sharp rejection) vs 2025-10-09 Day-2 bouncy-ball short. EV-R-20251009-029-a vs EV-R-20251010-002-a/-007-a/-012-a; IMG-2645f850466d.

### Valid vs invalid entries
- NAK 2025-07-17 dip buy without up-trend / no x2 (invalid) vs valid capitulation long with x2.
- CRML 2025-10-15 chase into over-extended run (invalid) vs valid turn short.
- GEO 2024-11-06 capi short against trend full size.

### Early vs late
- IONQ 2024-11-12 IONQ-01 (shorts before turn, lost) vs IONQ-02 (turn short, won).
- CPRI 2024-11-14 CPRI-01 (top, stopped) vs CPRI-02 (1-min bar break, worked). IMG-cdf2e2044148.
- RGTI 2025-01-21 top short (missed drop) vs spot 1 lower high (ANTI). IMG-ef0f78d14650, IMG-e4329fbe438b.
- GPUS 2025-10-09 capi long on first drop bar (left side of V) vs right side.

### Breakouts
- FUBO 2025-01-08 first $5 break stopped (FUBO-02) vs re-entry after weak pullback (FUBO-03). IMG-1af37e0fbabd.
- TLRY 2025-07-09 fake first break (-700) vs later legs. IMG-8caf57ff3e6b.
- QSG 2025-04-02 5 breakout big loss (huge size, overtrading) vs successful capi breakout (QBTS 4.25 / INDO 4 / ECX 1.52).
- GPUS 2025-05-06 over-extended leg vs small range near top. IMG-f5b6f92d544c, IMG-787fb974d5da.
- WOLF 2025-03-31 2.6 break (fast win) vs consolidation long that "can't go". IMG-bb8967b69f06, IMG-d301aa9c18f7.

### Reversals
- UAMY 2025-10-21 capi long lost (no x2) vs FMC 2025-10-30 rejected (no x2) / vs successful x2 capi.
- FUBO 2025-01-08 (open refused to fall, no short) vs 2025-01-10 (backside, short every setup). IMG-5803677ee5a6, IMG-800d3cc3d013.
- ASTS 2024-08-19 H&S idea wrong vs ROKU 64 double top / UAMY 123 low.
- QSI 2025-01-06 turn bar, expected breakdown failed.
- RR 2025-09-25 Day 3 vs earlier day-1/2 turn.

### Taken vs rejected
- PSKY 2025-08-13 capi short rejected vs ANTI short taken (same stock same day).
- OPEN 2025-07-21 short rejected ("still not capitulate") vs later bouncy-ball break short.
- UAMY (taken, lost) vs FMC (rejected) - both no x2.
- JOBY 2025-09-30 (student, rejected) vs gap-down bouncy ball.
- CODX 2025-10-28 hypothetical, offering news.

### Conviction
- CRML "Very Strong bias ... 90%" -> worst trade; vs WOLF "not A+ but easy" -> fast win.
- RXRX 2025-01-22 "capitulation not enough": small size.
- GEO full size against trend; QSG huge size.

### Decision quality vs outcome
- Good decision, loss: APLD 2025-04-15 ("idea is good / just this time so bad"); EDU 2025-01-21 ("part of the game"); SMR 2024-10-22 scratch.
- Poor decision, profit: PDD 2024-08-26 ("win just because of luck"); PSKY 2025-08-13 ("其實我都好廢"); ASTS 2024-08-19 ("even for the idea, im wrong ... i can still make money").

## Final pair plan (after record lookups, 2026-12-17)
Texts verified against Messages.jsonl (m1.out, m2.out in /tmp/oliver/P5-CONTRAST): all key quotes present; EV quotes concatenate consecutive one-line messages.
- Similar: CC-001 OGN/ARVN 2025-05-01; CC-002 HIMS 2024-10-03 / ZONE 2025-11-10; CC-003 ENVX 2024-10-31 / TDOC+VTRS 2025-02-27 (no trade on TDOC/VTRS: observed pattern only); CC-004 QBTS 2025-01-02 / RR 2025-09-25; CC-005 SMR 2024-10-23 / SMR 2024-10-22.
- Valid/invalid: CC-006 CAN 2025-07-15 / NAK 2025-07-17; CC-007 RZLV 2025-09-11 / CRML 2025-10-15; CC-008 KULR 2024-12-26 / GEO 2024-11-06.
- Early/late: CC-009 CPRI 2024-11-14; CC-010 IONQ 2024-11-12; CC-011 QSI 2025-01-06 (4.30 vs 4.60); CC-012 RGTI 2025-01-21 (spot 1 vs 2-3).
- Breakouts: CC-013 FUBO 2025-01-08 ($5 first vs re-entry); CC-014 TLRY 2025-07-09; CC-015 GPUS 2025-05-05 (leg vs small range); CC-016 WOLF 2025-03-31.
- Reversals: CC-017 FUBO 2025-01-10 vs 2025-01-08; CC-018 GPUS 2025-10-13 vs 2025-10-09; CC-019 BULL 2025-10-08 vs UAMY 2025-10-21.
- Taken/rejected: CC-020 PSKY 2025-08-13; CC-021 OPEN 2025-07-21; CC-022 UAMY (taken) / FMC 2025-10-30 (rejected).
- Conviction: CC-023 CYPH 2025-11-13 / RR 2025-01-22 (C grade); CC-024 KULR / WRD 2025-04-09; CC-025 BULL / DVLT 2025-10-08.
- Decision vs outcome: CC-026 APLD 2025-04-15 / IONQ 2024-11-18; CC-027 EDU 2025-01-21 / PDD 2024-08-26; CC-028 CRML / ASTS 2024-08-19.
Key facts: HIMS trade TRD-20241003-HIMS-01 (status unclear, Easy Play). DVLT TRD-20251008-DVLT-01 (taken, result unknown, IMG-1c3fa469dd81). WOLF 2.6 break "earn very fast move" R-20250401-045; overall mixed. ZONE news R-20251111-006 (management: no known reason; would buy back stock if price stays). BULL R-20251009-005..010. RR 2025-09-25 posted same session 11:57-12:11 ET.

## Chart inspection (composites C01-C19 in /tmp/oliver/P5-CONTRAST, originals linked only)
All viewed; descriptions in records confirmed. Key visual separators: OGN gap below April low vs ARVN gap onto 6.01 line with rising PM lows; HIMS after-hours drop ~12% vs ZONE -50% daily with RV 23.92; ENVX room to 8.21 line vs TDOC/VTRS gap into ~8.8 support and full-day recovery; QBTS PM plan line 8.79 vs RR Day-3 bounce above first spike high; CAN open-bar stop-run wick at 0.90 reclaimed vs NAK entry one bar before the x2 flush; RZLV prior-1m-bar break at drive top vs CRML Alert line at PM low after open spike; KULR tape seller/quick cover then new highs vs GEO day-1 news spike; CPRI 3 short marks (first stopped); IONQ vertical run/turn; QSI 4.35 touch vs 4.62 wick; RGTI spots 1-3; FUBO $5 first push, pullback ~4.91, run 5.44; TLRY 0.62 retest; GPUS-05 leg into ~4.93 faded vs circled tight range 5.0-5.2; WOLF 2.60 break vs circled consolidation; UAMY red bars flat volume vs GPUS 10-13 climax wick at 0.41 daily line; GPUS 10-09 first x2 bar then second x2 flush; BULL volume surge circled into ~10:16 low then V; DVLT one-bar flush wick; PSKY no volume expansion at top; OPEN 3 legs far above VWAP vs drift into 3.90; FMC steady staircase; CYPH Day-2 tight base under ~1.73; RR 01-22 open-bar break; APLD 4.54 double bottom broken at open; IONQ 11-18 24.99 break after plunge; EDU flush + St line; PDD base on 10 EMA; ASTS H&S drawing vs breakout to 36.4.
