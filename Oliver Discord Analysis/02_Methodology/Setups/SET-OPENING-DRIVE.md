---
title: Opening drive
type: setup
setup_id: SET-OPENING-DRIVE
direction: either
family: opening
task_id: P5-ENC-F
generated_by: methodology-researcher
status: final
version: 1.0
phase: 5
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
confidence: MEDIUM
tags: [oliver-research, setup]
---
# Opening drive (SET-OPENING-DRIVE)

The opening drive is the first strong directional move after the 09:30 ET open. Oliver trades with it when the daily chart and the premarket agree: a gap through a daily level in the direction of the daily trend, then a premarket that trends steadily in a small range near its extreme. The entry is the break of a premarket level (premarket support or low, a premarket higher low, a premarket high or flat top) at the open or within the first few bars. The thesis is momentum: holders trapped by a fresh gap, and a level the whole market can see. The same words also name the opening move as information about the day ("normally opening drive can tell the truth") and the leg that later pullback, range and failed-drive trades refer to.

| Field | Value |
|---|---|
| Direction | Either; follows the drive. Trades: 23 short, 15 long, 1 both, 3 unclear (of 42) |
| Family | opening |
| Parent / children | None / none. Siblings: [SET-OPENING-DRIVE-FAILED](SET-OPENING-DRIVE-FAILED.md) (fade the drive once it fails), [SET-OPENING-RANGE-BREAK](SET-OPENING-RANGE-BREAK.md) |
| Related | [SET-BREAKDOWN-SHORT](SET-BREAKDOWN-SHORT.md), [SET-BREAKOUT-LONG](SET-BREAKOUT-LONG.md), [SET-CAPITULATION-SHORT](SET-CAPITULATION-SHORT.md), [SET-BOUNCY-BALL](SET-BOUNCY-BALL.md), [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md), [SET-PULLBACK-LONG](SET-PULLBACK-LONG.md), [SET-RANGE-AT-TOP-BREAKOUT](SET-RANGE-AT-TOP-BREAKOUT.md) |
| Period seen | 2024-08-29 to 2025-11-10 (52 trading dates, plus one undated example) |
| Oliver evidence / all evidence | 73 / 73 |
| When the evidence was posted | 3 during the session, 16 the same day after the close, 54 on later days (reviews) |
| Trades by status | taken 21, unclear 17, missed 4 (42 in total) |
| Trades with a documented result | 12 of 42: 7 wins, 5 losses; 30 unknown |
| Chart records | 88 (54 intraday, 14 multi-timeframe, 13 daily, 7 other) |
| Overall confidence | MEDIUM |

Four trades also sit in neighbouring digests: HIMS 2024-10-03, QBTS 2025-03-20 and OPEN 2025-07-16 in the failed-drive entry, and OGN 2025-05-01 in the opening-range entry.

## 1. Setup name

- Opening drive: trade in the direction of the first strong move after 09:30 ET, entered on the break of a premarket level at the open. Oliver's label is "Opening Drive", first written "Openinig Drive" (IREN, 2024-08-29). [EXPLICIT · HIGH] EV-R-20240830-001-a, EV-R-20240922-001-b
- The label covers three different things, which this entry keeps apart:
  - the trade with the drive (the setup proper);
  - the opening move read as information about direction ("normally opening drive can tell the truth"; "上星期5 係opening drive long 既日子", last Friday was an opening-drive-long day);
  - the leg that later trades refer to (first pullback, flat top, range at the top, a failed drive).

  [INFERRED · MEDIUM] EV-R-20250116-035-a, EV-R-20251021-017-a, EV-R-20241031-011-a, EV-R-20250605-026-a

## 2. Alternative terminology

- Short forms: "opening drive short", "Opening Drive short the momentum", "opening drive breakdown pre market low", "oepning drive breakdown pre market support", "short open", "short at opening", "opening breakdown", "opening flush". [EXPLICIT · HIGH] EV-R-20241212-024-a, EV-R-20240922-001-a, EV-R-20250530-002-a, EV-R-20250502-017-a, EV-R-20250107-019-a, EV-R-20240909-001-a, EV-R-20241220-020-a
- Long forms: "opening Drive long breakout", "oepning drive long the pre market flat top breakout", "long the open breakout", "opening drive up", "Gap up Opening Drive". [EXPLICIT · HIGH] EV-R-20240926-016-a, EV-R-20250528-001-a, EV-R-20250928-010-b, EV-R-20241029-017-a, EV-R-20250717-002-a
- Grades and teaching names: "classic", "class opening drive", "what I teach opening drive", "case 1" in the October 2025 gap playbook. [EXPLICIT · MEDIUM] EV-R-20251008-015-a, EV-R-20251101-018-a, EV-R-20250905-005-a, EV-R-20251005-043-a
- "Tier 1 gap" names the kind of gap that makes the drive likely, not the trade. [EXPLICIT · MEDIUM] EV-R-20251008-003-a
- Same mechanics under other labels: "1min bar high break" (RR, BYND, ATYR); "break pre market and daily resistance chase long" (JOBY); "一開市我一見到個bid 企到上25, 我直接long" (at the open, as soon as I saw the bid standing above 25, I went long directly: Unity). [OBSERVED · MEDIUM] EV-R-20250123-009-a, EV-R-20250930-003-a, EV-R-20250916-004-a, EV-R-20250805-010-a, EV-R-20241205-010-a
- Excluded: "3-April-2025 UAA Anti Opening drive: Don't Trade what you think" is the title of a losing-trade review whose content is not in the archive. [EXPLICIT · LOW] EV-R-20250404-001-a
- "opening drive capitulation" is a drive stretched into a capitulation. When it fails, it belongs to [SET-OPENING-DRIVE-FAILED](SET-OPENING-DRIVE-FAILED.md). [EXPLICIT · MEDIUM] EV-R-20250605-026-a, EV-R-20250813-006-a

## 3. Underlying trading thesis

