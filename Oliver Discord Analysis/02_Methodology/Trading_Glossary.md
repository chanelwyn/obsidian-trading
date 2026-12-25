---
title: Trading Glossary
type: methodology
status: final
version: 1.0
phase: 5
task_id: P5-GLOSS
generated_by: methodology-researcher
holdout_status: later_evidence_marked
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, methodology, glossary]
---
# Trading Glossary

## Purpose and scope

This glossary lets a learner read Oliver's English-Cantonese trading talk and the research documents that quote it. It records what each term means in Oliver's own usage during the training period (US Eastern trading dates before 2025-12-01; terms that came later are in the section ‘Later evidence’). It is not a dictionary of trading and it gives no advice. Where translation would lose meaning the original form is kept: English slang (`capi`, `bouncy ball`, `hold bid`), Cantonese (食, 炒, 琴日), Traditional Chinese (關鍵買賣點, 雙頂) and platform names (DAS).

How the entries were built:

- Setup names and aliases come from [setup_taxonomy.json](setup_taxonomy.json) (summarised in [Setup_Taxonomy.md](Setup_Taxonomy.md)); each setup entry links to its page under `Setups/`. Modifiers are shown as `MOD-...` codes from the same file.
- First and last dates for the roughly 45 tracked labels are reused from the terminology timeline in [Strategy_Evolution.md](Strategy_Evolution.md) (trading dates, label-based). For other terms the dates and counts were computed by a text search over the quote field of Oliver's evidence records (`author_role` oliver, including his posts in the student room); the count is "records" (extraction units, not messages) and "dates" (trading date, or posting date when none). Repetition inside one post or day inflates the record count.
- Cantonese and Chinese terms were found by scanning Oliver's evidence quotes for CJK characters: 709 of 2,574 evidence records (all authors) carry CJK text in the quote, mostly grammar words. Only trading-relevant terms are listed; grammar particles (例如 既, 呢, 係, 咁) are not.
- Month narratives under `08_Intermediate/Monthly_Analysis/` were used only as leads for terms to check. Every example is an exact quote from the evidence record cited, checked by script against `01_Data/Evidence.jsonl`.
- Student wording is not used to define Oliver's term. Outside traders whom Oliver cites as method sources (Lance, Steven Dux, SMB, james) are named as such.

Basis labels describe Oliver's meaning, not the dictionary one: `EXPLICIT` means Oliver states or glosses it; `OBSERVED` means his use shows it; `INFERRED` is my reading of several uses. Confidence: `HIGH` = stated or used consistently on two or more dates; `MEDIUM` = several consistent uses without a definition; `LOW` = one use, thin or ambiguous (marked UNCLEAR where the meaning is not settled). Quote dates are US trading dates (ET) of the session discussed, not posting dates; most reviews were posted a day later (HKT).

## Summary

- 151 entries in nine groups (Setups and patterns 35; Price action and levels 13; Volume, tape and order flow 12; Execution and orders 10; Risk and sizing 9; Review, grading and psychology 10; Platforms and tools 10; Cantonese and Chinese expressions 42; Abbreviations 10).
- Oliver's central English terms are built from usage rather than definition: `bouncy ball`, `capi` and `hold bid` have no definition sentence in the training data, so their meaning here is INFERRED from repeated use.
- A few terms were defined on one date only: Anti (2025-01-21), Tier 1 gap (2025-10-07), case 1-4 (2025-10), `backside = trend change` (2024-11-18). Treat these as thinly dated.
- Several words carry more than one sense depending on direction or timeframe: `capitulation upside/downside` names the move, not the trade; `backside` follows the prior trend; `hold bid` and `huge ask` can be a floor, a ceiling or a trigger.
- Cantonese carries much of the execution vocabulary: 食 (take profit), 走 (exit), 打 (trade), 追 (chase), 炸 (flush), 琴日 (yesterday), 蚊 (dollars).
- Seven terminology conflicts are logged as CON-320 to CON-326 (below), including 食 (three senses) and 琴日 (which day).
- Terms that month narratives mention but Oliver's own quotes do not support (hidden bid, plan A/B/C, absorption, iceberg, flush as a noun, premarket-high abbreviations) are left out or marked UNCLEAR.
- Labels that stop appearing (`capi short`, `easy play`, `day low breakdown`, `bouncy ball short`) mean last documented use, not abandonment; see KR-1120 in [Strategy_Evolution.md](Strategy_Evolution.md).

## Glossary entries

### Setups and patterns

#### capitulation

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** The final, exhausted burst of a one-sided move.
- **In Oliver's usage:** Oliver's name for an intraday (or daily) exhaustion move in which bars get bigger and volume expands until the last buyers or sellers are used up; the trade is the reversal after it. He separates it from mere over-extension and says small bars are 'price acceptance'. Direction depends on the move that capitulates, not on the trade.
- **Example:** "我打反彈通常有兩個setup 1 Capitulation 2 Form Higher lower (PDD is this case)" (EV-R-20240827-006-a, 2024-08-26)
- **Example:** "Most powerful Play: UPC Capitulation" (EV-R-20240821-004-a, 2024-08-20)
- **First and last use (training period):** 2024-05-13 (pre-archive case list) to 2025-10-30 trading date; live Oliver use from 2024-08-20 (Strategy_Evolution section 4; 143 records on 49 dates)
- **Related setups and modifiers:** [SET-CAPITULATION](Setups/SET-CAPITULATION.md), [SET-CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md), [SET-CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md); `MOD-VOL-X2`
- **Ambiguity or change of meaning:** Mostly short-the-top in 2024 and long-the-bottom in 2025 (CON-321 below). Frequent in both rooms; a student's use (shorting any over-extended stock toward the 20 MA) is not taken as Oliver's meaning.

