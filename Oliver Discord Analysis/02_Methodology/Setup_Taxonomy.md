---
title: Setup Taxonomy
type: methodology
status: draft
version: 0.2
phase: 5
task_id: P5-TAX
generated_by: methodology-researcher (content); 07_Scripts/build_taxonomy.py (rendering)
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology, setups, taxonomy]
---
# Setup Taxonomy

## Purpose and scope

This document names the trading setups that recur in Oliver's training-period material (US Eastern trading dates up to 2025-11-30) and maps his raw labels onto them. One setup, the trapped gap, was added after the framework freeze. It is the reference list for the [Setup Encyclopedia](Setup_Encyclopedia.md) and every other methodology document. The machine-readable version is [setup_taxonomy.json](setup_taxonomy.json).

- A **setup** is a repeatable pattern with a thesis and an entry. A **modifier** qualifies a setup: context (daily over-extension, gaps, news), quality grade (A+), volume, day count, level or execution tactic.
- Raw labels were recorded verbatim during extraction. Each canonical entry lists the regular expressions that map labels to it; one label can belong to several setups and modifiers (for example "bouncy ball breakdown short").
- Counts are computed by script from `01_Data`. They cover the training period; the column ‘Later trades’ and the lines ‘Later evidence’ give December 2025 to June 2026. Evidence counts include student statements; `oliver_evidence_count` in the JSON gives Oliver's share. Counts measure how often a name was used, not how good or reliable the setup is.

## Summary

- 23 setups in 6 families and 61 modifiers.
- 990 distinct raw labels (2,895 occurrences): 63.7% of occurrences map to a setup and 98.3% to a setup or modifier; 0 labels used three or more times are unmapped.
- Most used: Capitulation (219), Breakout long (205), Bouncy ball (137), Breakdown short (134), Daily over-extended turn (76), Opening drive (73).
- Confidence: HIGH 11, MEDIUM 9, LOW 3.

## Family tree

- **reversal**
  - `SET-CAPITULATION` Capitulation (intraday exhaustion reversal) (either)
    - `SET-CAPITULATION-SHORT` Capitulation short (upside capitulation, short the top or turn) (short)
    - `SET-CAPITULATION-LONG` Capitulation long (downside capitulation, buy the bottom or turn) (long)
  - `SET-DAILY-OVEREXTENDED-TURN` Daily over-extended turn (daily capitulation playbook) (either)
  - `SET-ANTI` ANTI (first lower high / higher low after a capitulation, 關鍵買賣點) (either)
  - `SET-BOUNCE-SHORT` Bounce short (lower-high short) (short)
  - `SET-REVERSAL-PATTERN` Classic reversal chart pattern (double/triple top or bottom, head and shoulders, 123 low) (either)
- **continuation_break**
  - `SET-BOUNCY-BALL` Bouncy ball (either)
    - `SET-BOUNCY-BALL-SHORT` Bouncy ball short (weak bounce at support, then breakdown) (short)
    - `SET-BOUNCY-BALL-LONG` Bouncy ball long (tight hold near the high, then breakout) (long)
  - `SET-BREAKDOWN-SHORT` Breakdown short (short the break of a support level) (short)
    - `SET-DAY-LOW-BREAKDOWN` Day low breakdown (short)
  - `SET-BREAKOUT-LONG` Breakout long (buy the break of resistance) (long)
    - `SET-RANGE-AT-TOP-BREAKOUT` Range-at-top breakout (consolidation near the high, flat top, VCP) (long)
- **multi_day**
  - `SET-MULTIDAY-BREAKOUT` Multi-day (daily) breakout or breakdown, day-3 play (either)
  - `SET-SECOND-DAY-PLAY` Second day play (day 2) (either)
- **continuation_pullback**
  - `SET-PULLBACK-LONG` Pullback long / dip buy (in an uptrending stock) (long)
  - `SET-SUPPORT-LONG` Support long / false-breakdown long (long)
- **opening**
  - `SET-OPENING-DRIVE` Opening drive (either)
  - `SET-OPENING-DRIVE-FAILED` Failed opening drive (fade the drive once it fails) (either)
  - `SET-OPENING-RANGE-BREAK` Opening range breakout / breakdown (either)
  - `SET-TRAPPED-GAP` Trapped gap (stops triggered at the open) (short)
- **range**
  - `SET-RANGE-SCALP` Range scalp (buy the range low, sell the range high) (either)

## Setups at a glance

| ID | Name | Direction | Main aliases | Evidence | Trades | Charts | Dates | Period | Later trades | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|
| `SET-CAPITULATION` | Capitulation (intraday exhaustion reversal) | either | "capitulation", "capi", "capitulation trade", "capitulate" | 219 | 121 | 204 | 100 | 2019-10-01 to 2025-11-12 | 17 | HIGH |
| `SET-CAPITULATION-SHORT` | Capitulation short (upside capitulation, short the top or turn) | short | "capi short", "capitulation short", "capitulation upside", "top capi short" | 28 | 15 | 39 | 21 | 2024-05-13 to 2025-10-20 | 0 | HIGH |
| `SET-CAPITULATION-LONG` | Capitulation long (downside capitulation, buy the bottom or turn) | long | "capitulation long", "capi long", "capi bounce", "capitulation bounce" | 52 | 40 | 86 | 40 | 2024-11-06 to 2025-10-23 | 2 | HIGH |
| `SET-DAILY-OVEREXTENDED-TURN` | Daily over-extended turn (daily capitulation playbook) | either | "daily over extended", "daily over extended turn", "daily capitulation", "daily capi" | 76 | 53 | 87 | 49 | 2019-11-06 to 2025-11-13 | 2 | HIGH |
| `SET-ANTI` | ANTI (first lower high / higher low after a capitulation, 關鍵買賣點) | either | "Anti", "Anti setup", "Anti trade", "Anti concept" | 15 | 8 | 9 | 5 | 2024-08-26 to 2025-10-07 | 2 | MEDIUM |
| `SET-BOUNCE-SHORT` | Bounce short (lower-high short) | short | "bounce short", "lower high short", "short the bounce", "bounce back to EMA short" | 37 | 21 | 33 | 20 | 2024-08-28 to 2025-10-23 | 3 | MEDIUM |
| `SET-REVERSAL-PATTERN` | Classic reversal chart pattern (double/triple top or bottom, head and shoulders, 123 low) | either | "double top", ‘雙頂 (double top)’, ‘雙底 (double bottom)’, ‘3底 (triple bottom)’ | 12 | 8 | 13 | 8 | 2024-08-19 to 2025-10-21 | 0 | LOW |
| `SET-BOUNCY-BALL` | Bouncy ball | either | "bouncy ball", "bounce ball", "bouncyball", "bouncey ball" | 137 | 72 | 103 | 86 | 2024-09-05 to 2025-11-13 | 19 | HIGH |
| `SET-BOUNCY-BALL-SHORT` | Bouncy ball short (weak bounce at support, then breakdown) | short | "bouncy ball short", "bouncy ball breakdown", "bouncy ball at day low", "bouncy ball breakdown short" | 18 | 13 | 27 | 17 | 2024-09-24 to 2025-09-30 | 3 | HIGH |
| `SET-BOUNCY-BALL-LONG` | Bouncy ball long (tight hold near the high, then breakout) | long | "bouncy ball long", ‘bouncy ball 但是long 版本 (bouncy ball, but the long version)’, "bouncy ball but upside", "bouncy ball at high" | 17 | 12 | 19 | 12 | 2024-09-11 to 2025-09-24 | 2 | MEDIUM |
| `SET-BREAKDOWN-SHORT` | Breakdown short (short the break of a support level) | short | "breakdown short", "breakdown", "short every breakdown", "short every possible break" | 134 | 108 | 189 | 88 | 2024-08-20 to 2025-10-23 | 16 | HIGH |
| `SET-DAY-LOW-BREAKDOWN` | Day low breakdown | short | "day low breakdown", "breakdown day low", ‘short every break of day low’, "short day low breakdown" | 21 | 13 | 20 | 17 | 2024-08-20 to 2025-10-03 | 2 | HIGH |
| `SET-BREAKOUT-LONG` | Breakout long (buy the break of resistance) | long | "breakout long", "breakout", "long breakout", "premarket high breakout" | 205 | 143 | 229 | 99 | 2024-08-20 to 2025-11-13 | 27 | HIGH |
| `SET-RANGE-AT-TOP-BREAKOUT` | Range-at-top breakout (consolidation near the high, flat top, VCP) | long | "small range at top", "range at top", ‘consolidation at high breakout’, "flat top breakout" | 51 | 42 | 62 | 36 | 2024-09-11 to 2025-10-06 | 1 | HIGH |
| `SET-MULTIDAY-BREAKOUT` | Multi-day (daily) breakout or breakdown, day-3 play | either | "multi day breakout", "multiday breakout", "daily breakout", "daily break" | 39 | 24 | 44 | 23 | 2024-09-13 to 2025-10-06 | 3 | MEDIUM |
| `SET-PULLBACK-LONG` | Pullback long / dip buy (in an uptrending stock) | long | "pullback trade", "first pullback", "low float pullback trade", "dip buy" | 35 | 27 | 56 | 22 | 2024-09-06 to 2025-10-17 | 7 | HIGH |
| `SET-SUPPORT-LONG` | Support long / false-breakdown long | long | "support play", "support long", "false breakdown", ‘failed breakdown’ | 26 | 18 | 29 | 23 | 2024-10-28 to 2025-10-22 | 2 | MEDIUM |
| `SET-OPENING-DRIVE` | Opening drive | either | "opening drive", "opening drive up", "opening drive down", "opening drive long" | 73 | 42 | 88 | 53 | 2024-08-29 to 2025-11-10 | 10 | MEDIUM |
| `SET-OPENING-DRIVE-FAILED` | Failed opening drive (fade the drive once it fails) | either | "opening drive failed", "opening drive fail", "opening drive failed long", "opening drive failed short" | 18 | 16 | 24 | 15 | 2024-09-30 to 2025-09-11 | 0 | MEDIUM |
| `SET-OPENING-RANGE-BREAK` | Opening range breakout / breakdown | either | "opening range breakout", "opening range breakdown", ‘opening range low breakdown’, ‘tight opening range breakout’ | 22 | 15 | 27 | 20 | 2024-08-22 to 2025-10-15 | 5 | MEDIUM |
| `SET-SECOND-DAY-PLAY` | Second day play (day 2) | either | "second day play", ‘seond day play (sic)’, "day 2", "day 2 play" | 34 | 19 | 22 | 20 | 2024-08-23 to 2025-10-15 | 4 | MEDIUM |
| `SET-RANGE-SCALP` | Range scalp (buy the range low, sell the range high) | either | "range scalp", "range play", "range low long", "area scalp" | 6 | 5 | 11 | 6 | 2024-10-23 to 2025-07-11 | 0 | LOW |
| `SET-TRAPPED-GAP` | Trapped gap (stops triggered at the open) | short | "gap analysis", ‘stop loss trigger’, ‘case 1 (TME post, distance between open and stops)’, ‘trapped buyers’ | 0 | 0 | 0 | 0 | - to - | 2 | LOW |