- A gap that breaks a daily level in the direction of the daily trend, followed by a premarket that cannot bounce, sets up a break at the open. He gave this as the usual pattern ("Normally if the stock: 1 gap up/ down , break the daily Support and resistance 2 follow daily trend ... 3 pre market show weakness, can't make any bounce , and consolidation near day low 4 Short the pre market support breakdown") and called the matching schematic "the ideal case". [EXPLICIT · HIGH] EV-R-20240922-001-b, EV-R-20240922-004-a, EV-R-20240922-008-a; see KR-0120 in [Market_Context.md](../Market_Context.md)
- Trapped holders supply the momentum: "Tier 1 gap? Long tern and short term trader both are trapped by the fresh news gap ... that make the opening drive momentum more likely to happen". The BMEA case pictures someone who bought the previous day's "big green bar, breakout bar, big vol" and then suffers the gap down. [EXPLICIT · MEDIUM] EV-R-20251008-003-a, EV-R-20251008-006-a (one date)
- The expected result is fast momentum in the drive's direction: "expect momentum come in and drive down" (case 1). [EXPLICIT · MEDIUM] EV-R-20251005-043-a
- Long mirror: "if have the daily breakout, strong opening drive upmove ... then form bull bias, long bias"; RDDT combined "daily breakout + Strong pre market + Strong opening drive up". [EXPLICIT · MEDIUM] EV-R-20241111-025-a, EV-R-20241031-011-a
- The open is a test of the daily plan: "normally opening drive can tell the truth". [EXPLICIT · MEDIUM] EV-R-20250116-035-a; see KR-0122 in [Market_Context.md](../Market_Context.md)

## 4. Suitable market environment

- The market regime decides which side drives. In earnings season: "如果牛市, eaarning gap down, opening drive up 既機會有幾大 ... 如果係最近大市大跌, earnings stock gap up, and opening drive down profit taking 既機會" (in a bull market, how likely is an opening drive up on an earnings gap down; after a big market fall, how likely is an opening drive down on profit-taking after an earnings gap up). [CONTEXT_DEPENDENT · MEDIUM] EV-R-20241024-012-a
- Strong tape: on 2025-02-06 "all gap down stock, opening drive up and up trend ... no one stock keep dropping from the gap down list". On 2024-10-23 "頭一個鐘 基本上所有野都係breakout long" (in the first hour basically everything was a breakout long), on a day he noticed his own short bias. [EXPLICIT · MEDIUM] EV-R-20250208-031-a, EV-R-20241024-005-a, EV-R-20241024-003-a
- Sector rotation: "know what strongest sector last time ... so I spot the opening drive in these sector". [EXPLICIT · LOW] EV-R-20241210-002-a (one date)
- September 2025: "the market changed again / everyday have strong uptrend stock / need to look for more long breakout setup", alongside learning "gap pattern for the opening drive" from a third-party trading room. [EXPLICIT · MEDIUM] EV-R-20250912-006-a
- Market heat and themes as background: KR-0104 and KR-0110 in [Market_Context.md](../Market_Context.md).
- UNKNOWN: no stated index (SPY/QQQ) condition for opening drives in single stocks (searched OD digest and open-related evidence). The only signal-ticker case is FXI for Chinese names, an opening-range plan (see [SET-OPENING-RANGE-BREAK](SET-OPENING-RANGE-BREAK.md)).

## 5. Stock selection requirements

- Gap names found premarket. Preference: "pre market 最橫行果D 係首選" (the stock that ranges tightest premarket is the first choice), because its premarket high is the breakout level. See KR-0222 and KR-0221 in [Stock_Selection.md](../Stock_Selection.md). [EXPLICIT · HIGH] EV-R-20241210-005-a, EV-R-20250107-014-a
- Daily chart first: "daily > pre market" (KR-0219). NWL shows the ideal combination ("A+ daily chart and A+ pre market chart"). [EXPLICIT · HIGH] EV-R-20251101-018-a, EV-R-20251101-019-a
- News quality: the Tier 1 gap is a fresh-news gap. ZONE (2025-11-10) lost partly because "我無check 到個news" (I did not check the news). [EXPLICIT · MEDIUM] EV-R-20251008-003-a, EV-R-20251111-011-a
- Discovery at the open: the gap-up list in Trade Ideas, "see flat line ... then i check the tape" (AIIO). Strong stocks "suddenly run up in opening hour", which premarket cannot predict. See KR-0226 and KR-0121. [EXPLICIT · MEDIUM] EV-S-20250926-009-a, EV-R-20250710-010-a
- Gap size: on crash gap-downs of 30-80%, the opening drive is "好難估" (hard to guess); above about 30%, he also considers the long side (KR-0217 in [Stock_Selection.md](../Stock_Selection.md)). [EXPLICIT · MEDIUM] EV-R-20250930-003-a
- Liquidity limits size at the open (KR-0602, KR-0626 in [Risk_Management.md](../Risk_Management.md)); see section 15.

## 6. Higher-timeframe context

- Short side: a daily downtrend with a gap below daily support. APLS gapped through a June-September range floor on record volume; OGN "gap down below daily support and no support anymore ... OGN daily chart win !"; FIG "good daily chart breakdown". [EXPLICIT · HIGH] EV-R-20240922-001-b, EV-R-20250502-009-a, EV-R-20250905-005-a · Charts: IMG-a987131049d2
- Long side: a daily breakout, usually with news (RDDT, IONQ "Strong daily breakout, with good news"). [EXPLICIT · MEDIUM] EV-R-20241031-011-a, EV-R-20241111-015-a
- A daily that is already far extended reverses the reading. EA "already drop from 170 to 140, and now gap down to 117": its weak premarket "only show me, this is far more extended", so he bought the drive up as "just momentum trade". The weak-premarket short applies only to stocks that "just breakdown daily support" or to an "over extended uptrend stock". [EXPLICIT · HIGH] EV-R-20250124-014-a, EV-R-20250124-018-a, EV-R-20250124-021-a; see KR-0113 and KR-0120 in [Market_Context.md](../Market_Context.md)
- An over-extended fall into daily support with a drive down: "very very difficult ... keep going down for my point of view" (RUN). [EXPLICIT · MEDIUM] EV-R-20250618-011-a
- Over-extended daily: a drive in the extension's direction is usually the set-up for the failed-drive fade, not for a with-the-drive trade (QBTS, RZLV). See [SET-OPENING-DRIVE-FAILED](SET-OPENING-DRIVE-FAILED.md) and [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md). [EXPLICIT · MEDIUM] EV-R-20250321-006-a, EV-R-20250912-022-a
- Day count matters. RR (2025-09-25) looked like an opening-drive breakdown on the 2-minute chart ("pre market down trend, breakdown and gap down yesterday low ... opening drive ... breakdown 4 is good"), but it was Day 3 of an over-extended down move: "don't chase shorting in day 3 over extended down move ... consider the big picture". [EXPLICIT · MEDIUM] EV-R-20250925-047-a, EV-R-20250926-019-a
- First red day after a parabolic run: CRML, "first day turn, 90% going down ... im ready to crush opening drive". It opened the other way (section 21). [EXPLICIT · MEDIUM] EV-R-20251016-003-a · Charts: IMG-7d6daca91cbc

## 7. Intraday structure