#### capitulation upside / capitulation downside

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Capitulation of a rising move / of a falling move.
- **In Oliver's usage:** Names the direction of the capitulating move, not the trade: an 'upside' capitulation is shorted, a 'downside' one is bought. Oliver also writes 'capi upside' and 'capi down side'.
- **Example:** "capitulation upside and then turn down" (EV-R-20250730-004-a, 2025-07-29)
- **Example:** "when something capi upside ... and pullback huge" (EV-R-20250107-002-a, 2025-01-03)
- **First and last use (training period):** 2024-12-30 to 2025-10-20 (9 Oliver evidence records on 9 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** [SET-CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md), [SET-CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md)
- **Ambiguity or change of meaning:** First documented 2024-12-30 (scan names 'Capitulation Upside' and 'Capitulation Downside' in a student-room link, EV-S-20241231-001-b). A reader who takes 'capi upside' as 'buy the upside' will invert the trade.

#### capi short / capi long

- **Language:** English slang · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Short the top after an upside capitulation / buy the bottom after a downside one.
- **In Oliver's usage:** Direction suffixes on 'capi'. 'Capi short' appears in 2024-11 to 2024-12 and the idea continues without the label; 'capi long' starts 2024-12 and dominates 2025.
- **Example:** "if something capi, breakdown 1 min bar low always is my entry" (EV-R-20241114-048-a, 2024-11-13)
- **Example:** "the recent market very reward capitulation long playbook ... now is the capi era" (EV-R-20251015-018-a, 2025-10-14)
- **First and last use (training period):** capi short 2024-11-06 to 2024-12-26; capi long 2024-12-17 to 2025-10-15 (trading dates, Strategy_Evolution section 4; 6 and 13 records)
- **Related setups and modifiers:** [SET-CAPITULATION-SHORT](Setups/SET-CAPITULATION-SHORT.md), [SET-CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md)
- **Ambiguity or change of meaning:** The 'capi era' remark (2025-10-14) is a market-regime claim, not a definition. The short suffix stops being written while the long suffix starts; this is thin evidence of a label change, not of an abandoned idea (see Strategy_Evolution KR-1120).

#### price capi / vol capi (vol x2)

- **Language:** English slang · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** A capitulation shown in price, or in volume.
- **In Oliver's usage:** Oliver's later test for a real capitulation: price roughly doubles its bar size and volume roughly doubles ('price x2, vol x2'). Without both he calls the trade lower grade, and 'over extended' is not capitulation.
- **Example:** "一係唔夠price capi, 一係就無vol capi" (EV-R-20250725-009-a, 2025-07-24)
- **Example:** "But over extended 唔等於Capitulation ... price 沒有x2 ... vol 沒有x2" (EV-R-20251022-005-a, 2025-10-21)
- **First and last use (training period):** vol capitulation 2024-12-04; 2x vol 2025-07-14; vol x2 2025-09-24 to 2025-10-21 (Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-CAPITULATION](Setups/SET-CAPITULATION.md); `MOD-VOL-X2`
- **Ambiguity or change of meaning:** Lesson in 2024-12, trigger in 2025-07, central test from 2025-09. Oliver also says very crowded names rarely reach x2, so 'relative' volume is accepted (EV-R-20251015-037-a, 2025-10-14). The first x2 use in a quote is 2025-07-09.

#### daily capi / daily over extended

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Capitulation or over-extension on the daily chart.
- **In Oliver's usage:** Oliver's name for the daily playbook: a stock whose daily chart has run far and fast, then turns. He waits for the daily turn and trades with it intraday. In 2024-09 he calls it 'outside my playbook' but being built in; 'daily capi' and 'daily over extended' name the same playbook.
- **Example:** "ORCL -Daily Over extended  (this is outside my playbook, But Im building it into my playbook" (EV-R-20240914-007-a, 2024-09-13)
- **Example:** "A++ MSTR... daily capi = smci trade" (EV-R-20241122-008-a, 2024-11-21)
- **First and last use (training period):** daily over extended 2024-09-13 to 2025-09-30; daily over extended turn 2025-01-07 to 2025-06-24 (Strategy_Evolution section 4; 34 records on 15 dates)
- **Related setups and modifiers:** [SET-DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md); `MOD-DAILY-OVEREXTENDED`, `MOD-DAILY-CAPITULATION`
- **Ambiguity or change of meaning:** Status moves from 'outside my playbook' (2024-09) to central (2025-01) to 'don't know how to handle' (2025-09), see CON-080 in Strategy_Evolution. 'Daily bouncy ball' is a related label (SET-BOUNCY-BALL alias).

#### bouncy ball

- **Language:** English slang · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Literally a bouncing ball; Oliver's label for a stall-and-break pattern.
- **In Oliver's usage:** Oliver's label for a stock that stalls in a tight, weak bounce or flat base against a level after a directional move, then breaks that level the way it was heading. Used from its first appearance as an established term (compared with another trade, not defined). The original form is short (weak bounce at day low or support, then breakdown); long and 'at high' forms follow.
- **Example:** "Easy money IONQ Bouncy ball" (EV-R-20241002-007-a, 2024-10-01)
- **Example:** "tigr this one is classic bouncy ball" (EV-R-20241010-003-a, 2024-10-09)
- **First and last use (training period):** 2024-09-05 to 2025-11-13 trading dates; 123 records on 57 dates (Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md), [SET-BOUNCY-BALL-SHORT](Setups/SET-BOUNCY-BALL-SHORT.md), [SET-BOUNCY-BALL-LONG](Setups/SET-BOUNCY-BALL-LONG.md)
- **Ambiguity or change of meaning:** No single definition sentence was found in the training data; the meaning is built from usage (INFERRED). Opposite directions share the label (CON-325). Students write 'bounce ball' or 'bouncyball'.

#### bouncy ball at high

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Bouncy ball in the long direction.
- **In Oliver's usage:** A tight hold just under a high followed by a break up; Oliver applies the bouncy-ball name to it and calls the low-float version the same principle (一個原理).
- **Example:** "OP is the one bouncy ball at high and break" (EV-R-20250722-036-a, 2025-07-21)
- **Example:** "其實都係同bouncy ball 一個原理 ... 不過low float 夾埋人個威力勁好多" (EV-R-20241016-006-a, 2024-10-15)
- **First and last use (training period):** bouncy ball long 2024-12-09 to 2025-09-24 (10 records on 4 dates, Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-BOUNCY-BALL-LONG](Setups/SET-BOUNCY-BALL-LONG.md), [SET-RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md)
- **Ambiguity or change of meaning:** Overlaps with 'small range at top'. Whether Oliver treats the two as one setup is not stated (UNCLEAR).

#### bounce short

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Short a bounce that stalls.
- **In Oliver's usage:** Short a bounce that stalls at resistance (EMA, VWAP, premarket line, day or daily high) in a stock that has already turned down, entering at the lower high. His stated keys on 2025-09-16: a big up move before, then at least one crash.
- **Example:** "1 Bounce back to EMA Short" (EV-R-20240829-003-a, 2024-08-28)
- **Example:** "this mindset is come from steven dux Bounce short ... not come from lance" (EV-R-20250107-007-a, 2025-01-03)
- **First and last use (training period):** bounce short 2025-01-02 to 2025-10-23 trading dates (31 records on 12 dates, Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md)
- **Ambiguity or change of meaning:** Attributed to Steven Dux on 2025-01-03; a similar 'Bounce back to EMA Short' appears in 2024-08 (CON-326). The Cantonese phrase 打反彈 is a different, generic idea.

#### Anti

- **Language:** English trading term (borrowed course label) · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** The first lower high (or higher low) after a capitulation.
- **In Oliver's usage:** A setup named on 2025-01-21 as 'ANTI setup from 關鍵買賣點'. Four conditions he lists that day: capitulated and over-extended, a big pullback, a bounce to near the high forming a lower high, and a low-volume bounce; entry spots 1, 2, 3 with 'highest EV 1>2>3'. Later called 'first lower high short'.
- **Example:** "this is new setup i want to talk about ... this is ANTI setup from 關鍵買賣點" (EV-R-20250122-025-a, 2025-01-21)
- **Example:** "1 stock need capitulation, make over extended so that the stock have room to turn" (EV-R-20250122-027-a, 2025-01-21)
- **First and last use (training period):** anti setup 2025-01-21; anti concept 2025-08-13; anti trade 2025-09-25; first lower high short 2025-02-07 to 2025-10-07 (Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-ANTI](Setups/SET-ANTI.md), [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md); 關鍵買賣點
- **Ambiguity or change of meaning:** 'Anti' is not the English word; it is a course label whose origin Oliver credits to 關鍵買賣點. He states the four conditions on one date only (2025-01-21), so the full checklist is thinly dated.

#### form higher lower

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** A bounce that forms a higher low (or lower high) after a turn.
- **In Oliver's usage:** Named on 2024-08-26 as one of his two bounce setups, next to capitulation; PDD is his example. The same idea reappears as Anti and 'first lower high short'.
- **Example:** "我打反彈通常有兩個setup 1 Capitulation 2 Form Higher lower (PDD is this case)" (EV-R-20240827-006-a, 2024-08-26)
- **First and last use (training period):** 2024-08-26 (single record, 3 records, 1 date; Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-ANTI](Setups/SET-ANTI.md)
- **Ambiguity or change of meaning:** UNCLEAR: the wording is one line and Oliver does not define it in the training data; the link to Anti is INFERRED from the shared lower-high idea.

#### lower high short (LH short)

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Short the first lower high after a top.
- **In Oliver's usage:** Oliver restricts it mainly to daily over-extended stocks and enters at the lower high with the stop at the high; 'LH' is the written shorthand ('wait it form LH (lower high)').
- **Example:** "You see wait it form LH (lower high)" (EV-R-20241001-019-a, 2024-09-30)
- **First and last use (training period):** lower high short 2025-02-07 to 2025-10-07 trading dates (15 records on 4 dates, Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md), [SET-ANTI](Setups/SET-ANTI.md)
- **Ambiguity or change of meaning:** LH is documented once as an abbreviation in Oliver's own words (2024-09-30). Sometimes called 'bounce short' and 'Anti'; whether these are one setup is a taxonomy question.

#### second day play / day 2 / day 3 play

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Trading the day after (or two days after) a big event day.
- **In Oliver's usage:** Second day play (2024) becomes 'day 2' and then a day 1 / day 2 / day 3 framework in 2025: day 1 is the event or turn day, day 2 the follow-up, day 3 the breakout. Both continuation longs and shorts after a day-1 turn are called by these names.
- **Example:** "A+ ( I missed) TIGR Second day play !!!" (EV-R-20241005-001-a, 2024-10-04)
- **Example:** "Day3 play CPRI 其實21 我一直有alert" (EV-R-20241030-003-a, 2024-10-29)
- **Example:** "KDP 連續跌左兩日, day 2 跌得仲多過day 1" (EV-R-20250828-002-a, 2025-08-27)
- **First and last use (training period):** second day play 2024-08-23 to 2025-10-09; day 2 2024-09-24 to 2025-10-15; day3 play 2024-10-29 (Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-SECOND-DAY-PLAY](Setups/SET-SECOND-DAY-PLAY.md), [SET-MULTIDAY-BREAKOUT](Setups/SET-MULTIDAY-BREAKOUT.md); `MOD-DAY-1`, `MOD-DAY-2`, `MOD-DAY-3`
- **Ambiguity or change of meaning:** The attack-day question (day 1 or day 2) is CON-081 in Strategy_Evolution. The source spelling 'Seond day play' is a typo of the same label.

#### opening drive

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** The first strong directional run after the 09:30 ET open.
- **In Oliver's usage:** Oliver trades with the first strong move when the gap and premarket set it up; a fresh-news 'Tier 1 gap' makes it likelier. He also uses it as a mindset ('my mindset is opening drive') and names long and short versions.
- **Example:** "my mindset is opening drive" (EV-R-20250107-013-a, 2025-01-03)
- **Example:** "Easy Play: Opening Drive to pre market resistance Short" (EV-R-20241004-002-a, 2024-10-03)
- **First and last use (training period):** 2024-09-13 to 2025-11-10 (74 Oliver evidence records on 58 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** [SET-OPENING-DRIVE](Setups/SET-OPENING-DRIVE.md), [SET-OPENING-DRIVE-FAILED](Setups/SET-OPENING-DRIVE-FAILED.md)
- **Ambiguity or change of meaning:** The source spelling 'Openinig Drive' is a typo. 'Opening drive' is not 'opening range'; see the next-but-one entry.

#### opening drive failed

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** An opening drive that reverses.
- **In Oliver's usage:** Plan 1 of the daily over-extended playbook: if the opening drive goes up and fails, short into the failure. The mirror (a drive down that fails at support) is bought on the turn.
- **Example:** "If Opening drive go up ->Short into the failed opening drive" (EV-R-20240914-010-a, 2024-09-13)
- **Example:** "daily capi 2 ways to plan 1 opening drive go up and failed short -> best caes lance really like" (EV-R-20241003-004-a, 2024-10-02)
- **First and last use (training period):** 2024-09-13 to 2025-09-11 (12 Oliver evidence records on 9 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** [SET-OPENING-DRIVE-FAILED](Setups/SET-OPENING-DRIVE-FAILED.md), [SET-DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md)
- **Ambiguity or change of meaning:** Oliver credits Lance with calling this the best case. 'Back through open' is the label he attributes to SMB for a similar failure (EV-R-20250717-022-a).

#### opening range breakdown / breakout

- **Language:** English trading term · **Basis for Oliver's meaning:** OBSERVED · MEDIUM
- **Gloss:** A break of the early-session range.
- **In Oliver's usage:** The range is the first minutes after the open (sometimes the premarket range). Oliver shorts the opening-range low in weak stocks and buys the opening-range high in strong ones.
- **Example:** "SNOW opening range breakdown Short 120" (EV-R-20240823-003-a, 2024-08-22)
- **Example:** "當時個spy 已經break opening range high and run higher" (EV-R-20250128-005-a, 2025-01-27)
- **First and last use (training period):** 2024-08-22 to 2025-10-15 (22 Oliver evidence records on 21 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** [SET-OPENING-RANGE-BREAK](Setups/SET-OPENING-RANGE-BREAK.md)
- **Ambiguity or change of meaning:** The width of the range (minutes) is not stated in these quotes (UNKNOWN). Not the same as 'opening drive'.

#### day low breakdown

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Short the break of the day's low.
- **In Oliver's usage:** Oliver prefers shorting a day-low break, but warns of stocks that break the day low repeatedly and only get green prints; 'short every break day of low' (2025-10, case 3) is the later form.
- **Example:** "2 Breakdown Day low Short" (EV-R-20240829-003-b, 2024-08-28)
- **Example:** "我本身都係鐘意short day low breakout" (EV-R-20241127-016-a, 2024-11-26)
- **First and last use (training period):** day low breakdown 2024-08-20 to 2025-02-14; short every break of day low 2025-09-18 to 2025-10-03 (Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-DAY-LOW-BREAKDOWN](Setups/SET-DAY-LOW-BREAKDOWN.md), [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md)
- **Ambiguity or change of meaning:** Oliver himself writes 'breakout' for the day-low break in EV-R-20241127-016-a; the direction is clear from 'short'.

#### short every breakdown

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Repeat the short on every break once the bias is short.
- **In Oliver's usage:** Once a short bias forms from the daily chart, Oliver (following Lance) shorts every possible break; restated in 2025-10 as 'case 3'. It is a repetition rule, not a setup of its own.
- **Example:** "just as lance, short every possible break" (EV-R-20250108-008-a, 2025-01-07)
- **Example:** "case 3: gap up, and no run higher, then short every break day of low" (EV-R-20251005-049-a, 2025-10-03)
- **First and last use (training period):** short every breakdown 2025-01-28 to 2025-08-13 trading dates (8 records on 4 dates; Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md), [SET-DAY-LOW-BREAKDOWN](Setups/SET-DAY-LOW-BREAKDOWN.md); `MOD-EVERY-BREAK`
- **Ambiguity or change of meaning:** Restraint on stretched or random stocks is documented against it (CON-087 in Strategy_Evolution).

#### A+ breakout / breakout long

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** A buy on the break of resistance, graded A+ in hindsight.
- **In Oliver's usage:** 'A+ Breakout' is a hindsight tag from 2024-08-20 (a missed trade); in the setup taxonomy it is the strongest breakout case: strong sector, strong stock, multi-day breakout, small range, supportive tape.
- **Example:** "Missed : A+ Breakout LUNR $5" (EV-R-20240821-006-a, 2024-08-20)
- **First and last use (training period):** breakout long 2024-09-12 to 2025-07-23 trading dates (52 records on 18 dates; Strategy_Evolution section 4 and label_frequency.tsv)
- **Related setups and modifiers:** [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md), [SET-MULTIDAY-BREAKOUT](Setups/SET-MULTIDAY-BREAKOUT.md); `MOD-GRADE-A-PLUS`
- **Ambiguity or change of meaning:** 'A+' on this label first marks a missed trade in review, only later a sizing grade (see the entry for A+).

#### small range at top / range at top

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** A tight sideways range just under the high, before a break.
- **In Oliver's usage:** Added as the name of the 10:30 scan on 2025-02-13 ('range at top'); Oliver praises 'small range near top' and a tight hold below a level as the base for a breakout.
- **Example:** "hey!!! this is fucking good small range near top !!!" (EV-R-20250506-032-a, 2025-05-05)
- **Example:** "form super tight range just below the 0.95" (EV-R-20250724-025-a, 2025-07-23)
- **First and last use (training period):** small range at top 2024-11-14 to 2025-05-19; range at top 2025-02-13 to 2025-06-04 (Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md); `MOD-CONSOLIDATION`
- **Ambiguity or change of meaning:** 'Range at top' is the 2025 scan name; 'small range' alone can also mean small-range bars below a level that fail (EV-R-20250724-027-a).

#### low float breakout / low float

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** A breakout in a stock with few shares available to trade.
- **In Oliver's usage:** Low float adds speed and crowd power: Oliver says low float plus crowd participation makes a bouncy-ball pattern far more powerful (威力勁好多); a low-float setup is also discussed as a named group ('low float setup ... all fit').
- **Example:** "不過low float 夾埋人個威力勁好多" (EV-R-20241016-006-a, 2024-10-15)
- **Example:** "但都係琴日講既low float setup" (EV-R-20250402-033-a, 2025-04-01)
- **First and last use (training period):** low float breakout long 2024-10-15 to 2025-05-05 (11 records on 3 dates; Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md); `MOD-LOW-FLOAT`
- **Ambiguity or change of meaning:** The float size that counts as 'low' is not stated in the quotes read (UNKNOWN).

#### huge ask breakout

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Buying the break of a large resting offer once it is eaten.
- **In Oliver's usage:** A tape-based breakout variant: a huge offer sits at a price, buyers print into it ('all green print hitting huge ask') and the ask shrinks, then he buys the break.
- **Example:** "CAN 0.84 huge ask breakout, 0.849x take profit" (EV-R-20250925-017-a, 2025-09-24)
- **Example:** "i long when all green print hitting huge ask, and the ask become small" (EV-R-20250708-009-a, 2025-07-07)
- **First and last use (training period):** huge ask breakout 2025-07-07 to 2025-09-24 (8 records on 3 dates; Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md); `MOD-TAPE-BID-ASK`
- **Ambiguity or change of meaning:** Also used for shorts: 'Huge ask and keep refreshing ... here short' (EV-R-20250917-028-a), where a huge ask is a ceiling, not a target.

#### dip buy / pullback trade

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Buy a pullback in a stock that is trending up.
- **In Oliver's usage:** Oliver insists the stock must be trending up; he buys a fast pullback into support when it holds or makes a false breakdown, with a stop if there is no bounce. 'Buy the dip' (2024-09) and 'low float pullback trade' (2025-01) are relabelled 'dip buy' in 2025-07.
- **Example:** "im interested to dip buy it" (EV-R-20250716-015-a, 2025-07-15)
- **Example:** "1 bullish trend (Must be) -> 2 form intraday support area, and fast pullback to that area -> 3 false breakdown as a entry" (EV-R-20250117-005-a, 2025-01-16)
- **First and last use (training period):** dip buy 2025-07-15 to 2025-09-29; pullback trade 2025-01-16 to 2025-10-06; first pullback 2024-10-30 to 2024-11-08 (Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md), [SET-SUPPORT-LONG](Setups/SET-SUPPORT-LONG.md)
- **Ambiguity or change of meaning:** A pullback in a weak stock is 'on9 trade', not a pullback trade (EV-R-20250117-014-a). 'Dip buy' may differ from 'Anti', which is a short-side pullback concept.

#### farmer skill

- **Language:** English slang (Oliver's coinage) · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Patient dip buying (the name itself is unexplained).
- **In Oliver's usage:** Oliver's name for a pullback-buying skill: after a strong up leg, long the first pullbacks one after another in a trending stock.
- **Example:** "I long every dip pullback ... using farmer skill to buy the dip" (EV-R-20250213-009-a, 2025-02-12)
- **Example:** "after the strong up leg, you can use trading farmer skill to long these two pullback" (EV-R-20250401-039-a, 2025-03-31)
- **First and last use (training period):** label first and last 2025-02-12 (Strategy_Evolution section 4); the phrase also occurs in a quote on 2025-03-31
- **Related setups and modifiers:** [SET-PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md)
- **Ambiguity or change of meaning:** The farming metaphor is my reading; Oliver does not explain the name (UNCLEAR). Two dates only.

#### sit trend

- **Language:** English trading term · **Basis for Oliver's meaning:** OBSERVED · LOW
- **Gloss:** Hold the position while the trend runs.
- **In Oliver's usage:** Oliver pairs it with a bar-based trail: 'breakout 5.10 long 然後用min bar low for 坐trend'. 'Easy sit trend long' is a first pullback to VWAP that holds.
- **Example:** "this is easy sit trend long ... this is the first time pullback to VWAP and hold" (EV-R-20250213-013-a, 2025-02-12)
- **First and last use (training period):** 2025-02-12 to 2025-06-06 (2 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** [SET-PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md)
- **Ambiguity or change of meaning:** Not a separate setup; it describes the management stance. Cantonese 坐 is the same word as 'sit'.

#### support play / false breakdown

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Buying a support that holds, or a failed break of it.
- **In Oliver's usage:** Oliver names a daily false breakdown as a support play: a super strong stock briefly breaks below the prior bar low, cannot follow through, and reclaims the support. His bias follows the level: hold above and he is long, break with volume and he switches.
- **Example:** "this is daily false breakdown , support play" (EV-R-20250109-014-a, 2025-01-08)
- **Example:** "if you fucking hold above 12, then i long mindset" (EV-R-20250213-007-a, 2025-02-12)
- **First and last use (training period):** 2024-10-30 to 2025-10-22 (4 Oliver evidence records on 4 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** [SET-SUPPORT-LONG](Setups/SET-SUPPORT-LONG.md)
- **Ambiguity or change of meaning:** 'False breakdown' is also the entry in step 3 of his pullback checklist (EV-R-20250117-005-a).

#### range scalp / range bounce

- **Language:** English trading term · **Basis for Oliver's meaning:** INFERRED · LOW
- **Gloss:** Buy the bottom of an established range and sell the top.
- **In Oliver's usage:** Thin: Oliver mentions buying at the range bottom or on a range breakout, and reads a daily as a 'range bounce pattern'.
- **Example:** "可以上去range 底or breakout range 時long" (EV-R-20241024-021-a, 2024-10-23)
- **Example:** "look like range bounce pattern" (EV-R-20250213-004-a, 2025-02-12)
- **First and last use (training period):** 2024-10-23 to 2025-07-11 (6 records in the taxonomy; SET-RANGE-SCALP)
- **Related setups and modifiers:** [SET-RANGE-SCALP](Setups/SET-RANGE-SCALP.md)
- **Ambiguity or change of meaning:** The setup name 'range scalp' is the taxonomy's, not necessarily Oliver's wording (UNCLEAR).

#### mean reversion

- **Language:** English trading term · **Basis for Oliver's meaning:** OBSERVED · MEDIUM
- **Gloss:** A move back toward an average after a stretch.
- **In Oliver's usage:** Used for a bounce back to VWAP or an EMA in a stretched stock, and as a question (in Cantonese) about how to trade mean reversion besides capitulation.
- **Example:** "KSS mean reversion bounce to VWAP" (EV-R-20241127-008-a, 2024-11-26)
- **Example:** "除左capitulation 仲可以點打mean reversion?" (EV-R-20250814-020-a, 2025-08-13)
- **First and last use (training period):** 2024-09-24 to 2025-08-13 (4 Oliver evidence records on 4 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-MEAN-REVERSION`; [SET-CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md)
- **Ambiguity or change of meaning:** 4 records on 4 dates; no formal definition.

#### back through open

- **Language:** English trading term (attributed to SMB) · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Price falling (or rising) back through the open price after a drive.
- **In Oliver's usage:** Oliver says a setup he describes is what SMB 'always called Back through open'; it is the failure of an opening drive.
- **Example:** "this setup justin smb always called Back through open" (EV-R-20250717-022-a, 2025-07-16)
- **First and last use (training period):** 2025-07-16 to 2025-07-16 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** [SET-OPENING-DRIVE-FAILED](Setups/SET-OPENING-DRIVE-FAILED.md)
- **Ambiguity or change of meaning:** Single use (2025-07-16). A third-party label; Oliver does not make it his own. Cited as a method source only.

#### 雙頂 / 雙底 / 3底 (double top, double bottom, triple bottom)

- **Language:** Traditional Chinese · **Basis for Oliver's meaning:** OBSERVED · MEDIUM
- **Gloss:** Double top, double bottom, triple bottom.
- **In Oliver's usage:** Classic reversal shapes: 'KULR 雙頂short ... support take profit'; 'form 3底long ... target vwap'. Each appears once or twice.
- **Example:** "KULR 雙頂short ... support take profit" (EV-R-20250123-019-a, 2025-01-22)
- **Example:** "then 23 form 3底long ... target vwap 23.50" (EV-R-20241107-007-a, 2024-11-06)
- **First and last use (training period):** 2024-10-03 to 2025-01-27 (6 Oliver evidence records on 5 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** [SET-REVERSAL-PATTERN](Setups/SET-REVERSAL-PATTERN.md)
- **Ambiguity or change of meaning:** Oliver also writes 'double top' in English (EV-R-20241004-004-a, 'Easy Play BILI Resistance Double top Short').

#### head and shoulder

- **Language:** English trading term · **Basis for Oliver's meaning:** OBSERVED · LOW
- **Gloss:** Head-and-shoulders reversal shape.
- **In Oliver's usage:** Used once, in 2024-08, as an expectation for a stock; not a recurring setup.
- **Example:** "I expect head and shoulder" (EV-R-20240820-004-a, 2024-08-19)
- **First and last use (training period):** 2024-08-19 to 2024-08-19 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** [SET-REVERSAL-PATTERN](Setups/SET-REVERSAL-PATTERN.md)
- **Ambiguity or change of meaning:** One use on 2024-08-19. Frequency is not quality; do not read it as a playbook entry.

#### 123 low

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Two failed breakdowns at a low, then a turn.
- **In Oliver's usage:** Oliver places it among the 關鍵買賣點 reversal patterns: first breakdown, second breakdown, a '123 low' formed. Seller exhaustion at the low.
- **Example:** "形成左123 low ... 呢個係關鍵買賣點講轉勢既其中一個pattern" (EV-R-20251022-013-a, 2025-10-21)
- **First and last use (training period):** 123 low 2025-10-21 (single date; Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-REVERSAL-PATTERN](Setups/SET-REVERSAL-PATTERN.md)
- **Ambiguity or change of meaning:** The pattern definition is partly mine: the quote names two breakdowns and the 123 shape without counting rules.

#### case 1 / case 2 / case 3 / case 4 (gap cases)

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Oliver's four-way gap framework of October 2025.
- **In Oliver's usage:** Case 1: opening-drive breakdown of a premarket higher low. Case 2: gap up, capitulates further, short the turn. Case 3: gap up, no run, short every day-low break. Case 4: gap down.
- **Example:** "case 2: gap up and capi more and then short the turn" (EV-R-20251005-047-a, 2025-10-03)
- **Example:** "RZLV = case 1 ... case 1 opening drive 一開就short breakdown" (EV-R-20251005-061-a, 2025-09-16)
- **First and last use (training period):** case 1 2025-09-16 to 2025-10-03; case 3 2025-09-18 to 2025-09-30; first posted 2025-10-04 (Strategy_Evolution section 4)
- **Related setups and modifiers:** `MOD-GAP-CASE`; [SET-OPENING-DRIVE](Setups/SET-OPENING-DRIVE.md), [SET-DAY-LOW-BREAKDOWN](Setups/SET-DAY-LOW-BREAKDOWN.md)
- **Ambiguity or change of meaning:** Case numbers were applied to older examples after the fact (posting 2025-10-04, trading dates from 2025-09-16). Not to be confused with 'case study'.

#### Tier 1 gap

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** A gap on fresh news that traps both long- and short-term holders.
- **In Oliver's usage:** Oliver's definition on 2025-10-07: fresh-news gap that traps long- and short-term traders, which makes opening-drive momentum more likely.
- **Example:** "what is Tier 1 gap? Long tern and short term trader both are trapped by the fresh news gap" (EV-R-20251008-003-a, 2025-10-07)
- **Example:** "HUMA also is a Tier 1 gap" (EV-R-20251008-019-a, 2025-10-07)
- **First and last use (training period):** 2025-10-07 (single date, 5 records; Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-OPENING-DRIVE](Setups/SET-OPENING-DRIVE.md); `MOD-GAP`
- **Ambiguity or change of meaning:** 'Tier' here is unrelated to 'tier A' (a stock grade); see CON-324. Single date, so thinly dated.

#### stage 1234 / transition

- **Language:** English trading term (borrowed) · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Four market-cycle stages; moves between them are 'transitions'.
- **In Oliver's usage:** Oliver credits 'james' with the idea: transition 1->2 is 'A', 3->4 is 'C'; large moves tend to sit in those transitions, which also suits swing trades.
- **Example:** "this is just basic concept of stage 1234 which everyone know ... transition just mean the transition 1 into 2" (EV-R-20250926-033-a, 2025-09-25)
- **First and last use (training period):** stage 1234 2025-09-25 to 2025-10-23 (2 records on 2 dates; Strategy_Evolution section 4)
- **Related setups and modifiers:** `MOD-MARKET-REGIME`
- **Ambiguity or change of meaning:** Newest and thin. The 'four market stages' reading in the later October narrative is in Strategy_Evolution KR-1121. 'James' is an outside method source, named as such.

#### daily swing setup / swing trade

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Holding past the day on a daily-chart setup.
- **In Oliver's usage:** First a missed idea (2025-01), then a classic setup he says he cannot yet play ('I don't know how I can play swing trading'), then an executed overnight style in 2025-11.
- **Example:** "because i don't know how I can play swing trading.. I hate something random i can only swing, if the intraday align with daily" (EV-R-20250805-013-a, 2025-08-04)
- **First and last use (training period):** daily swing setup 2025-01-15; swing trade classic setup 2025-08-04; swing momentum breakout undated 2025-10 (Strategy_Evolution section 4)
- **Related setups and modifiers:** `MOD-DAILY-ALIGNMENT`
- **Ambiguity or change of meaning:** CON-082 in Strategy_Evolution records the 2025-08 versus 2025-11 contrast. 'Swing' is not defined in hours or days in the quotes read.

### Price action and levels

#### over extended

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Stretched far from its base or average.
- **In Oliver's usage:** A stock (daily or intraday) that has run far and fast. It is context for capitulation, Anti, bounce short and the daily playbook; Oliver says over-extended alone does not equal capitulation. Applies to indices too ('HK already over extended').
- **Example:** "when daily over extended, then intraday over extended" (EV-R-20251008-046-a, 2025-10-07)
- **Example:** "But over extended 唔等於Capitulation" (EV-R-20251022-005-a, 2025-10-21)
- **First and last use (training period):** 2024-08-19 to 2025-10-29 (101 Oliver evidence records on 66 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-DAILY-OVEREXTENDED`; [SET-DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md), [SET-CAPITULATION](Setups/SET-CAPITULATION.md)
- **Ambiguity or change of meaning:** 'Over extended' 2024-11-13 to 2025-10-23 by label (Strategy_Evolution section 4). One of the most frequent terms in the corpus (101 Oliver records here), so counts are inflated by repetition within a day.

#### back side / front side

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** The phase of a move after / before the trend has turned.
- **In Oliver's usage:** 'Front side' is still trending (shorting it lost money on 2024-09-30). 'Back side' is the turn: lower highs and lower lows after an uptrend; Lance's daily break of the prior bar low; or, in a down-trending stock, the turn up. 2025-10: 'first big red bar' can show the back side.
- **Example:** "steady uptrend, then turn to backside, become lower high lower low" (EV-R-20241001-012-a, 2024-09-30)
- **Example:** "backside = trend change" (EV-R-20241119-009-a, 2024-11-18)
- **Example:** "from lance point of view, daily bar break = back side = real turn" (EV-R-20241220-010-a, 2024-12-19)
- **First and last use (training period):** backside 2024-09-30 to 2025-10-23; back side 2024-11-18 to 2025-10-07 (Strategy_Evolution section 4; 11 records each)
- **Related setups and modifiers:** `MOD-BACKSIDE`; [SET-BOUNCE-SHORT](Setups/SET-BOUNCE-SHORT.md), [SET-DAILY-OVEREXTENDED-TURN](Setups/SET-DAILY-OVEREXTENDED-TURN.md)
- **Ambiguity or change of meaning:** Meaning drifts and depends on the stock's prior trend: CON-320 below and CON-086 in Strategy_Evolution. 'Front side' appears once in the training data (EV-R-20241001-014-a).

#### day low / day high

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** The lowest / highest price of the current session so far.
- **In Oliver's usage:** Break levels for shorts and longs ('Breakdown Day low Short'); also a profit target ('my target is simply day high'). Distinct from the daily chart's prior day high.
- **Example:** "my target is simply day high 45.7" (EV-R-20250504-029-a, 2025-05-02)
- **Example:** "Short the breakdown day low" (EV-R-20240924-003-a, 2024-09-23)
- **First and last use (training period):** 2024-08-20 to 2025-10-30 (71 Oliver evidence records on 53 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-LEVEL-DAY-HIGH-LOW`; [SET-DAY-LOW-BREAKDOWN](Setups/SET-DAY-LOW-BREAKDOWN.md)

#### pre market high / pre market low

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** The extreme of the premarket session (04:00 to 09:30 ET).
- **In Oliver's usage:** Premarket levels act as resistance or support at the open; a break of the premarket high is a common long trigger. Oliver writes 'pre market' with a space.
- **Example:** "break pre market and daily resistance chase long" (EV-R-20250805-010-a, 2025-08-04)
- **Example:** "UPS breakdown pre market low short" (EV-R-20250201-003-a, 2025-01-31)
- **First and last use (training period):** 2024-09-05 to 2025-11-10 (37 Oliver evidence records on 33 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-LEVEL-PREMARKET`; [SET-OPENING-DRIVE](Setups/SET-OPENING-DRIVE.md), [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md)

#### prior bar low / daily prior bar low

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** The low of the previous bar (intraday) or previous day (daily).
- **In Oliver's usage:** On the daily, the first day that closes or trades below the prior bar low is, for Lance, the back-side turn. On 1- or 2-minute bars, a break of the prior bar low is an entry trigger.
- **Example:** "ARBE also daily prior bar low breakdown" (EV-R-20250109-033-a, 2025-01-08)
- **Example:** "RGTI just open near prior bar low !!!!" (EV-R-20241220-008-a, 2024-12-19)
- **First and last use (training period):** 2024-10-03 to 2025-11-13 (38 Oliver evidence records on 32 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-LEVEL-PRIOR-BAR`
- **Ambiguity or change of meaning:** Which timeframe is meant must be read from context: daily (turn) versus 1m/2m (trigger and stop; CON-084 in Strategy_Evolution).

#### price acceptance

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Price settling into small bars at a level instead of being rejected.
- **In Oliver's usage:** Oliver contrasts it with capitulation: bars should get bigger and bigger, 'small = price acceptance'.
- **Example:** "每一支bar應該愈來愈大 ... 而唔係small, small = price acceptance" (EV-R-20250212-048-a, 2025-02-11)
- **First and last use (training period):** 2025-02-11 to 2025-02-11 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-PRICE-REJECTION`
- **Ambiguity or change of meaning:** One use (2025-02-11). The wording is tied to what he says 'lance want from price capi'.

#### price rejection

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** A level that repels price, or the lack of it.
- **In Oliver's usage:** 'No price rejection' at resistance means a breakout is likely; rejection at support means the support holds and a long is playable. On 2025-10-08 he says a reaction is price rejection, 'not bouncy ball'.
- **Example:** "this is not bouncy ball ... this is price rejection ... tell you that the support not kidding" (EV-R-20251009-029-a, 2025-10-08)
- **Example:** "no any price rejection in 0.9500 anymore" (EV-R-20250724-027-a, 2025-07-23)
- **First and last use (training period):** 2025-10-08 (Strategy_Evolution section 4: 3 records on 1 date by label; the phrase occurs in 6 Oliver quotes from 2025-05-02)
- **Related setups and modifiers:** `MOD-PRICE-REJECTION`; [SET-SUPPORT-LONG](Setups/SET-SUPPORT-LONG.md), [SET-BOUNCY-BALL](Setups/SET-BOUNCY-BALL.md)
- **Ambiguity or change of meaning:** Direction depends on the level: rejection of support (long) versus no rejection of resistance (breakout). Read the sentence for the level.

#### leg / 3 push

- **Language:** English trading term · **Basis for Oliver's meaning:** OBSERVED · MEDIUM
- **Gloss:** A swing in price; a third push marks exhaustion.
- **In Oliver's usage:** Counting legs of an up or down move ('3 leg run, And Vol Capitulation !'; 'leg 1' after a wick). He ties the third leg to capitulation and measured targets.
- **Example:** "3 leg run, And Vol Capitulation !" (EV-R-20241205-019-a, 2024-12-04)
- **Example:** "I catch the psny capi leg with size" (EV-R-20251113-002-a, 2025-11-12)
- **First and last use (training period):** 2024-09-12 to 2025-11-12 (23 Oliver evidence records on 17 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-LEG-COUNT`
- **Ambiguity or change of meaning:** No fixed rule such as 'short the third push' is stated in these quotes (UNKNOWN).

#### gap / gapper (gap up, gap down)

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** A stock opening above or below the prior close; a stock that gapped.
- **In Oliver's usage:** Context for opening-drive and Tier 1 gap trades; 'gap down below support' and 'gap up above day 1 high' are common context phrases.
- **Example:** "this is Day 2, gap up above day 1 high" (EV-R-20240926-017-a, 2024-09-25)
- **Example:** "FIG gap down below support" (EV-R-20250905-003-a, 2025-09-04)
- **First and last use (training period):** 2024-08-23 to 2025-10-30 (74 Oliver evidence records on 50 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-GAP`; [SET-OPENING-DRIVE](Setups/SET-OPENING-DRIVE.md)

#### no man's land

- **Language:** English trading term · **Basis for Oliver's meaning:** OBSERVED · MEDIUM
- **Gloss:** The middle of a range where price has no edge.
- **In Oliver's usage:** Used for a price zone midway between support and resistance and for a daily chart with no clear level ('daily chart no man land').
- **Example:** "no man lands (中間位)" (EV-R-20251029-029-a, 2025-10-28)
- **Example:** "daily chart no man land" (EV-R-20241227-002-a, 2024-12-26)
- **First and last use (training period):** 2024-10-09 to 2025-10-30 (5 Oliver evidence records on 5 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Spelt 'no man land' and 'no man lands'; five Oliver records on five dates.

#### small range bar / tight range

- **Language:** English trading term · **Basis for Oliver's meaning:** OBSERVED · MEDIUM
- **Gloss:** Bars with little high-low spread.
- **In Oliver's usage:** Positive when tight under a level before a break; negative when small bars show price will not be rejected ('fuck small range bar ... no any price rejection').
- **Example:** "fuck small range bar ... no any price rejection in 0.9500 anymore" (EV-R-20250724-027-a, 2025-07-23)
- **Example:** "hold very tight at high , breakout" (EV-R-20250410-006-a, 2025-04-09)
- **First and last use (training period):** 2024-11-08 to 2025-10-15 (18 Oliver evidence records on 14 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-CONSOLIDATION`
- **Ambiguity or change of meaning:** The sign flips with context (a tight base below a breakout versus small bars with no rejection at resistance); see 'small range at top'.

#### area / key level

- **Language:** English trading term · **Basis for Oliver's meaning:** OBSERVED · LOW
- **Gloss:** A zone rather than an exact price.
- **In Oliver's usage:** Oliver speaks of 'area' ('5.85 area', 'intraday support area') and of a '$5 key level for signal', treating levels as approximate zones.
- **Example:** "我一炸落去5.85 area 已經take 大部分proft" (EV-R-20241212-021-a, 2024-12-11)
- **Example:** "i still need to wait $5 key level for signal" (EV-R-20250109-014-a, 2025-01-08)
- **First and last use (training period):** not computed (no stable text pattern); dates of the examples above: 2024-12-11 to 2025-01-08
- **Related setups and modifiers:** `MOD-LEVEL-AREA`, `MOD-LEVEL-PRICE`
- **Ambiguity or change of meaning:** No tolerance (cents or per cent) for an 'area' is stated (UNKNOWN).

#### trend continuation / break of prior trend

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** With-trend versus against-trend context.
- **In Oliver's usage:** '逆勢' / counter-trend trades are criticised ('just 逆勢trade' for a pullback in a weak stock); Oliver wants a bullish trend 'must be' for pullback longs.
- **Example:** "1 bullish trend (Must be)" (EV-R-20250117-005-a, 2025-01-16)
- **First and last use (training period):** not computed (no stable text pattern); dates of the examples above: 2025-01-16 to 2025-01-16
- **Related setups and modifiers:** `MOD-TREND-STRUCTURE`; [SET-PULLBACK-LONG](Setups/SET-PULLBACK-LONG.md)
- **Ambiguity or change of meaning:** See the Cantonese entry 逆勢.

### Volume, tape and order flow

#### tape

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** The stream of trade prints and the live bid/ask.
- **In Oliver's usage:** Oliver reads the tape for who is pressing and who is absorbing: 'tape 超弱, seller 超強', 'this is how i learn tape read'. A fake ECN venue shows in the prints ('this ACB fake ecn').
- **Example:** "this is how i learn tape read" (EV-R-20250508-031-a, 2025-05-07)
- **Example:** "I check back the tape ... again, this ACB fake ecn" (EV-R-20250114-003-a, 2025-01-13)
- **First and last use (training period):** 2024-09-25 to 2025-10-29 (34 Oliver evidence records on 27 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-TAPE-BID-ASK`, `MOD-TAPE-PRINTS`
- **Ambiguity or change of meaning:** 'Tape' covers time and sales plus the depth. Which tape facts decide an entry is in the Entry_Logic document, not here.

#### green print / red print

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** A trade at the ask / at the bid.
- **In Oliver's usage:** Buy-side hits (green) and sell-side hits (red) on the tape. Oliver notes stocks that break the day low yet only return green prints, and describes a buyer who eats all the red prints (食哂D red print).
- **Example:** "i long when all green print hitting huge ask, and the ask become small" (EV-R-20250708-009-a, 2025-07-07)
- **Example:** "hint: Buyer hold and 食哂D red print" (EV-R-20241127-025-a, 2024-11-26)
- **First and last use (training period):** 2024-11-05 to 2025-09-15 (11 Oliver evidence records on 8 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-TAPE-PRINTS`
- **Ambiguity or change of meaning:** 'Red print' occurs once in Oliver's own quotes; students use it more (student statements are not used to define Oliver's term).

#### hold bid / hold ask

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** A bid (or ask) that is held at a price while trades hit it.
- **In Oliver's usage:** A big bid that keeps being refreshed so price cannot fall (hold bid), or a big offer that keeps being refreshed so price cannot rise (hold ask). 'Stupid hold bid there' (2025-08-04) is his comment on a bid that held price up at 113 and 111 before the breakdown (the extraction reads it that way: INFERRED). A hold ask spotted in the premarket can be a breakout level.
- **Example:** "113 , 111, stupid hold bid there" (EV-R-20250805-016-a, 2025-08-04)
- **Example:** "pre market spot the hold ask 2.50" (EV-R-20250928-010-a, 2025-09-26)
- **Example:** "find hold bid at support to short breakdown" (EV-R-20240914-010-a, 2024-09-13)
- **First and last use (training period):** hold bid 2024-09-13 to 2025-09-15; hold ask 2024-12-12 to 2025-10-03 (Strategy_Evolution section 4; 28 and 19 records)
- **Related setups and modifiers:** `MOD-TAPE-BID-ASK`; [SET-BREAKDOWN-SHORT](Setups/SET-BREAKDOWN-SHORT.md), [SET-BREAKOUT-LONG](Setups/SET-BREAKOUT-LONG.md)
- **Ambiguity or change of meaning:** Context-dependent: on the short side a held bid under price is the level to short through (EV-R-20240914-010-a). The sign of 'hold' differs by direction. Oliver says he may film a video on 'hold bid, refresh ecn, hunt order' (EV-S-20241215-001-a); no definition text survives in the training data.

#### huge ask

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** A very large resting offer.
- **In Oliver's usage:** The target of 'huge ask breakout' longs, and a resistance to short ('2.15 Huge ask and keep refreshing ... here short , only risk 0.02').
- **Example:** "2.15 Huge ask and keep refreshing ... here short , only risk 0.02" (EV-R-20250917-028-a, 2025-09-16)
- **Example:** "1.57 huge ask ... i missed that break while playing tlry" (EV-R-20250710-034-a, 2025-07-09)
- **First and last use (training period):** 2025-07-07 to 2025-09-24 (7 Oliver evidence records on 5 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-TAPE-BID-ASK`
- **Ambiguity or change of meaning:** Same words, opposite trade: a huge ask is a ceiling to fade or a wall to buy through, depending on whether it is eaten.

#### refresh ECN / hunt order

- **Language:** English trading term (tape technique) · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Techniques for working fills at a displayed price.
- **In Oliver's usage:** Oliver lists 'hold bid, refresh ecn, hunt order' as tape-and-execution topics he plans to film.
- **Example:** "May be next week I flim video hold bid , refresh ecn, hunt order then send to you guys" (EV-S-20241215-001-a, posted 2024-12-15 HKT)
- **First and last use (training period):** 2024-12-15 to 2024-12-15 (2 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-ORDER-TECHNIQUE`
- **Ambiguity or change of meaning:** UNCLEAR. Only the list survives; the mechanics are not explained in the training data. Related: Oliver describes a seller using one ECN to press the ask and then dumping with a market order (EV-R-20250716-036-a).

#### stupid seller

- **Language:** English slang · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** A seller who keeps offering at one price regardless.
- **In Oliver's usage:** Oliver shorts at the level where a seller repeatedly offers: 'PDD stupid seller at 98, I short 97.99 and eat 97.85-97.90 for small size for many time'.
- **Example:** "PDD stupid seller at 98, I short 97.99 and eat 97.85-97.90 for small size for many time until it won't work anymore" (EV-R-20240913-005-a, 2024-09-12)
- **First and last use (training period):** 2024-09-12 to 2024-09-12 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Single use (2024-09-12). The mirror 'stupid hold bid' (2025-08-04) uses the same adjective.

#### Level 2 / time and sales

- **Language:** English trading term (platform data) · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** The order book depth / the list of trades.
- **In Oliver's usage:** Oliver set a self-study topic list for a student class (what level 2, time and sales, bid ask, spread and slippage are) and explains that a precision setting on his Level 2 once caused a missed trade.
- **Example:** "第二堂希望大家自習：什麼　是level 2 , time and sales , bid ask , spread , slippage" (EV-S-20241208-004-a, posted 2024-12-08 HKT)
- **Example:** "normally my level 2 only show 2個小數點後, 跌超過$1 後, 我開setting 轉4位" (EV-R-20241218-022-a, 2024-12-17)
- **First and last use (training period):** 2024-12-08 to 2024-12-17 (2 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-TAPE-PRINTS`
- **Ambiguity or change of meaning:** No definitions are given by Oliver in the quotes read; the gloss is dictionary-level (that is why this is LOW on 'his meaning').

#### bid ask spread / spread

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** The gap between best bid and best ask.
- **In Oliver's usage:** Wide spread plus slippage is a cost he warns about ('而ENPH 仲要大價得黎勁slippage 同大spread'); a thin or thick book is described in Cantonese (密盤, 厚).
- **Example:** "而ENPH 仲要大價得黎勁slippage 同大spread" (EV-R-20250523-004-a, 2025-05-22)
- **Example:** "除左spread 你仲要望佢滑價" (EV-S-20251016-004-a, 2025-10-16)
- **First and last use (training period):** 2024-09-05 to 2025-06-02 (20 Oliver evidence records on 16 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-ORDER-TECHNIQUE`
- **Ambiguity or change of meaning:** 28 Oliver records on 22 dates. See 滑價.

#### in play

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** A stock with a catalyst and heavy volume today.
- **In Oliver's usage:** Selection filter: 'tier A mean A+++ stock in play'; a student-room remark by Oliver says RVOL is used to know clearly that a stock is really in play. A stock can slip from in play to not ('已經由in play 去到變到而家唔係太in play').
- **Example:** "tier A mean A+++ stock in play" (EV-R-20250522-007-a, 2025-05-21)
- **Example:** "RVOL 用黎for 明確知道D 股票真係in play" (EV-S-20250925-027-a, 2025-09-25)
- **First and last use (training period):** 2024-10-09 to 2025-09-25 (6 Oliver evidence records on 5 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-RELATIVE-STRENGTH`, `MOD-VOLUME-SPIKE`
- **Ambiguity or change of meaning:** 6 Oliver records on 5 dates. The RVOL quote is in the student room (author OLIVER).

#### RVOL (relative volume)

- **Language:** Abbreviation · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Volume relative to the usual volume for that stock.
- **In Oliver's usage:** 'Every upmove with High RVOL'; used to confirm a stock is in play.
- **Example:** "every upmove with High RVOL" (EV-R-20241017-016-a, 2024-10-16)
- **First and last use (training period):** 2024-10-16 to 2025-09-25 (3 Oliver evidence records on 3 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-VOLUME-SPIKE`
- **Ambiguity or change of meaning:** The threshold for 'high' is not stated (UNKNOWN).

#### vol spike / volume contraction

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** A sudden burst of volume / volume drying up.
- **In Oliver's usage:** Breakout needs a 'vol spike'; VCP and ANTI need contraction ('Vol contraction', 'low vol bounce').
- **Example:** "don't forget the vol spike" (EV-R-20250607-018-a, 2025-06-06)
- **Example:** "VCP 1 Strong upmove, 2 Vol contraction 3 Small pullback compared to upmove 4 Breakout with vol" (EV-R-20240912-003-a, 2024-09-11)
- **First and last use (training period):** 2024-09-11 to 2025-10-08 (17 Oliver evidence records on 13 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-VOLUME-SPIKE`, `MOD-LOW-VOLUME`

#### float / low float

- **Language:** English trading term (platform data) · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Number of shares available to trade.
- **In Oliver's usage:** Low float with a crowd makes a pattern 'far more powerful'; float is also on the scanner columns ('show4=Float').
- **Example:** "不過low float 夾埋人個威力勁好多" (EV-R-20241016-006-a, 2024-10-15)
- **First and last use (training period):** 2024-10-15 to 2025-10-31 (30 Oliver evidence records on 16 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-LOW-FLOAT`
- **Ambiguity or change of meaning:** 35 Oliver records mention 'float'; they include scanner URLs, so the count overstates trading comments.

### Execution and orders

#### 2 min bar low / bar low break

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** A break of the previous 1- or 2-minute bar's low (or high).
- **In Oliver's usage:** Oliver's entry trigger and trailing stop: '1min bar low break is the best timing' for capitulation shorts, 'long the 2 min bar high break and target ema' for longs, and 'min bar low for 坐trend' as a trail.
- **Example:** "1min bar low break is the best timing" (EV-R-20241113-004-a, 2024-11-12)
- **Example:** "breakout 5.10 long 然後用min bar low for 坐trend" (EV-R-20250607-010-a, 2025-06-06)
- **First and last use (training period):** 1min bar low break 2024-11-12 to 2024-11-13; 2 min bar high break 2025-04-07 to 2025-07-07; min bar low 2025-06-04 to 2025-06-10 (Strategy_Evolution section 4)
- **Related setups and modifiers:** `MOD-BAR-BREAK-TRIGGER`, `MOD-STOP-RULE`
- **Ambiguity or change of meaning:** The timeframe alternates (CON-084 in Strategy_Evolution). The raw label 'min bar low' is probably '2min bar low' (INFERRED).

#### bar stop

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Exit when price takes out the prior bar's low (or high).
- **In Oliver's usage:** Oliver says he should have 'just let the bar stop for me' instead of closing early.
- **Example:** "i should just let the bar stop for me" (EV-R-20251008-040-a, 2025-10-07)
- **First and last use (training period):** 2025-10-07 to 2025-10-07 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-STOP-RULE`
- **Ambiguity or change of meaning:** One use (2025-10-07). Related to the S/ST/T chart marks.

#### scalp

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** A quick small-profit trade.
- **In Oliver's usage:** Oliver scalps when the setup is not good enough to hold: 'easy 350 usd scalp', 'just scalpiing the breakout'. After a bad open he may only 'scalp some easy chop with small size'.
- **Example:** "I just want to scalp some" (EV-R-20241004-013-a, 2024-10-03)
- **Example:** "MLGO is just scalpiing the breakout" (EV-R-20250617-008-a, 2025-06-16)
- **First and last use (training period):** 2024-08-21 to 2025-10-08 (31 Oliver evidence records on 23 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-SCALP`
- **Ambiguity or change of meaning:** 31 Oliver records on 23 dates. 'Scalp' is about hold time and size, not a setup.

#### chase

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Entering after the move has started.
- **In Oliver's usage:** Warned against when an over-extended run hits support/resistance ('don't chase ... 90% lose'); he also names deliberate chases ('0.55 chase short', 'chase long' after a break).
- **Example:** "any over extended run into S/R level, don't chase ... 90% lose" (EV-R-20251016-030-a, 2025-10-15)
- **Example:** "0.56 alert ... 0.55 chase short" (EV-R-20251010-012-a, 2025-10-09)
- **First and last use (training period):** 2025-01-29 to 2025-10-29 (22 Oliver evidence records on 18 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-CHASE`
- **Ambiguity or change of meaning:** Both a mistake word and a deliberate tactic; see the entry for 追. The '90%' is Oliver's stated figure, not verified here.

#### alert

- **Language:** English trading term (platform feature) · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** A price alert set to trigger when a level is touched.
- **In Oliver's usage:** Oliver sets alerts instead of watching a screen ('set alert 5.09', '0.56 alert') and notes when a break 'alert trigger' arrives in seconds.
- **Example:** "然後pullback 落返黎, 我就set alert 5.09" (EV-R-20250607-008-a, 2025-06-06)
- **Example:** "so I alert 2.50 for Second day Breakdown , Trend continuation" (EV-R-20240826-007-a, 2024-08-23)
- **First and last use (training period):** 2024-08-23 to 2025-10-15 (31 Oliver evidence records on 24 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-ALERT-PLAN`

#### mon (monitor)

- **Language:** Abbreviation (English) · **Basis for Oliver's meaning:** INFERRED · LOW
- **Gloss:** Watch a stock without trading it.
- **In Oliver's usage:** 'i won't mon smmt at open ... i just set alert' means he will not monitor it at the open.
- **Example:** "i won't mon smmt at open" (EV-R-20250426-020-a, 2025-04-25)
- **First and last use (training period):** not computed (no stable text pattern); dates of the examples above: 2025-04-25 to 2025-04-25
- **Ambiguity or change of meaning:** UNCLEAR as an abbreviation; read as 'monitor' (INFERRED from the sentence). Month narratives gloss it the same way, but that is not independent.

#### re-entry / flip (反手)

- **Language:** English trading term and Cantonese · **Basis for Oliver's meaning:** OBSERVED · LOW
- **Gloss:** Reverse or re-enter after an exit.
- **In Oliver's usage:** '反手' is reversing the position at a level ('去到上一日support 反手'); the taxonomy also covers re-short and re-buy.
- **Example:** "UPS breakdown pre market low short, 去到上一日support 反手" (EV-R-20250201-003-a, 2025-01-31)
- **First and last use (training period):** 2025-01-31 to 2025-01-31 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-FLIP`
- **Ambiguity or change of meaning:** One use for 反手 (2025-01-31).

#### half / full size / cut down

- **Language:** English trading term · **Basis for Oliver's meaning:** OBSERVED · MEDIUM
- **Gloss:** Position-size words.
- **In Oliver's usage:** 'full size and hold half into halt', 'I eat half 46.20', 'cut down to 3.6k': he sizes down or scales out in steps rather than all at once.
- **Example:** "full size, and hold half into halt" (EV-R-20250516-021-a, 2025-05-15)
- **Example:** "i cut down to 3.6k and eat 7.05" (EV-R-20250301-030-a, 2025-02-28)
- **First and last use (training period):** 2024-11-06 to 2025-10-07 (15 Oliver evidence records on 10 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-EXIT-RULE`, `MOD-ADD-SIZE`
- **Ambiguity or change of meaning:** 'Eat' here is the English use of 食 (take profit); see 食.

#### market order

- **Language:** English trading term · **Basis for Oliver's meaning:** OBSERVED · LOW
- **Gloss:** An order filled immediately at the best price.
- **In Oliver's usage:** Oliver describes the tape sign of a seller dumping with a market order after pressing the ask through one ECN; in 2024-12 he used a market long and was filled at a poor price (秒斬).
- **Example:** "最後見到佢頂唔順一野market order sell 哂所有貨" (EV-R-20250716-036-a, 2025-07-15)
- **Example:** "由於我立即mkt long, 佢都係比94.5 我, 所以我秒斬了" (EV-R-20241210-013-a, 2024-12-09)
- **First and last use (training period):** 2025-07-15 to 2025-07-15 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-ORDER-TECHNIQUE`
- **Ambiguity or change of meaning:** 'mkt' is his abbreviation (one record).

#### SSR (short sale restriction)

- **Language:** Abbreviation · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Rule that limits short selling after a large fall.
- **In Oliver's usage:** Oliver says SSR limits sizing so a short is 'almost impossible to get enough share in SSR mode'; a long is 'not limited by SSR mode'.
- **Example:** "almost impossible to get enough share in SSR mode" (EV-R-20250830-009-a, 2025-08-29)
- **Example:** "this is A+ long trade, because the sizing will not limited by SSR mode" (EV-R-20251030-015-a, 2025-10-29)
- **First and last use (training period):** 2024-12-14 to 2025-10-29 (4 Oliver evidence records on 4 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-SSR`
- **Ambiguity or change of meaning:** Four dates (2024-12-14 to 2025-10-29). It is also a ticker-like token in narratives; the rule meaning is the one Oliver uses. See Strategy_Evolution KR-1107.

### Risk and sizing

#### size up / size big

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Increase position size.
- **In Oliver's usage:** Oliver's stated edge-based approach: find my strengths and keep sizing up; with vol capitulation 'i can size up bigger than just normal rubbish turn'; on days with few A+ opportunities he does not size big.
- **Example:** "找出我的強項, 然後繼續不斷size up" (EV-R-20241226-003-a, posted 2024-12-26 HKT)
- **Example:** "Today not many A+ opp for me to really size big" (EV-R-20240913-001-a, 2024-09-12)
- **First and last use (training period):** 2024-09-12 to 2025-09-29 (11 Oliver evidence records on 10 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-ADD-SIZE`
- **Ambiguity or change of meaning:** Sizing emphasis: 'size up my strengths' (2024-12) and 'control the drawdown' (2025-11), see KR-1118 in Strategy_Evolution. Actual share numbers are not generalised here.

#### tier A / max stop

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** A grade of stock quality that sets the maximum stop for the day.
- **In Oliver's usage:** 'tier A mean A+++ stock in play'; with many tier-A stocks he writes 'max stop =A' on the watchlist.
- **Example:** "tier A mean A+++ stock in play" (EV-R-20250522-007-a, 2025-05-21)
- **Example:** "if i think many tier A stock ... i will say max stop =A" (EV-R-20250501-003-a, 2025-04-30)
- **First and last use (training period):** 2025-04-30 to 2025-10-07 (4 Oliver quotes on 3 dates)
- **Ambiguity or change of meaning:** UNCLEAR what the letter 'A' means as a stop (a size unit or a price amount). CON-324. 'Tier' here is not the 'Tier 1' of Tier 1 gap.

#### stop / true stop (ST)

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** The price at which a trade is wrong.
- **In Oliver's usage:** In his chart legend: S = short, ST = true stop for the position (bar high), T = initial target. Stops are placed at the structure (bar high or low), commonly 'risk 0.02' in thin names.
- **Example:** "S= short ST= true stop for position(bar high) T= initial target" (EV-R-20250107-047-a, 2025-01-06)
- **Example:** "基本上我入親既位都係直接risk 0.02" (EV-R-20241030-025-a, 2024-10-29)
- **First and last use (training period):** 2024-08-19 to 2025-10-20 (65 Oliver evidence records on 47 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-STOP-RULE`
- **Ambiguity or change of meaning:** KR-1104 in Strategy_Evolution records that the stop sits at the trigger structure. The 1-minute versus 2-minute bar low is CON-084.

#### 止蝕 (stop loss)

- **Language:** Cantonese / Traditional Chinese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Stop loss.
- **In Oliver's usage:** Used as a plain stop-loss word: '可能71x 止蝕' and '如果止蝕好近 ... 輸9硬 ... 除非你放stop 28, which is not my style'. Oliver mixes it with English 'stop'.
- **Example:** "可能71x 止蝕" (EV-R-20241016-020-a, 2024-10-15)
- **Example:** "除非你放stop 28 , which is not my style" (EV-R-20251016-017-a, 2025-10-15)
- **First and last use (training period):** 2024-10-15 to 2025-10-15 (2 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-STOP-RULE`
- **Ambiguity or change of meaning:** Two uses only (2024-10-15, 2025-10-15). English 'stop' is far more common.

#### drawdown

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** A fall from a peak in the account.
- **In Oliver's usage:** Used in 2025-11 as a personal rule: 'control my drawdown 1.5k->500 then i trun off my computer early'.
- **Example:** "this month still negative 2k so that I control my drawdown 1.5k->500 then i trun off my computer early" (EV-R-20251113-002-d, 2025-11-12)
- **First and last use (training period):** 2025-11-12 to 2025-11-12 (2 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Two records on 2025-11-12 only. The dollar figures belong to his own account and are not generalised.

#### EV (expected value)

- **Language:** Abbreviation · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** The average result expected from a trade.
- **In Oliver's usage:** 'highest EV 1>2>3' ranks Anti entry spots; 'Every concept is the same , also EV stuff only'; 'EV mindset' is a 2024-12 goal.
- **Example:** "for the entry 1,2,3 ... highest EV 1>2>3" (EV-R-20250122-034-a, 2025-01-21)
- **Example:** "Every concept is the same , also EV stuff only" (EV-R-20251119-002-a, 2025-11-18)
- **First and last use (training period):** 2024-11-05 to 2025-11-24 (19 Oliver evidence records on 17 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-EV`
- **Ambiguity or change of meaning:** Not the same as 'EV-' evidence IDs. 19 Oliver quotes on 17 dates; no calculation is given in these quotes.

#### breakeven

- **Language:** English trading term · **Basis for Oliver's meaning:** OBSERVED · MEDIUM
- **Gloss:** Exit at the entry price.
- **In Oliver's usage:** '放Breakeven' a part of the position ('200 放Breakeven 落返16.2x 走哂'); 'when i short, it didn't drop, i breakeven'.
- **Example:** "when i short, it didn't drop, i breakeven" (EV-R-20240830-006-a, 2024-08-29)
- **First and last use (training period):** 2024-08-21 to 2025-06-25 (10 Oliver evidence records on 7 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-EXIT-RULE`

#### liq / slippage / 滑價

- **Language:** English trading term and Cantonese · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Liquidity limits and the cost of poor fills.
- **In Oliver's usage:** When size grows above the liquidity on offer, 'spread and slippage' cost money; he advises beginners not to bother until 7,000 to 10,000 shares.
- **Example:** "開始打大左後, 一定要先留意liq , 如果打大過liq provided, 會勁易好快硬食差價同滑價輸好多" (EV-R-20250305-002-a, 2025-03-04)
- **Example:** "1k 損失基本上黎自 自己係大spread 大slippage 既股票上" (EV-R-20250523-007-a, 2025-05-22)
- **First and last use (training period):** 2024-09-05 to 2025-10-16 (19 Oliver evidence records on 16 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** 19 Oliver quotes on 16 dates (2024-09-05 to 2025-10-16). 'liq' is Oliver's shorthand for liquidity (INFERRED from the sentence).

#### 5050

- **Language:** English slang · **Basis for Oliver's meaning:** OBSERVED · LOW
- **Gloss:** An even split, such as a 50% chance or an even long/short stance.
- **In Oliver's usage:** 'may be 5050' (how much of a win was luck) and 'i hold 5050 both side long and short' (bias).
- **Example:** "may be 5050" (EV-R-20240827-011-a, 2024-08-26)
- **Example:** "i hold 5050 both side long and short" (EV-R-20250501-034-a, 2025-04-30)
- **First and last use (training period):** 2024-08-26 to 2025-11-10 (3 Oliver evidence records on 3 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Three uses on three dates; the second is about directional bias, the first about luck.

### Review, grading and psychology

#### A+ / A++ / A+++

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Oliver's top grades for a setup, stock or day.
- **In Oliver's usage:** 'A+' started in 2024-08 as a hindsight tag ('A+ Breakout'), became a sizing grade from 2024-09-12 ('not many A+ opp for me to really size big'), and is still in use in 2025-10. A++ and A+++ are stronger grades ('tier A mean A+++').
- **Example:** "Today not many A+ opp for me to really size big" (EV-R-20240913-001-a, 2024-09-12)
- **Example:** "A++ MSTR... daily capi = smci trade..." (EV-R-20241122-008-a, 2024-11-21)
- **First and last use (training period):** a+ 2024-09-12 to 2025-10-08; a++ 2024-11-18 to 2025-05-21 (Strategy_Evolution section 4)
- **Related setups and modifiers:** `MOD-GRADE-A-PLUS`, `MOD-GRADE-A`
- **Ambiguity or change of meaning:** Hindsight tag versus pre-trade grade: CON-324. The criteria for A+ are not stated in one sentence; A+ capitulation = 'running higher, more vol, move more' (EV-R-20250123-017-a).

#### C setup / C grade / not my A setup

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Low-grade setup, trade or day.
- **In Oliver's usage:** 'this also not my A setup ... because capitulation not enough'; a day can be 'C grade'; the C setups add up slowly ('至於我賺果1.2k 純粹係所有C setup 慢慢加埋').
- **Example:** "as you can see, this also not my A setup ... because capitulation not enough" (EV-R-20250123-015-a, 2025-01-22)
- **Example:** "today pre market is C grade" (EV-R-20250603-002-a, 2025-06-02)
- **First and last use (training period):** c setup 2025-03-20 to 2025-05-23 (Strategy_Evolution section 4)
- **Related setups and modifiers:** `MOD-GRADE-C`, `MOD-OFF-PLAYBOOK`
- **Ambiguity or change of meaning:** Grades B and C appear rarely (6 and 19 label hits) against A+ (75).

#### easy money / easy play

- **Language:** English slang / English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** The clearest, simplest opportunity; also what he would call a layup.
- **In Oliver's usage:** A tag he gives the day's best, simplest trade in review ('Easy money IONQ Bouncy ball'; 'Easy Play: Opening Drive to pre market resistance Short'); also his reminder that 'easy money' need not mean large profit, only little loss.
- **Example:** "Easy Play: Opening Drive to pre market resistance Short" (EV-R-20241004-002-a, 2024-10-03)
- **Example:** "easy money 唔一定要賺好多好多, 但至少唔好輸得多" (EV-R-20250709-012-a, 2025-07-08)
- **First and last use (training period):** easy play 2024-10-03 to 2025-01-30; easy money 2024-09-20 to 2025-10-21 (Strategy_Evolution section 4)
- **Related setups and modifiers:** `MOD-EASY`
- **Ambiguity or change of meaning:** 'Easy' is Oliver's judgement for himself ('my easy not = your easy', EV-R-20241220-044-a), not a universal grade.

#### tough money / not easy

- **Language:** English slang · **Basis for Oliver's meaning:** INFERRED · LOW
- **Gloss:** A hard trade, possibly still worth taking.
- **In Oliver's usage:** 'Tough money IONQ daily breakdown'; 'ASPI Short report capitulation: tough money don't learn'. Month narratives read it as difficult but profitable; Oliver's own sense is UNCLEAR.
- **Example:** "Tough money IONQ daily breakdown" (EV-R-20241119-027-a, 2024-11-18)
- **Example:** "tough money don't learn" (EV-R-20241127-005-a, 2024-11-26)
- **First and last use (training period):** 2024-11-18 to 2024-11-26 (2 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-TOUGH`
- **Ambiguity or change of meaning:** Two uses (2024-11-18, 2024-11-26). 'Tough day' (EV-R-20241024-001-a, 一開始Tough day) is a different phrase for a day type.

#### best opp / most powerful play / play of the day

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** The best opportunity of the day, named in review.
- **In Oliver's usage:** Hindsight naming of the day's best trade: 'Most powerful Play: UPC Capitulation' (2024-08-20), 'Best opp is IONQ capitulation turn' (2024-11-12), 'play of the day OTLK Breakout' (2025-08-28).
- **Example:** "Best opp is IONQ capitulation turn" (EV-R-20241113-002-a, 2024-11-12)
- **Example:** "play of the day OTLK Breakout" (EV-R-20250829-002-a, 2025-08-28)
- **First and last use (training period):** best opp 2024-09-13 to 2025-07-17; most powerful play 2024-08-20; play of the day 2025-08-12 to 2025-08-28 (Strategy_Evolution section 4)
- **Related setups and modifiers:** `MOD-BEST-OPP`
- **Ambiguity or change of meaning:** Written after the session, so it is a retrospective grade, not evidence of what he planned. EV-R-20240914-003-a: 'best opp' named by 馬後炮 even on a losing day.

#### on9 / on99

- **Language:** Cantonese slang (Cantonese with English) · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Idiotic; a foolish trade or action.
- **In Oliver's usage:** Self-criticism or criticism of a trade: 'on9 trade' for a pullback in a weak stock, 'so on9 I cut profit all ... without any reason'. 'On99' is the same word with a repeated 9.
- **Example:** "don't call it pullback trade, call it on9 trade" (EV-R-20250117-014-a, 2025-01-16)
- **Example:** "so on9 I cut profit all near 13.25 without any reason" (EV-R-20250213-018-a, 2025-02-12)
- **First and last use (training period):** 2024-11-05 to 2025-10-28 (15 Oliver evidence records on 13 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-OFF-PLAYBOOK`
- **Ambiguity or change of meaning:** Crude Cantonese slang; the literal glossing is vulgar, so 'idiotic' is used here. 15 Oliver records on 13 dates, 2024-11-05 to 2025-10-28.

#### FOMO

- **Language:** Abbreviation / English slang · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Fear of missing out.
- **In Oliver's usage:** On 2025-10-15 he calls one trade a very bad fomo (好差既fomo) and says his overall bias affected his intraday decision.
- **Example:** "我做左個好差既fomo" (EV-R-20251016-014-a, 2025-10-15)
- **Example:** "my overal bias affect my intraday decision make me fomo" (EV-R-20251016-033-a, 2025-10-15)
- **First and last use (training period):** 2025-10-15 to 2025-10-15 (3 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-CHASE`
- **Ambiguity or change of meaning:** All three Oliver uses are on 2025-10-15.

#### playbook

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** The set of setups Oliver considers his own.
- **In Oliver's usage:** 'Not in my playbook' marks outside material (SMB 'big dog' setups) and 'this is outside my playbook' marked the daily over-extended stock in 2024-09. 'Capitulation is lance top number one pnl playbook' uses the word for Lance's method.
- **Example:** "they are not in my playbook , also not in my trade idea" (EV-R-20250214-010-a, 2025-02-13)
- **Example:** "capitulation is lance top number one pnl playbook" (EV-R-20250725-015-a, 2025-07-24)
- **First and last use (training period):** 2024-08-22 to 2025-11-24 (23 Oliver evidence records on 20 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-OFF-PLAYBOOK`, `MOD-THIRD-PARTY`
- **Ambiguity or change of meaning:** 'Playbook' also names a student's list of trades (offer of review of 'you guys playbook', EV-S-20250116-005-a). Do not read as a fixed rulebook.

#### Day 1 / Day 2 / Day 3 (day count)

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Days since the triggering event.
- **In Oliver's usage:** Day 1 is the event or breakout day; day 2 follows; day 3 is the next. 'day 2 跌得仲多過day 1' counts a decline; 'gap up above day 1 high' counts a gap.
- **Example:** "KDP 連續跌左兩日, day 2 跌得仲多過day 1" (EV-R-20250828-002-a, 2025-08-27)
- **Example:** "this is Day 2, gap up above day 1 high" (EV-R-20240926-017-a, 2024-09-25)
- **First and last use (training period):** 2024-08-23 to 2025-11-13 (63 Oliver evidence records on 36 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-DAY-1`, `MOD-DAY-2`, `MOD-DAY-3`; [SET-SECOND-DAY-PLAY](Setups/SET-SECOND-DAY-PLAY.md)
- **Ambiguity or change of meaning:** Which day is the 'attack' day (day 1 or day 2) differs by date: CON-081 in Strategy_Evolution.

#### bias / short bias / long bias

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Oliver's directional leaning before the trade.
- **In Oliver's usage:** 'when you form the short bias ... then the breakdown support is easy to spot'; he can hold two biases ('BURU bounce with news ... i have 2 bias, long and short'); a bias can mislead ('my overal bias affect my intraday decision').
- **Example:** "i have 2 bias, long and short" (EV-R-20251023-003-a, 2025-10-22)
- **Example:** "when you form the short bias ... then the breakdown support is easy to spot" (EV-R-20250108-008-a, 2025-01-07)
- **First and last use (training period):** 2024-10-03 to 2025-10-31 (28 Oliver evidence records on 18 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-BIAS`
- **Ambiguity or change of meaning:** 28 Oliver quotes on 18 dates. Bias is formed from the daily chart and premarket; it is a preparation tool, not a rule to ignore the tape.

### Platforms and tools

#### DAS (DAS Trader)

- **Language:** Platform · **Basis for Oliver's meaning:** INFERRED · MEDIUM
- **Gloss:** The order-entry and charting platform Oliver trades on.
- **In Oliver's usage:** Oliver complains that 'the das' lags during a trading day, which implies he trades on it (INFERRED); a student-room post says Hong Kong clients can link DAS and kinfo only through an international account.
- **Example:** "this is my main trade later day, the das still crazy lag" (EV-R-20250408-012-d, 2025-04-07)
- **Example:** "Only international can link das and kinfo" (EV-S-20251022-005-a, posted 2025-10-22 HKT)
- **First and last use (training period):** 2025-04-07 to 2025-10-22 (2 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Two Oliver quotes name DAS; chart records identify DAS from its window style, which is separate evidence (Chart_Analysis).

#### ECN / fake ECN (ACB)

- **Language:** Abbreviation / platform · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** An electronic venue that posts quotes and prints.
- **In Oliver's usage:** Oliver watches which venue a seller uses (a seller using the same ECN to keep pressing the ask down) and calls ACB a 'fake ecn' when it appears on the tape.
- **Example:** "I check back the tape ... again, this ACB fake ecn" (EV-R-20250114-003-a, 2025-01-13)
- **Example:** "首先你要spot 到一個seller 用緊同一個ECN 不斷壓個ask 落黎" (EV-R-20250716-036-a, 2025-07-15)
- **First and last use (training period):** 2024-12-15 to 2025-01-13 (3 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-ORDER-TECHNIQUE`
- **Ambiguity or change of meaning:** The meaning of 'fake' is not explained (UNCLEAR). The 'refresh ecn' technique is in the tape group.

#### TD

- **Language:** Abbreviation (broker, INFERRED) · **Basis for Oliver's meaning:** INFERRED · LOW
- **Gloss:** A broker Oliver uses that can block shorts.
- **In Oliver's usage:** Said when a short was impossible: 'TIGR (TD not allow to short)', 'TD so early become can't short WOLF'.
- **Example:** "TIGR (TD not allow to short )" (EV-R-20241015-004-a, 2024-10-14)
- **Example:** "only bad thing is TD so early become can't short WOLF" (EV-R-20250522-008-a, 2025-05-21)
- **First and last use (training period):** 2024-10-14 to 2025-10-22 (5 Oliver evidence records on 5 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** UNCLEAR what 'TD' stands for; read as his broker from the sentences (INFERRED). TIGR is a ticker, not a platform, in the first quote. Five Oliver records on five dates.

#### kinfo stat

- **Language:** Platform · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** A statistics tool Oliver names for his trade history.
- **In Oliver's usage:** He cites its figures ('原來我做long 多過short'); the tool links to DAS for international clients.
- **Example:** "from kinfo stat ... 原來我做long 多過short @@" (EV-R-20250208-040-a, 2025-02-07)
- **First and last use (training period):** 2025-02-07 to 2025-10-22 (3 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Three records on two dates. What it measures beyond long/short split is not stated.

#### Hammerstone

- **Language:** Platform (news source, UNCLEAR) · **Basis for Oliver's meaning:** INFERRED · LOW
- **Gloss:** A product Oliver criticises for speed or completeness.
- **In Oliver's usage:** '垃圾hammerstone 就係無' and 'hammerstone 已經好快, 都係慢少少'; read as a news or data feed from context.
- **Example:** "垃圾hammerstone 就係無" (EV-R-20250711-021-a, 2025-07-10)
- **Example:** "其實hammerstone 已經好快, 都係慢少少" (EV-R-20251029-010-a, 2025-10-28)
- **First and last use (training period):** 2025-07-10 to 2025-10-28 (2 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** UNCLEAR what it is: two uses in 2025-07 and 2025-10; the 2025-07 context concerns a news provider that is always late (EV-R-20250711-029-a). Month narratives also call it unverified.

#### scanner / scan

- **Language:** English trading term (platform feature) · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** A screen that lists stocks meeting set conditions.
- **In Oliver's usage:** Oliver says he will cover scanners in a monthly review; student-room links carry scan names such as 'Capitulation Upside'. He says he has never used thinkorswim's scanner.
- **Example:** "我下個月monthly review 講一講scanner" (EV-S-20250926-004-a, 2025-09-26)
- **Example:** "thinkorswim 既Scanner 我唔識 ... 無試過" (EV-S-20251001-019-a, 2025-09-30)
- **First and last use (training period):** 2024-12-30 to 2025-09-30 (6 Oliver evidence records on 5 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Six Oliver records on five dates. The saved 'Capitulation Upside/Downside' scans appear as URLs (EV-S-20241231-001-b, -c), which also contain column codes such as RV, TV and U5DP; those codes are not explained (UNKNOWN).

#### trading sim / replay

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Re-watching the session in a simulator.
- **In Oliver's usage:** Oliver reviews misses in the simulator ('我開返trading sim 重睇返我miss 左D 乜').
- **Example:** "我開返trading sim 重睇返我miss 左D 乜" (EV-R-20241218-022-a, 2024-12-17)
- **First and last use (training period):** 2024-11-04 to 2025-10-14 (3 Oliver evidence records on 3 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Three records on three dates.

#### watchlist

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** The short list of stocks he plans to watch.
- **In Oliver's usage:** Premarket picks ('beke is one I said in pre market watchlist'); stocks to revisit after a pullback or consolidation.
- **Example:** "beke is one I said in pre market watchlist" (EV-R-20241008-017-a, 2024-10-07)
- **Example:** "watchlist 佢地 ... 然後等之後pullback 或consolidation 睇下有無機會" (EV-R-20251125-036-a, 2025-11-24)
- **First and last use (training period):** 2024-10-07 to 2025-11-24 (10 Oliver evidence records on 10 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Selection rules are in Stock_Selection, not here.

#### news provider / Reuters Eikon

- **Language:** English trading term · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Source of headlines.
- **In Oliver's usage:** Oliver says that a provider that is always late means 'gg' and that he would switch to Reuters Eikon.
- **Example:** "我應該會轉去用reuters eikon" (EV-R-20250711-029-a, 2025-07-10)
- **First and last use (training period):** 2025-07-10 to 2025-07-10 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** One use (2025-07-10).

#### Lance (outside trader)

- **Language:** Proper name (cited method source) · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** A trader whose material Oliver studies and attributes.
- **In Oliver's usage:** Oliver names Lance for the back-side turn (daily bar break), 'short every possible break', and capitulation charts; he says capitulation is 'lance top number one pnl playbook'. The glossary names him only as a cited source.
- **Example:** "from lance point of view, daily bar break = back side = real turn" (EV-R-20241220-010-a, 2024-12-19)
- **Example:** "example of lance capi charts" (EV-R-20250212-013-a, 2025-02-11)
- **First and last use (training period):** 2024-10-02 to 2025-10-20 (68 Oliver evidence records on 43 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-THIRD-PARTY`
- **Ambiguity or change of meaning:** 68 Oliver records on 43 dates (2024-10-02 to 2025-10-20). Lance's own charts carry other dates and are not Oliver's trades. Other cited sources: Steven Dux (bounce short), SMB (back through open, 'big dog' setups), james (stage 1234).

### Cantonese and Chinese expressions

#### 琴日

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Yesterday.
- **In Oliver's usage:** Oliver writes 琴日 (the same idea is written 昨天 in one post) as 'yesterday'. In posts made after a US session closes, it can mean the day before the day under review, or the review day itself (CON-323).
- **Example:** "琴日頭一分鐘因為呢個mistake 一下輸1.2k" (EV-R-20250305-003-a, 2025-03-04)
- **Example:** "琴日1.10 勁撚大沽壓" (EV-R-20250717-016-a, 2025-07-16)
- **First and last use (training period):** 2024-09-25 to 2025-11-24 (26 Oliver evidence records on 21 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** 26 Oliver records on 21 dates. Do not convert to a trading date without checking the surrounding date header; see CON-323.

#### 食 (eat)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Literally 'eat'; used for taking profit and for absorbing.
- **In Oliver's usage:** Most often 'take the profit' ('我都係好快食左', 'eat 7.05'); 食哂D red print is a buyer absorbing the red prints; 食7格 is taking seven ticks; 食中 can mean 'caught' (a flush) and may be adverse.
- **Example:** "我都係好快食左" (EV-R-20241030-020-a, 2024-10-29)
- **Example:** "hint: Buyer hold and 食哂D red print" (EV-R-20241127-025-a, 2024-11-26)
- **Example:** "其實絕對可以拎100k 食7格, 然後7k usd 走人" (EV-R-20250523-018-a, 2025-05-22)
- **First and last use (training period):** 2024-10-21 to 2025-10-09 (17 Oliver evidence records on 13 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** 17 Oliver records on 13 dates (substring match including 食哂, 食中). Several senses: CON-322. English 'eat' in Oliver's English is the same word used the same way.

#### 食哂 / 走哂 (all of it)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Took all / got out of all.
- **In Oliver's usage:** 哂 marks 'all'. '0.81 食哂' = took all the profit at 0.81; '10.20 走哂' = exited the whole position at 10.20; '唔對路就走哂' = leave all once it is not going right.
- **Example:** "long 0.81 , 0.82 唔對路就走哂, 再急跌去到0.80 再long , 0.81 食哂" (EV-R-20250708-016-a, 2025-07-07)
- **Example:** "8.9 long, 10.00 halt, 一開沖上10.70 好快回落,  10.20 走哂" (EV-R-20250520-014-a, 2025-05-19)
- **First and last use (training period):** 2024-11-11 to 2025-07-07 (5 Oliver evidence records on 4 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** 食哂 three records, 走哂 four. Note that in 食哂D red print the 哂 means 'all of the prints', not 'all my position'.

#### 炒 (to trade actively)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Literally 'stir-fry'; to trade or speculate actively.
- **In Oliver's usage:** '炒到1030' (trade until 10:30), 我炒法 (my ways of trading), 當炒股 (stocks currently being speculated on). Not a specific setup.
- **Example:** "平時係我炒到1030 都限制自己" (EV-R-20250714-012-a, 2025-07-11)
- **Example:** "呢D 算係我咁多個炒法入面最最最簡單" (EV-R-20250607-013-a, 2025-06-06)
- **First and last use (training period):** 2024-10-01 to 2025-10-22 (18 Oliver evidence records on 16 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** 18 Oliver records on 16 dates. See the trading-window question (10:30 versus 1:30) in Strategy_Evolution CON-083.

#### 打 (to trade or enter)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Literally 'hit'; to enter or trade a position, or to break.
- **In Oliver's usage:** '打4萬股' (trade 40,000 shares), '打大' (trade bigger), '打反彈' (play the bounce), 打穿 (break through), 打stop (get stopped). Context decides which.
- **Example:** "好似只係打4萬股, 但都要一秒輸1k" (EV-R-20251010-020-a, 2025-10-09)
- **Example:** "所以我一開始mainly 都係打反彈" (EV-R-20250128-007-a, 2025-01-27)
- **Example:** "唔洗幾十秒alert trigger 仲要一野打穿" (EV-R-20251016-012-a, 2025-10-15)
- **First and last use (training period):** 2024-08-26 to 2025-10-28 (61 Oliver evidence records on 43 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** 61 Oliver records on 43 dates (substring match; includes compounds and some false positives such as 打算). 'Quantity' use (打N萬股) and 'break' use (打穿) differ.

#### 打反彈 / 捉capi (trade the bounce / catch the capitulation)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Trade the bounce; try to catch the capitulation.
- **In Oliver's usage:** '我打反彈通常有兩個setup' names the bounce trades; 捉capi is an attempt to catch the exact top or bottom, with the note that it may not fall smoothly afterwards.
- **Example:** "我打反彈通常有兩個setup" (EV-R-20240827-006-a, 2024-08-26)
- **Example:** "仲有隻LAC 我嘗試捉capi" (EV-R-20241030-020-a, 2024-10-29)
- **First and last use (training period):** 2024-08-26 to 2025-10-09 (4 Oliver evidence records on 4 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** [SET-CAPITULATION](Setups/SET-CAPITULATION.md), [SET-ANTI](Setups/SET-ANTI.md)
- **Ambiguity or change of meaning:** 打反彈 first documented 2024-08-26; 捉capi once (2024-10-29).

#### 追 (chase)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** To chase a move.
- **In Oliver's usage:** '追short' (chase a short), '唔會想再追long' (do not want to chase long again), '追住佢地黎睇' (follow stocks closely). The same word covers 'chase the price' and 'follow', so read context.
- **Example:** "追short" (EV-R-20251029-024-a, 2025-10-28)
- **Example:** "通常呢D 圖, 我都唔會想再追long" (EV-R-20241022-016-a, 2024-10-21)
- **Example:** "我追住佢地黎睇左成個月" (EV-S-20241231-004-a, 2024-12-30)
- **First and last use (training period):** 2024-10-21 to 2025-10-28 (14 Oliver evidence records on 10 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-CHASE`
- **Ambiguity or change of meaning:** 14 Oliver records on 10 dates. In the third example (2024-12-30) 追 means 'followed', not 'chased'.

#### 走 / 走人 (exit, leave)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** To leave a position, or to leave the market.
- **In Oliver's usage:** '7k usd 走人' is leaving with a result; '盡早走' is leaving early; 走唔到 means unable to get out.
- **Example:** "7k usd 走人" (EV-R-20250523-018-a, 2025-05-22)
- **Example:** "如果無動力再落我會好alert 任何fail 既機會盡早走" (EV-S-20250612-003-a, posted 2025-06-12 HKT)
- **First and last use (training period):** 2024-10-07 to 2025-10-21 (20 Oliver evidence records on 18 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** 20 Oliver records on 18 dates (substring includes 走哂). 'Cut' in English is used for the same act.

#### 試 / 試下 (try)

- **Language:** Cantonese · **Basis for Oliver's meaning:** OBSERVED · LOW
- **Gloss:** To try something small.
- **In Oliver's usage:** '咪129.71 long stop 129.69 試下lo' is a small test entry; also used in the advice not to try a bounce short unless two conditions occurred (EV-R-20250917-021-a).
- **Example:** "咪129.71 long stop 129.69 試下lo" (EV-R-20250524-005-a, 2025-05-23)
- **First and last use (training period):** 2024-10-07 to 2025-11-03 (16 Oliver evidence records on 14 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** 16 Oliver records on 14 dates; many are 'try' as ordinary speech. No setup meaning.

#### 炸 (blast, dump)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** To blast; a sharp, sudden drop.
- **In Oliver's usage:** A fast flush down: '一秒炸落0.51 take profit', '一野炸落去無bid'. Also used for being hit by it ('食中一下大lot 炸落去').
- **Example:** "0.55 chase short ... 然後一秒炸落0.51 take profit" (EV-R-20251010-012-a, 2025-10-09)
- **Example:** "一野炸落去無bid" (EV-R-20251010-025-a, 2025-10-09)
- **First and last use (training period):** 2024-10-21 to 2025-10-09 (8 Oliver evidence records on 3 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** 8 Oliver records on 3 dates (2024-10-21 to 2025-10-09). Month narratives gloss 'dump / flush'; the quotes agree on 'fast sharp drop'. Direction is always down in the quotes read.

#### 急跌 / 急升 (fast drop / fast rise)

- **Language:** Traditional Chinese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** A rapid fall or rise.
- **In Oliver's usage:** '愈急跌, 反彈既機會愈大' (the faster the fall, the better the bounce chance); '再急跌去到0.80 再long'.
- **Example:** "我覺得愈急跌, 反彈既機會愈大" (EV-R-20250221-009-a, 2025-02-20)
- **First and last use (training period):** 2025-02-20 to 2025-07-17 (5 Oliver evidence records on 3 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Five records for 急跌 on three dates; used as a capitulation-long sign. Applies to the index (spy) as well as stocks in that quote.

#### 原地升 / 45度 (rise in place / rise at 45 degrees)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Rising straight up from where it stood; rising steadily at about 45 degrees.
- **In Oliver's usage:** '佢直接原地升$1' describes a stock rising $1 from the spot without a pullback; '好多股票45度係咁升' describes steady grinding rises during a strong market.
- **Example:** "佢直接原地升$1" (EV-R-20250708-013-a, 2025-07-07)
- **Example:** "但我留意到有好多股票45度係咁升" (EV-R-20241120-003-a, 2024-11-19)
- **First and last use (training period):** 2024-11-19 to 2025-07-07 (3 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-MOMENTUM`
- **Ambiguity or change of meaning:** Each phrase appears on one date (2025-07-07, 2024-11-19).

#### 蚊 (dollar)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Dollar(s).
- **In Oliver's usage:** '41蚊open' = opened at $41; '7百幾蚊' = about $7xx; '一蚊' = one dollar.
- **Example:** "佢41蚊open" (EV-R-20250226-023-a, 2025-02-25)
- **Example:** "spread 住一蚊咁上" (EV-R-20250402-017-a, 2025-04-01)
- **First and last use (training period):** 2024-10-15 to 2025-11-12 (8 Oliver evidence records on 6 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** 8 Oliver records on 6 dates.

#### 格 (tick)

- **Language:** Cantonese · **Basis for Oliver's meaning:** INFERRED · LOW
- **Gloss:** A price step.
- **In Oliver's usage:** '10格都可以食2k' and '食7格' count ticks of profit; '格數型式' means per-share-number form. US tick size is $0.01 for most of these stocks, which is my inference.
- **Example:** "10格都可以食2k" (EV-S-20250105-017-b, posted 2025-01-05 HKT)
- **Example:** "其實絕對可以拎100k 食7格" (EV-R-20250523-018-a, 2025-05-22)
- **First and last use (training period):** 2024-11-07 to 2025-10-21 (5 Oliver evidence records on 5 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** UNCLEAR on tick size per 格 in each quote. Five records on five dates.

#### 拎 / 接 (take, catch)

- **Language:** Cantonese · **Basis for Oliver's meaning:** OBSERVED · LOW
- **Gloss:** 拎 = take or hold (shares); 接 = catch (buy a falling stock).
- **In Oliver's usage:** '拎100k' holds 100,000 shares; '拎唔到貨' cannot get filled; '我既做法係呢到接20' buys at 20 into a drop (catching).
- **Example:** "一開波幾秒拎唔到貨" (EV-R-20241210-009-a, 2024-12-09)
- **Example:** "我既做法係呢到接20" (EV-R-20241016-020-a, 2024-10-15)
- **First and last use (training period):** 2024-09-25 to 2025-11-24 (22 Oliver evidence records on 15 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Substring counts for single characters are inflated by compounds, so none is given. The first example is about being unable to get a fill in the first seconds after the open.

#### 接飛刀 (catching a falling knife)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Buying a stock in free fall.
- **In Oliver's usage:** '接飛刀前, 你要知道本身隻野係強' - before catching a falling knife you must know the stock is strong, know a clear support, and know the tape.
- **Example:** "接飛刀前, 你要知道本身隻野係強" (EV-R-20250716-025-a, 2025-07-15)
- **First and last use (training period):** 2025-07-15 to 2025-07-15 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** [SET-CAPITULATION-LONG](Setups/SET-CAPITULATION-LONG.md)
- **Ambiguity or change of meaning:** One use (2025-07-15), tied to 'not easy trade for beginner'.

#### 夾 (squeeze, join)

- **Language:** Cantonese · **Basis for Oliver's meaning:** INFERRED · LOW
- **Gloss:** Used for being squeezed, or for adding up.
- **In Oliver's usage:** '再比GME 夾一下輸400' (squeezed by GME for a loss); '夾埋人' (low float joined by the crowd).
- **Example:** "晏D 再比GME 夾一下輸400" (EV-R-20250614-004-a, 2025-06-13)
- **Example:** "low float 夾埋人個威力勁好多" (EV-R-20241016-006-a, 2024-10-15)
- **First and last use (training period):** 2024-10-15 to 2025-10-06 (3 Oliver evidence records on 3 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** UNCLEAR: two different senses in two quotes; three records on three dates.

#### 唔洗 (no need)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** No need to.
- **In Oliver's usage:** '唔洗諗一定9沖' (no need to think, just charge); '新手唔洗理住' (beginners need not bother with it).
- **Example:** "呢D 一爆其中一邊, 唔洗諗一定9沖" (EV-R-20250226-023-a, 2025-02-25)
- **Example:** "我覺得新手唔洗理住" (EV-R-20250305-004-a, 2025-03-04)
- **First and last use (training period):** 2025-02-25 to 2025-10-15 (6 Oliver evidence records on 6 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Not related to 洗盤 (shakeout), which does not appear in Oliver's own quotes.

#### 平倉 / 止賺 / 止蝕 (close, take-profit, stop-loss)

- **Language:** Cantonese / Traditional Chinese · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Close a position; take profit; cut a loss.
- **In Oliver's usage:** '已經係咁平倉, 等long 機會' closes positions; '止賺盤' are profit-taking orders (of other participants, in the quote); 止蝕 is a stop loss (see its own entry).
- **Example:** "已經係咁平倉, 等long 機會" (EV-R-20251029-027-a, 2025-10-28)
- **Example:** "朝早頭段止賺盤出黎" (EV-R-20250520-007-a, 2025-05-19)
- **First and last use (training period):** 2025-05-19 to 2025-10-28 (2 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** One record each. In the second quote 止賺盤 appears as selling by earlier holders at the open, not Oliver's own exit.

#### 秒斬 / 打stop (cut in a second, get stopped)

- **Language:** Cantonese with English · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Cut a loss at once; be stopped out.
- **In Oliver's usage:** '所以我秒斬了' after a market long filled at a poor price; '留少部分6.00 打stop' leaves a small part to be stopped at 6.00.
- **Example:** "所以我秒斬了" (EV-R-20241210-013-a, 2024-12-09)
- **Example:** "留少部分6.00 打stop" (EV-R-20241212-021-a, 2024-12-11)
- **First and last use (training period):** 2024-12-09 to 2024-12-11 (2 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** One record each (2024-12-09, 2024-12-11).

#### 9咁 / 9沖 / 9 long (recklessly)

- **Language:** Cantonese slang · **Basis for Oliver's meaning:** INFERRED · MEDIUM
- **Gloss:** Recklessly, indiscriminately, with abandon.
- **In Oliver's usage:** '我見佢升緊時係9咁short 佢' (shorting it recklessly while it was rising); '不斷9 long 博反彈' (not recklessly buying to gamble on a bounce); '一定9沖' (just charge in).
- **Example:** "lesson 就係我見佢升緊時係9咁short 佢" (EV-R-20241001-024-a, 2024-09-30)
- **Example:** "而唔係不斷9 long 博反彈" (EV-R-20241127-015-a, 2024-11-26)
- **First and last use (training period):** 2024-09-30 to 2025-07-09 (8 Oliver evidence records on 8 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Crude slang; the gloss is read from usage (INFERRED). Also '9咁升' in 2024-10-23 means 'rising like crazy' (EV-R-20241024-001-a). '9估' (wild guess) occurs once (EV-R-20241029-014-a). 輸9硬 means losing outright (EV-R-20251016-017-a).

#### 撚 (vulgar intensifier)

- **Language:** Cantonese slang · **Basis for Oliver's meaning:** INFERRED · MEDIUM
- **Gloss:** A vulgar intensifier inside a phrase, like 'damn'.
- **In Oliver's usage:** '最近好撚多capi' (so many capi lately), '好撚難捉' (very hard to catch). It adds emphasis, not content.
- **Example:** "最近好撚多capi" (EV-R-20250711-034-a, 2025-07-10)
- **First and last use (training period):** not computed (no stable text pattern); dates of the examples above: 2025-07-10 to 2025-07-10
- **Ambiguity or change of meaning:** Recorded so that a learner does not read it as a trading term. Crude; do not translate literally.

#### 仆街

- **Language:** Cantonese slang · **Basis for Oliver's meaning:** INFERRED · MEDIUM
- **Gloss:** An exclamation of disaster, like 'damn'.
- **In Oliver's usage:** '仆街, 我做左個好差既fomo' (damn, I made a very bad fomo trade); also '輸到仆街' (lose until finished).
- **Example:** "仆街, 我做左個好差既fomo" (EV-R-20251016-014-a, 2025-10-15)
- **First and last use (training period):** 2025-01-16 to 2025-10-15 (3 Oliver evidence records on 3 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Four Oliver records on three dates; not a trading term.

#### 馬後炮 (hindsight)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Wisdom after the event.
- **In Oliver's usage:** Oliver flags his own reading as 馬後炮: although he lost money that day, in hindsight there were two best opps.
- **Example:** "雖然呢日輸錢,不過馬後炮去睇返都有兩個Best opp" (EV-R-20240914-003-a, 2024-09-13)
- **First and last use (training period):** 2024-09-13 to 2024-09-13 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** One use (2024-09-13); useful as a marker of hindsight evidence.

#### 戰意 / 熄機 / 打和 / 好廢

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Fighting spirit / switch off the machine (stop trading) / draw (a flat day) / pretty useless.
- **In Oliver's usage:** Day-state words: '琴日戰意完全無' (no fighting spirit yesterday, and traded only 600 shares), '11:00 左右熄機' (stopped around 11:00), '打和或贏少少已經好好' (flat or slightly up is already good), '我都好廢' (I am pretty bad).
- **Example:** "琴日戰意完全無" (EV-R-20241116-019-a, 2024-11-15)
- **Example:** "呢日我11:00 左右熄機" (EV-R-20241015-002-a, 2024-10-14)
- **Example:** "打和或贏少少已經好好" (EV-R-20250709-013-a, 2025-07-08)
- **Example:** "其實我都好廢" (EV-R-20250814-037-a, 2025-08-13)
- **First and last use (training period):** 2024-10-14 to 2025-08-13 (7 Oliver evidence records on 6 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** 戰意 once, 熄機 once, 打和 three records on three dates, 好廢 two records on one date.

#### 刻意練習 (deliberate practice)

- **Language:** Traditional Chinese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Deliberate practice.
- **In Oliver's usage:** Oliver's goal-setting phrase for improving: what to practise and how, e.g. studying the prints before a breakout.
- **Example:** "刻意練習應該點做" (EV-R-20241226-001-a, posted 2024-12-26 HKT)
- **First and last use (training period):** 2024-11-13 to 2024-12-26 (3 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Three records on two dates (2024-11-13, 2024-12-26).

#### 心態 (mindset)

- **Language:** Traditional Chinese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Mental attitude.
- **In Oliver's usage:** '當面對performance not well / drawdown/ 或逆境時既心態' and 'detached from money ... focus trading process'.
- **Example:** "當面對performance not well / drawdown/ 或逆境時既心態" (EV-R-20251113-006-a, 2025-11-12)
- **Example:** "我而家都盡量學緊detached from money 呢種心態" (EV-R-20251113-018-a, 2025-11-12)
- **First and last use (training period):** 2025-06-13 to 2025-11-12 (3 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Three records on two dates. See the Psychology document for process rules.

#### 驚 (afraid)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Afraid, scared.
- **In Oliver's usage:** '開始驚之後仲有無能力賺錢' describes the fear that sets in after a losing run; a student-room remark (無人會驚, nobody will be scared) is about an unconvincing bar.
- **Example:** "開始驚之後仲有無能力賺錢" (EV-R-20250614-006-a, 2025-06-13)
- **First and last use (training period):** 2025-06-13 to 2025-10-09 (4 Oliver evidence records on 4 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Four uses on four dates; the sense changes between a personal fear and 'will anyone fear this bar'.

#### 密盤 (dense book)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** A thick, dense order book.
- **In Oliver's usage:** '密盤好處 係打得好大都得' - the benefit of a dense book is that one can trade large size and still scalp.
- **Example:** "密盤好處 係打得好大都得" (EV-S-20250105-017-b, posted 2025-01-05 HKT)
- **First and last use (training period):** 2025-01-05 to 2025-01-05 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** One use (2025-01-05, student room, by Oliver). A related phrase 'bid ask 厚' (thick bid and ask) appears once on 2024-10-29 (EV-R-20241030-025-a).

#### 沽壓 (selling pressure)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Selling pressure.
- **In Oliver's usage:** '1.10 勁撚大沽壓' marks a level where selling pressure was heavy; the next sentence says that after a gap above it he is long-biased.
- **Example:** "琴日1.10 勁撚大沽壓" (EV-R-20250717-016-a, 2025-07-16)
- **First and last use (training period):** 2025-07-16 to 2025-07-16 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** One use (2025-07-16); see 琴日 about which day is meant.

#### 閃電 (lightning)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Lightning-fast.
- **In Oliver's usage:** 'tape is 閃電' describes very fast tape for QBTS, RGTI and QUBT (volume above 100M) and says it is tough for beginners.
- **Example:** "tape is 閃電, some how is tough for beginner" (EV-R-20241220-041-a, 2024-12-19)
- **First and last use (training period):** 2024-12-19 to 2024-12-19 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** One use (2024-12-19).

#### 吹水 (idle chat)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** To chat or speculate idly.
- **In Oliver's usage:** 'just 吹水 for what i would chase if i was there' - he did not trade, only talked through what he would have chased.
- **Example:** "just 吹水 for what i would chase if i was there" (EV-R-20250410-024-a, 2025-04-09)
- **First and last use (training period):** 2025-04-09 to 2025-04-09 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** One use (2025-04-09).

#### 捉唔到 / 捉中 (could not catch / caught it)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Unable to catch; caught correctly.
- **In Oliver's usage:** '我捉唔到' on stocks rising without news; '捉唔到因為我既經驗同知識既不足' admits experience and knowledge gaps.
- **Example:** "有好多都無乜新聞 ... 但係咁升 ... 我捉唔到" (EV-R-20241120-006-a, 2024-11-19)
- **Example:** "捉唔到因為我既經驗同知識既不足" (EV-R-20250718-005-a, 2025-07-17)
- **First and last use (training period):** 2024-11-19 to 2025-07-17 (5 Oliver evidence records on 4 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Five records on four dates (2024-11-19 to 2025-07-17); the word is also used for 'catch the top' (捉capi).

#### 逆勢 (counter-trend)

- **Language:** Cantonese / Traditional Chinese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Against the trend.
- **In Oliver's usage:** 'capi 逆勢咁short 仲要full size 真係好on9' (shorting against the trend at full size is on9); 'just 逆勢trade' for a pullback long in a weak stock.
- **Example:** "capi 逆勢咁short 仲要full size 真係好on9" (EV-R-20241107-015-a, 2024-11-06)
- **Example:** "just 逆勢trade" (EV-R-20250117-014-a, 2025-01-16)
- **First and last use (training period):** 2024-11-06 to 2025-01-16 (2 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-TREND-STRUCTURE`
- **Ambiguity or change of meaning:** Two uses (2024-11-06, 2025-01-16); both are criticisms of the trade, not endorsements.

#### 關鍵買賣點 (Key Buy/Sell Points)

- **Language:** Traditional Chinese · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Key buy and sell points.
- **In Oliver's usage:** A course (or its material) that Oliver names as the origin of Anti and the 123 low: 'ANTI setup from 關鍵買賣點'.
- **Example:** "this is ANTI setup from 關鍵買賣點" (EV-R-20250122-025-a, 2025-01-21)
- **Example:** "呢個係關鍵買賣點講轉勢既其中一個pattern" (EV-R-20251022-013-a, 2025-10-21)
- **First and last use (training period):** 2025-01-21 to 2025-10-21 (4 records on 4 dates)
- **Related setups and modifiers:** [SET-ANTI](Setups/SET-ANTI.md), [SET-REVERSAL-PATTERN](Setups/SET-REVERSAL-PATTERN.md)
- **Ambiguity or change of meaning:** The course content is not in the archive beyond these remarks (UNKNOWN).

#### 教科書 (textbook)

- **Language:** Traditional Chinese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Textbook-perfect.
- **In Oliver's usage:** 'LAZR just classic ... 教科書式' calls a chart a textbook example; 'classic' in English is the more common word.
- **Example:** "LAZR just classic ... 教科書式" (EV-R-20251101-013-a, 2025-10-31)
- **First and last use (training period):** 2025-10-31 to 2025-10-31 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-CLASSIC`
- **Ambiguity or change of meaning:** One use (2025-10-31).

#### 輸 / 賺 (lose / earn)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** To lose / to earn.
- **In Oliver's usage:** '我連續輸3日' (I lost three days in a row); '賺錢' for profit. Frequent in review text and a sign of outcome reporting, not of a setup.
- **Example:** "我連續輸3日" (EV-R-20250614-004-a, 2025-06-13)
- **First and last use (training period):** 2024-09-13 to 2025-11-24 (60 Oliver evidence records on 37 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** 輸 29 records on many dates, 賺 33 records; results are Oliver's own account amounts and are not generalised.

#### 唔對路 (not going the right way)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Not behaving as expected.
- **In Oliver's usage:** '0.82 唔對路就走哂' - if it does not act right, leave all of it; '唔對路, 減減減' - reduce, reduce, reduce.
- **Example:** "唔對路, 減減減" (EV-R-20250716-024-a, 2025-07-15)
- **Example:** "0.82 唔對路就走哂" (EV-R-20250708-016-a, 2025-07-07)
- **First and last use (training period):** 2025-07-07 to 2025-07-15 (3 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Both uses on 2025-07 (07-07, 07-15). An 'exit when wrong' stance more than a rule.

#### 坐 (sit)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** To sit on a position.
- **In Oliver's usage:** '入場點令, 但坐唔到' admits he cannot sit on a trade even when the entry was good; '無回過就緊係坐' (if it has not bounced back, then of course sit).
- **Example:** "入場點令, 但坐唔到" (EV-R-20250715-008-a, 2025-07-14)
- **Example:** "無回過就緊係坐" (EV-S-20250612-002-a, posted 2025-06-12 HKT)
- **First and last use (training period):** 2024-10-07 to 2025-07-17 (6 Oliver evidence records on 6 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Six records on six dates. Same sense as 'sit trend'.

#### 一野 (in one go)

- **Language:** Cantonese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** In one move, all at once.
- **In Oliver's usage:** '一野打穿' (breaks through in one go), '最後一野見對路又再加返' (in the end, once it looked right, he added again).
- **Example:** "最後一野見對路又再加返" (EV-R-20250716-024-a, 2025-07-15)
- **Example:** "一野打穿pre market high 然後就沖上" (EV-R-20250520-020-a, 2025-05-19)
- **First and last use (training period):** 2025-04-28 to 2025-10-15 (9 Oliver evidence records on 7 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Substring is common; used for speed or suddenness.

#### 影線 (wick)

- **Language:** Traditional Chinese · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Candlestick wick (upper or lower shadow).
- **In Oliver's usage:** '下影線=反彈' (a lower wick equals a bounce); '上影線' (upper wick) for rejections.
- **Example:** "然後下影線=反彈" (EV-R-20241016-011-a, 2024-10-15)
- **First and last use (training period):** 2024-10-15 to 2025-10-02 (3 Oliver evidence records on 3 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Three records; a student also writes 影線 for choppy bars.

#### 跌停 (limit down)

- **Language:** Traditional Chinese · **Basis for Oliver's meaning:** INFERRED · LOW
- **Gloss:** Limit down, a price-band halt.
- **In Oliver's usage:** '呢到跌停, 我先去望 ... miss 撚左個open' and '由0.9 跌到0.71 跌停 ... 有5分鐘時間你去check news' describe a limit-down pause in which he checks news.
- **Example:** "不過佢呢到勁短時間由0.9 跌到0.71 跌停 ... 有5分鐘時間你去check news" (EV-R-20251029-006-a, 2025-10-28)
- **First and last use (training period):** 2025-10-28 to 2025-10-28 (2 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Two records on 2025-10-28. The 5-minute window suggests a volatility pause; the mechanism is my reading.

### Abbreviations

#### capi

- **Language:** Abbreviation / English slang · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Short for capitulation.
- **In Oliver's usage:** Oliver's everyday shorthand: 'capi short', 'capi long', 'daily capi', 'capi era', 'price capi'. Students spell it 'cap' or 'capi' too.
- **Example:** "if something capi, breakdown 1 min bar low always is my entry" (EV-R-20241114-048-a, 2024-11-13)
- **Example:** "now is the capi era" (EV-R-20251015-018-a, 2025-10-14)
- **First and last use (training period):** 2024-09-25 to 2025-10-14 trading dates; 54 records on 23 dates (Strategy_Evolution section 4)
- **Related setups and modifiers:** [SET-CAPITULATION](Setups/SET-CAPITULATION.md)
- **Ambiguity or change of meaning:** Appears as shorthand from 2024-09 after the full word has been in use since 2024-08. Direction is not carried by the word (CON-321).

#### VWAP

- **Language:** Abbreviation · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Volume-weighted average price.
- **In Oliver's usage:** A level and a target: 'target vwap 23.50', 'mean reversion bounce to VWAP'; 'if above vwap, don't short it unless it really capitulate' (cited from Lance).
- **Example:** "then 23 form 3底long ... target vwap 23.50" (EV-R-20241107-007-a, 2024-11-06)
- **Example:** "as lance said, if above vwap, don't short it unless it really capitulate" (EV-R-20250722-006-a, 2025-07-21)
- **First and last use (training period):** 2024-09-12 to 2025-10-21 (22 Oliver evidence records on 19 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-LEVEL-MA-VWAP`
- **Ambiguity or change of meaning:** 22 Oliver records on 19 dates. On DAS charts it begins at the 09:30 bar (chart analysis note, not Oliver's).

#### EMA / 10 ema / 20 ema

- **Language:** Abbreviation · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Exponential moving average.
- **In Oliver's usage:** A bounce or target level: '1 Bounce back to EMA Short', 'only target EMA bar 0.71 eat'; in the taxonomy's capitulation-long cases the targets are the 10 EMA, 20 EMA or VWAP.
- **Example:** "1 Bounce back to EMA Short" (EV-R-20240829-003-a, 2024-08-28)
- **Example:** "only target EMA bar 0.71 eat" (EV-R-20250619-008-a, 2025-06-18)
- **First and last use (training period):** 2024-08-28 to 2025-10-29 (35 Oliver evidence records on 28 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-LEVEL-MA-VWAP`
- **Ambiguity or change of meaning:** 35 Oliver records on 28 dates. The EMA length is often not written; read it from the chart.

#### MA / 200 MA

- **Language:** Abbreviation · **Basis for Oliver's meaning:** EXPLICIT · LOW
- **Gloss:** Moving average, typically the 200-day on the daily chart.
- **In Oliver's usage:** '未必要係200 ma 到捉bounce ... 但只少如果daily over extended up trend 既股票, 佢turn 左兩日, 大跌去返200 ma' - a daily over-extended name that turns can fall back to the 200 MA.
- **Example:** "未必要係200 ma 到捉bounce" (EV-R-20250926-016-a, 2025-09-25)
- **First and last use (training period):** 2024-09-06 to 2025-09-25 (3 Oliver evidence records on 2 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-LEVEL-DAILY-SR`
- **Ambiguity or change of meaning:** Three records on two dates; Oliver credits another trader for the 200 MA idea (EV-R-20250926-010-a).

#### SMB / DRC

- **Language:** Abbreviation (outside sources) · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** SMB is a trading education firm Oliver cites; DRC is UNCLEAR.
- **In Oliver's usage:** SMB: Oliver says a pattern is 'smb setup called big dog consilidation breakout long' (spelling as written) that is 'not in my playbook' and that 'justin smb' call a pattern 'Back through open'. DRC: 'if lance DRC today, may be can see XPEV breakout 21.50'.
- **Example:** "they are smb setup called big dog consilidation breakout long" (EV-R-20250214-010-a, 2025-02-13)
- **Example:** "if lance DRC today, may be can see XPEV breakout 21.50 , 21.72 +100k USD" (EV-R-20250227-015-a, 2025-02-26)
- **First and last use (training period):** 2024-08-22 to 2025-10-08 (12 Oliver evidence records on 10 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** `MOD-THIRD-PARTY`
- **Ambiguity or change of meaning:** DRC is UNCLEAR (six uses 2024-08-22 to 2025-05-22; always next to Lance's name, possibly his daily report or room). Month narratives say 'abbreviation not defined', which is consistent.

#### GG

- **Language:** Abbreviation / English slang · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** Game over.
- **In Oliver's usage:** '如果唔預期呢下, miss左就Gg' (if you do not expect this, you miss it and it's gg); '用緊既news provider 係不嬲都唔齊就gg'.
- **Example:** "如果唔預期呢下, miss左就Gg" (EV-R-20251005-063-a, 2025-09-16)
- **First and last use (training period):** 2025-02-14 to 2025-09-16 (6 Oliver evidence records on 5 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** Six records on five dates.

#### S / ST / T (chart marks)

- **Language:** Abbreviation (chart legend) · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Short entry / true stop / initial target on his annotated charts.
- **In Oliver's usage:** Oliver's legend: 'S= short ST= true stop for position(bar high) T= initial target'. Another legend, L/T, is cited in the schema from R-20250107-024.
- **Example:** "S= short ST= true stop for position(bar high) T= initial target" (EV-R-20250107-047-a, 2025-01-06)
- **First and last use (training period):** 2025-01-06 to 2025-01-06 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** The L/T legend is stated in the research schema (R-20250107-024), not quoted here.

#### halt / LULD

- **Language:** English trading term (abbreviation) · **Basis for Oliver's meaning:** EXPLICIT · MEDIUM
- **Gloss:** A trading pause.
- **In Oliver's usage:** '10.00 halt, 一開沖上10.70' and 'rckt trying to halt at 2.70, so that i out all' - he holds into a halt or exits before one.
- **Example:** "8.9 long, 10.00 halt, 一開沖上10.70 好快回落,  10.20 走哂" (EV-R-20250520-014-a, 2025-05-19)
- **Example:** "rckt trying to halt at 2.70 , so that i out all" (EV-R-20250528-004-a, 2025-05-27)
- **First and last use (training period):** 2025-05-15 to 2025-05-27 (4 Oliver evidence records on 3 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** 'LULD' is the research notes' reading; the abbreviation itself does not appear in Oliver's quotes (UNKNOWN as to his own wording). Four records.

#### VCP

- **Language:** Abbreviation · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Volatility contraction pattern, as a name.
- **In Oliver's usage:** Oliver gives his own checklist and says he does not care about the name: 'if you like, you can call it VCP , I don't care about the name, I care the price action'. Checklist: strong up move, volume contraction, small pullback relative to the move, breakout with volume.
- **Example:** "if you like, you can call it VCP , I don't care about the name, I care the price action" (EV-R-20240912-001-b, 2024-09-11)
- **Example:** "VCP 1 Strong upmove, 2 Vol contraction 3 Small pullback compared to upmove 4 Breakout with vol" (EV-R-20240912-003-a, 2024-09-11)
- **First and last use (training period):** 2024-09-11 to 2024-09-11 (2 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Related setups and modifiers:** [SET-RANGE-AT-TOP-BREAKOUT](Setups/SET-RANGE-AT-TOP-BREAKOUT.md)
- **Ambiguity or change of meaning:** Single date (2024-09-11). Keeps the name from third-party material; see 'small range at top'.

#### LH

- **Language:** Abbreviation · **Basis for Oliver's meaning:** EXPLICIT · HIGH
- **Gloss:** Lower high.
- **In Oliver's usage:** 'You see wait it form LH (lower high)' - an Oliver gloss in the same line.
- **Example:** "You see wait it form LH (lower high)" (EV-R-20241001-019-a, 2024-09-30)
- **First and last use (training period):** 2024-09-30 to 2024-09-30 (1 Oliver evidence records on 1 dates whose quote text matches; trading date, or posting date where none)
- **Ambiguity or change of meaning:** One use (2024-09-30).

## Terminology conflicts

These are conflicts in what a term means or which day or direction it names. Setup-definition conflicts stay in the taxonomy and Strategy_Evolution (for example CON-080 to CON-087 there); the entries below add the glossary view.

### CON-320 · "back side" names different turns

- **Position A (turn down after an up-trend):** "steady uptrend, then turn to backside, become lower high lower low" (EV-R-20241001-012-a, trading date 2024-09-30, posted 2024-10-01). Also "wait for the backside !!!!" before shorting a parabolic push (EV-R-20250722-004-a, 2025-07-21), and "short the bounce top everytime when they are in backside" (EV-R-20251021-016-a, 2025-10-20).
- **Position B (turn up after a down-trend):** "backside = trend change" / "from down to up" (EV-R-20241119-009-a, 2024-11-18), said while waiting for a 2-minute bar-high break to "confirm me back side" on a long (EV-R-20241119-008-a).
- **Position C (a daily test):** "daily bar break = back side = real turn", Oliver relaying Lance (EV-R-20241220-010-a, 2024-12-19). **Position D (an intraday sign):** "the first big red bar, can be a signal the stock turn back side" (EV-R-20251008-046-a, 2025-10-07).
- **Possible explanation:** the direction follows the prior trend (the turn away from it), so A and B are not opposed (INFERRED, MEDIUM; B is a long case, A and the 2025 uses are short cases). The trigger test moved from intraday lower highs (2024-09) to a 2-minute breakout (2024-11), the daily prior-bar-low break (2024-12), and the first big red bar (2025-10): evolution plus different timeframes.
- **Status:** EXPLAINED for direction; the choice of trigger test remains OPEN under CON-086 in [Strategy_Evolution.md](Strategy_Evolution.md).

### CON-321 · "capi" without a suffix does not say which way to trade

- **Position A (short the top):** 2024 uses are about the upside blow-off: "我嘗試捉capi, 不過個頂捉完" (EV-R-20241030-020-a, 2024-10-29); "if something capi, breakdown 1 min bar low always is my entry" (EV-R-20241114-048-a, 2024-11-13).
- **Position B (buy the bottom):** "the recent market very reward capitulation long playbook ... now is the capi era" (EV-R-20251015-018-a, 2025-10-14).
- **Position C (the word names the move):** "capitulation upside and then turn down ... then become capitulaiton down side" (EV-R-20250730-004-a, 2025-07-29); "由capi upside 變capi down side" (EV-R-20251021-016-a, 2025-10-20). Price and volume are separate tests: "一係唔夠price capi, 一係就無vol capi" (EV-R-20250725-009-a, 2025-07-24).
- **Possible explanation:** evolution of use plus market regime. In 2024 the label mostly meant the short; in 2025 the long dominates (Strategy_Evolution KR-1109). The suffixes `upside`/`downside` (from 2024-12-30) and `short`/`long` (from 2024-11 and 2024-12) were added to remove the ambiguity. A bare "capi" in 2024-09 to 2024-11 text should be read as the move that capitulated, not the trade.
- **Status:** EXPLAINED (INFERRED, MEDIUM).

### CON-322 · 食 has three or four senses

- **Take profit:** "我都係好快食左" (EV-R-20241030-020-a, 2024-10-29); "食7格" (EV-R-20250523-018-a, 2025-05-22).
- **Absorb the prints:** "Buyer hold and 食哂D red print" (EV-R-20241127-025-a, 2024-11-26).
- **Caught by a move:** "食中一下大lot 炸落去 ... 一秒輸1k" (EV-R-20251010-020-a, 2025-10-09), an adverse hit; against "食中炸0.46" (EV-R-20251010-031-a, same day), where the direction of benefit is not clear.
- **Possible explanation:** one verb ("eat") used for taking, absorbing and being hit; sense follows the object (profit, prints, a flush). The two 食中 uses on 2025-10-09 are UNCLEAR as to benefit or harm.
- **Status:** OPEN for 食中; the profit sense is settled.
- **Later evidence:** no new evidence. Later uses of 食 mean taking profit, a middle slice or slippage; no new use settles 食中.

### CON-323 · 琴日 ("yesterday") relative to which day?

- **Position A (the session reviewed):** a post written on 2025-03-05 HKT under the header 4-Mar says "昨天" and "琴日頭一分鐘因為呢個mistake 一下輸1.2k" about that 4 March session (EV-R-20250305-002-a, EV-R-20250305-003-a).
- **Position B (the session before the one reviewed):** a post written on 2025-07-17 HKT for the 16 July session says "OPEN 既例孑就係琴日1.10 勁撚大沽壓" then "今日gap up above 1.10", so 今日 is 16 July and 琴日 is the session before it (EV-R-20250717-016-a, trading date 2025-07-16; chart IMG-f0ebc5c7488c). Reading B is INFERRED from the next sentence.
- **Other cases:** "但都係琴日講既low float setup" (EV-R-20250402-033-a, posted 2025-04-02 HKT, trading date 2025-04-01).
- **Possible explanation:** 琴日 is "yesterday" in the Hong Kong calendar, where the US session ends the next morning, so it can name the US date of the review or the day before it. The extraction field `trading_date` equals the posting date minus one day in all 26 Oliver records that use 琴日, so the field cannot separate the two readings (it comes from the date header). Do not assign a trading date from 琴日 alone.
- **Status:** OPEN (route to data-engineer if a temporal correction is needed).
- **Later evidence:** leans to one side (A: usually the session being reviewed). Several later uses of 琴日 name the reviewed session. Some uses remain ambiguous, so a date still needs its context. EV-R-20251205-010-a, EV-R-20251209-003-a, EV-R-20260113-017-a

### CON-324 · "A", "A+" and "tier" are used for different things

- **Hindsight tag:** "Missed : A+ Breakout LUNR $5" (EV-R-20240821-006-a, 2024-08-20).
- **Sizing grade:** "not many A+ opp for me to really size big" (EV-R-20240913-001-a, 2024-09-12); "not my A setup ... because capitulation not enough" (EV-R-20250123-015-a, 2025-01-22).
- **Stock grade and stop size:** "tier A mean A+++ stock in play" (EV-R-20250522-007-a, 2025-05-21); "if i think many tier A stock ... i will say max stop =A" (EV-R-20250501-003-a, 2025-04-30).
- **Gap type:** "Tier 1 gap" (EV-R-20251008-003-a, 2025-10-07), unrelated to "tier A".
- **Possible explanation:** the same letters were reused as the trading grade developed. What "A" means as a maximum stop is UNCLEAR.
- **Status:** OPEN for "max stop = A"; EXPLAINED for the others.
- **Later evidence:** no new evidence. A, A+ and tier 1 keep their mixed uses. A new sheet rates day risk B, but nothing explains "max stop =A".

### CON-325 · "bouncy ball" names opposite directions and a contrast case

- **Short form:** "tigr this one is classic bouncy ball" (EV-R-20241010-003-a, 2024-10-09), a short that his broker did not allow (EV-R-20241015-004-a).
- **Long form:** "OP is the one bouncy ball at high and break" (EV-R-20250722-036-a, 2025-07-21); "其實都係同bouncy ball 一個原理 ... low float" (EV-R-20241016-006-a, 2024-10-15).
- **Contrast:** "this is not bouncy ball ... this is price rejection" (EV-R-20251009-029-a, 2025-10-08), a bounce that held and was a long.
- **Possible explanation:** the label describes the shape (tight, weak bounce against a level, then a break) and not the direction; the direction follows the prior move. The 2025-10-08 contrast adds that a bounce which holds support is a different thing. Whether the 2025-10 contrast is a new refinement is not settled.
- **Status:** OPEN.
- **Later evidence:** leans to one side (Label means consolidation shape; direction follows the break). He uses it for a breakout long on KITT and short breakdowns elsewhere, and says the concept is proper consolidation. He never states that direction follows the prior move. EV-R-20251210-002-a, EV-R-20260211-001-a, EV-R-20260110-004-a, EV-S-20260319-056-a

### CON-326 · "bounce short": 2024 numbered play or a 2025 borrowed mindset

- **Position A:** "1 Bounce back to EMA Short" is a numbered play in his 2024-08-28 review (EV-R-20240829-003-a).
- **Position B:** on 2025-01-03 the gap-up-near-daily-high bounce-short mindset "is come from steven dux Bounce short ... not come from lance" (EV-R-20250107-007-a), and on 2025-09-16 he states two conditions (two big up moves, at least one crash) and adds "呢個係steven dux 教" (EV-R-20250917-021-a).
- **Possible explanation:** two related ideas under one name: a generic short of a bounce to the EMA in 2024, and Steven Dux's conditioned version in 2025. This is INFERRED; the quotes do not say they differ.
- **Status:** OPEN.
- **Later evidence:** no new evidence. No later mention of Steven Dux or the numbered 2024 bounce short.

## Open questions and evidence gaps

- `bouncy ball`, `capi`, `hold bid`: no definition sentence exists in the training data; the meanings here are built from usage. None was found in the later period either.
- 食中, 夾, 格 (tick size per 格), 打 (trade or break) and `tough money` are UNCLEAR; the cited uses are in the entries.
- DRC, Hammerstone and TD are not defined in Oliver's own quotes; the readings are INFERRED or UNKNOWN.
- 琴日 and the `trading_date` field cannot be separated (CON-323); any correction belongs to the data-engineer.
- Terms the month narratives list that have no Oliver quote support here: hidden bid, absorption, iceberg, plan A/B/C, and Level 2 ladder tags such as LU (student room only). These were left out rather than defined.
- Quote counts are record counts and repeat within a post; they show use, not importance.
- Open escalations in `01_Data/Escalations.jsonl` that touch terms (for example how Oliver's capitulation direction is named in the student room) were not re-resolved here.

<!-- later-evidence:start glossary -->
## Later evidence (December 2025 to June 2026)

### New or shifted terms

Dates are US posting dates of the first message in his own text that uses the words. Images were not searched.

| Term | Meaning in his use | First seen |
|---|---|---|
| "gap analysis" | Asking what a gap does to people who already hold the stock, above all where their stops lie. Points to class notes that are not in the archive (KR-1320) | 2026-03-17 |
| "professional gap" | A gap that changes the view of recent days and traps holders | 2025-12-03 |
| "trapped" | Holders under water after a gap; since March 2026 tied to the place of their stops | 2025-10-07 |
| "easy mode", "hard mode" | First a way of trading to choose or to avoid; in March 2026 the grade of a flush: without news easy, with news hard (KR-1326) | 2024-09-22 |
| "back side" for a long | Also the turn of a fallen stock, for example "Backside long" on DCH; the short meaning stays the rule | 2025-12-16 |
| "偷步" | ‘Early start’: an entry before the usual trigger, over the shared high of the pullback days (KR-1340) | 2026-01-08 |
| "3 halt" | The third trading halt in one fall, after which he expects a bounce (KR-1324) | 2025-12-02 |
| "super capitulation" | An unusually large climax | 2026-03-18 |
| "case 1", "case 2" | Ad hoc numbering inside one post. Not the numbered gap cases of October 2025 | 2025-12-02 |
<!-- later-evidence:end glossary -->

## Related documents

- [Setup_Taxonomy.md](Setup_Taxonomy.md) and [setup_taxonomy.json](setup_taxonomy.json) for setup names, aliases and the 61 modifiers.
- [Setup_Encyclopedia.md](Setup_Encyclopedia.md) for the setup pages in prose.
- [Strategy_Evolution.md](Strategy_Evolution.md) for the dated terminology timeline and CON-080 to CON-087.
- [Entry_Logic.md](Entry_Logic.md), [Exit_Logic.md](Exit_Logic.md), [Risk_Management.md](Risk_Management.md), [Psychology.md](Psychology.md) and [Stock_Selection.md](Stock_Selection.md) for how the terms are used in decisions.

## Alphabetical index

Latin-script terms first, then Chinese-character terms (by Unicode order). Each link goes to the entry; the group is in brackets.

- [123 low](#123-low) (Setups and patterns)
- [2 min bar low / bar low break](#2-min-bar-low--bar-low-break) (Execution and orders)
- [5050](#5050) (Risk and sizing)
- [9咁 / 9沖 / 9 long (recklessly)](#9咁--9沖--9-long-recklessly) (Cantonese and Chinese expressions)
- [A+ / A++ / A+++](#a--a--a) (Review, grading and psychology)
- [A+ breakout / breakout long](#a-breakout--breakout-long) (Setups and patterns)
- [alert](#alert) (Execution and orders)
- [Anti](#anti) (Setups and patterns)
- [area / key level](#area--key-level) (Price action and levels)
- [back side / front side](#back-side--front-side) (Price action and levels)
- [back through open](#back-through-open) (Setups and patterns)
- [bar stop](#bar-stop) (Execution and orders)
- [best opp / most powerful play / play of the day](#best-opp--most-powerful-play--play-of-the-day) (Review, grading and psychology)
- [bias / short bias / long bias](#bias--short-bias--long-bias) (Review, grading and psychology)
- [bid ask spread / spread](#bid-ask-spread--spread) (Volume, tape and order flow)
- [bounce short](#bounce-short) (Setups and patterns)
- [bouncy ball](#bouncy-ball) (Setups and patterns)
- [bouncy ball at high](#bouncy-ball-at-high) (Setups and patterns)
- [breakeven](#breakeven) (Risk and sizing)
- [C setup / C grade / not my A setup](#c-setup--c-grade--not-my-a-setup) (Review, grading and psychology)
- [capi](#capi) (Abbreviations)
- [capi short / capi long](#capi-short--capi-long) (Setups and patterns)
- [capitulation](#capitulation) (Setups and patterns)
- [capitulation upside / capitulation downside](#capitulation-upside--capitulation-downside) (Setups and patterns)
- [case 1 / case 2 / case 3 / case 4 (gap cases)](#case-1--case-2--case-3--case-4-gap-cases) (Setups and patterns)
- [chase](#chase) (Execution and orders)
- [daily capi / daily over extended](#daily-capi--daily-over-extended) (Setups and patterns)
- [daily swing setup / swing trade](#daily-swing-setup--swing-trade) (Setups and patterns)
- [DAS (DAS Trader)](#das-das-trader) (Platforms and tools)
- [Day 1 / Day 2 / Day 3 (day count)](#day-1--day-2--day-3-day-count) (Review, grading and psychology)
- [day low / day high](#day-low--day-high) (Price action and levels)
- [day low breakdown](#day-low-breakdown) (Setups and patterns)
- [dip buy / pullback trade](#dip-buy--pullback-trade) (Setups and patterns)
- [drawdown](#drawdown) (Risk and sizing)
- [easy money / easy play](#easy-money--easy-play) (Review, grading and psychology)
- [ECN / fake ECN (ACB)](#ecn--fake-ecn-acb) (Platforms and tools)
- [EMA / 10 ema / 20 ema](#ema--10-ema--20-ema) (Abbreviations)
- [EV (expected value)](#ev-expected-value) (Risk and sizing)
- [farmer skill](#farmer-skill) (Setups and patterns)
- [float / low float](#float--low-float) (Volume, tape and order flow)
- [FOMO](#fomo) (Review, grading and psychology)
- [form higher lower](#form-higher-lower) (Setups and patterns)
- [gap / gapper (gap up, gap down)](#gap--gapper-gap-up-gap-down) (Price action and levels)
- [GG](#gg) (Abbreviations)
- [green print / red print](#green-print--red-print) (Volume, tape and order flow)
- [half / full size / cut down](#half--full-size--cut-down) (Execution and orders)
- [halt / LULD](#halt--luld) (Abbreviations)
- [Hammerstone](#hammerstone) (Platforms and tools)
- [head and shoulder](#head-and-shoulder) (Setups and patterns)
- [hold bid / hold ask](#hold-bid--hold-ask) (Volume, tape and order flow)
- [huge ask](#huge-ask) (Volume, tape and order flow)
- [huge ask breakout](#huge-ask-breakout) (Setups and patterns)
- [in play](#in-play) (Volume, tape and order flow)
- [kinfo stat](#kinfo-stat) (Platforms and tools)
- [Lance (outside trader)](#lance-outside-trader) (Platforms and tools)
- [leg / 3 push](#leg--3-push) (Price action and levels)
- [Level 2 / time and sales](#level-2--time-and-sales) (Volume, tape and order flow)
- [LH](#lh) (Abbreviations)
- [liq / slippage / 滑價](#liq--slippage--滑價) (Risk and sizing)
- [low float breakout / low float](#low-float-breakout--low-float) (Setups and patterns)
- [lower high short (LH short)](#lower-high-short-lh-short) (Setups and patterns)
- [MA / 200 MA](#ma--200-ma) (Abbreviations)
- [market order](#market-order) (Execution and orders)
- [mean reversion](#mean-reversion) (Setups and patterns)
- [mon (monitor)](#mon-monitor) (Execution and orders)
- [news provider / Reuters Eikon](#news-provider--reuters-eikon) (Platforms and tools)
- [no man's land](#no-mans-land) (Price action and levels)
- [on9 / on99](#on9--on99) (Review, grading and psychology)
- [opening drive](#opening-drive) (Setups and patterns)
- [opening drive failed](#opening-drive-failed) (Setups and patterns)
- [opening range breakdown / breakout](#opening-range-breakdown--breakout) (Setups and patterns)
- [over extended](#over-extended) (Price action and levels)
- [playbook](#playbook) (Review, grading and psychology)
- [pre market high / pre market low](#pre-market-high--pre-market-low) (Price action and levels)
- [price acceptance](#price-acceptance) (Price action and levels)
- [price capi / vol capi (vol x2)](#price-capi--vol-capi-vol-x2) (Setups and patterns)
- [price rejection](#price-rejection) (Price action and levels)
- [prior bar low / daily prior bar low](#prior-bar-low--daily-prior-bar-low) (Price action and levels)
- [range scalp / range bounce](#range-scalp--range-bounce) (Setups and patterns)
- [re-entry / flip (反手)](#re-entry--flip-反手) (Execution and orders)
- [refresh ECN / hunt order](#refresh-ecn--hunt-order) (Volume, tape and order flow)
- [RVOL (relative volume)](#rvol-relative-volume) (Volume, tape and order flow)
- [S / ST / T (chart marks)](#s--st--t-chart-marks) (Abbreviations)
- [scalp](#scalp) (Execution and orders)
- [scanner / scan](#scanner--scan) (Platforms and tools)
- [second day play / day 2 / day 3 play](#second-day-play--day-2--day-3-play) (Setups and patterns)
- [short every breakdown](#short-every-breakdown) (Setups and patterns)
- [sit trend](#sit-trend) (Setups and patterns)
- [size up / size big](#size-up--size-big) (Risk and sizing)
- [small range at top / range at top](#small-range-at-top--range-at-top) (Setups and patterns)
- [small range bar / tight range](#small-range-bar--tight-range) (Price action and levels)
- [SMB / DRC](#smb--drc) (Abbreviations)
- [SSR (short sale restriction)](#ssr-short-sale-restriction) (Execution and orders)
- [stage 1234 / transition](#stage-1234--transition) (Setups and patterns)
- [stop / true stop (ST)](#stop--true-stop-st) (Risk and sizing)
- [stupid seller](#stupid-seller) (Volume, tape and order flow)
- [support play / false breakdown](#support-play--false-breakdown) (Setups and patterns)
- [tape](#tape) (Volume, tape and order flow)
- [TD](#td) (Platforms and tools)
- [Tier 1 gap](#tier-1-gap) (Setups and patterns)
- [tier A / max stop](#tier-a--max-stop) (Risk and sizing)
- [tough money / not easy](#tough-money--not-easy) (Review, grading and psychology)
- [trading sim / replay](#trading-sim--replay) (Platforms and tools)
- [trend continuation / break of prior trend](#trend-continuation--break-of-prior-trend) (Price action and levels)
- [VCP](#vcp) (Abbreviations)
- [vol spike / volume contraction](#vol-spike--volume-contraction) (Volume, tape and order flow)
- [VWAP](#vwap) (Abbreviations)
- [watchlist](#watchlist) (Platforms and tools)
- [一野 (in one go)](#一野-in-one-go) (Cantonese and Chinese expressions)
- [仆街](#仆街) (Cantonese and Chinese expressions)
- [刻意練習 (deliberate practice)](#刻意練習-deliberate-practice) (Cantonese and Chinese expressions)
- [原地升 / 45度 (rise in place / rise at 45 degrees)](#原地升--45度-rise-in-place--rise-at-45-degrees) (Cantonese and Chinese expressions)
- [吹水 (idle chat)](#吹水-idle-chat) (Cantonese and Chinese expressions)
- [唔對路 (not going the right way)](#唔對路-not-going-the-right-way) (Cantonese and Chinese expressions)
- [唔洗 (no need)](#唔洗-no-need) (Cantonese and Chinese expressions)
- [坐 (sit)](#坐-sit) (Cantonese and Chinese expressions)
- [夾 (squeeze, join)](#夾-squeeze-join) (Cantonese and Chinese expressions)
- [密盤 (dense book)](#密盤-dense-book) (Cantonese and Chinese expressions)
- [平倉 / 止賺 / 止蝕 (close, take-profit, stop-loss)](#平倉--止賺--止蝕-close-take-profit-stop-loss) (Cantonese and Chinese expressions)
- [影線 (wick)](#影線-wick) (Cantonese and Chinese expressions)
- [心態 (mindset)](#心態-mindset) (Cantonese and Chinese expressions)
- [急跌 / 急升 (fast drop / fast rise)](#急跌--急升-fast-drop--fast-rise) (Cantonese and Chinese expressions)
- [戰意 / 熄機 / 打和 / 好廢](#戰意--熄機--打和--好廢) (Cantonese and Chinese expressions)
- [打 (to trade or enter)](#打-to-trade-or-enter) (Cantonese and Chinese expressions)
- [打反彈 / 捉capi (trade the bounce / catch the capitulation)](#打反彈--捉capi-trade-the-bounce--catch-the-capitulation) (Cantonese and Chinese expressions)
- [拎 / 接 (take, catch)](#拎--接-take-catch) (Cantonese and Chinese expressions)
- [捉唔到 / 捉中 (could not catch / caught it)](#捉唔到--捉中-could-not-catch--caught-it) (Cantonese and Chinese expressions)
- [接飛刀 (catching a falling knife)](#接飛刀-catching-a-falling-knife) (Cantonese and Chinese expressions)
- [撚 (vulgar intensifier)](#撚-vulgar-intensifier) (Cantonese and Chinese expressions)
- [教科書 (textbook)](#教科書-textbook) (Cantonese and Chinese expressions)
- [格 (tick)](#格-tick) (Cantonese and Chinese expressions)
- [止蝕 (stop loss)](#止蝕-stop-loss) (Risk and sizing)
- [沽壓 (selling pressure)](#沽壓-selling-pressure) (Cantonese and Chinese expressions)
- [炒 (to trade actively)](#炒-to-trade-actively) (Cantonese and Chinese expressions)
- [炸 (blast, dump)](#炸-blast-dump) (Cantonese and Chinese expressions)
- [琴日](#琴日) (Cantonese and Chinese expressions)
- [秒斬 / 打stop (cut in a second, get stopped)](#秒斬--打stop-cut-in-a-second-get-stopped) (Cantonese and Chinese expressions)
- [蚊 (dollar)](#蚊-dollar) (Cantonese and Chinese expressions)
- [試 / 試下 (try)](#試--試下-try) (Cantonese and Chinese expressions)
- [走 / 走人 (exit, leave)](#走--走人-exit-leave) (Cantonese and Chinese expressions)
- [跌停 (limit down)](#跌停-limit-down) (Cantonese and Chinese expressions)
- [輸 / 賺 (lose / earn)](#輸--賺-lose--earn) (Cantonese and Chinese expressions)
- [追 (chase)](#追-chase) (Cantonese and Chinese expressions)
- [逆勢 (counter-trend)](#逆勢-counter-trend) (Cantonese and Chinese expressions)
- [閃電 (lightning)](#閃電-lightning) (Cantonese and Chinese expressions)
- [關鍵買賣點 (Key Buy/Sell Points)](#關鍵買賣點-key-buysell-points) (Cantonese and Chinese expressions)
- [雙頂 / 雙底 / 3底 (double top, double bottom, triple bottom)](#雙頂--雙底--3底-double-top-double-bottom-triple-bottom) (Setups and patterns)
- [食 (eat)](#食-eat) (Cantonese and Chinese expressions)
- [食哂 / 走哂 (all of it)](#食哂--走哂-all-of-it) (Cantonese and Chinese expressions)
- [馬後炮 (hindsight)](#馬後炮-hindsight) (Cantonese and Chinese expressions)
- [驚 (afraid)](#驚-afraid) (Cantonese and Chinese expressions)
