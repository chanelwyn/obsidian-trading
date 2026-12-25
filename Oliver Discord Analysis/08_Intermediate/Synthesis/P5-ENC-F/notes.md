---
title: P5-ENC-F working notes
task_id: P5-ENC-F
status: working
---
# P5-ENC-F notes (opening family + range scalp)

Setups: SET-OPENING-DRIVE, SET-OPENING-DRIVE-FAILED, SET-OPENING-RANGE-BREAK, SET-RANGE-SCALP. CON range 272-283.
Output: 02_Methodology/Setups/<SETUP_ID>.md. Neighbours: SET-BREAKOUT-LONG (being written, not in Setups/ yet), SET-BREAKDOWN-SHORT, SET-CAPITULATION-SHORT, SET-BOUNCY-BALL, SET-DAILY-OVEREXTENDED-TURN.

## Step log
1. Read schema, synthesis_v1, encyclopedia_v1. Taxonomy JSON entries read (counts: OD 73 ev/42 trd/88 charts/53 dates; ODF 18/16/24/15; ORB 22/15/27/20; RS 6/5/11/6).
2. Read digests (evidence + trades) for all four.
3. Grepped Market_Context / Stock_Selection / Risk / Psychology: cite KR-0113, KR-0114, KR-0119, KR-0120 (opening-drive checklist, HIGH), KR-0121, KR-0122 (open tests the daily thesis, HIGH), KR-0123 (opening window, 10:30 scan), KR-0217 (extreme gap-downs long), KR-0219 (daily > premarket), KR-0221 (watchlist), KR-0222 (premarket tight range / steady trend, HIGH), KR-0223 (premarket over-extension disqualifier), KR-0224 (empty premarket = wait), KR-0226; Risk KR-0613 (time stop: IBRX), KR-0614 (adds: NFE ORB + bouncy add; TSLA test size); Psychology CON-061 (chase vs don't chase: UPS plan 3 "chase short fast").
4. Neighbour section 22: BREAKDOWN-SHORT folds ORB in (EV-R-20250320-007-a); DAILY-OVEREXTENDED-TURN holds plan 1 (failed OD) and plan 2/3; CAPITULATION-SHORT lists IREN opening-drive top (TRD-20240829-IREN-02) and RZLV failed OD; BOUNCY-BALL: FIG premarket bouncy ball -> classic OD (EV-R-20250905-005-a); CAPITULATION-LONG: ALTS/PONY failed OD down (EV-R-20250905-014-a), HUMA "opening drive crazy large" (capi long, Tier 1 gap).

## Key digest findings (to verify)

### SET-OPENING-DRIVE
- Label covers 3 things: (a) the opening move as context ("opening drive can tell the truth" LICY EV-R-20250116-035-a; "opening drive up day" EV-R-20251021-017-a); (b) a with-the-drive entry at/just after 09:30 (break of premarket low/high or the higher low); (c) trades after the drive (first pullback, flat-top, fade at top IREN).
- Checklist APLS EV-R-20240922-001-b (gap through daily S/R; follows daily trend; premarket weak no bounce consolidates near low; short premarket support breakdown). MRNA same pattern EV-R-20240922-008-a (undated, LOW).
- Premarket shape: small range + steady trend (SES EV-R-20250107-014-a PRE_DECISION HIGH); hand-drawn range at high/low then breakout at open (EV-R-20250530-010-a); "pre market you need find something good in price action" (EV-R-20250530-006-a); FIG premarket bouncy ball + daily breakdown "what I teach" (EV-R-20250905-005-a).
- Context filters: EA - weak premarket applies only to "just breakdown daily support" or over-extended uptrend (EV-R-20250124-014-a PRE_DECISION); EA over-extended down -> long the drive up as momentum (EV-R-20250124-021-a). Earnings mindset bull/bear (EV-R-20241024-012-a). Tier 1 gap (EV-R-20251008-003-a). Strongest sector (EV-R-20241210-002-a). Daily breakout + strong OD up => long bias, look for breakouts (EV-R-20241111-025-a).
- Case 1 (Oct 2025 playbook): gap up, premarket uptrend higher low, 9:30 OD breakdown of higher low short (EV-R-20251005-043-a; RZLV EV-R-20251005-061-a; RR EV-R-20251005-055-a).
- Long forms: CAPR OD long breakout 10.10 A+ missed (EV-R-20240926-016-a); QUBT through 3/3.10 (EV-R-20241122-005-a); CMCSA (EV-R-20250201-005-a); RCKT premarket flat top (EV-R-20250528-001-a); AIIO open breakout 2.50 hold ask, risk 2.49 (EV-R-20250928-010-b, EV-S-20250927-003-a); BYND 1-min bar high break if not driving down (EV-R-20250930-003-a); PTIX three long-breakout patterns, #1 = OD through premarket high (EV-R-20250520-020-a).
- After the drive: first pullback (RDDT EV-R-20241031-011-a; IONQ EV-R-20241111-015-a; UPST EV-R-20241111-009-a); OD up then pullback support long / breakout long "super effective 2021" (EV-R-20241029-017-a); GPUS "normally I miss OD leg, like midday range at top more" (EV-R-20250506-023-a) - preference vs OD.
- Losses: IBRX 3.20 10k shares "1 sec lost 800" (EV-R-20241212-024-a; TRD-20241211-IBRX-01); APLD can't fill, lowest bid, stop (EV-R-20250416-004-a); ARVN shorted 6.2x-6.3x instead of break of 6 (EV-R-20250502-017-a/-021-a) vs OGN win (EV-R-20250502-025-a); CRML first-day-turn OD short FOMO "worst trade" (EV-R-20251016-003-a); ZONE OD into 0.50 premarket resistance short, ignored news/daily (EV-R-20251111-003-a).
- Wins: IREN (fade top though), CHPT, APLS, OKLO, SES, EA, OGN, (ABSI aggregate).
- Third-party: learning gap patterns for OD from another room (EV-R-20250912-006-a) - Sept 2025 evolution.
- Crash gap-downs: OD hard to guess; if no drive down and breaks 1m bar high, often runs (EV-R-20250930-003-a; counter EV-R-20250916-004-a).

### SET-OPENING-DRIVE-FAILED
- Plan 1 of daily capi (EV-R-20241003-004-a HIGH, EV-R-20250515-005-a), "best ideal case" (EV-R-20241001-012-a), HIMS "Opening Drive to pre market resistance Short" Easy Play (EV-R-20241004-002-a), QBTS into prior bar high "insane opp" (EV-R-20250321-006-a), "Back through open" (SMB term, EV-R-20250717-022-a).
- Long side (failed drive down): SOFI/SOUN (EV-R-20250408-018-a), PONY missed (EV-R-20250605-021-a, -026-a), TLRY prior bar high break (EV-R-20250730-010-a), KDP 2min prior bar high (EV-R-20250828-008-a), OPAD into support (EV-R-20250830-007-a), ALTS (EV-R-20250905-017-a), NIO 5.60 with 2min bar low close (EV-R-20250911-003-a).
- Short side taken: RZLV 7.30 prior-bar break, "only play 2400 and earn 1k" (EV-R-20250912-020-a).
- Lance FUTU (UNVERIFIED, third party) EV-R-20241003-008-a. ORCL two-branch plan (EV-R-20240914-010-a).

### SET-OPENING-RANGE-BREAK
- Short: SNOW 120 (EV-R-20240823-003-a; DURING), TGT 126 premarket/OR low (EV-R-20241122-001-a), BEKE OR low (EV-R-20241003-006-a), FUBO OR support (EV-R-20250111-003-a/-005-a), OGN OR low + PM low (EV-R-20250502-025-a), NFE 1.68 + bouncy add (EV-R-20250909-003-a), BURU 0.43 = PM support = OR low (EV-R-20251015-006-a), TIGR A+ (EV-S-20241214-002-f).
- Long: SMR (EV-R-20241017-012-a), TSLA OR high + flag add small size (EV-R-20250312-023-a), PONY PM resistance + OR breakout (EV-R-20250429-013-a), UNCY took profit same bar regret (EV-R-20250611-007-a), BURU tight OR flat 0.38 day 2 target 0.4 (EV-R-20251016-043-a).
- Folding: "just short every intraday support breakdown" (EV-R-20250320-007-a); UPS "opening range, then break -> more like bouncy ball" (EV-R-20250131-007-a).
- OR as information: FUBO opening range strong -> "should go down but not going down" (EV-R-20250109-011-a HIGH DURING).
- 30-min OR (ATYR EV-R-20250917-007-a hindsight); FXI "some kind of opening range for me" (EV-R-20250405-008-a PRE).

### SET-RANGE-SCALP
- TVGN range low or range breakout (EV-R-20241024-021-a), RGTI both ways (EV-R-20241220-016-a), BBY "nothing special or A+" (EV-R-20250305-021-a; after big opening loss? KR context CON-062 says "scalping small after a big opening loss (2025-03-04; EV-R-20250305-025-a)"), PDD "C setup" bid bottom ask top "not meaningful" (EV-R-20250321-028-a), OPEN area scalp ~4k (EV-R-20250714-008-a), LYFT daily range bounce (EV-R-20250213-004-a; daily context, not intraday scalp).

## Open items
- verify originals; look at charts (>=2 per setup); search counterexamples; escalations.

## Step log (cont.)
5. Originals checked (msgs.py): APLS R-20240922-001/-008, SES R-20250107-013..019 (posted 2025-01-06 RTH = review 3 days later), EA R-20250124-013..027, BMEA R-20251008-003..016, IBRX R-20241212-024..041, ARVN/OGN R-20250502-017..025, BYND R-20250930-002..010, GPUS R-20250506-020..028, ZONE R-20251111-003..012, NTLA R-20250530-004..012, R-20250912-003..011; ODF R-20241001-010..014, R-20241003-002..010, R-20241004-002, R-20250321-004..008, R-20250408-016..019, R-20250515-003..007, R-20250605-019..028, R-20250717-020..022, R-20250730-008..012, R-20250828-006..009, R-20250830-003..009, R-20250905-015..019, R-20250911-001..005, R-20250912-018..022, R-20240914-008..012, R-20241105-001..003; ORB/RS R-20240823-001..005, R-20241017-009..020, R-20241122-001..003, R-20250109-009..013, R-20250111-003..007, R-20250131-005..009, R-20250312-021..025, R-20250320-005..008, R-20250405-006..010, R-20250429-008..017, R-20250611-005..009, R-20250909-001..005, R-20250917-005..009, R-20251015-004..008, R-20251016-041..050, R-20241024-019..023, R-20241220-014..018, R-20250213-002..006, R-20250305-019..025, R-20250321-026..030, R-20250714-006..014. All match digests.
6. Timing: only 3 of 119 evidence items across the four setups were posted during RTH on the trading date (EV-R-20250925-047-a, EV-S-20250926-007-a, EV-R-20251017-005-a). "DURING_EXECUTION"/"PRE_DECISION" tags are mostly review accounts.
7. Charts viewed: APLS IMG-a987131049d2, BMEA IMG-b921fd8b064a, OGN IMG-2a00fb8d3a25 (OD); QBTS IMG-536d94e2264c, TLRY IMG-aed284037d9d (ODF); SNOW IMG-4c5db26629be, BURU IMG-f3b5ba03e994, SMR IMG-f1e95786874b (ORB); BBY IMG-fd4f2fbd1f6c, RGTI IMG-d0b140e5faae (RS). APLS and OGN first RTH bar spikes up before the break; SNOW breaks ~09:46 below a base at round 120.
8. Counterexample search (search.py over Evidence.jsonl, non-digest Oliver items): open-bar/first-minute regex 85 hits; chop/scalp regex 64 hits. Added: JOBY open-bar chase long EV-R-20250805-010-a; Unity bid above 25 EV-R-20241205-010-a; RR 1-min bar high EV-R-20250123-009-a; ATYR EV-R-20250916-004-a; 3rd-party 1-min rule EV-R-20250912-014-a; first-minute losses (VSAT EV-R-20250212-052-a, BMBL EV-R-20250220-008-a, EV-R-20250305-003-a) -> KR-0626; FUTU 12-09 A+ cut in seconds (EV-R-20241210-007/-009/-013/-014/-016/-021-a); first hour all breakout long missed EV-R-20241024-005-a; scalps graded C/nothing special (JD EV-R-20240822-007-a, PGY EV-R-20241113-025-a, CORZ EV-R-20250307-009-a, ACXP EV-R-20250619-012-a), sizing makes scalps pay EV-R-20250617-013/-014-a.
9. Extraction discrepancy: EV-R-20241003-004-a summary says plan 2 is what Lance likes; taxonomy reads plan 1. Original single line is ambiguous; R-20241003-010 (Lance "like to find opening drive failed short") supports plan 1; Lance "short every breakdown" (MOD-EVERY-BREAK) fits plan 2 -> CON-275 OPEN.

## Contradiction plan (CON-272..277)
- CON-272 OD: taught classic / "my mindset is opening drive" vs "normally i will miss this opening drive leg ... like the midday range at top more" (EXPLAINED: side and stock type).
- CON-273 OD: crash gap-down drives "hard to guess" vs Tier 1 gap makes drive "more likely" (OPEN).
- CON-274 ODF: HIMS drive into premarket resistance short = Easy Play vs ZONE same shape, "with the news ... should long 0.5" (EXPLAINED: gap size + news, KR-0217).
- CON-275 ODF: which daily-capi plan is "best case lance really like" (OPEN; ranking unresolved, both called best/ideal 2024-09-30).
- CON-276 ORB: own label (TIGR A+, 19 dates) vs "actually just short every intraday support breakdown" / "more like bouncy ball" (EXPLAINED: level variant).
- CON-277 RS: low-grade fallback ("nothing special", "not meaningful", C setup) vs July 2025 deliberate longer-hours scalping with size (OPEN).

## Escalation verdicts
- ESC-TB-R-2025-07-a-02 RESOLVED: whole 16-Jul review studied from a trader on X (R-20250717-037..039, EV-R-20250717-037-a); "Back through open" is an SMB term (R-20250717-022). Weight as studied third-party pattern.
- ESC-TB-R-2025-08-a-02 UNRESOLVED: no other OPAD message 2025-08-28..31 (searched Messages.jsonl).
- ESC-VB-R-2024-10-b-01 UNRESOLVED (proposed): circle ~10:00 at ~15.2 is first break above the 09:30-09:56 range ~14.4-15.1 = ORB (INFERRED); ~10:06 and ~10:46 after up-legs = bull-flag; ~15:00 after midday range = consolidation near high.
- ESC-VB-R-2025-04-b-01 UNRESOLVED: T = take profit by legend R-20250107-024 and BURU T beside stated target 0.4 (R-20251016-048); no text says PONY 04-28 was traded.

## Completion (P5-ENC-F)
- Written: 02_Methodology/Setups/SET-OPENING-DRIVE.md (CON-272, CON-273), SET-OPENING-DRIVE-FAILED.md (CON-274, CON-275), SET-OPENING-RANGE-BREAK.md (CON-276), SET-RANGE-SCALP.md (CON-277). CON-278..283 unused.
- check_methodology.py --con 272-283: 0 errors, 0 warnings on all four.
- escalations.md: 1 RESOLVED (ESC-TB-R-2025-07-a-02), 3 UNRESOLVED with partial readings.
- Open issues: opening-range length undefined; no initial stops documented for OD shorts, ODF or ORB; ODF has no documented loss; "best case" ranking (CON-275) and crash-gap vs Tier-1 gap (CON-273) open; range-scalp role after July 2025 (CON-277) open. Links to SET-BREAKOUT-LONG, SET-PULLBACK-LONG, SET-RANGE-AT-TOP-BREAKOUT, SET-SUPPORT-LONG, SET-SECOND-DAY-PLAY targets depend on other tasks' files.
