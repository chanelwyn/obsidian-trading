---
task: ACR-PILOT
role: advanced-chart-reviewer
model: opus
effort: max
status: COMPLETED
scope: escalations to advanced-chart-reviewer in VB-*-2025-01-* + blind QA of 15 chart records
escalations_reviewed: 10
escalations_confirmed: 2
escalations_corrected: 7
escalations_unresolved: 1
qa_records_checked: 15
qa_records_with_material_error: 1
qa_material_errors: 2
qa_minor_errors: 24
corrections_file: 08_Intermediate/Chart_Analysis/corrections_ACR-PILOT.jsonl
corrections_lines: 89
---
# ACR-PILOT: chart escalations and blind QA of the January 2025 pilot batches

## Method

- For every escalation I opened the images with Read first, then cropped them with Pillow. Crops, scripts and notes are in `/tmp/oliver/ACR-PILOT/`, outside the repository. I wrote down my own reading before opening the chart record (`show.py --img`) and the messages. Prices that drive a conclusion were measured in pixels: linear interpolation between two labelled axis ticks. Bar times were mapped from the tick positions. On DAS 2-minute charts a bar sits just right of its tick, and bars are counted from 09:30.
- How DAS screenshots are read in this report:
  - The status line at the bottom is a hover or cursor bar. It is often later than the last drawn bar.
  - The black arrow tag on the price axis is the last price at capture time.
  - Black lines with yellow tags are levels drawn by the user.
  - `VWAP (0)` is plotted from 09:30 only.
  - A horizontal scrollbar means the view is scrolled back.
- Verdicts: CONFIRMED means the record's chart reading stands. CORRECTED means one or more fields change (listed in the corrections file). UNRESOLVED means the answer is not in the authorised evidence.
- Severity: **material** means the error would mislead a trading conclusion: the entry/exit logic, the level relationship, the session or date, or outcome leakage in a chart whose bars show the result. Everything else is **minor**.
- Deviations from the protocol:
  - ESC-VB-R-2025-01-f-02: I read messages R-20250131-013..028 before opening its two images. The records were still read last.
  - QA #9: label messages R-20250120-010..012 appeared in a context window before I viewed the image.
  - decision_phase is corrected for one record only (IMG-0af8a7e40986). Elsewhere the field is ambiguous; see systematic issue 7.
- Exclusions and privacy: no holdout material, rulebook, monthly files or JSON knowledge base were opened. Two images show Discord display names (IMG-6af71b8d3de0, IMG-eecf8ad3b896). They are not reproduced here. No source images were copied.

## Part 1: escalations (10)

