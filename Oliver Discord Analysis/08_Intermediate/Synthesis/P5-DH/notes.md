# P5-DH working notes (methodology-researcher)

Task: Decision_Hierarchy.md (KR-0900..0999), Discretionary_Reasoning.md (KR-1000..1099), CON-020..039.
Started 2026-12-17. Fresh run (notes dir was empty).

## Inputs read
- RESEARCH_SCHEMA.md, prompts/synthesis_v1.md, BRIEF_REQUIREMENTS Phase 5 (decision framework bullet).
- principles_index.md (236 KR, 9 docs).
- Comparative_Cases/README.md: V1-V10; V1 (HTF location/room) dominant in 7 of 28 pairs, V2 (entry location/extension) dominant in 6, V3 climax 4, V4 turn trigger 4, V10 proof of level 3, V5 grade follows decision (descriptive), V6 liquidity 1 (CC-024), V7 execution 2, V8 opening RS 1 (CC-017), V9 news 1 (CC-002). CON-284..287 there.
- Framework proposals already made: KR-0325 (entry stages 6-9: confirmation splits in 3; risk is not separate; waiting is an output; override path KR-0308), KR-0129 (stage 3 before/inside 2; stage 1 split slow regime vs fast index; premarket inside 4 below 3; CX EV-R-20250603-002-a intraday scanner route), KR-0128 (context = gate + dial, not trigger; CX EV-R-20250507-008-a), KR-0126 (daily sets direction/room; intraday grants permission/timing; CRML failure), KR-0307 (daily permits, level locates, live price/tape decide, volume/tape size), KR-0324 (entry chain plan>structure>trigger>size>execution>immediate check), KR-1117 (stage model 1-4 summarised only; "which setup is easiest now"), KR-1121, KR-1123 (swing = another playbook, "we trade for EV, not for style").

## Emerging structure (to verify)
- Route split: top-down premarket route vs bottom-up intraday alert route (10:30 re-scan, gap list, alerts) -> selection and daily thesis order reverses on route 2.
- Missing stages: trader state / daily risk budget (max stop A/B/C, fatigue, after-loss) as a parallel gate; tradability gate before chart (KR-0706).
- Merge: 4+5 -> premarket plan (levels + if-then + alerts + grade + max stop). 7-9 -> one trigger decision. 10+11 -> running EV check, target set at plan.
- Review feeds back: misses -> selection tools (KR-0238), setup easiness -> playbook (KR-1117).
- Waiting outputs: KR-0224 empty premarket; KR-0709 wrong side; KR-0713 too early; KR-0714 trigger+alert; KR-0720 after miss; KR-0707 spread wait.

