---
title: Setup Encyclopedia
type: methodology
status: draft
version: 0.2
phase: 5
generated_by: 07_Scripts/build_encyclopedia_index.py (index); methodology-researcher (entries)
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology, setups]
---
# Setup Encyclopedia

## Purpose and scope

Index of the 23 setup entries. 22 were reconstructed from Oliver's training-period material (US Eastern trading dates up to 2025-11-30); 1 was added after the framework freeze. Each entry is a separate page in [Setups/](Setups/) with the same 27 numbered sections, so the same question can be compared across setups. Section 28 of the frozen entries adds what December 2025 to June 2026 showed. Names, aliases and label mapping come from the [Setup Taxonomy](Setup_Taxonomy.md).

How to read an entry:

- Every statement ends with a tag such as `[EXPLICIT · HIGH]` (classification and confidence of that statement) and the evidence IDs behind it. Look evidence up in `01_Data/Evidence.jsonl` or with `07_Scripts/query.py ev <ID>`.
- `UNKNOWN` means the training material does not document the field; it is not filled from general trading knowledge.
- Parent entries hold the shared logic; child entries (for example the short and long forms) describe what differs.
- Examples separate what was known before the decision from what happened afterwards, and a trade counts as a success or failure example only when its result is documented. Most trades have no documented result, so the entries say little about how often a setup works.
- Reported results are selective. Across all setups, wins outnumber losses by about four to one among the trades with a stated result, while Oliver puts his own win rate at "3x%" in May 2025 and "40-50%" for one month in September 2025 (EV-R-20250507-045-a, EV-S-20250927-005-a). An entry with wins and no documented loss (bouncy ball, second-day play, opening-range break, support long, failed opening drive, range scalp) says nothing about its real success rate.
- This is a reconstruction of a documented discretionary method for study, not trading advice.

## Setups at a glance