| Escalation | Images | Verdict | Corrected fields | Confidence | Reasoning |
|---|---|---|---|---|---|
| ESC-VB-R-2025-01-a-01 (SES, 3 Jan) | IMG-69cf592b50e7, IMG-b3ef86b72075, IMG-17675d796ad8, IMG-ae683590c6bb | CORRECTED | 69cf: setup_candidates, market_structure, summary (material); price_levels, annotations. b3ef: annotations. 1767: annotations, entry/exit markers, price_levels, volume, summary. ae68: price_levels, trend_momentum | MEDIUM-HIGH | Trade 1 was a **short at the open from ~2.29-2.30** (circle on the 09:30 bar top), covered fast near the premarket-low line ~2.18-2.20 ('T' stroke; R-20250107-019). It was not a short on a break of the premarket low: the line only took a one-bar wick to ~2.14 (09:32 bar) and price reversed. Trade 2: long on the break of the 3-bar common high ~2.205 (1m bars 09:32-09:34; L circle 09:33-09:35), exit 'T' ~2.43-2.44 (09:40-09:41) (R-021/022/024). Trade 3: short 2.34-2.35 on repeated 2m highs (09:56-10:04, line ~2.355; R-027/028). The 10:06 bar breaks below 2.30 (low ~2.245, wick ~2.20); no exit is marked. Only 2.35/2.34 is stated in text (EXPLICIT). The other prices are chart-position estimates (INFERRED). |
| ESC-VB-R-2025-01-a-02 (QSI daily) | IMG-0af8a7e40986 | CORRECTED | shows_outcome no→yes, decision_phase pre→retro, price_action, summary, uncertainty (material); annotations, indicators | HIGH | '1' = over-extension arrow from ~2.1 (about 19-20 Nov) to ~4.9. '2' = oval on the 3 Jan turn candle (wick ~5.75). '3' = small arrowhead/loop at ~3.65-3.80 on the 3.83 line under the 6 Jan candle, i.e. 'today open so near 4, i expected breakdown 4, 3.8' (R-20250107-032). The position of the digit '3' (~2.5-2.9) is not a target. **3.83 is the prior-bar (3 Jan) low: yes.** The 3 Jan lower wick ends exactly on the line (pixel y310) and the 6 Jan low is 3.81 (y312). The last candle is the full 6 Jan session (status line O 4 H 4.63 L 3.81 C 4.11, V 62.9M; posted 6 Jan 22:01 ET), not a premarket snapshot. |
| ESC-VB-R-2025-01-b-01 (QSI 2m, 6 Jan) | IMG-eddd056ad029, IMG-0c07db5f5bed | CORRECTED | eddd: summary, uncertainty, shows_outcome no→partial (material); price_action, indicators, time_window. 0c07: exit_markers (material); entry_markers, price_levels, support_resistance | MEDIUM | **S** = the 4.60 short at the spike on the **09:38** bar (wick ~4.60-4.63), not 09:34. **ST ~4.32** = 'true stop for position (bar high)' (R-047), placed at a recent bar high *after* the drop and next to the VWAP (~4.31-4.32). It is a protective stop for the 4.60 short, not an initial stop. **T ~4.26** = initial target, already touched by the 09:40 low ~4.25 (09:44 wick 4.13). The chart documents the 4.60 short (R-045), not the 4.30-area attempt, which is on IMG-56ca9dd55bca (line ~4.35). The 4.55 add is not marked separately. On the execution chart, sell triangles at ~4.58-4.60 and ~4.555 are on the 09:38 bar. The record's 'green = buy-to-cover' is unsupported: Oliver says the triangles mix open/add/reduce (R-054/055). |
| ESC-VB-R-2025-01-c-01 (LICY, 15 Jan) | IMG-044733188d64, IMG-1729382f7513, IMG-c36de0f0fab2, IMG-003998a07fa4 | CORRECTED (minor + resolution) | 0447: shows_outcome. 1729: time_window, relation_to_message (resolution). c36d: time_window, stop_markers, shows_outcome. 0039: time_window, exit_markers, relation_to_message | MEDIUM | **'stop when break $1' (R-039)** is the exit of the 0.94 long when price fell back below $1 on the **09:44** bar (1.015→~0.955). It is a stop/exit, not a buy-stop entry; R-039 was posted right after the image that ends on that bar. There were two longs. L1: ~0.94 near the pullback low (R-037), stop 'day low' (0.87 premarket low or ~0.915 regular-session low: UNRESOLVED), fill price on exit not stated. L2: 20k on the $1 break (09:54 bar, ~1.00-1.01) after the weak 0.955-1.00 range (R-041..043). Cut all while 1.06 kept being re-offered (R-045). The exit price is not stated; the circled bars trade ~1.035-1.055, so 'exit at ~1.06' overstates it. The records' time windows are one bar off (correct ends: 09:44, 09:54, 10:06). The footers and tag 1.13 leak later prices. |
| ESC-VB-R-2025-01-c-02 (RR) | IMG-6af71b8d3de0, IMG-02d48466c9c1 (context IMG-8e01e49e9506) | CORRECTED | 6af7: session_id null→SES-20250116 (material). 02d4: chart_date 2025-01-15→2025-01-14, shows_outcome no→yes (material) | Session MEDIUM; not-same-trade HIGH | The RR 2.78 hold-bid screenshot is posted with R-20250117-002/003 ('16-Jan-2025 : no winning trade ... take a look RR 2.78'), so it belongs to SES-20250116. The stamp '昨天11:11' is 16 Jan 11:11 ET (regular session) if the Discord clock was ET, or 15 Jan 22:11 ET (after hours) if HKT; hence MEDIUM. It is **not** the 14 Jan capi short. That trade is the 10:18-10:20 top ~3.22-3.26 with 'T' ~3.02-3.06 at the EMA ('Short and target ema', R-20250116-026), a different price zone (2.77-2.80) and day. The RR daily's last drawn candle is 14 Jan (axis '14' after the 9 Jan closure gap; candle ~2.3→2.6, wick ~3.25), and the footer is the 15 Jan readout. No archive original of the quoted chat post was found. |
| ESC-VB-R-2025-01-d-01 (RGTI, 21 Jan) | IMG-ef0f78d14650, IMG-e4329fbe438b, IMG-5765deec44aa, IMG-3668f4cf7fb0 | CORRECTED | ef0f: price_levels, support_resistance (material). e432: price_levels, summary, support_resistance (material). 5765: shows_outcome. 3668: none | HIGH (mapping, levels) | On IMG-ef0f, numerals 1-4 are the four conditions of R-20250122-028..031: 1 up-arrow on the run 10.40→12.60; 2 stroke to a loop ~12.05-12.1 on the 09:48 drop (wick ~11.96); 3 line over the 09:50-09:56 lower-high wicks (12.42-12.46); 4 arrow to the shrinking volume of 09:52-09:56. On IMG-e432, numerals 1-3 are entry spots, a separate numbering. Spot 1 = the condition-3 level. Spot 2 ~11.93-11.96 is broken by the 10:00 bar (12.15→11.92). Spot 3 ~11.57-11.60 is broken by the 10:10 bar (11.69→11.34). **The lower-high line is ~12.46** (ticks 12.6@y46, 12.5@y73; line y82-85), not ~12.55-12.57. It is a lower high ~0.14 under the 12.60 high, not a near-retest. The EV order 1>2>3 is EXPLICIT (R-035..038). What the 'ANTI setup' is and why spot 1 has the highest EV is methodology (see notes below). |
| ESC-VB-R-2025-01-d-02 (WBA, 21 Jan) | IMG-c1fa226102bf | CORRECTED | summary, support_resistance (material); annotations | MEDIUM | This is the **long-side mirror** of the RGTI marks. 1 = down-arrow on the drop 11.70→~10.77. 2 = up-arrow on the bounce (09:46-09:48, 10.78→10.94). 3 = line ~10.82 under the 09:52 **higher low** (10.81) above the 10.77-10.78 low; it is not 'the low'. 4 = low-volume pullback (09:50-09:52, ~400K vs ~1M on the drop). The 09:54 bar 10.835→11.02 breaks up. Oliver states no direction (R-20250122-040), so the long reading is OBSERVED structure with INFERRED intent. |
| ESC-VB-R-2025-01-f-01 (bouncy ball) | IMG-d521b64b3bea, IMG-25559a4aed7a, IMG-00c00bbc796c | CONFIRMED (chart level); 2 minor fixes | 00c0: annotations (oval covers only the 10:08 bar). 2555: price_levels (115.64 = DAS last-price tag) | HIGH for chart facts | Both charts share the same sequence. After an opening flush and weak bounce, price prints repeated lows at one level: ASTS ~18.00-18.05 from ~10:00; UPS ~113.0-113.1 at 09:32, 09:44, 09:48-09:50 and 10:06-10:08. Highs are lower each time, under a falling EMA10 and VWAP (UPS VWAP 113.93 at 10:08). Bars shrink to tiny ranges on low volume: the ASTS oval holds 4 bars ~18.07-18.15 on 40-100K; the UPS oval holds the 10:08 doji, 'this crazy small bar' (R-20250131-034). Then the level breaks on rising volume: ASTS 10:22 18.1→17.83 on ~630K; UPS after 10:08, drift to ~110.2. The same UPS level hosted the earlier capitulation long (R-20250131-023..025). The visual definition (bounce count, trigger bar) is not stated by Oliver and goes to methodology-researcher. |
| ESC-VB-R-2025-01-f-02 (UPS fills, 30 Jan) | IMG-c6eda1960a33, IMG-2a92d18fe6b4 | CONFIRMED (fills only from text); minor fixes | 2a92: time_window, price_levels, price_action, summary. c6ed: price_levels, price_action | HIGH | The charts carry ovals only, no fills, so fills cannot be fixed from them. The text gives: short on the '117 breakdown' with a bad fill, covered at **116** (R-020 corrects R-019 '115 something'), with the 'proper stop at high 118' risking more than $1; then long **113.0x** at premarket support, 'catch 114.50 leg' (R-023..025). Pixel prices are consistent with this. 09:30 bar: 117.34→115.17 with wick ~118.0 (the 118 high), so 116 lies inside its range. 09:32 wick ~113.03 at the 113.24 line. 09:34 wick ~114.5. Three RTH bars are shown, not four, and the ~118 wick is on the 09:30 regular-session bar, not premarket. Prices: EXPLICIT (text) plus OBSERVED (chart-consistent); exact fills UNVERIFIED. |
| ESC-VB-S-2025-01-a-01 (student schematic) | IMG-89b399376c83 | UNRESOLVED (record CONFIRMED) | none | HIGH that no reply exists in the searched window | The record describes the image accurately: a hypothetical $10 'bouncy ball' long by STU-010 plus a falling-ask/green-print tape question. Oliver deferred ('Remind me in monthly review', 'I need to reply more detail in this case', S-20250111-003/004). A keyword search of Oliver's messages from 2025-01-11 to 2025-03-15 found no answer. The missing evidence is Oliver's reply, possibly in a monthly review, which this task may not read. The student's claim must not enter the method. |

