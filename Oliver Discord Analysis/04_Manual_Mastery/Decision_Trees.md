---
title: Decision Trees
type: guide
status: draft
version: 0.1
phase: 8
generated_by: education-designer
holdout_status: includes_holdout
tags: [oliver-research, mastery]
---
# Decision Trees

Seven trees. They show which way he **leans**. They are not commands, and they do not say a trade will work.

## How to read them

- The tree shape and the order of questions are teaching design, except in tree (c), which follows a documented guide.
- **Sure** rates how well the branch is supported, not how likely a trade is to win. **high**: stated or shown often. **medium**: real support with limits. **low**: thin or unsettled. **new**: from December 2025 on; check its confidence in [Later evidence](../02_Methodology/Later_Evidence.md).
- Every tree has a ‘not enough information’ end. Using it is a valid answer.
- Several branches were shaped with material from the same months as the [blind replays](Replay_Exercises/README.md). Treat a replay score after study as practice, not as a test.

| Tree | Question |
|---|---|
| [a](#a-from-open-chart-to-candidate-setups) | Which setups could this chart be? |
| [b](#b-trade-wait-or-pass) | Trade, wait or pass? |
| [c](#c-which-side-at-a-support-after-a-fall) | Which side at a support after a fall? |
| [d](#d-news-and-gaps) | What do the news and the gap change? |
| [e](#e-trigger-stop-and-size) | Trigger, stop and size? |
| [f](#f-hold-trim-add-or-leave) | Hold, trim, add or leave? |
| [g](#g-stop-trading-for-the-day) | Stop for the day? |

## a. From open chart to candidate setups

A chart can fit more than one setup. List the candidates, then let structure and trigger choose.

```mermaid
flowchart TD
  A0["Can you borrow it and get filled?"]
  A0 -->|"no"| X0["Study only. KR-0022. high"]
  A0 -->|"yes"| A1["Daily chart and level visible?"]
  A1 -->|"no"| NI["Not enough information: look for daily chart and level. KR-0024, KR-0036"]
  A1 -->|"yes, but price is between levels"| X1["No candidate yet. KR-0036. medium"]
  A1 -->|"yes"| A2["What stands out?"]
  A2 -->|"vertical daily run"| B1["Daily bar has turned?"]
  A2 -->|"big event on day 1"| B2["SET-SECOND-DAY-PLAY. medium / SET-MULTIDAY-BREAKOUT. medium"]
  A2 -->|"gap or first minutes"| B3["SET-OPENING-DRIVE / SET-OPENING-DRIVE-FAILED / SET-OPENING-RANGE-BREAK. medium"]
  A2 -->|"fast accelerating move"| B4["SET-CAPITULATION. high"]
  A2 -->|"small bars at a level"| B5["Where is the base?"]
  A2 -->|"price meets a level"| B6["Which way is it going?"]
  A2 -->|"range after a big move"| R1["SET-RANGE-SCALP. low"]
  B1 -->|"yes"| C1["SET-DAILY-OVEREXTENDED-TURN. high / SET-BOUNCE-SHORT. medium / SET-ANTI. medium"]
  B1 -->|"not yet"| C2["Wait for the turn. KR-0026. high"]
  B4 -->|"upward climax"| C3["SET-CAPITULATION-SHORT. medium"]
  B4 -->|"downward climax"| C4["SET-CAPITULATION-LONG. high"]
  B5 -->|"just above support"| C5["SET-BOUNCY-BALL-SHORT. medium / SET-BOUNCY-BALL. medium"]
  B5 -->|"just under the high"| C6["SET-RANGE-AT-TOP-BREAKOUT. high / SET-BOUNCY-BALL-LONG. medium"]
  B6 -->|"breaking resistance"| C7["SET-BREAKOUT-LONG. high"]
  B6 -->|"breaking support"| C8["SET-BREAKDOWN-SHORT. high / SET-DAY-LOW-BREAKDOWN. medium"]
  B6 -->|"dip into support, uptrend"| C9["SET-PULLBACK-LONG. high"]
  B6 -->|"support holds, fails to break"| C10["SET-SUPPORT-LONG. medium"]
  B6 -->|"fails twice at one level"| C11["SET-REVERSAL-PATTERN. low"]
```

**Text version**

| What stands out | Candidates | Sure |
|---|---|---|
| Cannot borrow or fill | None. Study only (KR-0022) | high |
| Price between levels | None yet (KR-0036) | medium |
| Vertical daily run, turned | [Daily over-extended turn](../02_Methodology/Setups/SET-DAILY-OVEREXTENDED-TURN.md) (high), [Bounce short](../02_Methodology/Setups/SET-BOUNCE-SHORT.md), [ANTI](../02_Methodology/Setups/SET-ANTI.md) (medium) | mixed |
| Vertical daily run, not turned | Wait (KR-0026) | high |
| Big event yesterday | [Second day play](../02_Methodology/Setups/SET-SECOND-DAY-PLAY.md), [Multi-day breakout or breakdown](../02_Methodology/Setups/SET-MULTIDAY-BREAKOUT.md) | medium |
| Gap or first minutes | [Opening drive](../02_Methodology/Setups/SET-OPENING-DRIVE.md), [Failed opening drive](../02_Methodology/Setups/SET-OPENING-DRIVE-FAILED.md), [Opening range break](../02_Methodology/Setups/SET-OPENING-RANGE-BREAK.md) | medium |
| Small gap down just after a heavy-volume breakout day | [Trapped gap](../02_Methodology/Setups/SET-TRAPPED-GAP.md) | low, **new** |
| Accelerating move | [Capitulation](../02_Methodology/Setups/SET-CAPITULATION.md), then [short](../02_Methodology/Setups/SET-CAPITULATION-SHORT.md) or [long](../02_Methodology/Setups/SET-CAPITULATION-LONG.md) | medium to high |
| Small bars above support | [Bouncy ball](../02_Methodology/Setups/SET-BOUNCY-BALL.md), [short form](../02_Methodology/Setups/SET-BOUNCY-BALL-SHORT.md) | medium |
| Small bars under the high | [Range-at-top breakout](../02_Methodology/Setups/SET-RANGE-AT-TOP-BREAKOUT.md), [Bouncy ball long](../02_Methodology/Setups/SET-BOUNCY-BALL-LONG.md) | medium to high |
| Break of a level | [Breakout long](../02_Methodology/Setups/SET-BREAKOUT-LONG.md), [Breakdown short](../02_Methodology/Setups/SET-BREAKDOWN-SHORT.md), [Day low breakdown](../02_Methodology/Setups/SET-DAY-LOW-BREAKDOWN.md) | medium to high |
| Dip or hold at support | [Pullback long](../02_Methodology/Setups/SET-PULLBACK-LONG.md), [Support long](../02_Methodology/Setups/SET-SUPPORT-LONG.md) | medium to high |
| Repeated failure at one level | [Reversal pattern](../02_Methodology/Setups/SET-REVERSAL-PATTERN.md) | low |
| Range after a big move | [Range scalp](../02_Methodology/Setups/SET-RANGE-SCALP.md), low grade | low |
| Daily chart or level not visible | **Not enough information:** look for them (KR-0024, KR-0036) | |

Newer ideas that also give candidates: trapped shorts, after a collapse that holds or once the day-2 high breaks (KR-1321), an early entry over a shared pullback high before the day-1 high (KR-1340), a habit of one stock (KR-1331), a measured move to an area where the fall may end (KR-1325). All **new**.

## b. Trade, wait or pass

```mermaid
flowchart TD
  G1["Fit to trade and day limit unused?"]
  G1 -->|"no"| S1["Stop. KR-0010, KR-0012. high"]
  G1 -->|"yes"| G2["Borrow and fill possible?"]
  G2 -->|"no"| P1["Pass. KR-0022. high"]
  G2 -->|"yes"| G3["Chart, news and level checked?"]
  G3 -->|"no"| NI["Not enough information: look for daily chart, news, level. KR-0028, KR-0036"]
  G3 -->|"yes"| G4["Daily permits this side?"]
  G4 -->|"no"| P2["Pass this setup. KR-0024. medium"]
  G4 -->|"yes"| G5["News caps it, chase, or chop?"]
  G5 -->|"yes"| W1["Wait for next structure or pass. KR-0048, KR-0705. medium"]
  G5 -->|"no"| G6["Setup structure formed?"]
  G6 -->|"not yet"| W2["Wait and set an alert. KR-0046, KR-0006. high"]
  G6 -->|"yes"| G7["Trigger printed?"]
  G7 -->|"no"| W3["Wait. KR-0055. high. Early only by KR-0056"]
  G7 -->|"yes"| G8["Loss at the proper stop acceptable?"]
  G8 -->|"no"| P3["Smaller, quicker, or pass. KR-0059. medium"]
  G8 -->|"yes"| T1["Trade. Dials set the size. KR-0002. medium"]
```

**Text version**

1. Unfit or limit used: stop (KR-0010, KR-0012). high.
2. No borrow or no fill: pass (KR-0022). high.
3. Daily chart, news or level unknown: **not enough information**, look for them (KR-0028, KR-0036).
4. Daily forbids the side: pass that setup (KR-0024). medium. A very strong open drive can override it (KR-0040).
5. News caps the move, move already run, or chop: wait or pass (KR-0048, KR-0705, [No-trade conditions](../02_Methodology/No_Trade_Conditions.md)). medium.
6. Structure not formed: wait with an alert (KR-0046). high.
7. No trigger: wait (KR-0055). high. Early entry is a documented variant (KR-0056). medium.
8. Stop too expensive: smaller, quicker or pass (KR-0059). medium.
9. Otherwise trade. Grade, liquidity, volume, tape and index set the size (KR-0002, KR-0060, KR-0061).

## c. Which side at a support after a fall

From [Support after a fall](../02_Methodology/Support_After_a_Fall.md). Its counts show which side he took or marked, not whether it worked.

```mermaid
flowchart TD
  M["Gap of about 30 percent or more, first day?"]
  M -->|"yes"| M1["Let the open decide: no drive down, buy. Weak shelf breaks, short. KR-1308. high"]
  M -->|"no"| Q1["Daily or prior day level known?"]
  Q1 -->|"no, only intraday low"| NI["Not enough information: look for daily level, news, first bounce, volume. KR-1311"]
  Q1 -->|"level lost, next one lower, no leg yet"| E1["Short the opening break. KR-1300, KR-1307. high"]
  Q1 -->|"level still holds"| Q2["How did price arrive?"]
  Q2 -->|"one fast leg"| E2["No new short. Lean buy, watch the bounce. KR-1301, KR-1302. high lean"]
  Q2 -->|"slow slide"| E3["No bounce assumed. Wait. KR-1301. low"]
  E2 --> Q3["First reaction?"]
  E3 --> Q3
  Q3 -->|"hard bounce, failed break, higher low"| E4["Buy the turn. KR-1303, KR-1304. high"]
  Q3 -->|"small bars, no real bounce"| E5["Short the break down. KR-1303. medium"]
  Q3 -->|"bounce fails, back at low"| E6["Short the new low. KR-1303. medium"]
  Q3 -->|"climax bar, about double size and volume"| E7["No more shorts. Buy the turn. KR-1305. high against shorting"]
  Q3 -->|"still falling, nothing yet"| E8["Wait. KR-1311. high"]
```

**Text version**, in the guide's order. The gap question is moved to the top here (teaching design).

| Step | Question | Answer | Lean | Sure | Rule |
|---|---|---|---|---|---|
| Place | Where is price against higher levels? | Level lost, next one clearly lower, no leg run | Short the opening break; next level is the target | high for side | KR-1300, KR-1306, KR-1307 |
| Place | | At a level that holds | No blind short | low on its own | KR-1300 |
| Arrival | How did it get there? | One fast leg | Lean buy; no new short; watch the reaction | high for lean, medium for the moment | KR-1301, KR-1302 |
| Arrival | | Slow slide, or there before any leg | Assume no bounce; wait | low | KR-1301 |
| Reaction | First bounce? | Hard bounce, failed break, higher low, prior bar high broken | Buy | high, but often it is his trigger | KR-1303, KR-1304 |
| Reaction | | Small bars at the low, shrinking volume | Short the break down; if it breaks up, drop the short idea | medium | KR-1303 |
| Reaction | | Bounce fails, back at the low | Short the new low | medium | KR-1303 |
| Volume | Climax? | Last bar about double | No more shorts; buy the turn | high against shorting | KR-1305 |
| Overrule | News, index, no borrow, stock habit? | Any of these | Follow it or stand aside | low to medium | KR-1310 |
| Still unclear | Conditions point both ways | Write both paths, or do not trade | high that he does this | KR-1311 |
| Missing | Only an intraday level, news unread, no daily chart | **Not enough information:** look for them | | KR-1311 |

Open points, so hold these branches loosely:

- A fast drive into a held daily support: buy the turn, or wait and short the base? (CON-420)
- Is a volume climax required at a daily level? (CON-421)
- Small bars at the low: short the break down, or buy the break up? (CON-422)

A later day back at the level without a bounce is weaker (KR-1309, medium). ‘Fast’ has no number.

## d. News and gaps

```mermaid
flowchart TD
  N0["News read and gap located on the daily?"]
  N0 -->|"no"| NI["Not enough information: look for the news and the daily level. KR-0028"]
  N0 -->|"yes"| N1["What is it?"]
  N1 -->|"offering"| N2["Does the headline name a price?"]
  N1 -->|"deal news that caps the move"| X1["Pass. KR-0710. medium"]
  N1 -->|"huge gap down"| X2["Plan the long side too. Let the open decide. KR-0029, KR-1308. medium"]
  N1 -->|"bad news, daily support breaks"| X3["SET-BREAKDOWN-SHORT / SET-OPENING-DRIVE. KR-0028. high"]
  N1 -->|"gap stops at daily support"| X4["No blind short. SET-SUPPORT-LONG. KR-1300. high"]
  N1 -->|"good news, good daily, huge volume"| X5["SET-BREAKOUT-LONG. KR-0028. high"]
  N1 -->|"no news, fast flush or spike"| X6["SET-CAPITULATION, easier case. KR-0028, KR-1326. medium"]
  N1 -->|"news and a flush"| X7["Harder case: wait for the volume bar. KR-1326. new"]
  N1 -->|"gap under breakout buyers' stops"| X8["Short bias at the open. KR-1320. new"]
  N2 -->|"yes"| X9["Offering price is a target and turning area. KR-0404, KR-1322, KR-1323. medium"]
  N2 -->|"no"| X10["No level from it. Weigh size against value and float. KR-1322. new"]
```

**Text version**

| Case | Lean | Sure | Source |
|---|---|---|---|
| Offering, headline names a price | The price is a target and turning area; do not chase past it | medium | KR-0404, KR-1322, KR-1323 |
| Offering, no price in the headline | No level from it; weigh the offer against market value and float. The words ‘at the market’ do not decide this: one such headline still named a price | new | KR-0216, KR-1322 |
| Deal news that caps the move | Pass | medium | KR-0710 |
| Gap down of about 30% or more | Plan the long too; the open decides; read news before any short | medium | KR-0029, KR-1308 |
| Bad news and daily support breaks | [Breakdown short](../02_Methodology/Setups/SET-BREAKDOWN-SHORT.md) or [Opening drive](../02_Methodology/Setups/SET-OPENING-DRIVE.md) | high | KR-0028 |
| Gap stops at daily support | No blind short; see [Support long](../02_Methodology/Setups/SET-SUPPORT-LONG.md) | high | KR-1300 |
| Good news, good daily, huge volume | [Breakout long](../02_Methodology/Setups/SET-BREAKOUT-LONG.md) | high | KR-0028 |
| No news, fast flush or spike | [Capitulation](../02_Methodology/Setups/SET-CAPITULATION.md), the easier case | medium | KR-0028, KR-1326 |
| News and a flush | Harder: wait for the volume bar | new | KR-1326 |
| Gap to or under trapped buyers' stops | Short bias | new | KR-1320 |
| News unread or daily unseen | **Not enough information:** look for them | | KR-0028 |

A further headline can end a long slide, and a same-direction gap on a stretched stock can mean exhaustion (KR-0215, KR-0026). Which news gaps suit a capitulation or an opening drive is still open (KR-0028).

## e. Trigger, stop and size

```mermaid
flowchart TD
  T0["Setup, level and trigger named?"]
  T0 -->|"no"| NI["Not enough information: look for the level and the setup trigger. KR-0036, KR-0301"]
  T0 -->|"yes"| T1["Trigger printed?"]
  T1 -->|"no"| T2["One early entry condition holds?"]
  T2 -->|"no"| W1["Wait with an alert. KR-0055. high"]
  T2 -->|"yes"| V1["Early variant, note it. KR-0056. medium"]
  T1 -->|"yes"| S0["Which kind of setup?"]
  V1 --> S0
  S0 -->|"most setups"| S1["Stop at trigger bar or one tick past level. KR-0057. high"]
  S0 -->|"strong news, capitulation, daily or swing"| S2["Day low or high stop, smaller size. KR-0057, KR-0059. high"]
  S1 --> Z0["Loss at that stop acceptable at this size?"]
  S2 --> Z0
  Z0 -->|"no"| Z1["Smaller, quick profit, or pass. KR-0059. medium"]
  Z0 -->|"yes"| Z2["Size by grade and EV, inside liquidity. KR-0060, KR-0023. high"]
  Z2 -->|"unfamiliar or unconfirmed"| Z3["Test size. KR-0060. high"]
  Z2 -->|"volume, tape and index agree"| Z4["Size may step up. KR-0061. high"]
```

**Text version**

1. Level or trigger unclear: **not enough information**, look for them on the setup page (KR-0036, KR-0301).
2. Trigger not printed: wait (KR-0055, high). Early only with a tight base and near stop, a held order, the index already moving, or the last seconds before a break (KR-0056, medium).
3. Stop: the trigger structure for most setups; the day low or high for strong-news, capitulation and daily setups, with smaller size (KR-0057, high). Let the width follow the reward still open (KR-1327, new). No rule picks 1-minute or 2-minute bars (KR-0058).
4. Cannot afford the proper stop: smaller, quick profit or pass (KR-0059, medium).
5. Size: grade and expected value inside what the liquidity carries (KR-0060, KR-0023, high). Test size when unfamiliar or unconfirmed. Volume, tape and index resize (KR-0061).

Capitulation entries can be staged: starter, volume bar, adds (KR-1326, new).

## f. Hold, trim, add or leave

```mermaid
flowchart TD
  H0["Stop, target and reason written?"]
  H0 -->|"no"| NI["Not enough information: look for the level that proves you wrong, and the target. KR-0038, KR-0057"]
  H0 -->|"yes"| H1["Stop broken or reason gone?"]
  H1 -->|"yes"| E1["Exit at once. KR-0071. high"]
  H1 -->|"no"| H2["Moving your way?"]
  H2 -->|"no, and it should have"| E2["Cut or reduce. KR-0071, KR-1329. medium"]
  H2 -->|"yes"| H3["What now?"]
  H3 -->|"sudden spike or flush"| E3["Bank at least part. KR-0072. high"]
  H3 -->|"first target"| E4["Part off, rest trails the bar. KR-0072. high"]
  H3 -->|"volume holds, bars hold, room left"| E5["Lean to hold. KR-0073. low, unresolved"]
  H3 -->|"new trigger your way"| E6["May add. KR-0063. high"]
  H3 -->|"level answers hard against you"| E7["Out. A flip needs this answer, not only a failed signal. KR-0075. high"]
  H3 -->|"halt near or news"| E8["Plan the reopen or leave. KR-0076, KR-1324. medium"]
```

**Text version**

| Situation | Lean | Sure | Source |
|---|---|---|---|
| No stop, target or reason written | **Not enough information:** look for the levels | | KR-0038, KR-0057 |
| Stop broken or reason gone | Exit at once | high | KR-0071 |
| Should have moved and has not | Cut or reduce | medium | KR-0071, KR-1329 |
| Sudden spike or flush | Bank at least part | high as his habit | KR-0072 |
| First target | Part off, rest on the prior bar or next level | high as his habit | KR-0072 |
| Volume and bars hold, room left | Lean to hold | low: he teaches it and often does not do it | KR-0073, KR-0406 |
| Fresh trigger your way | May add | high | KR-0063 |
| A level holds hard against you | Leave. A flip needs this answer from the level; a failed signal alone is not enough | high | KR-0075 |
| Halt or news | Plan the reopen or leave | medium | KR-0076, KR-1324 |

After an exit, a new entry needs a new trigger (KR-0074). Do not trim on every small leg (KR-0502).

## g. Stop trading for the day

```mermaid
flowchart TD
  D0["Day limit written before the open?"]
  D0 -->|"no"| NI["Not enough information: look for your loss limit, write one first. KR-0010"]
  D0 -->|"yes"| D1["Limit reached?"]
  D1 -->|"yes"| X1["Stop. KR-0010. high"]
  D1 -->|"no"| D2["Large give-back from the peak?"]
  D2 -->|"yes"| X2["Stop. KR-0012. medium"]
  D2 -->|"no"| D3["Too tired or out of control?"]
  D3 -->|"yes"| X3["Rest. KR-0011, KR-0817. medium"]
  D3 -->|"no"| D4["Platform lagging?"]
  D4 -->|"yes"| X4["No large size, no wide spread. KR-0623. medium"]
  D4 -->|"no"| D5["Big early loss?"]
  D5 -->|"yes"| X5["Small easy trades or rest. KR-0011, KR-0622. medium"]
  D5 -->|"no"| D6["About 10:30 and nothing in play?"]
  D6 -->|"yes"| X6["Stop or alerts only. KR-0012, KR-0042. low to medium"]
  D6 -->|"no"| X7["Go on, smaller as the day ages. KR-0621. medium"]
```

**Text version**

1. No limit written: **not enough information**, write one first (KR-0010).
2. Limit reached: stop (KR-0010, high). He has broken this himself (CON-042).
3. Large give-back from the peak: stop (KR-0012, medium). No number is given.
4. Very tired or out of control: rest (KR-0011, KR-0817, medium).
5. Platform lagging: no large size, no wide-spread names (KR-0623, medium).
6. Big early loss: small easy trades or rest (KR-0011, KR-0622, medium). Which one applies when a top idea appears is unresolved (CON-062).
7. About 10:30 and nothing: stop or leave alerts on (KR-0012, KR-0042). low to medium: later sessions run longer.
8. Otherwise go on, smaller as the session ages (KR-0621).

## Related pages

[Pre-Market Checklist](PreMarket_Checklist.md) · [Live Trading Checklist](Live_Trading_Checklist.md) · [Post-Market Review](PostMarket_Review.md) · [Master Rulebook](../02_Methodology/Master_Rulebook.md) · [Decision Hierarchy](../02_Methodology/Decision_Hierarchy.md) · [Comparative cases](../03_Visual_Library/Comparative_Cases/README.md)

This is a study aid built from documented decisions. It is not trading advice.