| Setup | Direction | Confidence | Evidence (Oliver) | Trades | Period | Later trades | Fields UNKNOWN | Contradictions |
|---|---|---|---|---|---|---|---|---|
| **reversal** | | | | | | | | |
| [Capitulation (intraday exhaustion reversal) (SET-CAPITULATION)](Setups/SET-CAPITULATION.md) | either | HIGH | 219 (214) | 121 | 2019-10-01 to 2025-11-12 | 17 | 0 | 6 |
| ↳ [Capitulation short (upside capitulation, short the top or the turn) (SET-CAPITULATION-SHORT)](Setups/SET-CAPITULATION-SHORT.md) | short | MEDIUM | 28 (28) | 15 | 2024-05-13 to 2025-10-20 | 0 | 0 | 2 |
| ↳ [Capitulation long (downside capitulation, buy the turn) (SET-CAPITULATION-LONG)](Setups/SET-CAPITULATION-LONG.md) | long | HIGH | 52 (52) | 40 | 2024-11-06 to 2025-10-23 | 2 | 0 | 1 |
| [Daily over-extended turn (SET-DAILY-OVEREXTENDED-TURN)](Setups/SET-DAILY-OVEREXTENDED-TURN.md) | either | HIGH | 76 (72) | 53 | 2019-11-06 to 2025-11-13 | 2 | 0 | 3 |
| [ANTI (SET-ANTI)](Setups/SET-ANTI.md) | either | MEDIUM | 15 (15) | 8 | 2024-08-26 to 2025-10-07 | 2 | 0 | 2 |
| [Bounce short (SET-BOUNCE-SHORT)](Setups/SET-BOUNCE-SHORT.md) | short | MEDIUM | 37 (35) | 21 | 2024-08-28 to 2025-10-23 | 3 | 0 | 3 |
| [Classic reversal chart pattern (SET-REVERSAL-PATTERN)](Setups/SET-REVERSAL-PATTERN.md) | either | LOW | 12 (11) | 8 | 2024-08-19 to 2025-10-21 | 0 | 2 | 2 |
| **continuation break** | | | | | | | | |
| [Bouncy ball (SET-BOUNCY-BALL)](Setups/SET-BOUNCY-BALL.md) | either | MEDIUM | 137 (121) | 72 | 2024-09-05 to 2025-11-13 | 19 | 0 | 5 |
| ↳ [Bouncy ball short (SET-BOUNCY-BALL-SHORT)](Setups/SET-BOUNCY-BALL-SHORT.md) | short | MEDIUM | 18 (15) | 13 | 2024-09-24 to 2025-09-30 | 3 | 0 | 3 |
| ↳ [Bouncy ball long (SET-BOUNCY-BALL-LONG)](Setups/SET-BOUNCY-BALL-LONG.md) | long | MEDIUM | 17 (17) | 12 | 2024-09-11 to 2025-09-24 | 2 | 2 | 0 |
| [Breakdown short (SET-BREAKDOWN-SHORT)](Setups/SET-BREAKDOWN-SHORT.md) | short | HIGH | 134 (127) | 108 | 2024-08-20 to 2025-10-23 | 16 | 0 | 5 |
| ↳ [Day low breakdown (SET-DAY-LOW-BREAKDOWN)](Setups/SET-DAY-LOW-BREAKDOWN.md) | short | MEDIUM | 21 (18) | 13 | 2024-08-20 to 2025-10-03 | 2 | 1 | 1 |
| [Breakout long (SET-BREAKOUT-LONG)](Setups/SET-BREAKOUT-LONG.md) | long | HIGH | 205 (200) | 143 | 2024-08-20 to 2025-11-13 | 27 | 0 | 6 |
| ↳ [Range-at-top breakout (SET-RANGE-AT-TOP-BREAKOUT)](Setups/SET-RANGE-AT-TOP-BREAKOUT.md) | long | HIGH | 51 (51) | 42 | 2024-09-11 to 2025-10-06 | 1 | 0 | 3 |
| **multi day** | | | | | | | | |
| [Multi-day (daily) breakout or breakdown (SET-MULTIDAY-BREAKOUT)](Setups/SET-MULTIDAY-BREAKOUT.md) | either | MEDIUM | 39 (39) | 24 | 2024-09-13 to 2025-10-06 | 3 | 0 | 1 |
| [Second day play (SET-SECOND-DAY-PLAY)](Setups/SET-SECOND-DAY-PLAY.md) | either | MEDIUM | 34 (33) | 19 | 2024-08-23 to 2025-10-15 | 4 | 0 | 0 |
| **continuation pullback** | | | | | | | | |
| [Pullback long / dip buy (SET-PULLBACK-LONG)](Setups/SET-PULLBACK-LONG.md) | long | HIGH | 35 (35) | 27 | 2024-09-06 to 2025-10-17 | 7 | 0 | 3 |
| [Support long / false-breakdown long (SET-SUPPORT-LONG)](Setups/SET-SUPPORT-LONG.md) | long | MEDIUM | 26 (25) | 18 | 2024-10-28 to 2025-10-22 | 2 | 0 | 0 |
| **opening** | | | | | | | | |
| [Opening drive (SET-OPENING-DRIVE)](Setups/SET-OPENING-DRIVE.md) | either | MEDIUM | 73 (73) | 42 | 2024-08-29 to 2025-11-10 | 10 | 0 | 2 |
| [Failed opening drive (SET-OPENING-DRIVE-FAILED)](Setups/SET-OPENING-DRIVE-FAILED.md) | either | MEDIUM | 18 (18) | 16 | 2024-09-30 to 2025-09-11 | 0 | 2 | 2 |
| [Opening range breakout / breakdown (SET-OPENING-RANGE-BREAK)](Setups/SET-OPENING-RANGE-BREAK.md) | either | MEDIUM | 22 (22) | 15 | 2024-08-22 to 2025-10-15 | 5 | 1 | 1 |
| [Trapped gap (SET-TRAPPED-GAP)](Setups/SET-TRAPPED-GAP.md) | short | LOW | by hand, see the page | 0 | 2026-03-17 to 2026-03-19 | 2 | 4 | 0 |
| **range** | | | | | | | | |
| [Range scalp (SET-RANGE-SCALP)](Setups/SET-RANGE-SCALP.md) | either | LOW | 6 (6) | 5 | 2024-10-23 to 2025-07-11 | 0 | 5 | 1 |

Counts come from the taxonomy's label matching (a parent's counts include its children) and cover the training period; ‘Later trades’ counts December 2025 to June 2026. 17 of 621 entry fields are UNKNOWN.

Period runs from the first to the last trading date of the matched evidence and trades. The Discord messages start on 2024-08-19; earlier dates are 12 historical example trades from slides Oliver shared (S-20241214-002: his own May 2024 examples and 2019 examples he credits to another trader; TRD-20191001-AXSM-01 to TRD-20240531-SMMT-01), not sessions in the archive.

## Summaries

### Reversal