Tally: CONFIRMED 2, CORRECTED 7, UNRESOLVED 1. Records confirmed without change: IMG-8e01e49e9506, IMG-3668f4cf7fb0, IMG-d521b64b3bea, IMG-89b399376c83. The Part 1 corrections are 60 lines covering 21 images: 22 material, 37 minor, 1 resolution.

### Notes for methodology-researcher (chart-level only; no definitions given)

- **ANTI setup (ESC-d-01).** The chart shows the four conditions (R-20250122-028..031) all complete before spot 1. Spots 2 and 3 come later in the same down-leg, so less of the move is left, which matches Oliver's own reason (R-038). WBA (ESC-d-02) shows the same four-part shape on the long side, but Oliver gives no direction. Decide whether the setup is two-sided only from his words.
- **Bouncy ball (ESC-f-01, ESC-S-a-01).** In these charts it is a breakdown continuation after repeated lows, with tiny low-volume bars under falling averages. Oliver also uses the term for breakout longs: R-20240912-004 ('bouncy ball 但是long 版本'), R-20241015-010 ('bouncy ball but upside'), R-20241108-029 ('bouncy ball long breakout'), S-20250708-006 ('Bouncy ball breakout long'). The student's long-side tape rule stays unconfirmed.
- **QSI (ESC-a-02, ESC-b-01).** The 3 Jan low 3.83 was the daily 'breakdown 4, 3.8' level. On 6 Jan price dipped to 3.81 intraday (~11:04) but closed 4.11. The 'big pullback day' did not happen, as Oliver says.