## Stage -> governing KR map (from principles index/digest)
- S1 market env: KR-0100,0101,0102,0103,0104,0105(opp set grades day),0106(index = timing/veto),0107,0108(index shock),0109,0703(veto one direction),0700,0701,0702,0704(gap),1102,1125. KR-0129(b) split slow/fast.
- S0/parallel trader state + session risk: KR-0617 (max stop A/B/C, from 2025-04-29), 0625 stop conditions, 0817 fatigue, 0820 after losses, 0818, 0620, 0622, 0802.
- S2 selection: KR-0200 (right stock first), 0201 grades, 0202 in play/RVOL, 0204/0205 liquidity, 0209 broker, 0210 easy, 0211 news, 0219 daily>pm, 0220, 0221 watchlist(levels, alerts, grades, risk row), 0224 empty pm -> wait, 0226 intraday discovery (alerts, 10:30, gap list), 0228 leader, 0229 RS, 0234 layered, 0235 rejection catalogue, 0706 tradability first, 0707, 1101.
- S3 daily: KR-0110,0111,0112,0113,0114,0115(room=EV),0116,0117(same level read by daily strength),0118 day count,0119,0125 alignment = conviction,0126 conflict,0709 wrong side not looked for,1100.
- S4 intraday/premarket: KR-0120 (opening drive checklist), 0121 (pm list does not show all; intraday route), 0122 (open tests the daily thesis), 0123 time of day, 0127 chart set, 0311 pm = levels+if-then, 0312 open, 0314 after 10:30.
- S5 levels: KR-0708 no level no trade, 0300 chart first, 0310 hold bid/ask, 0115.
- S6 setup: KR-0323 family triggers, 0713 too early, 0714 trigger+alert, 0715, 0717 pass names missing condition.
- S7-9: KR-0301,0302,0304,0306,0307,0315,0316(anticipation),0317,0318,0319,0320,0321,0600,0602,0603,0608,0612,0624,0325.
- S10-11: KR-0400 targets named at entry,0405 exit into speed,0406,0407,0408,0410,0412,0416(CON),0500,0501,0502,0503,0504 re-entry,0506 flip,0511 running EV,0613 time stop,0611,0614.
- S12: KR-0822,0812,0717,0719,0238 misses->tools,0512 entry vs mgmt graded,0825 skill vs luck,1117 easiest setup now,0823.
- Existing CONs to cite (not duplicate): CON-104 index drop; CON-140/141/142 entry; CON-160 hold vs spike; CON-040/060/083 trading window; CON-286 every setup vs day 3; CON-284 day1/day2; CON-285 x2; CON-212 CRML; CON-180/181/182 no-trade; CON-042 loss caps; CON-062 size after loss.

## Planned new KR (Decision_Hierarchy, KR-09xx)
0900 revised sequence; 0901 two routes (planned vs discovered); 0902 trader-state/session-risk layer; 0903 levels are a product of 3 stages; 0904 risk assessed at 3-4 points; 0905 mgmt+exit = one loop, target set at plan; 0906 loops (re-entry/flip/next structure); 0907 review feeds next session; 0908 waiting at every stage with stage-specific release condition; 0909 mandatory/preference/discretionary links.
## Planned new KR (Discretionary_Reasoning, KR-10xx)
1000 dominance order in conflicts (V1-V10 + KR-0307/0126); 1001 veto asymmetry (failed signal vetoes, does not create opposite trade, except capi/flip); 1002 EV as common currency; 1003 grading inputs; 1004 disagreement lowers size before it removes the trade; 1005 conditions framed as probabilities; 1006 two symmetric failures (big-picture FOMO vs skipped daily).
## Chains to verify: OGN/ARVN, FUBO 0108/0110, PSKY 0813, HIVE 1020, AIIO 0926 (room, contemporaneous), QBTS 1212, CRML 1015, SERV 0214, HIMS daily not checked.