- **[Capitulation (intraday exhaustion reversal) (SET-CAPITULATION)](Setups/SET-CAPITULATION.md)** — A capitulation, in Oliver's usage, is a move that accelerates into exhaustion: each bar is bigger than the last, volume roughly doubles ("price x2, vol x2"), and price stretches far from the 10/20 EMA and VWAP, ideally into a daily level. The trade is the reversal after the exhaustion: short after an upside capitulation ([SET-CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md)), long after a downside one ([SET-CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md)). The thesis is that the last buyers or sellers are used up, so price snaps back towards the moving averages. Oliver separates a capitulation from mere over-extension (a stretched move made of steady, small bars is "price acceptance"), and from mid-2025 he says he waits for the volume x2 bar before acting. Short-side use dominated autumn 2024; long-side use dominated 2025, which he called "the capi era".

- **[Capitulation short (upside capitulation, short the top or the turn) (SET-CAPITULATION-SHORT)](Setups/SET-CAPITULATION-SHORT.md)** — The short side of [SET-CAPITULATION](Setups/SET-CAPITULATION.md): a stock that has run hard, often daily over-extended into daily resistance, makes a final burst with bigger bars and heavier volume, and Oliver shorts either the top, when the tape shows a seller, or the first turn, on the break of a 1-minute bar low, targeting the EMA or VWAP. The thesis is that the last buyers are used up. Documented use is densest from September 2024 to January 2025. His own record is mixed: the shorts that lost were placed before the exhaustion ("front side"), and by October 2025 he said he could not short the top and pointed to later entries ([SET-ANTI](Setups/SET-ANTI.md), [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md)). Everything not stated here is as in the parent entry.

- **[Capitulation long (downside capitulation, buy the turn) (SET-CAPITULATION-LONG)](Setups/SET-CAPITULATION-LONG.md)** — The long side of [SET-CAPITULATION](Setups/SET-CAPITULATION.md): a fast, accelerating sell-off with a volume climax, ideally into daily support and in a strong market, exhausts the sellers, and Oliver buys the turn to ride the snap-back to the 10 EMA, then the 20 EMA and VWAP. His entries range from buying the exact low when the tape shows a holding bid or green prints, to waiting for a failed break of the 2-minute prior bar low. It became his dominant capitulation form in 2025, with the mechanics set out in an April 2025 study and volume x2 made the explicit trigger in July 2025. Everything not stated here is as in the parent entry.

- **[Daily over-extended turn (SET-DAILY-OVEREXTENDED-TURN)](Setups/SET-DAILY-OVEREXTENDED-TURN.md)** — A multi-day reversal. A stock whose daily chart has run vertically ("daily over extended", also "daily capitulation") is traded in the direction of the turn once the daily bar turns: in Lance's definition, when price breaks the prior daily bar low, the stock is on the "back side". Oliver then trades the day intraday with the turn: short a failed opening drive up, short a lower high and every breakdown of support, or short an opening-range breakdown; the mirror (a stock over-extended down that gaps down and drives up) is bought on failed drives and breakouts. He called it "outside my playbook" in September 2024, sold a "Daily Capitulation Playbook" on Patreon by April 2025, and in late September 2025 was still re-studying how Day 1 and Day 2 of the turn pay. Most entries are retrospective reviews; outcomes are documented for 10 of 53 linked trades.

- **[ANTI (SET-ANTI)](Setups/SET-ANTI.md)** — ANTI is a reversal setup that Oliver took from the course material 關鍵買賣點 (‘key buy/sell points’) and introduced as a "new setup" on 2025-01-21 with RGTI. The thesis: once a stock has capitulated and is over-extended, a big pullback stops the momentum; the next bounce back towards the high, on low volume, forms a lower high, and that first lower high is the best place to short. He presents it as the alternative to shorting the top of a capitulation (‘wait for the turn’), and in October 2025 he restricted it to stocks whose daily chart is also over-extended. The long mirror (first higher low after a sell-off) is shown once (WBA). Documented use is thin: one definition post, one taken trade with a stated win (PSKY), two missed examples (RR, DVLT) and a disputed "Anti Trade" label on a losing RR trade.

- **[Bounce short (SET-BOUNCE-SHORT)](Setups/SET-BOUNCE-SHORT.md)** — A bounce short sells a bounce that stalls at resistance in a stock that has already turned down: a premarket line, the EMA or VWAP, the day high, the range the stock held before a crash, or a daily resistance area. The entry is at or near the lower high, or on the breakdown that follows it, with the stop at the high. Oliver attributes the mindset to Steven Dux and in 2025 states two keys: a big up-move first, then at least one crash; in October 2025 he adds that he rarely plays lower-high shorts unless the daily chart is over-extended. Before 2025 the same label covered resistance shorts on news gap-downs (bounce back to the EMA, opening drive into premarket resistance), so the setup narrowed over time (CON-218). Use is concentrated in September and October 2025, when he watched over-extended stocks that had turned "backside".