- Premarket shape:
  - a small range and a steady trend into the open ("the small range before open ... and steady trend before open", SES);
  - an uptrend or downtrend that ranges at its high or low ("just range at high or range at low ... if open, breakout, then go for it");
  - consolidation near the low with no bounce (APLS);
  - a premarket bouncy ball (FIG);
  - a premarket uptrend that prints a higher low (case 1);
  - a flat top (RCKT, AIIO).

  [EXPLICIT · HIGH] EV-R-20250107-014-a, EV-R-20250530-010-a, EV-R-20240922-001-b, EV-R-20250905-005-a, EV-R-20251005-043-a, EV-R-20250528-001-a, EV-S-20250926-009-a · Charts: IMG-395c002f8dfd, IMG-d1bc9688dad4
- "pre market you need to find something good in price action / so that may have chance for opening drive / chart is key is everything". [EXPLICIT · MEDIUM] EV-R-20250530-006-a
- The drive comes in the first one to three 2-minute bars. In the APLS and OGN charts the first regular-session bar spikes against the eventual direction before the break. [OBSERVED · MEDIUM] IMG-a987131049d2, IMG-2a00fb8d3a25 (viewed)
- After a drive up, the structures he watches next are a first pullback, a flat top, a tight consolidation and a range at the top (RDDT, UPST, GPUS 2025-10-06, OTLK). [EXPLICIT · MEDIUM] EV-R-20241031-011-a, EV-R-20241111-009-a, EV-R-20251007-024-a, EV-R-20250829-008-a
- Timeframe: 2-minute charts dominate (49 of 88 chart records are 2-minute only; 13 more pair the 2-minute with the daily). The 1-minute bar is used for the "1min bar high break". [OBSERVED · HIGH] charts digest count; EV-R-20250930-003-a

## 8. Visual recognition characteristics

Viewed for this entry: APLS (IMG-a987131049d2), BMEA (IMG-b921fd8b064a), OGN (IMG-2a00fb8d3a25).

- **APLS 2024-09-20 (daily plus 2-minute, DAS).** The daily bar gaps down from about 36.7 to 34 and breaks the floor of the range since June (August low about 33.5) on the highest volume of the chart (7.2M). On the 2-minute chart the premarket sits flat at about 33.9-34.1 for over an hour, with no bounce. Oliver's red circle is at about 34 on the 09:30 bar. The first bar wicks to about 34.45, then the bars fall to about 32.6, and the 09:30 volume bar is the largest. [OBSERVED · HIGH] IMG-a987131049d2, EV-R-20240922-001-b
- **BMEA 2025-10-07 (2-minute, DAS).** A premarket slide from about 2.45 to 1.95, traced by a red curve. Then a tight base of about 1.92-2.04, framed by two red lines, under the falling 10 and 20 EMAs. The 09:30 bar is one huge red bar through the base to about 1.81 (wick about 1.77) on about 1.3M shares, against tiny premarket volume. He called it "opening drive : classic". [OBSERVED · HIGH] IMG-b921fd8b064a, EV-R-20251008-015-a
- **OGN 2025-05-01 (2-minute, DAS).** A slide from about 13 to 11 before the open, then lower highs and a base at about 10.05-10.3 under the EMAs. The first regular-session bars spike to about 10.9, then the about 10.0 line (premarket low and opening-range low) breaks at about 09:36 on about 0.9M shares. The break is circled. [OBSERVED · HIGH] IMG-2a00fb8d3a25, EV-R-20250502-025-a
- Common features in the viewed cases: a horizontal premarket level; a compressed premarket (small bars, low volume); and a regular-session bar with the day's largest volume that takes the level. Oliver does not state the volume as a rule for this setup. [INFERRED · MEDIUM] (three charts)
- Long mirror from the chart records (not viewed by me): CAPR, premarket compression under about 10.1 followed by a vertical run to about 11.8; RCKT, a circled 2.32 premarket flat top. [OBSERVED · MEDIUM] IMG-331242ab90cd, IMG-b406420f75d7

## 9. Mandatory conditions

- A gap, and agreement between the daily and the premarket. For his opening-drive plays, a gap through a daily level in the daily trend's direction plus a premarket pointing the same way; KR-0120 rates this a mandatory condition. He wrote "Normally", so it is his usual pattern, not an exhaustive rule. Exception taken and won: EA 2025-01-23, long against a weak premarket and a daily breakdown gap (section 24). [EXPLICIT · MEDIUM] EV-R-20240922-001-b, EV-R-20250124-014-a, EV-R-20250905-005-a, EV-R-20251101-019-a, EV-R-20250124-021-a
- A premarket level for the break to act on: premarket support or low, a premarket higher low, a premarket high or flat top. ARVN shows the condition is binding: "for oepning drive breakdown pre market support / ARVN if breakdown 6, then is ok". [EXPLICIT · HIGH] EV-R-20250502-017-a, EV-R-20250530-002-a, EV-R-20241116-016-a, EV-R-20251005-043-a, EV-R-20250528-001-a
- No other mandatory condition is documented. Volume, float, price and time limits are not stated for this setup (searched OD digest and open-related evidence).

## 10. Optional confirmation

- A fresh-news "Tier 1 gap" that traps both long- and short-term holders. [EXPLICIT · MEDIUM] EV-R-20251008-003-a
- The premarket level coincides with the opening-range level: "OGN breakdown opening range low, and pre market low ... this is WHY OGN opening drive Win". [EXPLICIT · MEDIUM] EV-R-20250502-025-a
- Tape at the level: a held ask at 2.50 that the open takes out (AIIO, "pre market spot the hold ask 2.50 then long the open breakout 2.50"); a bid standing above 25 at the open (Unity). [EXPLICIT · MEDIUM] EV-R-20250928-010-b, EV-S-20250926-007-a, EV-R-20241205-010-a
- Market tone that agrees with the drive (all gap-downs driving up on strong days). [EXPLICIT · MEDIUM] EV-R-20250208-031-a
- Strongest sector of the previous session. [EXPLICIT · LOW] EV-R-20241210-002-a

## 11. Entry triggers