## Verified in original text (ev.py, Messages.jsonl; all training dates)
- EV usage: Oliver uses "EV" on 18 dates 2024-11-05..2025-11-25 (26 msgs). Key: EV-R-20241122-022-a (how far x prob), EV-R-20241212-034-a (EV highest at entry, decays), EV-R-20250122-034-a (spots 1>2>3), EV-R-20250212-011-a (no daily support -> capi EV low), EV-R-20250607-016-a (vol spike -> EV breakout up -> hold min bar low; explicit chain), EV-R-20250830-010-a (long no limit -> EV higher), EV-R-20251008-053-a (daily over-ext adds EV), EV-R-20251009-002-a (BULL EV>>>>DVLT consider daily), EV-R-20251029-035-a (CODX), EV-R-20251030-010-a (EV shift short->long), EV-R-20251125-010-a (different environment different playbook; trade for EV not style), EV-R-20241106-025-a (HIMS: didn't watch daily -> wrong EV).
- Probability framing: EV-S-20251014-013-a (PRE, room: "機率問題 ... adjust sizing ... prob game"), EV-R-20250107-036-a (cases with prob), EV-R-20250329-003-a (both side probability), EV-R-20241008-023-a (BEKE low prob), EV-R-20251031-004-a (FMC low prob).
- Order statements: EV-R-20241010-001-a (rule 1 Find Easy and In play), EV-R-20250805-005-a (daily > pre market), EV-R-20250130-013-a (big picture and right stock key; posted PRE), EV-R-20240922-001-b (APLS checklist daily->pm->trigger), EV-R-20250607-016-a (breakout chain), EV-S-20250926-009-a (AIIO gap list->flat line->tape->main watch), EV-S-20250925-016-a ("no chart no trade").
- Intraday route: EV-R-20240916-002-a (pm none but intraday many), EV-R-20240916-003-a (only need 1-2), EV-R-20250603-002-a/-003-a/-004-a (C-grade pm; trade idea fed BURU breakout, SMMT capi), EV-S-20250923-009-a (winning from intraday TI capi call-outs), EV-R-20250402-005-a (CORT not on watchlist, waited for TI alert), EV-R-20250214-012-a (10:30 scan).
- Session risk/state: EV-R-20250501-003-a (max stop = A), EV-R-20250501-006-a (boring day max stop C 200-400), EV-R-20250521-008-a (tired days), EV-R-20241022-002-a (500 shares defence), EV-R-20250307-004-a (PRE self-talk follow plan), EV-R-20251113-002-d (drawdown 1.5k->500 turn off).
- Risk at 4 points: EV-R-20250305-002-a (liquidity first after sizing up; 1.2k first-minute loss), EV-R-20250131-015-a (UPS proper stop >$1 -> fast profit), EV-R-20241122-022-a, EV-R-20241212-034-a.
- Levels: EV-R-20250106-014-a (8.7 line pm, if open bounce), EV-R-20241010-001-c (no man land), EV-R-20250502-021-a (ARVN $6), EV-R-20251021-031-a (HIVE 6.12 pm support, short 6.10, no tape, 5k).
- Loops: EV-R-20250109-019-a (FUBO fail then observe pullback), EV-R-20241213-021-a (QBTS attack 4.20), EV-R-20241024-021-a (TVGN after miss), EV-R-20250201-003-a (UPS flip at prior-day support), EV-R-20250329-022-a (WOLF every breakdown failed).
- Review->next: EV-R-20250305-006-a (which setup easiest now), EV-R-20250214-012-a, EV-R-20250507-024-a (PONY: only focus day 1/2 -> miss), EV-R-20250208-024-a (adapt market).
- Waits: EV-S-20251001-006-a (JOBY wrong side), EV-R-20250718-028-a (wait x2), EV-R-20240826-007-a (alert 2.50), EV-R-20250130-036-a (ASTS too late; posted PRE next day), EV-S-20250924-015-a (after the breakout).
- Precedence: EV-R-20250410-010-a (WRD liquidity small), EV-R-20250722-034-a (OP Schwab ban give up), EV-R-20250925-057-a + EV-R-20250926-019-a (RR, posted RTH same day: no big picture enough; don't chase day 3), EV-R-20251016-003-a (CRML very strong bias, posted after close), EV-R-20251016-014-a (didn't want to miss big picture opp, bad FOMO), EV-R-20251016-020-a (BITF same), EV-R-20250912-020-a (RZLV perfect), EV-R-20250109-011-a (FUBO opening range strong), EV-R-20240926-007-a (SFIX tape weak still failed -> drop or smaller) + EV-R-20240926-008-a (not long unless capi), EV-R-20250123-029-a (waited SPY red bar; little tape), EV-R-20250507-008-a (SPY dropping -> very very early short, huge size), EV-R-20250408-009-a (panic: index big picture, still waited 2-min bar high break).
- Grades: EV-R-20250522-007-a (tier A = A+++ in play), EV-R-20250307-015-a (A+ = size aggressively and hold longer), EV-R-20240913-001-a (not many A+, easy opps small), EV-R-20250429-018-a (WRD bouncy ball not in play grade C scalp), EV-R-20241119-030-a (IONQ breakdown extended, lucky), EV-R-20250917-038-a (huge size with tape confirmation), EV-R-20241016-035-a (DRUG out of playbook, 400-500 for learning).

## Charts viewed by me (Read)
- IMG-6e229ce3d803 OGN daily: downtrend, last bar gap below April low to ~9.45 on 31.0M volume (largest on chart); nothing drawn below. OK.
- IMG-dff12fbb843b ARVN daily: drawn line 6.01; last bar O 6.36 L 6.23 C 7.23 (status line 5/01/2025), held above the line. OK.
- IMG-aeacb7811e53 HIVE 2-min premarket 10/20: red line ~6.12 under a small range; status line 09:56 C 5.80 post-dates the last bar (outcome leak). OK.
- IMG-b07c81557104 max-stop post: "i add this column for adjusting my risk tolerance / C ... lose 300 then give up / A ... 700-800 ... i don't want to lose too much on boring days ... the lost will compound". OK.

## Grades (ESC-TB-R-2025-03-a-02)
- Grade words in Oliver msgs: 49 msgs on 37 dates 2024-08-21..2025-11-01. Scale seen: A+++, A++, A+, A, B-, C ("C grade", "C setup", "grade C scalp"), "easy but not A+", "nothing special". No D/F/C++ found with the patterns used.
- A+ defined 2025-03-06 (EV-R-20250307-015-a); A+ kept despite small P&L (EV-R-20250401-013-a); B- despite good result (EV-R-20241119-033-a); idea A+ / mgmt C (EV-R-20250226-029-a); A+ because sizing not limited by SSR (EV-R-20251030-015-a); C setups add up to 1.2k (R-20250321-015); "All give you A+" CRCL (EV-R-20250703-007-a) though untradable (KR-0706).

## Stats
- Evidence 2,574: RETRO 1,725, PRE 220, DURING 343, POST 286. Oliver 2,310: RETRO 1,597, PRE 168, DURING 267, POST 278.
- Trades 655: result unknown 504, win 108, loss 34, mixed 7, scratch 2. Status: taken 282, missed 94, rejected 7, watched 11, hypothetical 39, student 26, unclear 196.

## Final plan
- DH: KR-0900..0909 (10). DR: KR-1000..1006 (7). CON-020..024 (5): 020 stock-first vs daily-first (EXPLAINED), 021 context-not-trigger vs index-timed entries (OPEN), 022 process review vs "which setup makes money" (EXPLAINED), 023 premarket plan vs "premarket cannot tell" (EXPLAINED), 024 A+ chart grade vs A+ size grade (EXPLAINED).
- Revised stages: S0 trader state+session risk (ADDED); S1 regime+playbook (SPLIT from 1); S2 candidate = tradability+daily thesis+news+grade (MERGE 2+3; tradability first); S3 session plan = levels+if-then+alerts+targets (MERGE pm part of 4 + 5); S4 live context = open, RS, index, time (pm/intraday split of 4 + fast index from 1); S5 setup formation (6 + pre-trigger part of 7); S6 trigger decision (7 trigger + 8 + 9); S7 manage to exit (post-entry 7 + 10 + 11); S8 review (12) with loops S7->S5 and S8->S0-S2. Routes P and D.
- Writing started after this entry.

## Status (end of run)
- Written: 02_Methodology/Decision_Hierarchy.md (KR-0900..0909, CON-020..023), 02_Methodology/Discretionary_Reasoning.md (KR-1000..1006, CON-024), P5-DH/escalations.md (1 RESOLVED, 1 UNRESOLVED).
- check_methodology.py --kr 900-999 / 1000-1099 --con 20-39: no errors, no warnings. check_links.py: 92 links, 0 broken.
- Note for coordinator: check_methodology.py expects ranges as "900-999" (numbers), not "KR-0900:KR-0999".
- Open: CON-021 (index as trigger) OPEN; S2 check on discovered route UNKNOWN; holdout validation pending.