- **[Classic reversal chart pattern (SET-REVERSAL-PATTERN)](Setups/SET-REVERSAL-PATTERN.md)** — This entry groups the textbook reversal shapes Oliver names now and then: a double top short at resistance (BILI 2024-10-03, KULR 2025-01-22), double or triple bottom longs (CPNG 2024-11-06, SMR 2025-01-27), a head-and-shoulders short idea that failed (ASTS 2024-08-19) and the "123 low" from the course 關鍵買賣點 (UAMY 2025-10-21). The common thesis is exhaustion shown by repeated failure at one level: two failed breakdowns mean the sellers are exhausted, a second test of resistance gives a small, defined risk. Oliver treats the names loosely ("I don't care about the name, I care the price action") and says he rarely plays the 123 low. No shape has enough evidence to stand alone, so they are kept together.

### Continuation break

- **[Bouncy ball (SET-BOUNCY-BALL)](Setups/SET-BOUNCY-BALL.md)** — "Bouncy ball" is Oliver's own name for a stock that, after a directional move, stalls against a level in a run of small bars and cannot bounce (or pull back) far, then breaks that level in the direction of the original move. The thesis is continuation: a counter-move that cannot get going shows the other side has no strength, so when the level gives way the move resumes quickly. The original and most frequent form is short (a weak bounce or flat base just above the day low or a support, then the breakdown); from September 2024 he also names a long mirror (a tight hold near the high, then the breakout) and applies the idea to the premarket and the daily chart. He calls it a simple trade he takes "every day", but he ties it to context (gap down or daily over-extension for the short, a strong daily and intraday for the long) and to the market regime. This entry holds the shared logic; [SET-BOUNCY-BALL-SHORT](Setups/SET-BOUNCY-BALL-SHORT.md) and [SET-BOUNCY-BALL-LONG](Setups/SET-BOUNCY-BALL-LONG.md) cover what differs by direction.

- **[Bouncy ball short (SET-BOUNCY-BALL-SHORT)](Setups/SET-BOUNCY-BALL-SHORT.md)** — The short form is the original use of the name: after a drop (an opening flush, a gap down, or the turn of a daily over-extended runner) the stock bounces weakly or sits in a flat base of small bars just above a support, and Oliver shorts the break of that support. The thesis is that a bounce which cannot get going leaves the sellers in control, so the break should run. He limits it to gap-down stocks and daily over-extended uptrends, wants an intraday downtrend first, and stands aside in strong bull markets, on gap-downs into daily support and on names already stretched far down. The shared logic, examples and contradictions are in the [parent entry](Setups/SET-BOUNCY-BALL.md); this entry covers what is specific to the short side and the boundary with [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md).

- **[Bouncy ball long (SET-BOUNCY-BALL-LONG)](Setups/SET-BOUNCY-BALL-LONG.md)** — The long form mirrors the original short: after a strong move up the stock holds a tight range just under its high (small bars, shallow dips, often a held ask at the top), cannot pull back, and breaks out with volume. Oliver first named it on 2024-09-11 ("或者理解bouncy ball 但是long 版本" — ‘or understand it as a bouncy ball, but the long version’) and drew both forms side by side. He uses it on strong names whose daily and intraday charts agree, on the daily chart ("daily bouncy ball near high") and on day 2 of very strong movers. Most of the evidence is review commentary on trades he missed; a few taken trades (QBTS, CAN, AIIO, CYPH) carry it. The shared logic is in the [parent entry](Setups/SET-BOUNCY-BALL.md); this entry covers what differs on the long side.

- **[Breakdown short (SET-BREAKDOWN-SHORT)](Setups/SET-BREAKDOWN-SHORT.md)** — Oliver shorts a stock when price breaks a support level that traders are watching: the premarket low or premarket support, the opening-range low, the day low, a flat base or range low, the prior bar low, or a daily support. The thesis is continuation. A weak stock that loses a watched level should fall fast, because falls are quicker than rises and trapped buyers' stops add supply. He requires the short bias first. The stock must be weak with "huge potential", either a daily over-extended stock that has turned or "bad news, with bad daily chart, break down important support day 1". Once that bias is set, he follows Lance (the third-party trader he cites) and will "short every possible break". The label appears in all fifteen training months and is most frequent in October-November 2024, January 2025 and September-October 2025.