- **Short: break of premarket support or the premarket low at the open.** "Short the pre market support breakdown"; "NTLA opening drive breakdown pre market low 7.25,7.30 short"; OKLO "easy opening drive breakdown pre market low short". [EXPLICIT · HIGH] EV-R-20240922-001-b, EV-R-20250530-002-a, EV-R-20241116-016-a, EV-R-20250502-025-a
- **Short, case 1:** "gap up even higher, then pre market uptrend and form higher low, then 9:30 opening drive breakdown that higher low short" (RZLV, RR and CAN given as examples). [EXPLICIT · MEDIUM] EV-R-20251005-043-a, EV-R-20251005-061-a, EV-R-20251005-055-a · Charts: IMG-c94282a76c51
- **Short at the open itself (SES):** "short open, i take profiit when it bounce so fast". The visual review placed the entry at about 2.29-2.30 on the 09:30 bar (ESC-VB-R-2025-01-a-01, resolved). [EXPLICIT · MEDIUM] EV-R-20250107-019-a · Charts: IMG-69cf592b50e7
- **Long: break of the premarket high or flat top at the open.** CAPR "opening Drive long breakout 10.10"; RCKT "pre market flat top breakout"; AIIO "long the open breakout 2.50"; PTIX's first breakout pattern, "opening drive, 一野打穿pre market high 然後就沖上" (an opening drive that punches through the premarket high in one go and surges). [EXPLICIT · MEDIUM] EV-R-20240926-016-a, EV-R-20250528-001-a, EV-R-20250928-010-b, EV-R-20250520-020-a
- **Long: first 1-minute bar high break,** on crash gap-downs that do not drive down at the open. "只要一開市唔opening drive 去下, 而向上breakout 1min bar high / 通常都可以升到hihi" (if they do not drive down at the open but break the 1-minute bar high upward, they can usually run to the high). The tactic was copied from a third-party room, where the first 1-minute bar must be "range bar or red bar". [EXPLICIT · MEDIUM] EV-R-20250930-003-a, EV-R-20250930-008-a, EV-R-20250912-014-a, EV-R-20250123-009-a
- **Chase fast:** UPS plan 3, written before the open: "opening drive breakdown pre market low chase short fast / these are my high EV play". The chase here is a fast entry on a fresh break, not a late entry (CON-061 in [Psychology.md](../Psychology.md)). [EXPLICIT · MEDIUM] EV-R-20250131-008-a

## 12. Entry timing

- At 09:30 or within the first few 2-minute bars: "case 1 opening drive 一開就short breakdown" (short the breakdown as soon as it opens). The viewed breaks came on the 09:30 bar (APLS, BMEA) and at about 09:36 (OGN). [EXPLICIT · MEDIUM] EV-R-20251005-061-a · Charts: IMG-a987131049d2, IMG-b921fd8b064a, IMG-2a00fb8d3a25
- Wait for the level, not the first print. ARVN: "after market open, first arvn selling come out, but the chart show $6 is the spot to short, not 6.2x 6.3x !". [EXPLICIT · HIGH] EV-R-20250502-021-a, EV-R-20250502-022-a
- The setup belongs to the first part of the session. Range-at-top breakouts come later, "多數都係10:30 後" (mostly after 10:30). See KR-0123 in [Market_Context.md](../Market_Context.md). [EXPLICIT · MEDIUM] EV-R-20250520-016-a
- A late open can delay the trade: some NYSE stocks are not open several minutes after 09:30, and his broker could not fill the FUTU open breakout "幾秒" (for a few seconds). [EXPLICIT · MEDIUM] EV-R-20250226-017-a, EV-R-20241210-009-a

## 13. Invalidation conditions

- The open goes the other way. His stated habit: "if something i expected go down but go up ... normally i will set alert near low, then switch other stock" (CRML). A drive that fails is the opposite trade, [SET-OPENING-DRIVE-FAILED](SET-OPENING-DRIVE-FAILED.md). [EXPLICIT · MEDIUM] EV-R-20251016-008-a
- A premarket that keeps holding its 2-minute bar lows and bouncing into the open is not the weakness the short needs (ARVN against OGN). [EXPLICIT · MEDIUM] EV-R-20250502-016-a
- No follow-through straight away: "if something slow and didn't go right away in you favour , then need to consider cuting size !" (the IBRX lesson). See KR-0613 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · HIGH] EV-R-20241212-032-a, EV-R-20241212-034-a
- A fast bounce against a short is a reason to take profit (SES). [EXPLICIT · MEDIUM] EV-R-20250107-019-a
- UNKNOWN: no general reclaim rule (e.g., ‘out if it trades back above the broken premarket level’) is stated for this setup (searched OD digest, stop column of its 42 trades).

## 14. Stop placement

- One documented stop: AIIO, "I long 9600 share 2.51 and risk 2.49 / Best case lose 200USD ... but if some slippage can be -300 or -400". The stop sat 1 cent under the 2.50 breakout level. [EXPLICIT · MEDIUM] EV-S-20250927-003-a (single example)
- FUTU long (premarket high 93.06): in a later worked example the stop is the day low, 92.99, with size cut to fit ("200股 ... risk 300 usd ... 100股 ... risk 150 usd"). [EXPLICIT · MEDIUM] EV-R-20241210-016-a
- UNKNOWN for short-side opening drives: no stop price or rule is documented (searched the stop field and text of the 23 short trades).
- General stop logic is in [Risk_Management.md](../Risk_Management.md): KR-0604 (risk from size and stop distance) and KR-0612 (if the entry makes the proper stop too far, skip, reduce size or take a quick profit).

## 15. Risk considerations

- The opening seconds carry fill and slippage risk:
  - IBRX: "The opening drive short 3.20 / I shorting 10k / it spike in 1 sec to 3.29 ... 1 sec lost 800 usd";
  - APLD: "cant fill, and hit the lowest bid, then stop loss";
  - FUTU: filled at 94.5 on a market order above a 93.06 trigger, and cut within seconds.

  [EXPLICIT · HIGH] EV-R-20241212-024-a, EV-R-20250416-004-a, EV-R-20241210-013-a
- First-minute losses from size too large for the stock's liquidity recur (VSAT 2025-02-11, BMBL 2025-02-19, an unnamed stock 2025-03-04). These trades are not labelled opening drive; see KR-0626 and KR-0602 in [Risk_Management.md](../Risk_Management.md). [EXPLICIT · HIGH] EV-R-20250212-052-a, EV-R-20250220-008-a, EV-R-20250305-003-a
- His remedy for a high fill: "如果覺得拎得太高, 更合理做法應該係cut size cut 到risk day low 果個lost 係自己接受到" (if the fill feels too high, the more reasonable move is to cut size until the loss to the day low is acceptable). [EXPLICIT · MEDIUM] EV-R-20241210-014-a
- Short-side constraints (SSR, fills) push him towards longs in 2025: "now i more like long than short ... almost impossible to get enough share in SSR mode". See KR-0606. [EXPLICIT · MEDIUM] EV-R-20250830-009-a
- FOMO after the open moves against the plan: CRML, "追26short ,如果止蝕好近, 基本上都輸9硬" (chasing the short at 26 with a close stop basically loses for sure). See KR-0629 and KR-0804. [EXPLICIT · HIGH] EV-R-20251016-017-a, EV-R-20251016-014-a

## 16. Profit-taking logic

