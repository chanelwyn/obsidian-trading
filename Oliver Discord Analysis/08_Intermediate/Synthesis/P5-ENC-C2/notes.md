# P5-ENC-C2 notes (SET-BREAKDOWN-SHORT, SET-DAY-LOW-BREAKDOWN)

Run started: 2026-12-17 (fresh run, no prior notes/outputs).
CON range: CON-236 to CON-247. Outputs: 02_Methodology/Setups/SET-BREAKDOWN-SHORT.md, SET-DAY-LOW-BREAKDOWN.md.
Neighbours (written elsewhere): SET-BOUNCY-BALL (+ -SHORT/-LONG), SET-BOUNCE-SHORT, SET-OPENING-RANGE-BREAK.

## Progress
- [x] read schema, synthesis_v1, encyclopedia_v1, taxonomy entries
- [x] read setup digests (parent 134 ev / 107 trades / 188 charts; child 21 ev / 13 trades / 20 charts)

## Digest counts (script tr.py / ch.py on setup_*.tsv)
Parent trades: taken 41 (win 15, loss 2, scratch 2, mixed 1, unknown 21); unclear 41 (1 win); missed 11; hypothetical 7; student_trade 3 (2 win, 1 loss); rejected 2; watched 2. Results documented: 24/107. Direction: short 103, long 2 (SNAP-02 failed-breakdown long; UAMY-02 123-low hypothetical long), unclear 2.
Child trades: taken 5 (1 win LUNR, 4 unknown), unclear 4, watched 2, missed 1, hypothetical 1. Results documented 1/13.
Child charts 20: 2m 15, 2m+1D 3, 1D 1, schematic 1; shows_outcome yes 16.

## Leads to verify (original text)
R-20250108-008 short bias; R-20250130-009/023 right stock + Lance; R-20241114-048 1-min bar low on capi; R-20241127-016/022 KSS day low cannot fall;
R-20250320-007 ORB=intraday support; R-20240922-001 APLS conditions; R-20250218-006 SERV over-extended wait bouncy; R-20250416-009 APLD;
R-20250218-024 SOUN small; R-20250329-021 WOLF failness; R-20250213-007 LYFT vol; R-20250905-011 FIG RR; R-20251021-031 HIVE no tape;
R-20251005-043/049 case1/case3; R-20250905-037 LCID alert; R-20250321-010 daily+intraday align; S-20250724-002 hold until back above breakdown price;
R-20241212-019/021 QUBT scale; R-20250301-030 RUN cut; R-20241105-005/006 VKTX no chase; R-20250312-010 regime; R-20250501-044 SNAP failed bd long;
R-20250117-001 RR hold bid loss; R-20250416-004 APLD lost fill; R-20250405-008 FXI signal; R-20250507-008 SPY early short.