- **[Day low breakdown (SET-DAY-LOW-BREAKDOWN)](Setups/SET-DAY-LOW-BREAKDOWN.md)** — This is the [breakdown short](Setups/SET-BREAKDOWN-SHORT.md) in which the broken level is the session's day low, usually the low printed in the opening flush. Oliver shorts the first break of that low after a failed bounce, and in a weak or back-side stock he shorts every later break as well. He says he likes the trade ("我本身都係鐘意short day low breakout", ‘I myself like shorting day-low break[down]s’). In the same breath he warns that stocks which break the day low several times, get green prints and cannot fall are often bottoming. He also insists that it only works on the right stock: "don't stupid try short every day low ... in ramdom stock". Everything not listed here is as in the [parent entry](Setups/SET-BREAKDOWN-SHORT.md).

- **[Breakout long (SET-BREAKOUT-LONG)](Setups/SET-BREAKOUT-LONG.md)** — Buying a strong stock as it breaks a resistance level: the premarket high, the day high, a prior bar or prior-day high, a daily resistance or a round number. The thesis is continuation. A stock that is already strong and in play, with news and heavy volume, pauses under a level where sellers sat. When the level gives way with volume and a lifting tape, the move "should go right away", and a stop under the breakout bar risks only a few cents. Oliver calls it the simplest and most repeatable of his methods. He moved deliberately toward long-side breakouts from late October 2024, and from February 2025 he added a scan for strong stocks ranging at the top, which is the A+ form (child entry [SET-RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md)). "Breakout" is also his generic entry trigger inside reversal setups (capitulation bounce, failed opening drive, daily over-extended turn). Those uses are kept apart here (section 22).

- **[Range-at-top breakout (SET-RANGE-AT-TOP-BREAKOUT)](Setups/SET-RANGE-AT-TOP-BREAKOUT.md)** — A breakout from a tight base at, or just under, the high after a strong up-move. The stock "can't pullback at all": it prints small bars, makes shallow dips or higher lows, and volume dries up. It then breaks the top of the base with volume. The thesis is that buyers are absorbing supply at the high, so the break should release a second leg, and the base gives a stop only cents away. This is the form Oliver calls the A+ breakout ("small range at top"). From February 2025 he looked for it by scanning the strongest movers at about 10:30 ET and setting alerts, because it "mostly" forms after 10:30. Everything not covered here is as in the parent entry, [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md). The same price action is also called a bouncy ball long ([SET-BOUNCY-BALL-LONG](Setups/SET-BOUNCY-BALL-LONG.md)).

### Multi day

- **[Multi-day (daily) breakout or breakdown (SET-MULTIDAY-BREAKOUT)](Setups/SET-MULTIDAY-BREAKOUT.md)** — The multi-day breakout is a break through daily resistance or out of a multi-day range. It typically comes after a strong Day 1 on very high volume that closes near the high, followed by a quiet Day 2 (a small-range bar, or a low-volume pullback or range): ‘day 1 strong, day 2 small range, day 3 breakout’. The thesis is that explosive stocks often rest after the first surge and then "再突破再爆" (break out again and explode again). The daily chart supplies the setup and the intraday chart only the entry. Oliver times that entry to the daily break, would "long every possible long", and cuts at once if momentum is missing. A daily breakdown is the mirror case: Day 1 closes near the low, Day 2 stays near it, and Day 3 breaks down. He named it his "new playbook area" in May 2025 after repeatedly missing these moves; most of the evidence is retrospective and dominated by misses.

- **[Second day play (SET-SECOND-DAY-PLAY)](Setups/SET-SECOND-DAY-PLAY.md)** — The second day play trades a stock in the session after a big Day-1 event: a news gap, very heavy volume, a daily breakout or breakdown, or a daily turn. The direction follows whatever Day 1 set up. Oliver uses Day 1's levels (high, low, close, support) as the map for Day 2: - A Day 1 that closes near its low after bad news is shorted on the Day-2 break of the Day-1 low. - A Day 1 that closes strong near its high is bought on the Day-2 break of the premarket or Day-1 high, or on consolidation above it. - After a Day-1 turn in an over-extended runner, he says Day 2 is where he usually makes his money.

### Continuation pullback

- **[Pullback long / dip buy (SET-PULLBACK-LONG)](Setups/SET-PULLBACK-LONG.md)** — The pullback long buys a fast pullback into a clear support area in a stock that is already trending up. The entry comes where the pullback holds, or where it briefly breaks the support and then reclaims it (a false breakdown), and the trade is expected to bounce at once. The thesis is that in a bullish trend buyers outnumber sellers. Shorts who sold into the rise are sitting on a quick profit they have not yet taken, so a false breakdown makes them cover just as buyers step in, and the bounce is fast. On 2025-01-16 Oliver set this down as the "low float pullback trade": four steps and a hard warning never to take it in a back-side (weak) stock. He uses the same idea under the names "first pullback", "dip long", "dip buy" and "farmer skill". In July 2025 he called dip buys into a strong stock's support ‘a variation of the capitulation trade’; [CON-260](Setups/SET-PULLBACK-LONG.md#con-260--dip-buy-pullback-in-an-uptrend-or-a-capitulation-variation-re-test-of-taxonomy-con-003) tests that overlap.