## Part 2: blind QA sample (15 records)

Sample: `random.seed(2025); random.sample(pool, 15)`. The pool is the 92 records (of 117) in `Chart_Analysis/VB-*-2025-01-*.jsonl` whose image is not referenced by any escalation to this role (25 images excluded). Files were read in sorted order, line by line. For each image I wrote the blind reading before opening the record. Core fields are those named in the brief: ticker, timeframe, category, chart_date, price_levels, annotations, entry/exit markers, shows_outcome, and invented or message-derived content in `visible`.

| # | Image (batch) | Blind reading | Verdict | Core-field errors | Other minor |
|---|---|---|---|---|---|
| 1 | IMG-889834a0e41e (e) | WULF 2m DAS, 27 Jan 04:00-~11:26. Regular-session decline 5.49→~4.65 under EMA/VWAP; red oval on 3 bars ~4.84-4.93 (~10:58-11:02); later price action shown | **FAIL** | price_levels **material ×2**: 'premarket low ~4.6x at 06:10' is ~5.25 (pixel), and 'open ~5.0' is O ~5.49. These feed the interpretations 'opened under premarket support' and 'premarket low near the final low' | indicators (VWAP called a second MA / absent); platform unknown→DAS |
| 2 | IMG-395c002f8dfd (a) | SES 2m web platform, 3 Jan premarket to 09:28. Circle ~2.29-2.31 on the last bars; projected arrow to ~2.03-2.08; no later price action | PASS | none | time window starts in 2 Jan after-hours, not ~03:00 |
| 3 | IMG-17ce22a7e756 (f) | ASTS 2m DAS, 29 Jan to 09:38 (5 regular-session bars). Line 18.89; arrow ~19.5→~18.3; circle on the 588.8K volume bar; status 10:10 and tag 18.42 leak later prices | PASS | price_levels minor (premarket range mixes in 28 Jan after-hours) | '~9 post-open bars' should be 5 |
| 4 | IMG-62752f3edf1e (e) | EA 2m DAS, 23 Jan premarket and the 09:30 bar (117.5→120.6, wick 122.3). Line 117.27; loop ~118.0-118.5; tag 118.70 and status 09:58 leak | PASS | none | platform unknown→DAS |
| 5 | IMG-51ce659ecd45 (b) | FUBO 2m DAS, 8 Jan to 10:00. Line 5.07; big oval on the 4.60-4.96 range; status 10:38 C 5.33 leaks | PASS | none | VWAP line present but called 'no clear separate line' |
| 6 | IMG-a2675360165f (e) | SMR 2m DAS, 27 Jan to 09:48. Circle on the 09:42-09:44 lows ~22.22 (first low 09:34 wick 22.21); 'T' ~22.9; bounce shown | PASS | price_levels minor (low times given as 09:38/09:42) | VWAP called absent; platform unknown→DAS |
| 7 | IMG-a6dec28b137c (a) | LAES daily, Trade Ideas. Parabolic run; red line ~7.5 across the last 4 candles at the prior lows; last candle breaks it (body close ~6.1; tag 6.40) | PASS | price_levels and annotations minor (line spans 4 candles, not 2) | platform unknown→Trade Ideas; 'closes near 6.40' (6.40 is the tag) |
| 8 | IMG-6182630fbdda (d) | LAES 2m DAS video frame, 17 Jan premarket to 09:28. Line 4.5; arrow tracing the run 4.22→4.83; no later price action | PASS | none | volume tag 96.2K read as a baseline; '4.5 resistance then support' not visible |
| 9 | IMG-5f8bd5c96b14 (d) | Same, to the 09:30 bar. Numerals 1/2/3; lines ~4.67 and ~4.61 | PASS | none | none |
| 10 | IMG-c4358cb02d86 (e) | APLD 2m DAS, 27 Jan to ~11:26. Circle on tiny bars ~7.49-7.55 (~10:52-10:58), then breakdown to ~7.0; status 10:30 is a hover | PASS | none | VWAP called a 'second MA' / absent although the status-line VWAP 7.875 matches it; platform |
| 11 | IMG-3b91cb9ca123 (b) | KULR level 2 and time & sales; oval on the top 3 ACB bids 2.16/2.15/2.13 | PASS | none | none |
| 12 | IMG-10dc2bb9cdef (a) | Hand sketch on an empty grid (rise, peak, drop, 'x') | PASS | none | none |
| 13 | IMG-fdc3f6305890 (d) | EDU 2m DAS, 21 Jan to 09:36. Line 50; flush to ~45.1; loop ~46.5-46.7; status 09:52 and tag 46.50 leak | PASS | none | interpretation says both 'long upper wick' and 'long lower wick' |
| 14 | IMG-56ca9dd55bca (a) | QSI 2m DAS, 6 Jan to 09:34. Red line ~4.35 from the 07:25 premarket high; circle at ~4.35-4.39; down-arrow; tag 4.11 leaks | PASS | price_levels minor (4.39 wick is on the 09:34 bar, not 09:32) | platform; 'two bars' should be three |
| 15 | IMG-dba5f6a356a1 (a) | QBTS 2m web platform, 2 Jan premarket to 09:26. Arrow ~9.07→~8.52; VWAP 8.79, EMA 8.57, last 8.49; no later price action | PASS | none | ~500k volume burst is the prior regular-session close, not after-hours; time window |