## Verified originals (show/win.py) — key findings
- R-20250108-008..010 (SERV, 2025-01-07): "when you form the short bias / then the breakdown support is easy to spot / just as lance, short every possible break". VERIFIED.
- R-20250130-009..015, -021..025 (JBLU/Lance, 2025-01-28): "stupid lance short every breakdown setup / if you spot a weak stock, with a huge potential / let say, over extedned daily and turn / or bad news, with bad daily chart, break down important support day 1 / this big picture and choosing the right stock is the key"; "just short 9 the day low breakdown / don't make it complex / but 前題 [premise] of course you need to find the Right stock". VERIFIED. ("9" = Cantonese vulgar intensifier ~ "blindly/just".)
- R-20241114-048/049 (HTZ, 2024-11-13): "if you don't know how to read tape / ... if something capi, breakdown 1 min bar low always is my entry". VERIFIED.
- R-20241127-016..024 (KSS 2024-11-26): "我本身都係鐘意short day low breakout" (I myself like shorting day-low break[downs]); "有D股票再breakdown day low幾次都換黎green print跌唔落, 好多時都見底" (some stocks break the day low several times, get green prints, can't fall; often that's the bottom); broke 14.25/14.24 twice, couldn't fall -> only then idea of bar-high break long for a bounce, "而唔係不斷9 long 博反彈" (rather than blindly longing again and again); "Big Vol Breakdown 但都跌唔落" (but still couldn't fall). VERIFIED.
- R-20250320-004..008: QBTS RGTI "learn from lance, short every possible breakdown"; "these are kind of opening range breakdown / but actullay just short every intraday support breakdown". VERIFIED.
- R-20240922-001 (APLS 2024-09-20): 4 conditions (1 gap up/down breaking daily S/R; 2 follow daily trend (daily downtrend + gap down); 3 premarket weak, can't bounce, consolidation near day low; 4 short premarket support breakdown). VERIFIED.
- R-20250218-006..014 (SERV 2025-02-14): 14 looked great to short but missed: drop 15.50->14 "somehow over extended / i want it form bouncy ball, hold 2-4 min near 14 / then breakdown 14 I will short"; "stock so tricky and fast and spready / i don't mind if i wont chase". VERIFIED.
- R-20250416-009..016 (APLD 2025-04-15): 4.90->4.25 "already super over extended for me / i need it bouncy / so set alert and wait, until it bouncy ball 4.25 breakdown / don't do stupid thing"; "here is the moment you want to short it"; "ride with 2 min bar high". VERIFIED.
- R-20250416-004..007: APLD opening drive breakdown lost: "cant fill, and hit the lowest bid, then stop loss / but the idea is good". VERIFIED.
- R-20250218-025..031 SOUN: breakdown day low 10.80, "only short small, since i consider it as over extended and eat so fast"; then long bottom 10.42; slippage losses from scalping. VERIFIED.
- R-20250329-021..024 WOLF: "did short every breakdown, but almost every breakdown with some kind of failness / never mind, not hurt at all / only can't win big". VERIFIED.
- R-20250213-005..011 LYFT: daily "not very weak, range bounce pattern"; "if you break down 12 with vol, then i go for short mindset / if you hold above 12, then long mindset"; tape all green -> long every dip. VERIFIED.
- R-20250905-009..012 FIG: "breakdown 55 is huge / but so dangerous, short 55.00, if didn't drop, fig can spike into 55.50 in 1 second / so the real RR is not that good". VERIFIED.
- R-20251021-030..037 HIVE: short bias; "pre market give me 6.12 support / I just short breakdown 6.10 / actually no tape here, i just short the break pre market 6.12 hoping the momentum come in / also that's why I only short 5k / too fast too dip, eat all near 5.8". VERIFIED.
- S-20250724-001..008: student Q (breakdown then quiet, bid no reaction, white prints: exit?) -> Oliver: "Chart is important area / if something look very good daily + intraday, then i will hold until it come back above breakdown price / also, if the vol spike when breaking out / also the tier size you got / if heavy like 4 tier then can cut to 1 tier or 2". VERIFIED.
- R-20251005-043/049 case 1, case 3 (posted 2025-10-04 ET). VERIFIED.
- R-20250905-035..039 LCID day 3: "Anything super weak in last day, and today pre market just range near yesterday day low, we should highly alert for later breakdown short"; "I take this trade but small size". VERIFIED.
- R-20250321-008..013 QBTS: "breakdown 9.5 is also insane opp / because it is daily breakdown with intraday breakdown / all are align". VERIFIED.
- R-20241212-019..023 QUBT: "short breakdown 6.00 / 雖然佢最後都係唔Work 彈返上6.00 above / 但係我一炸落去5.85 area 已經take 大部分proft, 留少部分6.00打stop / easy 350 usd scalp". VERIFIED.
- R-20250301-030 RUN: "short the breakdown 10k, but didn't go immediately, i cut down to 3.6k and eat 7.05". VERIFIED.
- R-20241105-005..007 VKTX: "一break就行左好遠, 我無追到" (once it broke it ran far, I didn't chase); "算係我平時打開既breakdown short / 唔易捉, 睇多兩眼慢左就miss左". VERIFIED.
- R-20250312-009..015: over-extended gap-down names "can't go lower with bouncy ball breakdown"; treat as daily over-extended setup; "they gap down, but i don't want to trade breakdown already". VERIFIED (= CON-101 in Market_Context.md).
- R-20250501-041..050 SNAP: shorted 2-min bar low breakdown, big seller at ask, then failed breakdown -> long (TRD-20250430-SNAP-02 win). VERIFIED partly.
- R-20250117-001..003 RR: screenshot; "no winning trade"; RR 2.78. Chart-based EV-R-20250117-001-b (stopped at 2.80 many times; hold bid). Text only partially verifiable.
- R-20250405-006..010 FXI: four scenarios; "waiting to breakdown low (every low as support, e.g day low, pre market low) to signal me to really ready to hit chinese short". VERIFIED.
- R-20250507-007..010: "rgti 9.2 take all profit and turn to long because a) 9.2 daily support b) spy turn"; "keep watching the spy dropping huge / short very very earily and expect to breakdown / so i got huge size". VERIFIED.

## Other evidence (full records read via query.py ev)
- EV-R-20240925-018-a thesis: prefers down-side patterns; falls faster than rises; stop-loss selling fiercer than buying -> "short breakdown has higher win rate" (opinion, no stats; counter EV-R-20240913-015-a).
- EV-R-20251016-017-a CRML chase short with close stop basically loses.
- EV-R-20250504-006/008-a XYZ: after failed day-low breakdown, follow-through decides (weak bounce near low -> still weak; strong rejection -> strong).
- EV-R-20241115-017-a NU: expected bouncy-ball short below 14, failed to break down -> should have longed 14.01 (mistake).
- EV-R-20251024-004-a stage 1234; backside short after turn (bounce or breakdown); reward = return to 20 EMA.
- EV-R-20250909-009-a NFE: weak daily downtrend gap below support, no support -> short every possible short setup (pullback or breakdown). counter EV-R-20250926-019-a (RR day-3 lesson).
- EV-R-20240826-009-a IQ: 2.50 small bounce -> can play breakdown short.
- EV-R-20250117-024-a: shorts treat a false breakdown as signal to cover.
- EV-R-20241212-016-a M: final add on 15.90 breakdown; TP when 2-min bar high breaks.
- EV-R-20250109-011-a/-014-a FUBO: should go down but doesn't = strong; daily false breakdown support play.

## Context docs to cite (do not repeat)
Stock_Selection KR-0214 (weak stocks with huge potential; mandatory for breakdown family), KR-0232, KR-0235.
Market_Context KR-0110, KR-0111, KR-0112, KR-0113, KR-0116, KR-0119, KR-0120, KR-0122, KR-0125, KR-0126, KR-0128, KR-0106 (index veto/timing), CON-101 (gap-down breakdowns), CON-104.
Risk_Management KR-0607, KR-0608, KR-0609, KR-0610, KR-0612, KR-0613, KR-0614, KR-0630.
Psychology KR-0803 (don't chase over-extended), CON-061 (don't chase vs chase short fast).

## Images viewed myself (Read tool)
- IMG-d75ac0d09e2d ENVX 2m DAS 2024-10-31: premarket low line ~9.15 (08:00 low) broken by big red 09:30 bars (circle 1); bounce ~9.3; flat base ~9.05 below VWAP; then circled breaks of short red lines at ~11:00 (~9.03), ~11:40 (~8.95), ~12:00 (~8.62), ~12:15 (~8.4). Staircase of small flat bases each broken; price below VWAP+EMA10 throughout. Volume heaviest at open. Values estimated from axis.
- IMG-c6eda1960a33 UPS 2m DAS 2025-01-30: premarket flush 136->115 (06:00-06:40), premarket range with drawn lines 120.37/118.15/116.91/113.24 (printed labels); 09:30 bar spikes into ~118 then circled turn at ~116.91-117 line; huge 09:30 volume (~890K). Chart ends at decision bar (depicted phase = during).
- IMG-1b82df226adb KSS 2m 2024-11-26: open spike to ~15.45, fade, bounce under EMAs ~14.85, steady decline to ~14.27; circled ~10:08 red bar on a volume bump breaks the drawn line ~14.27, next bar green; no follow-through. Matches "Big Vol Breakdown 但都跌唔落".
- IMG-e68100da775b VIPS 2m DAS 2024-08-20: premarket gap 14.3->13.0, range ~12.85-13.3; open sell-off to ~12.17 (~09:50), bounce to ~12.6 below VWAP (~10:05), back to the first low; red line ~12.17 with circled break ~10:28-10:32 on rising volume (largest bar ~412K at ~10:32), drift to ~11.87; status line 12:26 = outcome visible. Second red ellipse+arrow near VWAP ~12.3 (meaning not stated).
- IMG-4dea6c7085f6 PONY 2m DAS 2025-05-13: black line 18.98 (printed label) from prior day; open ~19.1, drop ~18.5, bounce to ~19.57 fails back under 18.98, circled break of red line ~18.43 (opening/day low) ~09:46-09:48, flush to ~16.95 by ~10:00 on rising volume; status 11:12 = outcome visible.
- IMG-a8900e6e4e7b case-3 schematic: rise, "Gap", choppy sideways top (no run), "short" circle at break of the sideways low, small base, second "short" at next break; line down.

## Stats (stats.py)
Parent: ev 134 (Oliver 127, student 7); Oliver trading dates 80 (2024-08-20..2025-10-23); temporal Oliver: RETRO 88, DURING 25, PRE 9, POST 5 (contemporaneous 34/127 = 27%).
Oliver ev by month: 24-08 6, 09 9, 10 18, 11 16, 12 5, 25-01 17, 02 4, 03 7, 04 6, 05 5, 06 2, 07 1, 08 3, 09 15, 10 11.
Trades 107 on 72 dates: taken 41 (win 15, loss 2, scratch 2, mixed 1, unknown 21), unclear 41 (1 win IONQ), missed 11, hypothetical 7, student 3 (2 win, 1 loss), rejected 2, watched 2. Documented result 24/107. Short 103, long 2, unclear 2.
Bouncy overlap: 19 parent ev + 15 trades carry 'bounc' labels. Level types (Oliver ev/trades): day low 22/17, opening range/drive 22/19, premarket 12/12, range/flat/intraday support 13/9, prior bar/bar low 8/7, daily 6/5, every-break 12/6.
Charts 188: 2m 124, 1D 19, 2m+1D 20, 1m 6; DAS 144; shows_outcome yes 128 / partial 44 / no 16.
Child: ev 21 (Oliver 18); 16 dates 2024-08-20..2025-10-03; RETRO 13, DURING 5. Trades 13 on 12 dates: taken 5 (1 win LUNR), unclear 4, watched 2, missed 1, hypothetical 1. Documented 1/13. Charts 20 (2m 15).

## Extra verified
- R-20250401-027..037: "lance entry for with trend, is only Breakout / no matter short or long / just breakout high and low / but main point is !!!! you have to pick the right stock" (x8) / "don't stupid try short every day low or long every day high in ramdom stock this is stupid". VERIFIED.
- R-20241003-003/004: daily capi 2 ways: "1 opening drive go up and failed short -> best case lance really like; 2 lower high lower low, then breakdown any support short (can be day low, pre market low, bouncy ball low, 總之down trend breakdown support)". VERIFIED.
- R-20241220-027..029 RGTI: downmove hard "因為佢呢個period不斷breakdown day low然後bounce little bit then drop". VERIFIED.
- R-20241114-028..033 ZI: "just short the day low / only problem so tough to fill share / second breakout I can't get fill / most make from the first breakdown / short around 10.68 bounce area / take profit near 10.50". VERIFIED.
- R-20250106-004..007 QBTS plan: back side, open near 2-day bar low 8.5, prior close near day low, "if today open and breakdown this area, may be down trend day". VERIFIED (timing of post ambiguous).
- Results verified: SNOW R-20240823-003/004; LUNR R-20240924-003..005 (also liquidity: 2-min vol 270k -> ideal 20-50k shares); APLD R-20240909-003..006; OPEN R-20250714-004; RZLV R-20250912-020..026; IREN R-20240830-005/006; SMR R-20241023-002..006 ("I should not close it so randomly"); ROKU R-20241101-015..021; IONQ R-20241119-030..034; ENVX R-20241101-005..008; thesis R-20240925-018..020.
- R-20250109-011..017 FUBO: opening range strong, "if something should go down, but not going down -> strong", wait $5; "daily false breakdown, support play". VERIFIED.
- R-20250312-016 "unless, they form really really bouncy ball at low". VERIFIED.
- R-20250329-015..019 WOLF: "1.51 long so cute / drop never bounce 0.01 and hold long time at 1.51 / buy the break 1.52 target 10 ema 1.6". VERIFIED.
- R-20241008-026..029 TIGR: "breakdown TIGR 13 short / when kweb is weak / all dropping". VERIFIED -> 'Day low 13' = day-low break at the 13 level.
- EV-R-20250208-024-a / EV-R-20250211-006-a: strong market, bouncy ball not work, long easier (HIGH). EV-R-20250710-016-a / -048-a: July 2025 "long, capi opp market", insisting on short selling painful. EV-R-20250926-019-a RR: don't chase shorting day 3 over-extended down move.

## Contradiction plan (CON-236..247)
Parent: CON-236 every break vs over-extended wait (EXPLAINED); CON-237 win-rate opinion vs failure record (OPEN, untestable); CON-238 stop: bar-high vs level reclaim (EXPLAINED); CON-239 anticipate vs wait for break (EXPLAINED); CON-240 volume at the break: confirmation vs big-vol break that fails (EXPLAINED).
Child: CON-241 repeated day-low breaks: continuation (case 3, RGTI, ENVX) vs bottoming (KSS) (EXPLAINED: response after the break).
Referenced not duplicated: CON-101 (Market_Context; answers ESC-TB-R-2025-03-a-01), CON-061 (Psychology chase), CON-005/CON-102 (day 1 vs day 2), CON-104.

## Escalations answerable
- ESC-TB-R-2025-01-b-01: RESOLVED (both: Lance-borrowed label + Oliver's own trades ENVX 2024-10-31, ROKU, QBTS/RGTI 2025-03-19, WOLF 2025-03-28, PSKY 2025-08-13).
- ESC-DB-S-05-01: RESOLVED (scoring box = student material; Oliver's own filter = "bad news, with bad daily chart, break down important support day 1" R-20250130-012 + APLS 4 conditions R-20240922-001).
- ESC-TB-R-2025-01-a-03: RESOLVED (criteria in Oliver's words R-20250109-011..017: refuses to drop while market drops = strong; wait for reclaim of $5 key level; then daily false breakdown long).
- ESC-DB-S-01-02: UNRESOLVED (partial: 'Day low 13' = TIGR day-low break at $13, R-20241008-026..029; other parts outside scope).
- ESC-VB-R-2025-09-a-01 / ESC-TB-R-2025-09-a-01: UNRESOLVED (LCID treated as alert rule only).
- ESC-TB-R-2025-03-a-01: already answered by CON-101 (Market_Context) — not re-answered.

## Progress (cont.)
- [x] SET-BREAKDOWN-SHORT.md written (67 KB; CON-236..240); checker passes (EV 133, IMG 37, TRD 34, msg 51).
- [ ] SET-DAY-LOW-BREAKDOWN.md (CON-241)
- [ ] escalations.md
- [x] SET-DAY-LOW-BREAKDOWN.md written (25 KB; CON-241); checker passes (EV 33, IMG 12, TRD 2, msg 8). Headings verified (27/27 both).
- [x] escalations.md: 4 RESOLVED (ESC-TB-R-2025-01-b-01, ESC-DB-S-05-01, ESC-TB-R-2025-01-a-03, ESC-TB-R-2025-03-a-01 concurring with CON-101), 3 UNRESOLVED.
- Distinct EV cited across both files: 148. Status: COMPLETED.
- Note: parent file is ~67 KB (above the 25-40 KB guide) because of the evidence base (134 records, 107 trades, three full example tables).