- **[Support long / false-breakdown long (SET-SUPPORT-LONG)](Setups/SET-SUPPORT-LONG.md)** — The support long is taken at a known support that holds. The forms seen are a strong price rejection at the level, a reclaim after a false (failed) breakdown, an opening drive down that fails into support, and a gap down into daily support. Oliver's reasoning is that both sides watch the level. When a stock "should go down, but not going down", trapped shorts cover and buyers step in. His bias follows the level: hold above it and he is in a long mindset; break it on volume and he switches to short. What price does after a failed breakdown matters more to him than the failure itself. The name appears on many dates from October 2024 to October 2025, almost all in reviews, and only three trades have a documented result.

### Opening

- **[Opening drive (SET-OPENING-DRIVE)](Setups/SET-OPENING-DRIVE.md)** — The opening drive is the first strong directional move after the 09:30 ET open. Oliver trades with it when the daily chart and the premarket agree: a gap through a daily level in the direction of the daily trend, then a premarket that trends steadily in a small range near its extreme. The entry is the break of a premarket level (premarket support or low, a premarket higher low, a premarket high or flat top) at the open or within the first few bars. The thesis is momentum: holders trapped by a fresh gap, and a level the whole market can see. The same words also name the opening move as information about the day ("normally opening drive can tell the truth") and the leg that later pullback, range and failed-drive trades refer to.

- **[Failed opening drive (SET-OPENING-DRIVE-FAILED)](Setups/SET-OPENING-DRIVE-FAILED.md)** — The failed opening drive fades an opening drive that stalls at a level. A drive up into premarket resistance or the prior daily bar high that fails is shorted on the turn. A drive down into support that fails is bought on the turn, usually on the break of the prior 1- or 2-minute bar high. Oliver plans it mainly as plan 1 of the daily-capitulation playbook he credits to Lance ("daily capi 2 ways to plan 1 opening drive go up and failed short"). In 2025 he applies it mostly on the long side after a downside over-extension ("everytime , daily over extended, and opening drive capitulation , that failed should be really good opp"). A smaller group fades a gap stock's opening counter-move into premarket resistance (HIMS, ZONE). All 18 Oliver evidence items are review posts.

- **[Opening range breakout / breakdown (SET-OPENING-RANGE-BREAK)](Setups/SET-OPENING-RANGE-BREAK.md)** — The opening-range break trades the break of the range a stock builds in its first minutes. That range is sometimes merged with the premarket range and once stretched to 30 minutes. The short side sells the break of the opening-range low in a weak or daily-capitulated stock (SNOW, TGT, BEKE, FUBO, OGN, NFE, BURU). The long side buys the break of the opening-range high in a strong stock (SMR, TSLA, PONY, UNCY, BURU on Day 2). Oliver himself folds the short side into "just short every intraday support breakdown", and once calls a planned opening-range break "more like bouncy ball". The opening range is also information: a range that will not fall when it should ("this opening range tell me fubo so strong!!!") reverses his bias.

- **[Trapped gap (SET-TRAPPED-GAP)](Setups/SET-TRAPPED-GAP.md)** — A strong day on heavy volume brings in new buyers. The next day the stock opens just under the price where those buyers probably have their stops. He shorts at the open, because the stop orders then reach the market together and press the price down. He showed this on two stocks in one week: TME (17 March 2026) and DVLT (19 March 2026). Both were wins in his own words, and both were explained after the session. The idea of trapped holders is older: five gaps between June and December 2025 carry it, but without a marked stop price.

### Range

- **[Range scalp (SET-RANGE-SCALP)](Setups/SET-RANGE-SCALP.md)** — The range scalp buys the bottom and sells or shorts the top of an intraday range that forms after a big move. It is repeated in small size and has no trend thesis. Oliver documents it on six dates (2024-10-23 to 2025-07-11) and grades it low: - "nothing special or A+" (BBY); - a "C setup" that is "not any meaningful" (PDD); - "無乜值得討論" (nothing much worth discussing, OPEN).

## Field coverage

Which of the 27 fields each entry documents (✓) or marks UNKNOWN (U). Gaps show where the archive is silent, which matters for the learning material and for the AI assistant's abstention rules.