## Setup definitions

### SET-CAPITULATION · Capitulation (intraday exhaustion reversal)

- **Direction:** either · **Family:** reversal
- **Working definition:** An intraday exhaustion move: price accelerates in one direction with each bar bigger than the last and volume expanding (Oliver's 'price x2, vol x2'), until the last buyers or sellers are used up. The trade is the reversal after the exhaustion: short after an upside capitulation, long after a downside one. Oliver separates capitulation from mere over-extension: a stretched move made of small bars is 'price acceptance', not capitulation.
- **How to tell it apart:**
  - Bars get bigger and volume roughly doubles near the extreme; small bars = price acceptance (EV-R-20250212-048-a, EV-R-20251022-005-a)
  - A+ grade: 'running higher, more vol, move more' (EV-R-20250123-017-a); 'capitulation not enough' = not an A setup (EV-R-20250123-015-a)
  - Entry on the turn, not into the move: 1-minute bar low break for a short (EV-R-20241114-048-a), failed break of the 2-minute prior bar low for a long (EV-R-20250402-018-a)
  - 'Upside' / 'downside' name the direction of the capitulating move, not the trade (EV-R-20250730-004-a)
  - One of Oliver's two bounce setups in Aug 2024, next to 'Form Higher lower' (EV-R-20240827-006-a)
- **Aliases:** "capitulation", "capi", "capitulation trade", "capitulate", "intraday capitulation", "price capitulation", "vol capitulation"
- **Related setups:** `SET-DAILY-OVEREXTENDED-TURN`, `SET-ANTI`, `SET-BOUNCE-SHORT`, `SET-PULLBACK-LONG`, `SET-OPENING-DRIVE-FAILED`
- **Usage:** 219 evidence records (214 Oliver), 121 trades, 204 chart records, 100 dates (2019-10-01 to 2025-11-12). Typical chart timeframes: 2m, 1D, 1m, D.
- **Key evidence:** EV-R-20240827-006-a, EV-R-20250123-017-a, EV-R-20250123-015-a, EV-R-20250212-048-a, EV-R-20251022-005-a, EV-R-20250730-004-a, EV-S-20241231-001-b, EV-S-20241231-001-c
- **Confidence:** HIGH — Named on many separate dates; the defining conditions are stated directly on 2025-01-22, 2025-02-11 and 2025-10-21 and were checked in the original messages; decision-time accounts exist.
- **Notes:** Parent of the short and long forms. The bare label 'capitulation'/'capi' carries no direction. Oliver's Trade Ideas scans named after it use 5-day falls or rises of at least 10% (EV-S-20241231-001-b/-c). His playbook case list (S-20241214-002, posted 2024-12-14) also cites historical cases back to 2019; first_seen/last_seen cover the archive window only.
- **Later evidence:** 23 evidence records and 17 trades carry a label of this setup (2025-12-15 to 2026-04-23).

### SET-CAPITULATION-SHORT · Capitulation short (upside capitulation, short the top or turn)

- **Direction:** short · **Family:** reversal · **Parent:** `SET-CAPITULATION`
- **Working definition:** Short after an upside capitulation: a stock that has run hard intraday (often also daily over-extended) makes a final burst with bigger bars and heavier volume, and Oliver shorts the top or the first turn, typically on the break of a 1-minute bar low. Shorting a strong stock on the 'front side', before exhaustion shows, is the failure he warns about.
- **How to tell it apart:**
  - Needs visible exhaustion at the top (A+ = runs higher on more volume, bigger move; EV-R-20250123-017-a)
  - Trigger: break of the 1-minute bar low after the capi (EV-R-20241114-048-a, EV-R-20241114-036-a)
  - Differs from ANTI, which waits for the first lower high after the turn (EV-R-20250122-019-a, EV-R-20251008-046-a)
  - Differs from front-side shorting of a strong runner, which lost (EV-R-20241001-014-a); see CON-004
- **Aliases:** "capi short", "capitulation short", "capitulation upside", "top capi short", "short the top", "short the turn", "capi upmove short"
- **Related setups:** `SET-ANTI`, `SET-BOUNCE-SHORT`, `SET-DAILY-OVEREXTENDED-TURN`, `SET-OPENING-DRIVE-FAILED`
- **Usage:** 28 evidence records (28 Oliver), 15 trades, 39 chart records, 21 dates (2024-05-13 to 2025-10-20). Typical chart timeframes: 2m, 1D, 1m, D.
- **Key evidence:** EV-R-20250123-017-a, EV-R-20241114-048-a, EV-R-20241114-036-a, EV-R-20240830-007-a, EV-R-20250123-024-a, EV-R-20251021-016-a, EV-R-20241001-014-a, EV-R-20250122-019-a
- **Confidence:** HIGH — Conditions and trigger stated directly on separate dates (2024-11-13, 2025-01-22, 2025-10-20), checked in the original messages, with trades described from decision time; the timing tension with 'wait for the turn' is logged as CON-004.
- **Notes:** Matched labels include 'short the top' and 'keep shorting the top' (RXRX, ABSI 2025-01-22), which Oliver described as his method that day (EV-R-20250123-024-a) while also saying the capitulation was not enough for an A setup (EV-R-20250123-015-a).
- **Later evidence:** 0 evidence records and 0 trades carry a label of this setup.

### SET-CAPITULATION-LONG · Capitulation long (downside capitulation, buy the bottom or turn)

- **Direction:** long · **Family:** reversal · **Parent:** `SET-CAPITULATION`
- **Working definition:** Long after a downside capitulation: a fast, accelerating sell-off with expanding volume, ideally into daily support, exhausts the sellers. Oliver buys the turn, for example when a break of the 2-minute prior bar low cannot push lower, and targets a reversion to the 10 EMA, 20 EMA or VWAP.
- **How to tell it apart:**
  - Speed of the drop is the attraction (EV-R-20250131-026-a); daily support under the flush adds quality (EV-R-20250108-016-a)
  - Volume about x2 as a signal (EV-R-20250715-016-a)
  - Entry: a failed break of the 2-minute prior bar low, then buy the turn (EV-R-20250402-018-a); targets 10 EMA, 20 EMA, VWAP (EV-R-20250402-014-a)
  - Counter-trend after exhaustion, unlike the with-trend pullback long (EV-R-20250117-014-a); Oliver called the July 2025 dip buys a variation of it (EV-R-20250716-029-a, CON-003)
- **Aliases:** "capitulation long", "capi long", "capi bounce", "capitulation bounce", "capitulation downside", "buy the turn", "bottom long", ‘flush long’, "dip buy"
- **Related setups:** `SET-PULLBACK-LONG`, `SET-SUPPORT-LONG`, `SET-ANTI`, `SET-OPENING-DRIVE-FAILED`
- **Usage:** 52 evidence records (52 Oliver), 40 trades, 86 chart records, 40 dates (2024-11-06 to 2025-10-23). Typical chart timeframes: 2m, 1D, 1m, 15m.
- **Key evidence:** EV-R-20250131-026-a, EV-R-20250108-016-a, EV-R-20250715-016-a, EV-R-20250402-018-a, EV-R-20250402-014-a, EV-R-20250716-029-a, EV-R-20240827-006-a
- **Confidence:** HIGH — Conditions stated on several separate dates (2025-01-07, 2025-01-30, 2025-04-01, 2025-07-14); entry rule checked in the original message (R-20250402-018); many taken trades with decision-time accounts.
- **Notes:** The 'dip buy' label is matched here as well as under SET-PULLBACK-LONG because Oliver said those dip buys are 'capitulation trade 既一種變化' (a variation of the capitulation trade). Generic 'bounce long' labels (KSS, IREN, NVDA) are NOT matched here; they sit under MOD-BOUNCE.
- **Later evidence:** 2 evidence records and 2 trades carry a label of this setup (2026-03-20 to 2026-04-20).

### SET-DAILY-OVEREXTENDED-TURN · Daily over-extended turn (daily capitulation playbook)

- **Direction:** either · **Family:** reversal
- **Working definition:** A multi-day setup in a stock whose daily chart has run vertically (daily over-extended / daily capitulation). Oliver waits for the daily turn, in Lance's terms the first day that breaks the prior daily bar low ('back side', 'attack day'), and then trades intraday with the turn: short a failed opening drive up, or short lower highs and every breakdown of support. The mirror case, an over-extended stock that gaps down and then drives up at the open, is traded long.
- **How to tell it apart:**
  - Daily context first; intraday entries are failed drives or breakdowns (EV-R-20241003-004-a, EV-R-20250515-005-a)
  - Turn confirmed by a break of the prior daily bar low (EV-R-20241220-010-a, EV-R-20250106-001-a); not yet back side while the prior bar low holds (EV-R-20250429-004-a)
  - On the turn day: 'short every breakdown' / 'buy every breakout' in the new direction (EV-R-20250312-019-a)
  - Long version: over-extended stock gaps down, then opening drive up (EV-R-20250305-008-a)
  - Which day to attack is contested: Day 1 of the turn vs Day 2 (CON-005)
- **Aliases:** "daily over extended", "daily over extended turn", "daily capitulation", "daily capi", "daily capitulation playbook", "daily turn", ‘first day break prior bar low’, "attack day"
- **Related setups:** `SET-CAPITULATION`, `SET-OPENING-DRIVE-FAILED`, `SET-BREAKDOWN-SHORT`, `SET-BOUNCE-SHORT`, `SET-ANTI`, `SET-SECOND-DAY-PLAY`
- **Usage:** 76 evidence records (72 Oliver), 53 trades, 87 chart records, 49 dates (2019-11-06 to 2025-11-13). Typical chart timeframes: 1D, 2m, 1m, D.
- **Key evidence:** EV-R-20240914-007-a, EV-R-20241003-004-a, EV-R-20241220-010-a, EV-R-20250101-002-a, EV-R-20250108-005-a, EV-R-20250106-001-a, EV-R-20250312-019-a, EV-R-20250305-008-a, EV-R-20250408-001-a, EV-R-20250515-005-a, EV-R-20250925-031-a
- **Confidence:** HIGH — Named and planned explicitly on many dates from 2024-09-13 to 2025-10-20, including a PRE_DECISION plan (EV-R-20250106-001-a); plans checked in the original messages; details evolved (CON-002, CON-005).
- **Notes:** In Sept 2024 Oliver called it 'outside my playbook, but I'm building it into my playbook' (EV-R-20240914-007-a); by 2025 it was a Patreon 'Daily Capitulation Playbook' (EV-R-20250408-001-a) and a class topic (EV-R-20250703-011-a). 'Daily over extended' also acts as a context modifier (MOD-DAILY-OVEREXTENDED) for capitulation, ANTI, bounce short and bouncy ball. Historical cases from 2019 in the case list S-20241214-002 are outside the first_seen/last_seen window.
- **Later evidence:** 5 evidence records and 2 trades carry a label of this setup (2025-12-11 to 2026-05-29).

### SET-ANTI · ANTI (first lower high / higher low after a capitulation, 關鍵買賣點)

- **Direction:** either · **Family:** reversal
- **Working definition:** A setup from the course 關鍵買賣點 ('key buy/sell points'). Four conditions (stated 2025-01-21): (1) the stock has capitulated and is over-extended, so it has room to turn; (2) a big pullback stops the momentum; (3) a bounce back towards the high forms a lower high; (4) the bounce comes on low volume. Entry spots 1, 2 and 3, with expected value 1>2>3. Restated on 2025-10-07 as 'the first lower high short'. The long mirror forms a higher low after a sell-off.
- **How to tell it apart:**
  - Waits for the first lower high after the turn, not the top (vs capitulation short)
  - Over-extension precondition; Oliver restricts lower-high shorts to daily over-extended stocks (EV-R-20251008-050-a)
  - The first bounce is on low volume (EV-R-20250122-027-a)
  - Long mirror: drop, bounce, higher low on lower pullback volume (WBA, EV-R-20250122-040-a; chart IMG-c1fa226102bf)
- **Aliases:** "Anti", "Anti setup", "Anti trade", "Anti concept", "first lower high short", "lower high turn", ‘Form Higher lower (long mirror)’, ‘關鍵買賣點 (key buy/sell points)’
- **Related setups:** `SET-BOUNCE-SHORT`, `SET-CAPITULATION-SHORT`, `SET-DAILY-OVEREXTENDED-TURN`, `SET-REVERSAL-PATTERN`
- **Usage:** 15 evidence records (15 Oliver), 8 trades, 9 chart records, 5 dates (2024-08-26 to 2025-10-07). Typical chart timeframes: 2m, 1D.
- **Key evidence:** EV-R-20250122-025-a, EV-R-20250122-027-a, EV-R-20250122-034-a, EV-R-20250122-036-a, EV-R-20250122-040-a, EV-R-20250814-021-a, EV-R-20251008-046-a, EV-R-20240827-006-a, EV-R-20250925-023-a, EV-R-20250926-019-a
- **Confidence:** MEDIUM — Explicit definition checked in the original messages (R-20250122-025 to -037) and restated on 2025-10-07, but few documented trades, almost all evidence retrospective, and one labelled trade lost against the precondition (CON-006).
- **Notes:** Charts: IMG-ef0f78d14650 (RGTI, short-side spots 1-4) and IMG-c1fa226102bf (WBA, mirrored long side). 'Form Higher lower' (PDD, 2024-08-26; Oliver's second bounce setup, EV-R-20240827-006-a) is matched here as the long mirror: membership INFERRED, since the ANTI name appears only from 2025-01-21. 'Anti Opening drive' (UAA title, EV-R-20250404-001-a) is excluded as ambiguous. Oliver links the '123 low' to the same course (EV-R-20251022-013-a).
- **Later evidence:** 3 evidence records and 2 trades carry a label of this setup (2026-01-05 to 2026-01-06).

### SET-BOUNCE-SHORT · Bounce short (lower-high short)

- **Direction:** short · **Family:** reversal
- **Working definition:** Short a bounce that stalls at resistance (EMA, VWAP, a premarket line, the day high or a daily high) in a stock that has already turned down, entering at the lower high with the stop at the high. Oliver's stated keys (2025-09-17): a big up move before, then at least one crash. He plays lower-high shorts mainly when the daily chart is over-extended, rarely when only the intraday chart is.
- **How to tell it apart:**
  - Preconditions: prior big up move and one crash (EV-R-20250917-021-a)
  - Daily over-extension required for lower-high shorts (EV-R-20251008-050-a, EV-R-20251008-053-a)
  - Enters into the bounce at resistance with the stop at the high (EV-R-20250106-014-a, EV-R-20250926-018-a)
  - ANTI is the first such short after a capitulation; a bouncy ball short enters on the break of the base instead
- **Aliases:** "bounce short", "lower high short", "short the bounce", "bounce back to EMA short", "backside short", "premarket resistance short", "LH short"
- **Related setups:** `SET-ANTI`, `SET-CAPITULATION-SHORT`, `SET-DAILY-OVEREXTENDED-TURN`, `SET-BOUNCY-BALL-SHORT`, `SET-OPENING-DRIVE-FAILED`
- **Usage:** 37 evidence records (35 Oliver), 21 trades, 33 chart records, 20 dates (2024-08-28 to 2025-10-23). Typical chart timeframes: 2m, 1D, 5m, 15m.
- **Key evidence:** EV-R-20250917-021-a, EV-R-20251008-050-a, EV-R-20251008-053-a, EV-R-20250106-014-a, EV-R-20250926-018-a, EV-R-20250107-005-a, EV-R-20250107-007-a, EV-R-20241108-025-a
- **Confidence:** MEDIUM — Conditions stated directly on 2025-09-17 and 2025-10-07 (checked in the original messages), late in the period; earlier uses include resistance shorts on gap-ups near the daily high; few decision-time accounts.
- **Notes:** Oliver says the mindset comes from Steven Dux (EV-R-20250107-007-a) and that he rarely plays lower-high shorts (R-20251008-050). Gap-up-near-daily-high shorts (EV-R-20250107-005-a) are matched here because Oliver labelled them bounce shorts.
- **Later evidence:** 3 evidence records and 3 trades carry a label of this setup (2025-12-04 to 2026-03-04).

### SET-REVERSAL-PATTERN · Classic reversal chart pattern (double/triple top or bottom, head and shoulders, 123 low)

- **Direction:** either · **Family:** reversal
- **Working definition:** Textbook reversal shapes that Oliver names now and then: a double top short at resistance, double or triple bottom longs, head and shoulders, and the 123 low (two failed breakdowns at the bottom show seller exhaustion). He places the 123 low among the 關鍵買賣點 reversal patterns but says he rarely plays it.
- **How to tell it apart:**
  - Shape-based rather than speed- or volume-based
  - 123 low: first breakdown, second breakdown fails immediately, then the reversal; target 20 EMA or VWAP (EV-R-20251022-013-a, EV-R-20251022-020-a)
  - Oliver: 'I don't care about the name' when describing patterns (EV-R-20240912-001-b)
- **Aliases:** "double top", ‘雙頂 (double top)’, ‘雙底 (double bottom)’, ‘3底 (triple bottom)’, "head and shoulder", "123 low"
- **Related setups:** `SET-ANTI`, `SET-CAPITULATION`, `SET-BOUNCE-SHORT`
- **Usage:** 12 evidence records (11 Oliver), 8 trades, 13 chart records, 8 dates (2024-08-19 to 2025-10-21). Typical chart timeframes: 2m, 15m, 1D.
- **Key evidence:** EV-R-20240820-004-a, EV-R-20240820-007-a, EV-R-20241004-004-a, EV-R-20251022-013-a, EV-R-20251022-020-a, EV-R-20251022-025-a, EV-R-20240912-001-b
- **Confidence:** LOW — A mixed group of shapes with few dated uses; the one head-and-shoulders idea failed (EV-R-20240820-007-a) and Oliver says he rarely plays the 123 low (EV-R-20251022-025-a).
- **Notes:** Kept as a single setup because no shape has enough evidence on its own; split it if later evidence grows.
- **Later evidence:** 0 evidence records and 0 trades carry a label of this setup.

### SET-BOUNCY-BALL · Bouncy ball

- **Direction:** either · **Family:** continuation_break
- **Working definition:** Oliver's name for a stock that stalls in a tight, weak bounce or flat base against a level after a directional move (small bars that cannot bounce far) and then breaks the level in the direction of the move. The original and most frequent form is short: a weak bounce at the day low or support, then a breakdown. Oliver extends the name to a long version (a tight hold near the high, then a breakout) and to the daily chart.
- **How to tell it apart:**
  - A base of small bars pinned to the level; the break of the base is the entry
  - Selection for the short form: gap down or daily over-extended uptrend only (EV-S-20251001-006-a)
  - Regime-sensitive: failed often in a strong market (EV-R-20250208-024-a, EV-R-20250211-006-a)
  - Not the same as price rejection at support, which is a long (EV-R-20251009-029-a)
- **Aliases:** "bouncy ball", "bounce ball", "bouncyball", "bouncey ball", "classic bouncy ball", "daily bouncy ball"
- **Related setups:** `SET-BREAKDOWN-SHORT`, `SET-DAY-LOW-BREAKDOWN`, `SET-RANGE-AT-TOP-BREAKOUT`, `SET-SUPPORT-LONG`
- **Usage:** 137 evidence records (121 Oliver), 72 trades, 103 chart records, 86 dates (2024-09-05 to 2025-11-13). Typical chart timeframes: 2m, 1D, 1m, 2m (multi-day).
- **Key evidence:** EV-R-20241015-007-a, EV-R-20240912-004-a, EV-R-20241015-010-a, EV-S-20241231-001-d, EV-S-20241231-001-e, EV-S-20251001-006-a, EV-R-20250208-024-a, EV-R-20251009-029-a, EV-R-20251022-026-a
- **Confidence:** HIGH — Named on many separate dates with direct descriptions checked in the original messages (R-20241015-007, R-20240912-004, R-20241015-010, S-20251001-006); Oliver built Trade Ideas scans under this name.
- **Notes:** Parent label: most occurrences are the bare 'bouncy ball' with no direction. Two Trade Ideas scans named 'Bouncy Ball' (EV-S-20241231-001-d/-e). Daily bouncy ball: 'no bounce at the low for days = support not holding' (EV-R-20251022-026-a, short) and 'daily bouncy ball near high' (EV-R-20250724-003-a, long).
- **Later evidence:** 35 evidence records and 19 trades carry a label of this setup (2025-12-09 to 2026-06-07).

### SET-BOUNCY-BALL-SHORT · Bouncy ball short (weak bounce at support, then breakdown)

- **Direction:** short · **Family:** continuation_break · **Parent:** `SET-BOUNCY-BALL`
- **Working definition:** Short form of the bouncy ball: after a drop the stock bounces weakly and holds a tight base just above the day low or a support, and Oliver shorts the break of that base or level.
- **How to tell it apart:**
  - Weak, small-bar bounce at the low (EV-R-20241015-007-a 'Bouncy ball at day low, breakdown short'; EV-R-20250131-034-a 'this crazy small bar')
  - Only in a gap down or a daily over-extended uptrend (EV-S-20251001-006-a)
  - A gap down into daily support is not an automatic short (EV-R-20250228-002-a)
  - Enters on the break, unlike the bounce short, which enters into the bounce
- **Aliases:** "bouncy ball short", "bouncy ball breakdown", "bouncy ball at day low", "bouncy ball breakdown short", "lower high bouncy ball"
- **Related setups:** `SET-DAY-LOW-BREAKDOWN`, `SET-BREAKDOWN-SHORT`, `SET-BOUNCE-SHORT`
- **Usage:** 18 evidence records (15 Oliver), 13 trades, 27 chart records, 17 dates (2024-09-24 to 2025-09-30). Typical chart timeframes: 2m, 1D, 1d, 1m.
- **Key evidence:** EV-R-20241015-007-a, EV-R-20250131-034-a, EV-R-20250416-009-a, EV-R-20250128-016-a, EV-S-20251001-006-a, EV-R-20250228-002-a, EV-R-20250211-006-a
- **Confidence:** HIGH — Direct descriptions on separate dates (2024-10-14, 2025-01-30, 2025-09-30), checked in the original messages, plus decision-time use (NVDA 2025-01-27, EV-R-20250128-016-a).
- **Notes:** Only labels that state the short form are matched; most short bouncy balls carry the bare 'bouncy ball' label (see the parent).
- **Later evidence:** 7 evidence records and 3 trades carry a label of this setup (2026-03-18 to 2026-05-20).

### SET-BOUNCY-BALL-LONG · Bouncy ball long (tight hold near the high, then breakout)

- **Direction:** long · **Family:** continuation_break · **Parent:** `SET-BOUNCY-BALL`
- **Working definition:** Long mirror of the bouncy ball: after a strong up move the stock holds a tight range just under the high (small bars, shallow dips) and then breaks out. Oliver also reads a strong daily breakout that ranges near its high as a bouncy ball long, which overlaps with the small-range-at-top breakout.
- **How to tell it apart:**
  - Named by Oliver as the long version (EV-R-20240912-004-a) and 'bouncy ball but upside' (EV-R-20241015-010-a)
  - Same principle in low-float stocks (EV-R-20241016-006-a)
  - Overlaps SET-RANGE-AT-TOP-BREAKOUT: LAES 'range near high ... can view as bouncy ball long' (EV-R-20241227-016-a)
- **Aliases:** "bouncy ball long", ‘bouncy ball 但是long 版本 (bouncy ball, but the long version)’, "bouncy ball but upside", "bouncy ball at high", "bouncy ball breakout long", "daily bouncy ball near high"
- **Related setups:** `SET-RANGE-AT-TOP-BREAKOUT`, `SET-BREAKOUT-LONG`, `SET-MULTIDAY-BREAKOUT`
- **Usage:** 17 evidence records (17 Oliver), 12 trades, 19 chart records, 12 dates (2024-09-11 to 2025-09-24). Typical chart timeframes: 2m, 1D, 1m.
- **Key evidence:** EV-R-20240912-004-a, EV-R-20241015-010-a, EV-R-20241016-006-a, EV-R-20241227-016-a, EV-R-20250709-007-a, EV-R-20250716-005-a, EV-R-20250724-003-a
- **Confidence:** MEDIUM — Named explicitly on separate dates (checked: R-20240912-004, R-20241015-010), but mostly in hindsight reviews of missed or unclear trades, with few taken trades.
- **Later evidence:** 4 evidence records and 2 trades carry a label of this setup (2025-12-09 to 2026-06-07).

### SET-BREAKDOWN-SHORT · Breakdown short (short the break of a support level)

- **Direction:** short · **Family:** continuation_break
- **Working definition:** Short the break of a support level (day low, premarket low or support, opening-range low, prior bar low, flat support, round number) in a stock with a short bias: weak daily, gap down, or after a daily turn. Once the bias is set Oliver, following Lance, will 'short every possible break'; on capitulations the break of the 1-minute bar low is his entry.
- **How to tell it apart:**
  - Short bias first: 'when you form the short bias, then the breakdown support is easy to spot' (EV-R-20250108-008-a); 'you need to find the right stock' (EV-R-20250130-023-a)
  - Bar-break trigger, e.g., the 1-minute bar low (EV-R-20241114-048-a)
  - Caution: some stocks break the day low repeatedly, get green prints and cannot drop (EV-R-20241127-016-a)
  - Opening-range breakdowns are 'actually just short every intraday support breakdown' (EV-R-20250320-007-a)
- **Aliases:** "breakdown short", "breakdown", "short every breakdown", "short every possible break", ‘premarket support breakdown short’, ‘prior bar low breakdown short’, "breakout short"
- **Related setups:** `SET-DAY-LOW-BREAKDOWN`, `SET-BOUNCY-BALL-SHORT`, `SET-OPENING-RANGE-BREAK`, `SET-DAILY-OVEREXTENDED-TURN`
- **Usage:** 134 evidence records (127 Oliver), 108 trades, 189 chart records, 88 dates (2024-08-20 to 2025-10-23). Typical chart timeframes: 2m, 1D, 1m, 5m.
- **Key evidence:** EV-R-20250108-008-a, EV-R-20250111-007-a, EV-R-20241114-048-a, EV-R-20241127-016-a, EV-R-20250130-023-a, EV-R-20240922-001-b, EV-R-20250320-007-a
- **Confidence:** HIGH — Direct statements on separate dates (2024-11-13, 2024-11-26, 2025-01-07, 2025-03-19), checked in the original messages, and many taken trades with decision-time accounts.
- **Notes:** 'Breakout short' labels (TIGR, a student's HOOD trade) describe breakdowns and are matched here. 'False/failed breakdown' is excluded (support long).
- **Later evidence:** 18 evidence records and 16 trades carry a label of this setup (2025-12-11 to 2026-04-22).

### SET-DAY-LOW-BREAKDOWN · Day low breakdown

- **Direction:** short · **Family:** continuation_break · **Parent:** `SET-BREAKDOWN-SHORT`
- **Working definition:** Short the break of the intraday day low, typically after a weak open, a gap up that does not run (Oct 2025 'case 3'), or once the stock is on its back side.
- **How to tell it apart:**
  - Level = the session's day low (vs premarket low, opening range or prior bar)
  - Oliver: 'I like shorting day low breakdowns' but some stocks break it repeatedly without follow-through (EV-R-20241127-016-a)
  - Gap up with no run: short every break of the day low (EV-R-20251005-049-a, EV-R-20251005-069-a)
- **Aliases:** "day low breakdown", "breakdown day low", ‘short every break of day low’, "short day low breakdown"
- **Related setups:** `SET-BREAKDOWN-SHORT`, `SET-BOUNCY-BALL-SHORT`
- **Usage:** 21 evidence records (18 Oliver), 13 trades, 20 chart records, 17 dates (2024-08-20 to 2025-10-03). Typical chart timeframes: 2m, 1D.
- **Key evidence:** EV-R-20240821-002-a, EV-R-20241127-016-a, EV-R-20250128-016-a, EV-R-20250130-023-a, EV-R-20251005-049-a, EV-R-20251005-069-a
- **Confidence:** HIGH — Named directly on many separate dates from 2024-08-19 ('Easiest Play: VIPS Short Day low breakdown', checked) to 2025-09-30, with decision-time use.
- **Later evidence:** 2 evidence records and 2 trades carry a label of this setup (2026-02-06 to 2026-04-22).

### SET-BREAKOUT-LONG · Breakout long (buy the break of resistance)

- **Direction:** long · **Family:** continuation_break
- **Working definition:** Buy the break of a resistance (premarket high, day high, prior bar or prior-day high, daily resistance, round number) in a strong stock, ideally with volume and a supportive tape (ask held or lifted). Oliver's A+ breakout: strong sector, strong stock, daily multi-day breakout, strong opening up move, long consolidation, small range at the top, then a breakout with rising volume and momentum (EV-R-20250517-011-a).
- **How to tell it apart:**
  - Strong stock and sector, daily breakout alignment (EV-R-20250517-011-a, EV-R-20250520-015-a)
  - A tight base at the high separates A+ breakouts from chases (see SET-RANGE-AT-TOP-BREAKOUT)
  - Tape: 'hold ask' / 'huge ask' breakouts
  - Low float: 'confirm daily is strong, intraday is strong, then only do 1 breakout 2 dip' (EV-R-20250724-041-a)
- **Aliases:** "breakout long", "breakout", "long breakout", "premarket high breakout", "day high breakout", "hold ask breakout", "huge ask breakout", "a+ breakout"
- **Related setups:** `SET-RANGE-AT-TOP-BREAKOUT`, `SET-MULTIDAY-BREAKOUT`, `SET-BOUNCY-BALL-LONG`, `SET-OPENING-RANGE-BREAK`, `SET-PULLBACK-LONG`
- **Usage:** 205 evidence records (200 Oliver), 143 trades, 229 chart records, 99 dates (2024-08-20 to 2025-11-13). Typical chart timeframes: 2m, 1D, 1m, 15m.
- **Key evidence:** EV-R-20250517-011-a, EV-R-20250520-015-a, EV-R-20250520-020-a, EV-R-20250607-016-a, EV-R-20250724-041-a, EV-R-20241029-017-a
- **Confidence:** HIGH — Checklists stated directly on separate dates (2025-05-16, 2025-05-19, 2025-06-06), checked in the original messages, and many taken trades with decision-time accounts.
- **Notes:** Broad parent: many labels only say 'breakout'. 'Big dog consolidation breakout long' is an SMB setup Oliver says is not in his playbook (EV-R-20250214-010-a) and is excluded (MOD-THIRD-PARTY).
- **Later evidence:** 35 evidence records and 27 trades carry a label of this setup (2025-12-02 to 2026-06-07).

### SET-RANGE-AT-TOP-BREAKOUT · Range-at-top breakout (consolidation near the high, flat top, VCP)

- **Direction:** long · **Family:** continuation_break · **Parent:** `SET-BREAKOUT-LONG`
- **Working definition:** Breakout from a tight base just under the high after a strong up move: small-range bars or a flat top, contracting volume and shallow pullbacks, with entry on the break of the base. Oliver's VCP checklist: strong up move, volume contraction, small pullback relative to the up move, breakout with volume (EV-R-20240912-003-a).
- **How to tell it apart:**
  - The base sits at or near the high (vs a pullback to support)
  - Volume contraction in the base, expansion on the break (EV-R-20240912-003-a)
  - Part of the A+ breakout checklist ('small range at top', EV-R-20250517-011-a)
  - Scan approach: strongest stocks from the open, then look for a range at the top and set an alert (EV-R-20250214-012-a)
- **Aliases:** "small range at top", "range at top", ‘consolidation at high breakout’, "flat top breakout", "flat breakout", "bull flag", "VCP", ‘tight hold at high breakout’
- **Related setups:** `SET-BREAKOUT-LONG`, `SET-BOUNCY-BALL-LONG`, `SET-MULTIDAY-BREAKOUT`
- **Usage:** 51 evidence records (51 Oliver), 42 trades, 62 chart records, 36 dates (2024-09-11 to 2025-10-06). Typical chart timeframes: 2m, 1m, 1D.
- **Key evidence:** EV-R-20240912-003-a, EV-R-20241017-014-a, EV-R-20241017-015-a, EV-R-20250214-012-a, EV-R-20250517-011-a, EV-R-20241227-016-a, EV-R-20240912-001-b
- **Confidence:** HIGH — Direct descriptions on separate dates (2024-09-11, 2024-10-16, 2025-02-13, 2025-05-16), checked in the original messages, with taken trades.
- **Notes:** 'DRC breakout' labels (third-party course term) are matched here as tight-base breakouts; check them if the DRC meaning becomes clearer.
- **Later evidence:** 1 evidence records and 1 trades carry a label of this setup (2026-01-14 to 2026-01-14).

### SET-MULTIDAY-BREAKOUT · Multi-day (daily) breakout or breakdown, day-3 play

- **Direction:** either · **Family:** multi_day
- **Working definition:** A breakout through daily resistance or a multi-day range, often after a strong Day 1 on volume and a quiet Day 2 (small range or low-volume pullback): 'day 1 strong, day 2 small range, day 3 breakout'. Oliver aligns the intraday entry (premarket high break, opening drive) with the daily breakout and will 'long every possible long', cutting quickly if momentum is missing. A daily breakdown of support is the mirror case.
- **How to tell it apart:**
  - Defined on the daily chart; intraday entry must align (labels 'daily breakout align with intraday')
  - Day 1 big volume, then low-volume pullback or range, then breakout again (EV-R-20250507-027-a, EV-R-20251003-003-a)
  - Aggressive repeat entries, cut if no momentum (EV-R-20250507-039-a)
- **Aliases:** "multi day breakout", "multiday breakout", "daily breakout", "daily break", "day 3 play", ‘day 1 strong, day 2 small range, day 3 breakout’
- **Related setups:** `SET-BREAKOUT-LONG`, `SET-SECOND-DAY-PLAY`, `SET-RANGE-AT-TOP-BREAKOUT`, `SET-OPENING-DRIVE`
- **Usage:** 39 evidence records (39 Oliver), 24 trades, 44 chart records, 23 dates (2024-09-13 to 2025-10-06). Typical chart timeframes: 1D, 2m, 2m (multi-day), 2m (header 'RUN , 2').
- **Key evidence:** EV-R-20241030-007-a, EV-R-20241111-025-a, EV-R-20250507-027-a, EV-R-20250507-039-a, EV-R-20251003-003-a, EV-R-20240914-004-a
- **Confidence:** MEDIUM — Described directly on several dates (2024-10-29, 2025-05-06, 2025-10-02) but almost entirely in retrospective reviews; few taken trades.
- **Notes:** Direction is mostly long; the few short trades come from 'daily breakdown' labels.
- **Later evidence:** 5 evidence records and 3 trades carry a label of this setup (2025-12-03 to 2026-02-05).

### SET-PULLBACK-LONG · Pullback long / dip buy (in an uptrending stock)

- **Direction:** long · **Family:** continuation_pullback
- **Working definition:** Buy a pullback in a stock that is clearly trending up: after a powerful up move it drops fast into an intraday support area (often VWAP or a prior level) and holds or makes a false breakdown; entry is on the turn back up, with a stop if there is no immediate bounce. Oliver insists the stock must be trending up; a pullback long in a back-side (weak) stock is an 'on9' (Cantonese slang: stupid) counter-trend trade.
- **How to tell it apart:**
  - Must be an up-trending stock (EV-R-20250117-014-a)
  - Bullish trend, intraday support area, fast pullback, false breakdown or hold, entry (EV-R-20250117-005-a)
  - Stop if there is no immediate bounce (EV-R-20250117-030-a)
  - 'Farmer skill': repeatedly buying dips in a strong trend (EV-R-20250213-009-a, EV-R-20250401-039-a)
  - July 2025 dip buys called a variation of the capitulation trade (EV-R-20250716-029-a, CON-003)
- **Aliases:** "pullback trade", "first pullback", "low float pullback trade", "dip buy", "buy the dip", "dip long", "farmer skill", "sit trend long"
- **Related setups:** `SET-CAPITULATION-LONG`, `SET-SUPPORT-LONG`, `SET-BREAKOUT-LONG`
- **Usage:** 35 evidence records (35 Oliver), 27 trades, 56 chart records, 22 dates (2024-09-06 to 2025-10-17). Typical chart timeframes: 2m, 1D, 1m, D.
- **Key evidence:** EV-R-20250117-005-a, EV-R-20250117-014-a, EV-R-20250117-030-a, EV-R-20250213-009-a, EV-R-20250213-013-a, EV-R-20250401-039-a, EV-R-20250724-041-a, EV-R-20250716-029-a
- **Confidence:** HIGH — Direct statements on separate dates (2025-01-16, 2025-03-31, 2025-07-23), checked in the original messages, plus taken trades described from decision time (e.g., LYFT 2025-02-12, EV-R-20250213-013-a).
- **Later evidence:** 13 evidence records and 7 trades carry a label of this setup (2025-12-03 to 2026-04-22).

### SET-SUPPORT-LONG · Support long / false-breakdown long

- **Direction:** long · **Family:** continuation_pullback
- **Working definition:** Long at a support that holds: price rejection at a known level, a reclaim after a false (failed) breakdown, or a gap down into daily support. Oliver's bias follows the level: hold above it and he is in a long mindset; break it with volume and he switches to a short mindset (EV-R-20250213-007-a).
- **How to tell it apart:**
  - Level-defined: intraday or daily support (EV-R-20250109-014-a 'daily false breakdown, support play')
  - The price action after a failed breakdown matters more than the failure itself (EV-R-20250504-008-a)
  - Price rejection at support is a long, not a bouncy ball (EV-R-20251009-029-a)
- **Aliases:** "support play", "support long", "false breakdown", ‘failed breakdown’, "price rejection", ‘gap down into support’, ‘hold above support’
- **Related setups:** `SET-PULLBACK-LONG`, `SET-CAPITULATION-LONG`, `SET-BOUNCY-BALL`, `SET-RANGE-SCALP`
- **Usage:** 26 evidence records (25 Oliver), 18 trades, 29 chart records, 23 dates (2024-10-28 to 2025-10-22). Typical chart timeframes: 2m, 1D, 1m, D.
- **Key evidence:** EV-R-20250109-014-a, EV-R-20250213-007-a, EV-R-20250504-008-a, EV-R-20251009-029-a, EV-R-20250228-002-a, EV-R-20241029-017-a
- **Confidence:** MEDIUM — Named explicitly on many dates but for varied situations (intraday and daily supports, reclaims); few decision-time accounts.
- **Later evidence:** 2 evidence records and 2 trades carry a label of this setup (2025-12-16 to 2026-03-10).

### SET-OPENING-DRIVE · Opening drive

- **Direction:** either · **Family:** opening
- **Working definition:** Trade with the first strong directional move after the 09:30 ET open when the gap and premarket set it up. A fresh-news 'Tier 1 gap' traps both long- and short-term holders and makes opening-drive momentum more likely (EV-R-20251008-003-a); a small premarket range with a steady premarket trend is Oliver's classic pre-open sign (EV-R-20250107-014-a). The same label also names the opening move itself as context for other setups.
- **How to tell it apart:**
  - Trades with the drive, unlike SET-OPENING-DRIVE-FAILED, which fades it
  - 'Opening drive can tell the truth' (EV-R-20250116-035-a)
  - Oct 2025 case 1: opening-drive breakdown of a premarket higher low (EV-R-20251005-043-a)
- **Aliases:** "opening drive", "opening drive up", "opening drive down", "opening drive long", "opening drive short", "short open", "open breakout"
- **Related setups:** `SET-OPENING-DRIVE-FAILED`, `SET-OPENING-RANGE-BREAK`, `SET-BREAKDOWN-SHORT`, `SET-BREAKOUT-LONG`, `SET-PULLBACK-LONG`
- **Usage:** 73 evidence records (73 Oliver), 42 trades, 88 chart records, 53 dates (2024-08-29 to 2025-11-10). Typical chart timeframes: 2m, 1D, 1m, 2m (inferred from bar spacing).
- **Key evidence:** EV-R-20251008-003-a, EV-R-20250107-014-a, EV-R-20250116-035-a, EV-R-20240922-001-b, EV-R-20251005-043-a, EV-R-20241029-017-a
- **Confidence:** MEDIUM — Named on many dates, but the label covers both the opening move as context and trades with it; entry rules for trading with the drive are thinly documented.
- **Notes:** Direction follows the drive. 'Anti Opening drive' is excluded (ambiguous title only).
- **Later evidence:** 16 evidence records and 10 trades carry a label of this setup (2025-12-11 to 2026-04-17).

### SET-OPENING-DRIVE-FAILED · Failed opening drive (fade the drive once it fails)

- **Direction:** either · **Family:** opening
- **Working definition:** Trade against an opening drive once it fails: a drive up into resistance (premarket resistance, prior bar high) that fails is shorted; a drive down that fails at support is bought on the turn (e.g., the break of the prior bar high). It is plan 1 of Oliver's daily over-extended / daily capitulation playbook, 'the best case Lance really likes'.
- **How to tell it apart:**
  - 'If opening drive goes up -> short into the failed opening drive' (EV-R-20240914-010-a)
  - Daily-capi plan 1 (EV-R-20241003-004-a, EV-R-20250515-005-a)
  - Long side: 'opening drive failed turn long ... buy the break prior bar high' (EV-R-20250730-010-a)
- **Aliases:** "opening drive failed", "opening drive fail", "opening drive failed long", "opening drive failed short", "opening drive failed turn", "back through open"
- **Related setups:** `SET-OPENING-DRIVE`, `SET-DAILY-OVEREXTENDED-TURN`, `SET-CAPITULATION`, `SET-BOUNCE-SHORT`
- **Usage:** 18 evidence records (18 Oliver), 16 trades, 24 chart records, 15 dates (2024-09-30 to 2025-09-11). Typical chart timeframes: 2m, 1D, 1m.
- **Key evidence:** EV-R-20240914-010-a, EV-R-20241003-004-a, EV-R-20241001-012-a, EV-R-20250408-018-a, EV-R-20250515-005-a, EV-R-20250730-010-a, EV-R-20250605-026-a
- **Confidence:** MEDIUM — Stated as a plan on several dates (2024-09-13, 2024-10-02, 2025-04-07, 2025-05-14, 2025-07-29), but every Oliver evidence item for it is retrospective.
- **Later evidence:** 0 evidence records and 0 trades carry a label of this setup.

### SET-OPENING-RANGE-BREAK · Opening range breakout / breakdown

- **Direction:** either · **Family:** opening
- **Working definition:** Trade the break of the early-session range (sometimes the premarket range or a 30-minute range): long the opening-range breakout in a strong stock, short the opening-range low breakdown in a weak or daily-capitulated one. Oliver treats the breakdown as one case of shorting every intraday support breakdown.
- **How to tell it apart:**
  - Level = the opening range (vs day low or premarket low)
  - 'These are kind of opening range breakdown ... but actually just short every intraday support breakdown' (EV-R-20250320-007-a)
  - Daily-capi plan 2: opening range, then breakdown of the range short (EV-R-20250515-005-a)
- **Aliases:** "opening range breakout", "opening range breakdown", ‘opening range low breakdown’, ‘tight opening range breakout’, "ORB"
- **Related setups:** `SET-BREAKDOWN-SHORT`, `SET-BREAKOUT-LONG`, `SET-OPENING-DRIVE`
- **Usage:** 22 evidence records (22 Oliver), 15 trades, 27 chart records, 20 dates (2024-08-22 to 2025-10-15). Typical chart timeframes: 2m, 1D, 1m.
- **Key evidence:** EV-R-20241017-012-a, EV-R-20241003-006-a, EV-R-20241122-001-a, EV-R-20250320-007-a, EV-R-20250515-005-a, EV-S-20241214-002-f
- **Confidence:** MEDIUM — Named on many dates with decision-time use, but Oliver himself folds it into support breakdowns and breakouts.
- **Later evidence:** 9 evidence records and 5 trades carry a label of this setup (2025-12-04 to 2026-04-09).

### SET-SECOND-DAY-PLAY · Second day play (day 2)

- **Direction:** either · **Family:** multi_day
- **Working definition:** Trade a stock on the day after a big Day-1 event (news, big volume, daily breakout, or a big drop or turn). Two forms appear: a continuation long through the premarket or Day-1 high (Unity: Day 1 good news, big volume, daily breakout; Day 2 gap up, buy the premarket high breakout) and a short after a Day-1 turn ('often what I earn is their Day 2').
- **How to tell it apart:**
  - Defined by the day count after an event, not by one chart shape
  - Continuation long (EV-R-20240914-004-a) vs short after a Day-1 turn (EV-R-20250925-031-a)
  - More common outside earnings season (EV-R-20240914-017-a)
- **Aliases:** "second day play", ‘seond day play (sic)’, "day 2", "day 2 play", "second day breakout", "second day breakdown", "day 2 short"
- **Related setups:** `SET-MULTIDAY-BREAKOUT`, `SET-DAILY-OVEREXTENDED-TURN`, `SET-BREAKOUT-LONG`, `SET-BREAKDOWN-SHORT`
- **Usage:** 34 evidence records (33 Oliver), 19 trades, 22 chart records, 20 dates (2024-08-23 to 2025-10-15). Typical chart timeframes: 1D, 2m, 2m (multi-day), 15m.
- **Key evidence:** EV-R-20240826-002-a, EV-R-20240826-009-a, EV-R-20240914-004-a, EV-R-20240914-017-a, EV-R-20241018-007-a, EV-R-20250925-031-a
- **Confidence:** MEDIUM — Named as a playbook item ('Playbook: Second day play', 2024-08-23) and used on many dates, but in both directions and mostly retrospectively.
- **Notes:** Labels that are only a day count ('day 2') are matched; MOD-DAY-2 records the count as a modifier as well.
- **Later evidence:** 11 evidence records and 4 trades carry a label of this setup (2025-12-04 to 2026-04-17).

### SET-RANGE-SCALP · Range scalp (buy the range low, sell the range high)

- **Direction:** either · **Family:** range
- **Working definition:** Buy the bottom of an established intraday range and sell near the top, or trade the range breakout, when the stock is ranging rather than trending.
- **How to tell it apart:**
  - Range-bound context; no trend thesis
  - 'You can go long at the bottom of the range up there, or when the range breaks out' (EV-R-20241024-021-a)
- **Aliases:** "range scalp", "range play", "range low long", "area scalp", "range bounce"
- **Related setups:** `SET-SUPPORT-LONG`, `SET-RANGE-AT-TOP-BREAKOUT`
- **Usage:** 6 evidence records (6 Oliver), 5 trades, 11 chart records, 6 dates (2024-10-23 to 2025-07-11). Typical chart timeframes: 2m, 1D.
- **Key evidence:** EV-R-20241024-021-a, EV-R-20250213-004-a
- **Confidence:** LOW — Few dates and few explicit statements; usage is informal.
- **Later evidence:** 0 evidence records and 0 trades carry a label of this setup.

<!-- later-evidence:start SET-TRAPPED-GAP -->
### SET-TRAPPED-GAP · Trapped gap (stops triggered at the open)

- **Direction:** short · **Family:** opening
- **Working definition:** A strong day on heavy volume draws in new buyers. The next day the stock opens just under the price where those buyers probably have their stops. He shorts at the open or at the break of the premarket low, because the stop orders then reach the market together. ‘Trapped gap’ is the name on Chan's setup card; Oliver files the trade under "gap analysis".
- **How to tell it apart:**
  - Asks who has just bought and where they get out; an opening drive asks whether gap, daily trend and premarket agree (EV-R-20260318-009-a, EV-R-20260226-004-a)
  - The open lies just under the likely stops, 3 to 13% in the documented cases (my measurement); far below them the holders may wait or buy more (EV-R-20260318-015-a)
  - The stops can only fire once the regular session opens; some NYSE stocks open late (EV-R-20260318-019-a)
  - At a daily support close below he takes the other side: HUMA, PSTG (EV-R-20251008-024-a, EV-R-20251204-020-a)
  - A 'Tier 1 gap' or 'professional gap' names the kind of gap, not this trade (EV-R-20251008-003-a, EV-R-20251204-006-a)
- **Aliases:** "gap analysis", ‘stop loss trigger’, ‘case 1 (TME post, distance between open and stops)’, ‘trapped buyers’
- **Related setups:** `SET-OPENING-DRIVE`, `SET-BREAKDOWN-SHORT`, `SET-OPENING-RANGE-BREAK`, `SET-CAPITULATION-LONG`
- **Usage:** 0 evidence records (0 Oliver), 0 trades, 0 chart records, 0 dates (- to -). Typical chart timeframes: UNKNOWN.
- **Key evidence:** EV-R-20260318-009-a, EV-R-20260318-015-a, EV-R-20260318-019-a, EV-R-20260320-003-a, EV-R-20260320-007-a, EV-R-20260320-010-a, EV-R-20251008-006-a, EV-R-20240925-018-a
- **Confidence:** LOW — The idea is stated in his own words on seven stocks and six dates, but only two trades in one week show the marked stop price, both told afterwards, without fills, stop or cover.
- **Later evidence:** 0 evidence records and 2 trades carry a label of this setup (2026-03-17 to 2026-03-19).
<!-- later-evidence:end SET-TRAPPED-GAP -->

## Modifiers

Modifiers are not setups. They describe the context, quality or execution of a setup and are kept so that later documents can ask, for example, how a daily over-extended context changes a capitulation trade.

### Context

| ID | Name | Meaning | Label uses | Key evidence |
|---|---|---|---|---|
| `MOD-DAILY-OVEREXTENDED` | Over-extended (daily or intraday) | The daily (or intraday) chart has run far and fast from its base. Context for the daily over-extended turn, capitulation, ANTI, bounce short and bouncy ball; Oliver restricts lower-high shorts to daily over-extended stocks and separates over-extension from capitulation. | 93 | EV-R-20240914-007-a, EV-R-20251008-050-a, EV-R-20251022-005-a |
| `MOD-DAILY-CAPITULATION` | Daily capitulation (daily chart vertical run or flush) | Daily-chart capitulation (vertical daily run or flush); used interchangeably with 'daily over extended' as the name of the daily playbook (CON-002). | 53 | EV-R-20241003-004-a, EV-R-20250408-001-a |
| `MOD-BACKSIDE` | Back side / front side (phase of the move) | Phase of the move. 'Back side' = after the trend has turned (Lance: break of the prior daily bar low); 'front side' = still trending, before the turn. The direction follows the prior trend (CON-001). | 34 | EV-R-20241220-010-a, EV-R-20241119-009-a, EV-R-20241001-014-a |
| `MOD-GAP` | Gap context (gap up or down, Tier 1 gap, exhaustion gap) | Gap up or gap down at the open, gappers, 'Tier 1 gap' (fresh-news gap that traps long- and short-term holders), exhaustion gap. | 49 | EV-R-20251008-003-a, EV-R-20250107-005-a |
| `MOD-GAP-CASE` | Gap case 1-4 framework (Oct 2025) | Oliver's Oct 2025 gap framework: case 1 opening-drive breakdown of a premarket higher low; case 2 gap up, capitulates further, short the turn; case 3 gap up, no run, short every day-low break; case 4 gap down. | 12 | EV-R-20251005-043-a, EV-R-20251005-047-a, EV-R-20251005-049-a, EV-R-20251005-067-a |
| `MOD-NEWS-CATALYST` | News or earnings catalyst | News, earnings, offering, bankruptcy or short-report catalyst. | 24 | - |
| `MOD-LOW-FLOAT` | Low float | Low-float stock; selects the low-float pullback and breakout playbook. | 25 | - |
| `MOD-RELATIVE-STRENGTH` | Relative strength or weakness of the stock | Strength or weakness of the stock or sector relative to the market, including lists of the strongest movers from the open. | 18 | - |
| `MOD-MARKET-REGIME` | Market regime and market-wide context | Market-wide condition (trend day, defence day, SPY/QQQ moves, crowded trades) that changes which setups work. | 21 | - |
| `MOD-TREND-STRUCTURE` | Trend structure (higher lows, lower highs, with or against trend) | Trend structure: higher lows, lower highs, lower lows, with or against the trend ('逆勢' = counter-trend). | 59 | - |
| `MOD-SSR` | Short sale restriction (SSR) | Short sale restriction in force. | 4 | - |
| `MOD-BIAS` | Directional bias | Directional bias formed before entry (e.g., 'play long first'). | 5 | - |
| `MOD-DAILY-ALIGNMENT` | Daily chart setup and multi-timeframe alignment | Daily-chart setup, or alignment between the daily, 15-minute, premarket and intraday charts. | 20 | - |
| `MOD-LEG-COUNT` | Leg or push count (measured moves, third leg) | Counting legs or pushes (third leg, power leg, measured move). | 22 | - |
| `MOD-MOMENTUM` | Momentum, speed and slope of the move | Speed, slope and momentum of the move (e.g., '45度係咁升' = rising steadily at about 45 degrees). | 28 | - |
| `MOD-MEAN-REVERSION` | Mean reversion (move back toward EMA/VWAP) | Move back toward an average (EMA/VWAP) after a stretch. | 7 | - |
| `MOD-CONSOLIDATION` | Consolidation, tight range or base | Tight range, base or consolidation of small bars that precedes a break. | 55 | - |

### Quality grade

| ID | Name | Meaning | Label uses | Key evidence |
|---|---|---|---|---|
| `MOD-GRADE-A-PLUS` | Grade A+ (A+, A++, A+++, A!!) | Oliver's top grade (A+, A++, A!!) for a setup or opportunity; e.g., A+ capitulation = runs higher on more volume with a bigger move. | 75 | EV-R-20250123-017-a, EV-R-20250517-011-a |
| `MOD-GRADE-A` | Grade A | Grade A setup, trade or day ('not A setup' = below A; see MOD-OFF-PLAYBOOK). | 6 | EV-R-20250222-006-a |
| `MOD-GRADE-B` | Grade B | Grade B, including B-. | 6 | - |
| `MOD-GRADE-C` | Grade C | Grade C setup, trade or management. | 19 | - |
| `MOD-EASY` | Easy / easy money | 'Easy', 'easiest play', 'easy money', 'stupid money', 'layup': Oliver's tag for the clearest opportunity in a review. | 77 | - |
| `MOD-CLASSIC` | Classic / textbook example | Classic or textbook example ('教科書' = textbook). | 30 | - |
| `MOD-BEST-OPP` | Best opportunity of the day | Best opportunity or play of the day. | 25 | - |
| `MOD-EV` | Expected value judgement (high or low EV) | Expected-value judgement (e.g., ANTI entry spots 'highest EV 1>2>3'). | 6 | EV-R-20250122-034-a |
| `MOD-TOUGH` | Tough or hard trade (not easy) | Hard or tough trade; not easy. | 11 | - |
| `MOD-OFF-PLAYBOOK` | Not a setup / off-playbook / low-quality trade | Not a setup, below A grade, off-playbook or 'on9' (Cantonese slang: stupid) trade. | 18 | EV-R-20250201-007-a, EV-R-20250117-014-a |

### Volume condition

| ID | Name | Meaning | Label uses | Key evidence |
|---|---|---|---|---|
| `MOD-VOL-X2` | Volume x2 (and price x2) signal | Volume (and price) roughly doubling bar on bar; Oliver's capitulation signal ('price x2, vol x2'). | 35 | EV-R-20251022-005-a, EV-R-20250715-016-a |
| `MOD-VOLUME-SPIKE` | Volume spike / heavy relative volume | Volume spike or heavy relative volume. | 39 | - |
| `MOD-LOW-VOLUME` | Low volume (contraction, low-volume bounce or pullback) | Low or contracting volume (low-volume bounce in ANTI, volume contraction in a VCP). | 1 | EV-R-20250122-027-a, EV-R-20240912-003-a |

### Day count

| ID | Name | Meaning | Label uses | Key evidence |
|---|---|---|---|---|
| `MOD-DAY-1` | Day 1 | Day count: Day 1 (event or turn day). | 44 | - |
| `MOD-DAY-2` | Day 2 | Day count: Day 2 after the event or turn. | 60 | EV-R-20250925-031-a |
| `MOD-DAY-3` | Day 3 | Day count: Day 3. | 21 | - |

### Execution tactic

| ID | Name | Meaning | Label uses | Key evidence |
|---|---|---|---|---|
| `MOD-CHASE` | Chase (enter after the move has started) | Entering after the move has begun (chase, FOMO). | 32 | - |
| `MOD-SCALP` | Scalp | Short-hold scalp. | 23 | - |
| `MOD-ADD-SIZE` | Adding and position size | Adding to a position; sizing up or down. | 22 | - |
| `MOD-FLIP` | Flip / re-entry (反手, re-short, re-buy) | Flip or re-entry ('反手' = reverse the position; re-short, re-buy). | 14 | - |
| `MOD-BAR-BREAK-TRIGGER` | Bar-break trigger (1- or 2-minute prior bar high/low) | Entry trigger on the break of the prior 1- or 2-minute bar high or low. | 69 | EV-R-20241114-048-a, EV-R-20250402-018-a |
| `MOD-STOP-RULE` | Stop and trailing rule (bar low, day low, prior bar, tight stop) | Stop placement or trailing rule (bar low, day low, high of the bounce). | 47 | - |
| `MOD-TARGET` | Profit target (EMA, VWAP, measured move) | Profit target (EMA, VWAP, measured move). | 29 | EV-R-20250402-014-a |
| `MOD-EXIT-RULE` | Exit and partial-exit rule | Exit and partial-exit rule (half, cut, breakeven). | 21 | - |
| `MOD-ALERT-PLAN` | Alerts and conditional plans (plan A/B/C, if-then) | Alerts and conditional plans (plan A/B/C, if-then). | 26 | - |
| `MOD-EVERY-BREAK` | Repeat every break (short every breakdown / buy every breakout) | Repeat entries on every break in the bias direction ('short every possible break', Lance-style). | 22 | EV-R-20250108-008-a, EV-R-20250312-019-a |
| `MOD-RIGHT-SIDE-OF-V` | Right side of the V (wait for the turn before entering) | Wait for the right side of the V (the turn) before entering. | 8 | - |
| `MOD-ORDER-TECHNIQUE` | Order entry and fill technique | Order entry and fill technique (ECN refresh, hunting orders, slippage). | 23 | - |

### Other

| ID | Name | Meaning | Label uses | Key evidence |
|---|---|---|---|---|
| `MOD-TAPE-BID-ASK` | Tape: bid/ask behaviour (hold bid, hold ask, big bid, huge ask) | Tape and order flow: hold bid, hold ask, big bid or ask, sellers, absorption, order imbalance. | 103 | - |
| `MOD-TAPE-PRINTS` | Tape: prints and Level 2 / time and sales reading | Prints, time and sales and Level 2 reading (e.g., green or red prints). | 22 | - |
| `MOD-MISSED` | Missed opportunity | Missed opportunity. | 17 | - |
| `MOD-THIRD-PARTY` | Third-party source or borrowed label (Lance, SMB, Steven Dux, course material) | Label borrowed from a third party (Lance, SMB 'big dog', Steven Dux, DRC, the course 關鍵買賣點); Oliver marks some as outside his playbook. | 30 | EV-R-20250214-010-a, EV-R-20241220-010-a, EV-R-20250107-007-a |
| `MOD-STUDENT-LABEL` | Student wording (not Oliver's label) | Label recorded from a student's wording, not Oliver's. | 8 | - |
| `MOD-PRICE-REJECTION` | Price rejection at a level (or its absence) | Whether price is rejected at a level. Rejection at support = the support holds (long); no rejection at resistance = breakout likely; no rejection or bounce at support for days = the support fails. 'Price acceptance' = small bars that accept the level. | 10 | EV-R-20251009-029-a, EV-R-20250528-014-a, EV-R-20251022-026-a, EV-R-20250212-048-a |
| `MOD-FAILED` | Failed pattern or trap | Failed pattern or trap; the failure often triggers the opposite trade (failed opening drive, false breakdown). | 47 | - |
| `MOD-BOUNCE` | Generic bounce wording (no named setup) | Generic bounce wording without a named setup (bounce long, bounce once, failed bounce, weak bounce). Bounce longs after a flush resemble capitulation longs, but Oliver did not call them that. | 16 | EV-R-20241127-010-a, EV-R-20250128-007-a, EV-R-20250220-002-a |

### Level

| ID | Name | Meaning | Label uses | Key evidence |
|---|---|---|---|---|
| `MOD-LEVEL-PREMARKET` | Premarket high/low/support/resistance | Premarket high, low, support or resistance. | 89 | - |
| `MOD-LEVEL-DAY-HIGH-LOW` | Day high / day low | Intraday day high or day low. | 65 | - |
| `MOD-LEVEL-OPENING-RANGE` | Opening range and open price | Opening range and open price. | 43 | - |
| `MOD-LEVEL-PRIOR-BAR` | Prior bar or prior day high/low | Prior bar or prior-day high/low, including the Day-1 high/low and the prior daily bar low. | 84 | - |
| `MOD-LEVEL-DAILY-SR` | Daily support / resistance | Daily support or resistance (including the 200 MA and 15-minute chart levels). | 33 | - |
| `MOD-LEVEL-MA-VWAP` | Moving average / VWAP | Moving average (EMA/MA) or VWAP. | 39 | - |
| `MOD-LEVEL-PRICE` | Specific price or round-number level | A specific price or round-number level. | 85 | - |
| `MOD-LEVEL-AREA` | Area, flat line and equal highs/lows | Area, flat line, equal highs or lows, key level, 'resistance play'. | 40 | - |

## Contradictions

Taxonomy-level conflicts: the same name used for different things, or different names for the same thing. Status in capitals at the end of each entry.

### CON-001 · backside" direction

"backside" direction: turn down (Lance, daily bar break: EV-R-20241220-010-a, EV-R-20250106-001-a, EV-R-20250429-004-a) vs turn up (OKLO "backside = trend change ... from down to up": EV-R-20241119-009-a, EV-R-20241119-002-a). EXPLAINED (side after the turn of the prior trend).

### CON-002 · daily over-extended vs daily capitulation

daily over-extended vs daily capitulation: same playbook under both names (EV-R-20250408-001-a vs EV-R-20250408-018-a same review; EV-S-20241214-002-f) vs "over extended 唔等於 Capitulation" (EV-R-20251022-005-a; bar-size rule EV-R-20250212-048-a). OPEN (daily naming vs intraday definition).
- **Later evidence:** leans to one side (Different: capitulation adds a climax to over-extension). His February sheet labels over-extension and capitulation separately. On IBM he doubts a true capitulation but calls it over-extended enough; on RERE he waits for volume capitulation. The daily naming is still not defined. EV-S-20260205-003-b, EV-S-20260205-003-c, EV-R-20260424-005-a, EV-R-20260312-004-a

### CON-003 · dip buy

"dip buy": pullback in an uptrend (EV-R-20250117-005-a, EV-R-20250213-009-a, EV-R-20250401-039-a) vs ‘variation of the capitulation trade’ (EV-R-20250716-029-a, EV-R-20250716-015-a, EV-R-20250716-032-a). EXPLAINED in part (shared entry; context differs).

### CON-004 · capitulation short timing

capitulation short timing: "short the top" (EV-R-20250123-024-a, EV-R-20250123-017-a, EV-R-20251021-016-a, EV-R-20240830-007-a) vs front-side shorting lost / wait for the turn (EV-R-20241001-014-a, EV-R-20250122-019-a, EV-R-20251008-046-a). OPEN, context-dependent.
- **Later evidence:** leans to one side (Wait for the back side on daily capitulation shorts). The WVE review waits for the prior daily bar low to break; the DVLT review calls the stock not yet back side, though he traded it. Against this, an intraday three-leg run into yesterday's high is graded A+ short, though he had no shares to borrow. EV-R-20251212-004-a, EV-R-20260107-003-a, EV-R-20251218-013-a, EV-R-20251218-017-a

### CON-005 · daily turn timing

daily turn timing: first day breaking prior daily bar low = best attack day (EV-R-20250101-002-a, EV-R-20250108-005-a) vs ‘often what I earn is their Day 2 ... Day 1 turn I can't make money’ (EV-R-20250925-031-a). OPEN.
- **Later evidence:** still open. A first-red-day short plan (TPET) sits beside later day-2 short plans. No outcomes allow a comparison. EV-R-20260305-007-a, EV-S-20260205-003-c, EV-R-20260418-014-a

### CON-006 · ANTI label on RR 2025-09-25 Day-3 short in an over-extended down move (EV-R-20250925-023-a, EV-R-20250925-057-a, EV-R-20250926-019-a; TRD-20250925-RR-01 loss) vs ANTI precondition (EV-R-20250122-027-a, EV-R-20251008-046-a). EXPLAINED (Oliver's own lesson).

ANTI label on RR 2025-09-25 Day-3 short in an over-extended down move (EV-R-20250925-023-a, EV-R-20250925-057-a, EV-R-20250926-019-a; TRD-20250925-RR-01 loss) vs ANTI precondition (EV-R-20250122-027-a, EV-R-20251008-046-a). EXPLAINED (Oliver's own lesson).

## Unmapped labels

43 raw labels match no setup or modifier (50 occurrences). Labels used twice or more, or with a recorded reason, are listed; the full list is in the JSON.

| Label | Uses | Reason |
|---|---|---|
| Lost big | 2 | Outcome description (TAL front-side short, EV-R-20241001-023-a), not a setup. |
| room to go down | 2 | Expectation of remaining downside (FUBO, EV-R-20250109-005-a); context wording, not a setup. |
| Anti Opening drive | 2 | Patreon title only ('UAA Anti Opening drive: Don't Trade what you think', EV-R-20250404-001-a); 'Anti' may mean the ANTI setup or 'against the opening drive'; no content in the training evidence. |
| wolf 1 short | 2 | Ticker plus a count ('wolf 1 short, look good', EV-R-20250621-009-a); no setup content. |
| second break | 2 | Second break of the premarket high, then a first pullback that holds (BYND, EV-R-20251020-012-a); overlaps breakout and pullback long on a single date; left unmapped rather than guessed. |
| short call | 2 | Options position (BIDU short call, EV-S-20250923-013-a), outside the intraday setup taxonomy. |
| selectivity | 2 | Process term (trade selection, EV-S-20250927-005-a), not a setup. |
| magic formula | 1 | Process, teaching or meta wording used once; not a setup or modifier. |
| 2nd play | 1 | Generic direction, sequence or reversal word used once without setup content. |
| 10k playbook | 1 | Process, teaching or meta wording used once; not a setup or modifier. |
| turn | 1 | Generic direction, sequence or reversal word used once without setup content. |
| pullback huge | 1 | Generic direction, sequence or reversal word used once without setup content. |
| big red bar | 1 | Bar or price-action description used once without a named setup. |
| consider long | 1 | Generic direction, sequence or reversal word used once without setup content. |
| small bars | 1 | Bar or price-action description used once without a named setup. |
| reversal | 1 | Generic direction, sequence or reversal word used once without setup content. |
| T | 1 | Generic direction, sequence or reversal word used once without setup content. |
| new playbook | 1 | Process, teaching or meta wording used once; not a setup or modifier. |
| cup of tea | 1 | Process, teaching or meta wording used once; not a setup or modifier. |
| win by process | 1 | Process, teaching or meta wording used once; not a setup or modifier. |
| liquidity | 1 | Stock-selection wording used once. |
| long and eat small | 1 | Generic direction, sequence or reversal word used once without setup content. |
| first buy point | 1 | Generic direction, sequence or reversal word used once without setup content. |
| pullback short | 1 | Generic direction, sequence or reversal word used once without setup content. |
| long line | 1 | Generic direction, sequence or reversal word used once without setup content. |
| 炒開 | 1 | Process, teaching or meta wording used once; not a setup or modifier. |
| 當炒股 | 1 | Process, teaching or meta wording used once; not a setup or modifier. |
| flood gate | 1 | Bar or price-action description used once without a named setup. |
| cap | 1 | Stock-selection wording used once. |
| bar low | 1 | Bar or price-action description used once without a named setup. |
| no chart no trade | 1 | Process, teaching or meta wording used once; not a setup or modifier. |
| in play | 1 | Stock-selection wording used once. |
| Strong Why | 1 | Process, teaching or meta wording used once; not a setup or modifier. |
| similar to trade 2 | 1 | Process, teaching or meta wording used once; not a setup or modifier. |
| wrong ticker error | 1 | Process, teaching or meta wording used once; not a setup or modifier. |
| short | 1 | Generic direction, sequence or reversal word used once without setup content. |
| swing question | 1 | Process, teaching or meta wording used once; not a setup or modifier. |

## Open questions and evidence gaps

- Contradictions marked OPEN above need the setup encyclopedia and the contrastive analysis to settle.
- Outcome data are sparse: most trades carry no documented result, so counts here say nothing about how well a setup works.
- Labels were recorded by several extraction agents; the same idea can appear under slightly different wording, which the patterns try to absorb. See [pattern_check.tsv](../08_Intermediate/Synthesis/P5-TAX/pattern_check.tsv) for every label each pattern captures.

## Related documents

- [Setup_Encyclopedia.md](Setup_Encyclopedia.md): full 27-field entries per setup.
- [Market_Context.md](Market_Context.md), [Stock_Selection.md](Stock_Selection.md), [Risk_Management.md](Risk_Management.md), [Psychology.md](Psychology.md).
- [Working notes for this task](../08_Intermediate/Synthesis/P5-TAX/notes.md).