### Error-rate summary

| Field | Records with an error / checked | Material | Minor |
|---|---|---|---|
| ticker | 0/15 | 0 | 0 |
| timeframe | 0/15 | 0 | 0 |
| category | 0/15 | 0 | 0 |
| chart_date | 0/15 (2 correctly null; #7 could be INFERRED 2024-12-31) | 0 | 0 |
| visible.price_levels | 5/15 | 2 (both in #1) | 4 |
| visible.annotations | 1/15 | 0 | 1 |
| entry / exit / stop markers | 0/15 | 0 | 0 |
| shows_outcome | 0/15 (#3 'yes' could be 'partial'; not counted) | 0 | 0 |
| invented or message-derived content in `visible` | 0/15 (message meanings were kept in interpretation) | 0 | 0 |
| **Core fields total** | 6 field errors in 5 records | **2** | **5** |
| platform | 6/15 | 0 | 6 |
| indicators (VWAP not recognised) | 4/15 (4 of 5 'no VWAP' claims wrong) | 0 | 4 |
| time window / bar count | 3/15 | 0 | 3 |
| volume | 2/15 | 0 | 2 |
| interpretation (not counted elsewhere) | 4/15 | 0 | 4 |
| **All fields** | | **2** | **24** |

- **1/15 records** has a material error (95% Wilson interval ~1%-30%). 10/15 have all core fields correct, and 3/15 have no error at all. Ticker, timeframe, category, date and outcome labelling were reliable throughout the sample.
- Error density differs by batch. Batch e had the only material error and most of the VWAP and platform errors. Batch d had only minor volume and interpretation slips, and the level-2 and sketch records were clean.
- The escalated set is much worse: 21 of 25 escalated images needed corrections, 9 of them material. That set is biased towards hard images, but the same kinds of error recur in both sets (issues 1-4 below).
- The 29 QA corrections are in the corrections file: 4 material (QA #1: price_levels and the three interpretation fields built on it) and 25 minor.

## Systematic issues and recommended fixes for the remaining ~1,300 images

1. **Price and bar-time misreads without tick anchoring.** These caused the only material errors in the random sample and several in the escalations.
   - Evidence: RGTI lower high recorded at ~12.57 instead of ~12.46; WULF premarket low recorded at 4.6x instead of ~5.25 and open ~5.0 instead of 5.49; bar times one or two bars off (QSI spike 09:34 vs 09:38; SES, LICY, SMR, QSI #14); bar counts wrong (UPS 4 vs 3; ASTS 9 vs 5).
   - Prompt fix: any price that drives an interpretation (a drawn line, an entry/exit mark, the session high/low, the open) must be measured on a crop between two labelled ticks. State the bar time as a count of bars after 09:30, or as a range when unsure.
   - Schema fix: add `price_read_method` (pixel|estimate) to price items. A small helper in `07_Scripts` that converts pixel y to price from two ticks would make this cheap.
2. **Later prices leak through DAS status lines, last-price tags and scrolled views.**
   - Evidence: the QSI daily was read as a 'premarket snapshot'; the QSI 2m was 'captured 20 min after the open'; LICY ×2, RGTI IMG-5765deec44aa and the RR daily were labelled shows_outcome 'no'. The random sample handled this well (6/6 leaking images were flagged), so the risk is concentrated in hard charts.
   - Schema fix: add `visible.status_line` {time, values, later_than_last_bar} and `visible.last_price_tag` {value, matches_last_bar}. Rule: if either is later than the last drawn bar, shows_outcome is at least `partial`, and the leak source is listed.
3. **The VWAP line on DAS charts is not recognised.**
   - Evidence: the batch e report states that "VWAP (0) appears in the legend but no VWAP line is drawn". At least 19 pilot records say VWAP is absent or unclear (13 in batch e; regex count). In the sample, 4 of 5 such claims were wrong; the second line was even called 'a second MA' while the status-line VWAP matched it.
   - Prompt fix: DAS plots `VWAP (0)` from 09:30 only. The second smooth line that starts at the 09:30 bar is the VWAP; check it against the status-line VWAP value when one is shown. Charts that are premarket only have none.
4. **Message-derived meanings are stored in `visible` markers.**
   - Evidence: an unlabelled line 'meaning not stated' was put in stop_markers (IMG-c36de0f0fab2); an unlabelled circle was recorded as an exit (IMG-003998a07fa4); green triangles were called 'buy-to-cover' (IMG-0c07db5f5bed); a derived '+0.24' P&L appeared in a summary (IMG-17675d796ad8).
   - Schema fix: `visible.marks` records shape, position and printed label only. Add `interpretation.marker_roles` with role, source message ID and classification. Only printed letters covered by an Oliver legend (L/T per R-20250107-024; S/ST/T per R-20250107-047) may go into entry/exit/stop markers, citing the legend.
5. **Setup characterisation conflates trigger, entry and target.**
   - Evidence: SES trade 1 was recorded as 'short the break of the premarket low' when it was a short at the open covered at that line; the WBA 1-4 mapping; the RGTI spot-1 'retest of the high'.
   - Prompt fix: for each annotated trade write entry mark → price/time, exit mark → price/time, and say which level is the trigger and which the target, each with its source (visible or message). Escalate when the wording could mean either entry or exit ('stop when break $1').
6. **Platform labelling is inconsistent.**
   - Evidence: batches a and e label DAS charts 'unknown' (18 records), and the Trade Ideas watermark was recorded as 'unknown'.
   - Prompt fix: add a recognition table. DAS = title 'TICKER--N Minute' or '--1 Day', legend 'Price (Candle) / VWAP (0) / Moving Average (Expone@10)', 'Volume (BAR)', status line with %PRC. Trade Ideas = watermark. The unnamed web platform with an O/H/V/C/L/D header gets one fixed label.
7. **decision_phase mixes two questions.** It is used both for what the chart depicts and for when the image was made (pilot counts: retro 45, during 35, pre 22, post 14, often for identical review screenshots). Schema fix: split it into `depicted_phase` (pre/during/post relative to the marked decision) and `capture_timing` (live/retro, from the posting time and the status line). All review-channel images get `retrospective_account: true`.
8. **chart_date is taken from the footer instead of the last drawn bar** (RR daily). Rule: chart_date is the date of the last drawn bar, and the footer date is recorded separately.
9. **QA gate.** Re-measure the pixel levels and bar times for a 10% sample of each new batch before it is accepted, prioritising images with drawn levels or execution marks. The pilot shows those are where the material errors are.

## Notes for the coordinator

- `corrections_ACR-PILOT.jsonl` has 89 lines: 26 material, 62 minor, 1 resolution. Each `reason` starts with `[source; severity]`. Each `old` value was copied by script from the current record, so the lines can be applied mechanically. No other agent's file was edited.
- The RR screenshot (IMG-6af71b8d3de0) goes to SES-20250116. This is consistent with the existing override that moves RB-20250116-02 to 2025-01-15.
- Not reviewed here: escalations to other roles (for example DB-S-01), and the empty escalation file for batch e.