| Setup | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `SET-CAPITULATION` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-CAPITULATION-SHORT` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-CAPITULATION-LONG` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-DAILY-OVEREXTENDED-TURN` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-ANTI` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-BOUNCE-SHORT` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-REVERSAL-PATTERN` | ✓ | ✓ | ✓ | U | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | U | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-BOUNCY-BALL` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-BOUNCY-BALL-SHORT` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-BOUNCY-BALL-LONG` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | U | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | U | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-BREAKDOWN-SHORT` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-DAY-LOW-BREAKDOWN` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | U | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-BREAKOUT-LONG` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-RANGE-AT-TOP-BREAKOUT` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-MULTIDAY-BREAKOUT` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-PULLBACK-LONG` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-SUPPORT-LONG` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-OPENING-DRIVE` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-OPENING-DRIVE-FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | U | U | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-OPENING-RANGE-BREAK` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | U | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-SECOND-DAY-PLAY` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-RANGE-SCALP` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | U | U | ✓ | ✓ | U | U | ✓ | ✓ | ✓ | U | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SET-TRAPPED-GAP` | ✓ | ✓ | ✓ | U | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | U | U | ✓ | U | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

Field numbers: 1 Setup name; 2 Alternative terminology; 3 Underlying trading thesis; 4 Suitable market environment; 5 Stock selection requirements; 6 Higher-timeframe context; 7 Intraday structure; 8 Visual recognition characteristics; 9 Mandatory conditions; 10 Optional confirmation; 11 Entry triggers; 12 Entry timing; 13 Invalidation conditions; 14 Stop placement; 15 Risk considerations; 16 Profit-taking logic; 17 Trade management; 18 Disqualifying conditions; 19 Common execution mistakes; 20 Successful historical examples; 21 Failed historical examples; 22 Similar-looking counterexamples; 23 Missed opportunities; 24 Exceptions and discretionary variations; 25 Evolution over time; 26 Supporting evidence references; 27 Confidence and limitations.

## Contradictions recorded in the entries

| ID | Entry | Title |
|---|---|---|
| CON-200 | [SET-CAPITULATION](Setups/SET-CAPITULATION.md) | Over-extended versus capitulation (tests taxonomy CON-002) |
| CON-201 | [SET-CAPITULATION](Setups/SET-CAPITULATION.md) | How often capitulations occur |
| CON-202 | [SET-CAPITULATION](Setups/SET-CAPITULATION.md) | Volume x2: strict requirement or relative judgement |
| CON-203 | [SET-CAPITULATION](Setups/SET-CAPITULATION.md) | Volume x2 as the entry signal versus ‘the real capitulation volume comes later’ |
| CON-204 | [SET-CAPITULATION](Setups/SET-CAPITULATION.md) | "No news" as a must versus a winning capitulation long on a news gap |
| CON-205 | [SET-CAPITULATION](Setups/SET-CAPITULATION.md) | Quick EMA/VWAP targets versus holding for more |
| CON-206 | [SET-CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md) | Short the top versus wait for the turn (tests taxonomy CON-004) |
| CON-207 | [SET-CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md) | Capitulation short label on a fast bounce into resistance |
| CON-208 | [SET-CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md) | Buy the exact bottom versus wait for the right side of the V |
| CON-212 | [SET-DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md) | Day-1 attack on CRML versus the stated Day-2 preference three weeks earlier |
| CON-213 | [SET-DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md) | ‘The first break of the prior bar low is the day so bearish’ versus first-break days that did not fall |
| CON-214 | [SET-DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md) | ‘Easiest setup now’ versus ‘I don't really know how to handle them’ |
| CON-215 | [SET-ANTI](Setups/SET-ANTI.md) | "Anti" as a setup name versus "Anti" as a title on losing trades |
| CON-216 | [SET-ANTI](Setups/SET-ANTI.md) | ‘Spot 1 is ideal’ versus his own entries at spots 2-3 and on the breakdown |
| CON-217 | [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md) | ‘I rarely play lower-high shorts’ versus a run of documented ones |
| CON-218 | [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md) | The two keys (big up-move, then a crash) versus earlier resistance shorts without them |
| CON-219 | [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md) | ‘Bounce short in the days after the turn’ versus ‘don't short Day 3’ (same session) |
| CON-220 | [SET-REVERSAL-PATTERN](Setups/SET-REVERSAL-PATTERN.md) | UAMY 2025-10-21: ‘don't rush in without capitulation’ versus a 123 low long on the same stock |
| CON-221 | [SET-REVERSAL-PATTERN](Setups/SET-REVERSAL-PATTERN.md) | ROKU 2024-10-31: double top called best versus "short every breakdown" in practice |
| CON-224 | [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md) | A failed bouncy ball: ‘not necessarily a long’ versus a long taken because bouncy balls were failing |
| CON-225 | [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md) | "Bouncy ball" at a low on a long versus ‘not bouncy ball, price rejection’ |
| CON-226 | [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md) | Hold rules versus repeated quick exits |
| CON-227 | [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md) | A "fresh day" play versus day-2 bouncy balls |
| CON-228 | [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md) | Extracted trade directions that conflict with the original text or chart |
| CON-229 | [SET-BOUNCY-BALL-SHORT](Setups/SET-BOUNCY-BALL-SHORT.md) | A gap down qualifies the short versus ‘can't blindly short gap down bouncy ball stock’ |
| CON-230 | [SET-BOUNCY-BALL-SHORT](Setups/SET-BOUNCY-BALL-SHORT.md) | Wait for the base versus chase the break |
| CON-231 | [SET-BOUNCY-BALL-SHORT](Setups/SET-BOUNCY-BALL-SHORT.md) | Entry on the break versus inside the base |
| CON-236 | [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md) | "Short every possible break" versus waiting for a base after a stretched drop |
| CON-237 | [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md) | ‘Short breakdown higher win rate’ versus a record of failed breakdowns |
| CON-238 | [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md) | Stop on the bar high versus holding until the level is reclaimed |
| CON-239 | [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md) | Short the confirmed break versus short before the break |
| CON-240 | [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md) | Volume at the break: confirmation or warning |
| CON-241 | [SET-DAY-LOW-BREAKDOWN](Setups/SET-DAY-LOW-BREAKDOWN.md) | Repeated day-low breaks: continuation or bottom? |
| CON-248 | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md) | SMB consolidation breakout "not in my playbook" vs adopted the same day |
| CON-249 | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md) | No breakout long on gap-up daily runners vs QBTS 2024-12-10 |
| CON-250 | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md) | "Hold it" with the bar low vs selling into the first spike |
| CON-251 | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md) | Chase long accepted vs rejected |
| CON-252 | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md) | Volume on the break: required vs a booster of expected value |
| CON-253 | [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md) | Low-float plays: Lance's ‘breakout, not pullback’ vs Oliver's ‘breakout or dip’; ‘rarely play’ vs main earner |
| CON-254 | [SET-RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md) | The preferred late form vs his early finish |
| CON-255 | [SET-RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md) | How shallow the base must be |
| CON-256 | [SET-RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md) | A low float sideways at the top "勝算好高" vs DRUG's $5 break "not easy" |
| CON-263 | [SET-MULTIDAY-BREAKOUT](Setups/SET-MULTIDAY-BREAKOUT.md) | Day-trade exits versus holding the multi-day breakout as a swing |
| CON-260 | [SET-PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md) | "Dip buy": pullback in an uptrend, or a capitulation variation (re-test of taxonomy CON-003) |
| CON-261 | [SET-PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md) | Up-trend requirement versus the LAES dip long under a faded daily |
| CON-262 | [SET-PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md) | "Fast pullback" versus "weak pullback" |
| CON-272 | [SET-OPENING-DRIVE](Setups/SET-OPENING-DRIVE.md) | Opening-drive leg: a taught classic vs ‘normally I will miss this opening drive leg’ |
| CON-273 | [SET-OPENING-DRIVE](Setups/SET-OPENING-DRIVE.md) | Crash gap-downs: the drive is ‘hard to guess’ vs the Tier 1 gap makes it "more likely" |
| CON-274 | [SET-OPENING-DRIVE-FAILED](Setups/SET-OPENING-DRIVE-FAILED.md) | The drive into premarket resistance: "Easy Play" short (HIMS) vs ‘should long’ (ZONE) |
| CON-275 | [SET-OPENING-DRIVE-FAILED](Setups/SET-OPENING-DRIVE-FAILED.md) | Which daily-capitulation plan is ‘the best case lance really like’? |
| CON-276 | [SET-OPENING-RANGE-BREAK](Setups/SET-OPENING-RANGE-BREAK.md) | Opening-range breakdown: a named A+ setup vs ‘actually just short every intraday support breakdown’ |
| CON-277 | [SET-RANGE-SCALP](Setups/SET-RANGE-SCALP.md) | Range scalps: a low-grade fallback vs a deliberate source of income |

## Related documents

- [Setup_Taxonomy.md](Setup_Taxonomy.md) and [setup_taxonomy.json](setup_taxonomy.json): names, aliases, label patterns, modifiers.
- [Market_Context.md](Market_Context.md), [Stock_Selection.md](Stock_Selection.md), [Risk_Management.md](Risk_Management.md), [Psychology.md](Psychology.md), [No_Trade_Conditions.md](No_Trade_Conditions.md).