- Into a fast counter-move: SES, "i take profiit when it bounce so fast". [EXPLICIT · MEDIUM] EV-R-20250107-019-a
- When the move slows: RR 1-minute bar-high long, "when it go up fast and slow i take all". [EXPLICIT · MEDIUM] EV-R-20250123-009-a
- Scaled covers: IREN short, "cover 9.00 ,8.80 ,8.70 , 8.65" (a fade of the drive's top, section 24). [EXPLICIT · MEDIUM] EV-R-20240830-007-a
- Out at once when the stock tries to halt (RCKT at 2.70). [OBSERVED · MEDIUM] TRD-20250527-RCKT-01, EV-R-20250528-001-a
- EMA as the target of an "opening drive capitulation" (BBAI). [EXPLICIT · LOW] EV-R-20250813-006-a
- After a long drive and breakout: hold while the 2-minute bars hold (OTLK, a missed trade, so hypothetical). [EXPLICIT · LOW] EV-R-20250829-008-a, TRD-20250828-OTLK-01
- Split exits generally: KR-0616 in [Risk_Management.md](../Risk_Management.md).

## 17. Trade management

- Flip when the drive ends:
  - CHPT: "I short at opening and buy the dip";
  - OKLO: opening-drive short, then "capitulation down to 19.20 area long to 20";
  - ABSI: "I exactly short the open, and long the exact bottom".

  [EXPLICIT · MEDIUM] EV-R-20240909-001-a, EV-R-20241116-016-a, EV-R-20250728-010-a
- After a drive up, wait for structure before entering or adding: "D 股票opening drive up, then pullback form setup, either pullback support long or breakout long". He says it was "super effective" in the 2021 market. [EXPLICIT · MEDIUM] EV-R-20241029-017-a, EV-R-20241111-009-a, EV-R-20241031-011-a
- Size must fit the stop to the day low (section 15). Time stop: KR-0613. [EXPLICIT · MEDIUM] EV-R-20241210-014-a

## 18. Disqualifying conditions

- Daily already far extended in the gap's direction, which makes a weak premarket a sign of exhaustion (EA; KR-0113, KR-0120). [EXPLICIT · HIGH] EV-R-20250124-018-a, EV-R-20250124-014-a
- A premarket that is not weak: ARVN kept holding its 2-minute bar lows; OPAD "bounce all day in pre market, not that weak !". [EXPLICIT · MEDIUM] EV-R-20250502-016-a, EV-R-20250830-005-a
- Day 3 of an over-extended down move (RR): "don't chase shorting". [EXPLICIT · MEDIUM] EV-R-20250926-019-a
- Extreme gap-down with supportive company news (ZONE, -50%): "呢個combine 埋個news, 唔應該阻頭阻勢short 0.5 / 而係long 0.5" (combined with the news, I should not have stood in the way shorting 0.5, but should have gone long at 0.5). See KR-0217. [EXPLICIT · MEDIUM] EV-R-20251111-008-a, EV-R-20251111-011-a
- An over-extended fall into daily support (RUN). [EXPLICIT · MEDIUM] EV-R-20250618-011-a
- An empty premarket means wait (KR-0224 in [Stock_Selection.md](../Stock_Selection.md)).

## 19. Common execution mistakes

- **Shorting before the level breaks:** ARVN at 6.2x-6.3x instead of below 6, "this is my false to short there / that why i lose big". [EXPLICIT · HIGH] EV-R-20250502-021-a, EV-R-20250502-022-a
- **Size too big for the open:** IBRX 10k shares; and the lesson, "when full size, at that exact moment, the EV suppose is highest / but when time go, and the stock still sitting there / the EV go down a lot". [EXPLICIT · HIGH] EV-R-20241212-024-a, EV-R-20241212-034-a
- **Cutting an A+ entry over a bad fill instead of cutting size** (FUTU): "even 100 share, can be 1k usd profit". [EXPLICIT · MEDIUM] EV-R-20241210-014-a, EV-R-20241210-021-a
- **Chasing after the open went against the plan:** CRML, "我見到, 但又唔想miss 個big picture opp ... 仆街, 我做左個好差既fomo" (I saw it, but did not want to miss the big-picture opportunity ... damn, I did a really bad FOMO trade). [EXPLICIT · HIGH] EV-R-20251016-014-a, EV-R-20251016-030-a
- **Trading the intraday chart without the daily and the news** (ZONE): "chart is ok short, but with the news, i think not good". [EXPLICIT · MEDIUM] EV-R-20251111-011-a

## 20. Successful historical examples

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-08-29 | IREN | TRD-20240829-IREN-02; EV-R-20240830-001-a, EV-R-20240830-007-a | IMG-4a2f45d73384 | Opening drive up | Short the top at 9.10; covered 9.00, 8.80, 8.70, 8.65 | No grade. A fade of the drive's top, not a with-the-drive entry (section 24) |
| 2024-09-06 | CHPT | TRD-20240906-CHPT-01; EV-R-20240909-001-a | IMG-5f92307d6aea | Spotted from a room member's call | Short at the open, then bought the dip; "quick 500 usd" for both legs | Listed under "Most Easiest Trade" |
| 2024-09-20 | APLS | TRD-20240920-APLS-01; EV-R-20240922-001-a, EV-R-20240922-001-b | IMG-a987131049d2 | Daily downtrend, gap below about 34 support, flat weak premarket near the low | Short the premarket-support break at the open; no amounts | "Easy money"; the schematic is "the ideal case" (EV-R-20240922-004-a) |
| 2024-11-15 | OKLO | TRD-20241115-OKLO-01; EV-R-20241116-016-a | IMG-8a2f5095fb82 | Premarket low | Opening-drive breakdown short, then a capitulation long from about 19.20 to 20 | "easy"; listed under "What I earned yesterday" (amount not stated) |
| 2025-01-03 | SES | TRD-20250103-SES-01; EV-R-20250107-013-a, EV-R-20250107-014-a, EV-R-20250107-019-a | IMG-395c002f8dfd, IMG-69cf592b50e7 | Gap near the daily high; small premarket range drifting below VWAP; "my mindset is opening drive" | Short the open; profit taken on a fast bounce (no prices stated) | "this is the classic i like pre market i teach in my class" |
| 2025-01-23 | EA | TRD-20250123-EA-01; EV-R-20250124-014-a, EV-R-20250124-021-a, EV-R-20250124-027-a | IMG-77ad343806a4, IMG-62752f3edf1e | Drop from 170 to 140, then a gap to 117; weak premarket read as over-extension | Long the drive up; EA and ASTS "both of these made over 2k very soon" (split not stated) | "this is just momentum trade" |
| 2025-05-01 | OGN | TRD-20250501-OGN-01; EV-R-20250502-009-a, EV-R-20250502-025-a | IMG-2a00fb8d3a25 | Gap below daily support with nothing underneath; premarket low about 10.05 | Short on the break of the opening-range low and premarket low; win, no amount | "this is WHY OGN opening drive Win" |

## 21. Failed historical examples

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-12-11 | IBRX | TRD-20241211-IBRX-01; EV-R-20241212-024-a, EV-R-20241212-032-a | — | Not stated beyond the opening drive | Short at 3.20 with 10k shares; spiked to 3.29 in one second; "1 sec lost 800 usd" | "this is so stupid that open lost so much"; lesson on cutting size when a big position stalls |
| 2025-04-15 | APLD | TRD-20250415-APLD-01; EV-R-20250416-004-a | IMG-f8f026c5ce84 | Opening-drive breakdown at 4.54, an after-hours low tested twice (chart) | Could not fill well, hit at the lowest bid, stopped out | "(but this one i lost)" |
| 2025-05-01 | ARVN | TRD-20250501-ARVN-01; EV-R-20250502-016-a, EV-R-20250502-021-a, EV-R-20250502-022-a | IMG-e434dc0b40ea | Premarket held its 2-minute bar lows and kept bouncing; valid only below 6 | Shorted the first selling at 6.2x-6.3x | "this is my false to short there / that why i lose big" |
| 2025-10-15 | CRML | TRD-20251015-CRML-01; EV-R-20251016-003-a, EV-R-20251016-008-a, EV-R-20251016-014-a | IMG-7d6daca91cbc, IMG-103d3ed1f69e | "Very Strong bias short ... first day turn"; ready to short the drive | Opened up to 28 against the bias; alert at 26.5; chased the short near 26 | Called it his worst trade; "做左個好差既fomo" (did a very bad FOMO) |
| 2025-11-10 | ZONE | TRD-20251110-ZONE-01; EV-R-20251111-003-a, EV-R-20251111-011-a | IMG-db5c78ba0dec | Drive from 0.45 into the 0.50 premarket resistance; daily gap of -50%; news not checked | Short about 0.50, covered at 0.5150-0.52 | "技術上intraday 咁short 無乜問題" (technically the intraday short was fine), "but with the news, i think not good". A fade into resistance (CON-274 in [SET-OPENING-DRIVE-FAILED](SET-OPENING-DRIVE-FAILED.md)) |

## 22. Similar-looking counterexamples

- **Failed opening drive** ([SET-OPENING-DRIVE-FAILED](SET-OPENING-DRIVE-FAILED.md)): the same opening move, traded in the opposite direction once it stalls at resistance or support. The ORCL plan holds both: "1 If Opening drive go up ->Short into the failed opening drive 2 If opening Drive go down-> find hold bid at support to short breakdown". [EXPLICIT · MEDIUM] EV-R-20240914-010-a
- **Breakdown short** ([SET-BREAKDOWN-SHORT](SET-BREAKDOWN-SHORT.md)): the opening-drive short is a breakdown of a premarket level timed at the open. That entry lists "opening drive breakdown pre market low" among its level variants and needs no base before the break. [EXPLICIT · HIGH] EV-R-20250530-002-a, EV-R-20241116-016-a
- **Capitulation short** ([SET-CAPITULATION-SHORT](SET-CAPITULATION-SHORT.md)): October 2025 separates "case 2: gap up and capi more and then short the turn" from case 1 (breakdown of the premarket higher low at 09:30). IREN's "short the top" of a drive belongs to that family. [EXPLICIT · MEDIUM] EV-R-20251005-047-a, EV-R-20251005-043-a
- **Opening-range break** ([SET-OPENING-RANGE-BREAK](SET-OPENING-RANGE-BREAK.md)): UPS shows the choice before the open between "2 opening range , then break -> more like bouncy ball" and "3 opening drive breakdown pre market low chase short fast". The opening-range trade waits for a range to form. [EXPLICIT · MEDIUM] EV-R-20250131-007-a, EV-R-20250131-008-a
- **Bouncy ball** ([SET-BOUNCY-BALL](SET-BOUNCY-BALL.md)): a premarket bouncy ball can be the set-up for an opening drive (FIG). [EXPLICIT · MEDIUM] EV-R-20250905-005-a
- **Breakout long, second-day play and range at the top** ([SET-BREAKOUT-LONG](SET-BREAKOUT-LONG.md)):
  - Unity's premarket-high breakout at the open was labelled "Second day play";
  - JOBY's open-bar break was a "Multiday breakout play";
  - on GPUS he would rather wait for the midday range at the top ([SET-RANGE-AT-TOP-BREAKOUT](SET-RANGE-AT-TOP-BREAKOUT.md)).

  The trigger can be identical; the label follows the context he stresses. [EXPLICIT · MEDIUM] EV-R-20240914-004-a, EV-R-20250805-010-a, EV-R-20250506-023-a
- **Same-day pair, ARVN versus OGN (2025-05-01):** both were gap-down opening-drive shorts. OGN had no daily support below and a weak premarket; ARVN's premarket kept bouncing. The deciding features were the daily location and the premarket weakness. [EXPLICIT · HIGH] EV-R-20250502-009-a, EV-R-20250502-016-a, EV-R-20250502-025-a
- **RR Day 3 (2025-09-25):** a textbook opening-drive breakdown on the 2-minute chart, but Day 3 of an over-extended down move, so not to be chased. [EXPLICIT · MEDIUM] EV-R-20250925-047-a, EV-R-20250926-019-a

## 23. Missed opportunities

| Trading date | Ticker | Trade / evidence IDs | Charts | What was known before the decision | What happened | Oliver's own assessment |
|---|---|---|---|---|---|---|
| 2024-09-25 | CAPR | TRD-20240925-CAPR-01; EV-R-20240926-016-a | IMG-331242ab90cd | Premarket compression under about 10.10 | Vertical run to about 11.8 in a few bars (chart record) | "I would say CAPR opening Drive long breakout 10.10" is the real A+ of the day |
| 2024-10-23 | (first-hour gappers) | EV-R-20241024-005-a | — | Strong market; his scans favoured shorts | "頭一個鐘 基本上所有野都係breakout long" (in the first hour basically everything was a breakout long) | "of course i missed all" |
| 2024-12-09 | FUTU | TRD-20241209-FUTU-01; EV-R-20241210-007-a, EV-R-20241210-013-a, EV-R-20241210-021-a | IMG-65ddd68ab42b | Open breakout of the 93.06 premarket high, "really A+" | Filled at 94.5, cut in seconds; price ran to about 105 by about 10:10 (chart) | "even 100 share, can be 1k usd profit" |
| 2025-04-04 | HOOD | TRD-20250404-HOOD-01; EV-R-20250405-024-a | IMG-19f8f792db80 | Hard flush after the open | Not stated beyond the chart | Listed as missed |
| 2025-08-28 | OTLK | TRD-20250828-OTLK-01; EV-R-20250829-008-a, EV-R-20250829-012-a | — | "strong opening drive, weak pullback, 0.93 big ask hold" | Breakout above 0.93 (chart record: run to about 1.22) | "play of the day" (EV-R-20250829-002-a); "50k share = 10k usd profit" is his hypothetical |

## 24. Exceptions and discretionary variations

- **Fade the top while still saying "opening drive".** The first use (IREN, 2024-08-29) shorts the top of a drive up. Later such trades are named as failed drives or capitulations. [EXPLICIT · MEDIUM] EV-R-20240830-001-a
- **Long the drive up after an extreme fall** (EA). [EXPLICIT · HIGH] EV-R-20250124-021-a
- **Pre-open scenario lists:** ORCL (two branches), FXI ("four way before open", including "opening drive down and keep dropping") and UPS (three plans). He picks the branch the open confirms (KR-0122). [EXPLICIT · MEDIUM] EV-R-20240914-010-a, EV-R-20250405-006-a, EV-R-20250131-008-a
- **Preference against the long drive on momentum runners:** "normally i willl miss this opening drive leg / i like the midday range at top more than opening drive". See CON-272. [EXPLICIT · MEDIUM] EV-R-20250506-023-a
- **The 1-minute bar-high long on crash gap-downs,** borrowed from a third-party room in September 2025 ("所以我都試下", so I tried it too). The ATYR trade on 2025-09-15 used it; its result is not documented. [EXPLICIT · MEDIUM] EV-R-20250930-008-a, EV-R-20250916-004-a
- **Daily over-extended down, then a gap down and a drive up,** read as a daily turn. See [SET-DAILY-OVEREXTENDED-TURN](SET-DAILY-OVEREXTENDED-TURN.md). [EXPLICIT · MEDIUM] EV-R-20250305-008-a

## 25. Evolution over time

- First use 2024-08-29 (IREN); last 2025-11-10 (ZONE). Evidence by month:

  | Months | Items |
  |---|---|
  | 2024-08 to 2024-12 | 1, 5, 4, 5, 4 |
  | 2025-01 to 2025-04 | 8, 1, 2, 2 |
  | 2025-05 to 2025-08 | 11, 2, 3, 2 |
  | 2025-09 to 2025-11 | 10, 11, 1 |

  [OBSERVED · HIGH] digest count
- **September 2024:** the checklist is stated (APLS), short side.
- **January 2025:** the premarket shape is taught (SES), and the over-extension exception appears (EA).
- **May 2025:** a review cluster (ARVN against OGN, NTLA, RCKT, the three PTIX breakout patterns).
- **September to October 2025:** most of the new material comes from outside his own playbook:
  - "gap pattern for the opening drive" and the 1-minute bar-high long, from a third-party room;
  - the case 1 / case 2 gap playbook;
  - the "Tier 1 gap".

  Long-side examples become more frequent (AIIO, BYND, GPUS), in line with his "market changed again" remark and the SSR constraint on shorts. [EXPLICIT · MEDIUM] EV-R-20250912-006-a, EV-R-20250930-008-a, EV-R-20251005-043-a, EV-R-20251008-003-a, EV-R-20250830-009-a
- Reading: refinements and borrowed variants on a stable core (daily plus premarket, break of a premarket level), plus a regime effect on direction. The evidence for any new rule after May 2025 is thin.

## 26. Supporting evidence references

- EV-R-20240922-001-b: the four-point checklist (gap, daily trend, weak premarket, premarket support break).
- EV-R-20240922-004-a: the schematic called "the ideal case".
- EV-R-20250107-014-a: the premarket he likes and teaches (small range, steady trend).
- EV-R-20250124-014-a, EV-R-20250124-021-a: weak premarket applies to fresh daily breakdowns; over-extended means long the drive up.
- EV-R-20250116-035-a: "normally opening drive can tell the truth".
- EV-R-20251008-003-a: the Tier 1 gap and trapped holders.
- EV-R-20251005-043-a: case 1, the 09:30 break of the premarket higher low.
- EV-R-20250502-017-a, EV-R-20250502-021-a, EV-R-20250502-025-a: ARVN against OGN, short only at the premarket level.
- EV-R-20250530-010-a: range at the high or low before the open, then go with the breakout.
- EV-R-20250928-010-b, EV-S-20250927-003-a: the AIIO open breakout with its 2.49 stop.
- EV-R-20250930-003-a, EV-R-20250912-014-a: the 1-minute bar-high long on crash gap-downs, with the room's condition.
- EV-R-20241212-024-a, EV-R-20241212-034-a: IBRX first-second loss and the size lesson.
- EV-R-20251016-014-a: CRML FOMO after the open went against the plan.
- EV-R-20250506-023-a: preference for the midday range at the top over the drive leg.
- EV-R-20250925-047-a, EV-R-20250926-019-a: RR Day-3 trap.

## 27. Confidence and limitations

| Area | Confidence | Basis |
|---|---|---|
| Definition | MEDIUM | Named on 52 dates, but the label is used for context, for trades with the drive and, once, for a fade |
| Conditions | HIGH (core) / MEDIUM (rest) | Gap plus daily-premarket agreement and a premarket level are stated and applied on many dates (KR-0120); confirmations rest on one or two dates each |
| Entries | MEDIUM | Several explicit triggers; timing mostly from reviews and three viewed charts |
| Stops and exits | LOW | One documented stop (AIIO); exits are case remarks |
| Examples | MEDIUM | 12 trades with documented results (7 wins, 5 losses), few amounts |

- Only 3 of 73 evidence items were posted during the session; the rest are reviews written after the close, including items the extraction tagged `PRE_DECISION` or `DURING_EXECUTION`.
- 30 of 42 trades have no documented result, and wins rarely carry amounts; the counts say nothing about how often the setup works.
- Several examples (IREN, ZONE) sit between this setup and the failed-drive fade, so the label boundary is fuzzy.
- Borrowed third-party material (Lance, a room learned from in September 2025) is mixed with his own trades; borrowed items are marked where the text says so.

<!-- later-evidence:start setup -->
## 28. Later evidence (December 2025 to June 2026)

Sections 1 to 27 rest on evidence up to 30 November 2025. This section adds what came after the framework was frozen. Some stock-days below are replay cases, so do the [blind replays](../../04_Manual_Mastery/Replay_Exercises/README.md) first.

**The conditions of section 9, compared with the later months** (full table: [Holdout_Rule_Check.md](../../06_Validation/Holdout_Rule_Check.md)):

| No. | Condition, first words | Later | What was seen | Evidence |
|---|---|---|---|---|
| 1 | A gap, and agreement between the daily and the premarket. For his opening-drive plays, a gap … | held and extended, on three or more dates | Aligned cases: LUNR opened below daily support, DVLT gapped under breakout buyers' stops, NFLX large gap down. DVLT (12 January) was shorted against its gap up. New: A no-news gap up in a daily downtrend name that faded before is shorted at the open. A massive gap down can instead give an upward drive. | EV-R-20260226-002-a, EV-R-20260320-007-a, EV-R-20260418-003-a, EV-R-20260113-017-a, EV-R-20251212-014-a |
| 2 | A premarket level for the break to act on: premarket support or low, a premarket higher low, a … | held and extended, on three or more dates | Premarket levels appear for RZLT, UAVS, SIDU and NFLX. But DVLT was "easy opening drive as usual ... target pre market low", and LUNR was shorted at the open off a daily level. New: He also enters on the opening bar on an expected drive, with the premarket low as target rather than break level (DVLT, 20 March). | EV-R-20251212-010-a, EV-R-20260115-006-a, EV-R-20260113-021-a, EV-R-20260321-011-a, EV-R-20260226-004-a |
| 3 | No other mandatory condition is documented. Volume, float, price and time limits are not … | held and extended, on two dates | No volume, float or time limit is made general. He does state conditions for one variant (RZLT, 11 December) and a price condition for one stock habit (DVLT, 15 January). New: Massive gap-down variant: premarket range into the open, no selling at the open, price rising; day-low stop. A DVLT-only habit applies while it is under 1. | EV-R-20251212-010-a, EV-R-20251212-014-a, EV-R-20260116-005-a |

**Later rules that bear on it:** KR-1307 Weak premarket at the low: short the opening break ([Support_After_a_Fall.md](../Support_After_a_Fall.md)); KR-1308 Massive gap: let the open decide ([Support_After_a_Fall.md](../Support_After_a_Fall.md)); KR-1320 Trapped buyers: a gap under their likely stops ([Later_Evidence.md](../Later_Evidence.md)); KR-1331 Habit of one stock: trade the repeat ([Later_Evidence.md](../Later_Evidence.md)).

**Later trades with a label of this setup:** 10 (unclear 5, taken 4, missed 1). Results of the trades taken: unknown 3, win 1. Results are what he posted, not a sample of all his trades.

| Date | Stock | Side | Status | Result | Trade | Charts |
|---|---|---|---|---|---|---|
| 2025-12-11 | RZLT | long | unclear | – | TRD-20251211-RZLT-01 | IMG-966ef7460c52 |
| 2025-12-23 | DVLT | long | taken | unknown | TRD-20251223-DVLT-01 | IMG-dc572ee25a27, IMG-46a95fba6f91 |
| 2025-12-23 | SIDU | long | unclear | – | TRD-20251223-SIDU-01 | IMG-ecd3526456b5, IMG-f5d83b5c0d7e |
| 2026-01-08 | UAVS | long | missed | – | TRD-20260108-UAVS-01 | IMG-ebc883e0e279, IMG-c12830bf4f82 |
| 2026-01-12 | DVLT | short | taken | unknown | TRD-20260112-DVLT-01 | IMG-3f0ffa80b3ee, IMG-a2fd04059cbc, IMG-76d233914d03 |
| 2026-01-13 | UAVS | long | unclear | – | TRD-20260113-UAVS-01 | IMG-30cf89785ef1, IMG-f62119897ed4, IMG-b7911ff93d34 |
| 2026-01-15 | DVLT | short | taken | win | TRD-20260115-DVLT-01 | IMG-f56f8f46bf9b, IMG-a82bd0f119c2 |
| 2026-01-29 | JOBY | long | taken | unknown | TRD-20260129-JOBY-02 | IMG-690dde0d3a40 |
| 2026-03-20 | DVLT | short | unclear | – | TRD-20260320-DVLT-01 | IMG-e7ea86e42cc7 |
| 2026-04-17 | NFLX | short | unclear | – | TRD-20260417-NFLX-01 | IMG-18b59471a5bb, IMG-e83812389c7d |
<!-- later-evidence:end setup -->

## Contradictions

### CON-272 · Opening-drive leg: a taught classic vs ‘normally I will miss this opening drive leg’

- **Position A:** the opening drive is his taught classic and a high-EV plan:
  - "this is the classic i like pre market i teach in my class" (SES, reviewed 2025-01-06);
  - "my mindset is opening drive";
  - "opening drive : classic ... if you go to my class, and don't know this pattern ..." (BMEA, 2025-10-07);
  - UPS plan 3, "these are my high EV play".

  EV-R-20250107-014-a, EV-R-20250107-013-a, EV-R-20251008-015-a, EV-R-20250131-008-a
- **Position B:** "normally i willl miss this opening drive leg / i like the midday range at top more than opening drive" (GPUS, 2025-05-05). Breakouts "多數都係10:30 後" (are mostly after 10:30). EV-R-20250506-023-a, EV-R-20250520-016-a
- **Possible explanation:** a setup and stock-type difference. The taught classic is the gap name with a prepared premarket level, mostly short. Position B concerns long momentum runners already moving, where he prefers to wait for the range at the top. He still names long opening drives as A+ (CAPR) and trades them (RCKT, AIIO).
- **Status:** EXPLAINED.

### CON-273 · Crash gap-downs: the drive is ‘hard to guess’ vs the Tier 1 gap makes it "more likely"

- **Position A:** "通常呢D 暴跌Gap down 既opening drive 都好難估, 到底升跌跌" (the opening drive of these crash gap-downs is usually hard to guess, up or down), for gaps of 30-80% (2025-09-29). EV-R-20250930-003-a
- **Position B:** the BMEA "Tier 1 gap" (a fall of about 30% by the open bar's low) "make the opening drive momentum more likely to happen", and its drive down was "classic ... just easy money" (2025-10-07). EV-R-20251008-003-a, EV-R-20251008-015-a · Charts: IMG-b921fd8b064a
- **Possible explanation:** gap type. The Tier 1 gap follows a fresh-news gap against holders who bought a breakout the day before. The crash gaps in Position A are extreme falls, where long-side interest is strong (KR-0217). Oliver states no rule that tells the two apart before the open, and the two statements are eight days apart.
- **Status:** OPEN.
- **Later evidence:** leans to one side (A: do not guess; act on the first move). After massive gap-downs he plans to buy only if the open goes up without a drive down. A Tier 1 gap is still read as washing out bounce buyers; no pre-open test separates the two. EV-R-20251212-014-a, EV-R-20251224-017-a, EV-R-20251202-005-a
