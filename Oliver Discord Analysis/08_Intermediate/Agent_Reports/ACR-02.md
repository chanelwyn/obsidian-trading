---
task: P5-ACR02
role: advanced-chart-reviewer
model: opus
effort: max
status: COMPLETED
scope: 19 open or unresolved chart escalations + blind QA of 30 randomly drawn chart records (training material only)
escalations_reviewed: 19
escalations_resolved: 11
escalations_confirmed: 4
escalations_corrected: 3
escalations_unresolved: 1
qa_records_checked: 30
qa_records_with_material_error: 4
qa_material_errors: 4
qa_minor_errors: 20
corrections_file: 08_Intermediate/Chart_Analysis/corrections_ACR-02.jsonl
corrections_lines: 93
text_corrections_file: 08_Intermediate/Agent_Reports/ACR-02_corrections.jsonl
text_corrections_lines: 30
---
# ACR-02: chart escalations and blind QA of 30 chart records

## Method

- I opened each escalated image and wrote down my own reading before reading the messages and the first analyst's record. Prices that drive a conclusion were measured in pixels between two axis labels; bar times were counted from two labelled ticks. A DAS bar sits just right of its tick. Crops and notes are in `/tmp/oliver/P5-ACR02/`, outside the repository.
- For the quality sample I wrote down ticker, timeframe, window, levels, indicators, marks and outcome from the image, then compared them with the record.
- Verdicts: RESOLVED means the open question is answered. CONFIRMED means the recorded reading stands. CORRECTED means the recorded reading was wrong in part. UNRESOLVED means the answer is not in the authorised evidence.
- Severity: **material** means wrong ticker, direction or timeframe, an invented value, missed outcome leakage or a wrong marker role. Everything else is **minor**.
- Departures from a fully blind protocol:
  - `pack_CHARTS.md` prints the messages next to the image IDs, so message text was visible before I opened the images.
  - For IMG-9e6164b9e910 I saw the first analyst's caption in `show.py` before the image, and for IMG-95fcb9ab4406 a data test printed the tag value first.
  - I rechecked my QA findings on zoomed crops at the end. One claimed error (window start of IMG-18b1bc6c1f1b) did not hold and was dropped.
- No holdout material, rulebook, monthly file or JSON knowledge base was opened. Three images show Discord display names (IMG-68b9201016f3, IMG-280c995802cd, IMG-d51e6eaedb67); they are not reproduced here.

## Part 1: escalations (19)

| Escalation | Images | Verdict | Corrected fields | Confidence | Reasoning |
|---|---|---|---|---|---|
| ESC-TB-R-2024-09-a-02 | IMG-66c27c00c79f (RLAY) | RESOLVED | capture_timing, uncertainty | MEDIUM | Oliver labels this chart 'Strong Upmove' himself, so it is his own example of criterion 1. The only up-leg is on the 2-minute chart, 09:30-09:34: about 6.70 (wick) or 6.80 (open) to just above 7.00, roughly 4-5%, with a first bar of ~911K. The 09:36-09:42 bars then stay small under the 7.05 line and the 09:44 bar breaks it. The stock had gapped down from the prior day's 8.3-9.1 range, so no daily up-move is shown. Answer: in his usage the criterion is met on the 2-minute regular-session leg. He gives no size threshold; do not derive one from this case. |
| ESC-TB-R-2024-12-a-01 | IMG-33fe53980c0c (XPEV), IMG-dcb1523f6ae5 (NIO) | CONFIRMED | uncertainty (both images) | MEDIUM | Message order R-20241210-033 to -037: XPEV chart, 'so easy xpev..', 'NIO also', NIO chart, 'i long the breakout 8k share'. The last sentence follows the NIO chart directly, so the 8k is most likely NIO, as the trade records already say. The line before the XPEV chart is 'So I find the lowest risk to trade' (R-20241210-032), so an XPEV trade is plausible, but he does not state one. Both charts carry only a circle on the breakout (XPEV ~14.20-14.33 at ~09:56-09:58; NIO ~5.25-5.285 at ~09:58). An 8k lot on a ~$4 stock appears in the same week (QBTS, R-20241213-011). Missing: a fill, or a message that names the ticker. |
| ESC-TB-R-2025-01-a-02 | IMG-eddd056ad029 (QSI) | RESOLVED | support_resistance; TRD-20250106-QSI-01 (stop fields) | HIGH (levels) | S is the ~4.60 spike on the 09:38 bar. ST ~4.32 is drawn on the high of the 09:44 bar ('true stop for position(bar high)', R-20250107-047); the next bar, high ~4.37, trades through it. T ~4.26 sits at the EMA10, just under the 09:34-09:36 lows (~4.27). ST lies below the 4.60 and 4.55 entries, so it protects those shorts after the drop and is not an initial stop. Same finding as ACR-PILOT ESC-VB-R-2025-01-b-01. |
| ESC-TB-R-2025-01-b-02 | IMG-c6eda1960a33 (UPS) | CONFIRMED | none | HIGH | The image has no DAS execution markers, only an oval on the 116.91 line at the 09:28 and 09:30 bars. The 09:30 bar spans ~118.0 to ~115.17, so the stated 117 in and 116 out both fit, but exact fills cannot be recovered. Prices come from text only (R-20250131-014 to -020). Same result as ACR-PILOT ESC-VB-R-2025-01-f-02. |
| ESC-TB-R-2025-08-a-01 | IMG-0952f436aae7 (PSKY) | RESOLVED | as in ESC-VB-R-2025-08-a-01 | HIGH (pairing) | 'out' closes the first short: its leader line touches the 13:28 bar, whose high (~16.37) is the first after the first S to exceed the prior bar's high (~16.26). That is his rule 'break prior bar high so that i flat all' (R-20250814-033). The second S follows on the 13:30-13:32 bars. The exit of the second short is not marked and its price is not stated, so it cannot be recovered. |
| ESC-VB-R-2024-09-b-01 | IMG-6ca4108f9054, IMG-68b9201016f3 (MNSO) | RESOLVED | uncertainty, relation_to_message; TRD-20240924-MNSO-01 | HIGH (owner), MEDIUM (order) | The diamonds are Oliver's own fills. The same journal layout carries fills he states in text on other days: KULR 'I short 4.43 area' with a fill table at 4.435 (R-20241227-010, -011) and HIMS 60.50, 61.5 and 62.8 (R-20250221-016). Here the sell is ~12.79, at the break of the ~12.81 first low, and the buy ~12.62-12.63, both on the 10:06 bar. Short then cover is inferred from the falling bar and 'short again'; the sell is above the buy, so the pair is a gain in either order. Size is not shown. The room callout at 12.90 fits the 10:00 ET price. |
| ESC-VB-R-2024-10-b-01 | IMG-f1e95786874b (SMR) | RESOLVED | marker_roles | MEDIUM-HIGH (INFERRED) | Circle 1 (~15.2, 09:58-10:00) clears the 09:46 high (~15.2) and the premarket high (~15.1): opening range breakout. Circle 2 (~16.0, 10:08) breaks a 3-bar pause and circle 3 (~17.4-17.5, 10:46, ~858K volume) breaks a longer flag: both are bull-flag breakouts after an up-move. Circle 4 (~18.0-18.2, ~15:00) leaves the midday base under the high: consolidation near the day high, then breakout. IMG-9267436f3384 repeats circles 1-3 with arrows to their volume bars. The image has no labels, so the mapping rests on shape plus the order of R-20241017-013 to -015. |
| ESC-VB-R-2024-10-b-02 | IMG-af74854d9a17 (NVAX) | RESOLVED | uncertainty, indicators, volume, capture_timing | HIGH (chart); his result unknown | The 09:36 bar breaks the 10.00 line to ~9.75. The status line is a genuine later bar: at 10:08 price traded 10.49-10.58, back above the line, and the tag at capture is 10.12. So the break worked for a few minutes and had reversed within ~32 minutes. It is not a clean success; use it as a counterexample for holding a breakdown, not as proof that the trigger failed. '我既easy play' (my easy play) suggests it was his own play, but no fill or result is stated. |
| ESC-VB-R-2024-10-d-01 | IMG-c064875ef1fa (PHUN) | RESOLVED | uncertainty, relation_to_message, time_window_visible; TRD-20241028-PHUN-01, EV-R-20241029-010-a | HIGH (direction), MEDIUM (traded) | His slide S-20241214-002 lists '28-Oct-2024 PHUN Bouncy ball Breakdown' under 'Bouncy ball example: Me' (EV-S-20241214-002-f). That fits the chart (the circled ~10:32 bar breaks the ~10.70 line to ~10.08, then price returns to ~10.6) and the next messages, which call the examples essentially the same trade and say why he used to prefer the short side (R-20241029-011, -012). So PHUN is a short-side example of his own. 'Traded' rests on the heading 'Me', which is not proof: the same list names TIGR of 2 October 2024, a day on which he says he missed a TIGR short (R-20241003-015). Entry, size and result are not stated. |
| ESC-VB-R-2024-10-d-02 | IMG-e2425d99b0e9, IMG-d67bce1dbe6f, IMG-688bd24f7f0f, IMG-b0907b23bbcc, IMG-ea2b24df6bd6, IMG-9b96e3cb5d15, IMG-f90f65d8e357 | RESOLVED | uncertainty (all seven), indicators (IMG-b0907b23bbcc) | HIGH | The price tag is the last price at capture. TVGN shows 2.76 on the 2-minute chart ending 10:02 (last bar ~2.90) and on the 15-minute chart ending 19:55, where it equals the last bar (IMG-06e0d5fbc31c). In 65 ticker-days with both kinds of image the tags are identical in 38 and within 1% in 11 more. The status line is the bar under the cursor, not a clock: the PONY line '10:06 ... C: 8.04' on a chart ending ~08:48 equals the 10:06 bar drawn on IMG-8d3d15a010e6, and on other charts it points to a bar before the last one. Both can leak later prices; neither dates the screenshot. Charts with two EMAs show several black tags, and some are line values, not prices. For blind exercises crop off the right axis strip and the bottom status line. |
| ESC-VB-R-2024-12-a-01 | IMG-33fe53980c0c (XPEV), IMG-dcb1523f6ae5 (NIO) | CONFIRMED | as in ESC-TB-R-2024-12-a-01 | MEDIUM | Most likely NIO, by message order (see ESC-TB-R-2024-12-a-01). The only price evidence is the mark: the oval covers ~5.25-5.285 and the ~09:58 bar breaks the prior high of ~5.28, so an entry near 5.27-5.28 is INFERRED, not a fill. No later record in the merged evidence returns to this trade. Missing: a fill, or a message that names the ticker. |
| ESC-VB-R-2025-02-c-01 | IMG-c764d8fea452 (TH) | CORRECTED | marker_roles, marks, summary, price_action, relation_to_message, setup_candidates, indicators, uncertainty, capture_timing; EV-R-20250226-002-a | HIGH (marks, '9'), MEDIUM (roles) | The stroke (~4.91 to ~4.89) lies on the 09:32-09:42 highs. Oval 1 (09:44, ~4.88-4.905) is a rejection just under it. Ovals 2-4 are on the bars that break small flat bases (10:02 ~4.73-4.77; 10:08-10:10 ~4.70-4.73; 10:18-10:20 ~4.60-4.625), not on bounce bars as recorded. The EMA10 runs above price from ~09:46 to ~11:36, not under it. '9' is a slang intensifier (same use in R-20240922-008, R-20241001-024, R-20250130-023, R-20250710-016, R-20251016-017), not a level, time or size. He took the trade: 'these two trade earn more' (R-20250226-009, with ABR). Entry, stop, target and size are not stated and cannot be reconstructed. |
| ESC-VB-R-2025-04-b-01 | IMG-f226dfa738b4, IMG-78c96e518afe, IMG-d6afcddb5566 (PONY) | RESOLVED | marker_roles, uncertainty (IMG-d6afcddb5566) | MEDIUM-HIGH | Image 1 is an if-then plan for a short under the 6.84 day-1 low; by 10:06 price was at 8.04, so it had not triggered. Images 2 and 3 are the long alternative: arrows under two higher lows (~7.32, ~7.39), trigger 7.62 (circle) and a T on the 7.87 line. T is a target by his own legends (R-20250107-024, -047), and 7.87 equals the second premarket high of that morning (~05:45). No message says he traded it, so the trade status stays unclear. |
| ESC-VB-R-2025-06-c-01 | IMG-e7ea39a00feb, IMG-a5a0a2f71d39 (WOLF), IMG-d5737c5263bc (ONMD) | CORRECTED | marker_roles (all three), relation_to_message, support_resistance, price_levels, uncertainty; EV-R-20250625-015-a, TRD-20250624-ONMD-01, TRD-20250624-WOLF-01 | MEDIUM-HIGH | The marks can be used as INFERRED markers, but not with the recorded roles. ONMD is reversed in the record: the circle is on the 09:58 bar that breaks the 0.55 line (the long), and the T stands on the ~0.64 line (the target). WOLF: the circle and line at ~0.62 are the first long ('long ok size at 0.63 break', R-20250625-008), the loop at ~0.66 (~10:29) is the big add ('this break 0.66 i go huge', R-20250625-013), the loop at ~0.68 is unlabelled, and the T at ~0.725 is the target, just under the ~0.738 high. The record called that loop and the T exits. No message or mark gives an exit, so exits stay unknown. |
| ESC-VB-R-2025-07-d-01 | IMG-0446382a69d9, IMG-a1d25d1e05bc, IMG-98602e8cf340 (ESPR) | RESOLVED | marker_roles, indicators, shows_outcome, uncertainty | HIGH (mapping) | 1 = price really capitulates, far from EMA and VWAP. 2 = volume 2x to 3x. 3 = no news (written beside the 3; the newest item on the page is from 9 June). 4 = daily resistance 1.93-2.09. The numbers follow the images, not the order of the text list (R-20250725-006). The '20%' bracket runs from ~2.07 to ~1.71 (-17%) and ends on the VWAP, so it shows the move back to the VWAP. No entry mark is drawn, so whether he means the peak or the first drop is not documented on these charts. |
| ESC-VB-R-2025-08-a-01 | IMG-0952f436aae7 (PSKY) | CONFIRMED | marker_roles, marks, last_price_tag, uncertainty (bar times); EV-R-20250814-030-a, TRD-20250813-PSKY-03 | HIGH | The recorded reading stands; times move by about one bar. First S: 13:16-13:18 bars, ~16.75-16.87, above the EMA10 (~16.6), his first target. 'out': 13:28 bar, high ~16.37 against ~16.26 on the bar before; it closes the first short. Second S: 13:30-13:32 bars, ~15.94-16.16, at the break of the ~16.03-16.09 lows of the three bars before. All are axis readings of drawn marks, not fills. The second exit is not marked; price reached the VWAP at ~14.45 by 13:54, which he says he could not hold to. |
| ESC-VB-R-2025-09-a-01 | IMG-b6474253d9f7 (LCID), IMG-a0939fcf67c6, IMG-5f3c107fa123 (VFF) | RESOLVED | uncertainty (both), summary and price_levels (IMG-a0939fcf67c6) | HIGH | 'I take this trade but small size' (R-20250905-039) stands between the VFF daily chart and the VFF text, and R-20250905-041 to -046 go on to describe that VFF long. The LCID sentence (R-20250905-037) is a general alert rule. No message says an LCID short was taken. The trade records already say this; only the chart notes needed changing. |
| ESC-VB-R-2025-10-e-01 | IMG-e305b7a1a0bc, IMG-103d3ed1f69e (CRML) | CORRECTED | marker_roles, marks, summary, relation_to_message (first image); price_levels, summary, uncertainty (second) | MEDIUM | Lower mark (~25.88-26.0): the chased short ('追26short', R-20251016-017). Upper mark: a small circle at ~26.57-26.69 on the upper wick of the 09:34 bar, followed by a drawn sad face. It is best read as where a close stop was hit, not as the alert. The alert was 26.5, as he states (R-20251016-009); that equals the 09:30 open (~26.50, recorded as ~26.35). The drawn 'Alert' line underlines the ~26.2 low, so text and drawing mark two different levels. The stop-out reading is INFERRED: no fill or label confirms it. |
| ESC-VB-S-2025-01-a-01 | IMG-89b399376c83 (student schematic) | UNRESOLVED | none | n/a | The image is a student's own sketch and question, so it cannot contain the answer. Oliver deferred it to a monthly review. Missing: that reply. Two earlier searches found none and I did not search again. |

Tally: 11 RESOLVED, 4 CONFIRMED, 3 CORRECTED, 1 UNRESOLVED. Two pairs describe the same trade: the NIO/XPEV rows and the PSKY rows.

Still not recoverable from any chart: his exits on WOLF, ONMD and the second PSKY short; fills on UPS, TH, NVAX and PHUN; and whether he traded XPEV, PONY (28 April) or ESPR.

## Part 2: blind quality sample (30 records)

| # | Image (batch) | Blind reading | Verdict | Core-field errors | Other minor |
|---|---|---|---|---|---|
| 1 | IMG-010aacb7843d (VB-R-2025-02-b) | CLF 2m and daily, 13 Feb 2025. Circles ~11.0 (~11:10) and ~11.2 (~15:25). Full session. | minor errors | none | daily low is ~9.0 in late December, not ~9.4 in January |
| 2 | IMG-0487b134dff2 (VB-R-2025-02-d) | RUN 2m, 27-28 Feb 2025, to 10:14. Line 7.91; circle ~7.16-7.22 on the break of the 7.2 base; low ~7.02. Outcome shown. | OK | none | none |
| 3 | IMG-18291eda0674 (VB-R-2025-08-a) | PSTV daily, BigCharts, to 4 Aug 2025. Red line ~0.6; last bar ~0.59 to ~0.74. | minor errors | none | platform 'unknown' although BigCharts is printed; window starts ~early May, not June |
| 4 | IMG-183725947cb4 (VB-R-2024-09-a) | Sketches: PDD flat-top breakout, LUNR blow-off top, NIO down legs under an EMA with the low circled. | OK | none | none |
| 5 | IMG-18b1bc6c1f1b (VB-S-2025-10-b) | UAMY 1m in Futu, video frame, 16 Oct 2025, 09:57:23 ET. Price 11.92, low 11.88. | OK | none | none |
| 6 | IMG-1f9209466e9c (VB-S-2025-08-a) | Book page on if-then statements. Not a chart. | OK | none | none |
| 7 | IMG-258d6411e60c (VB-S-2025-09-a) | Scanner list 'Capitulation Mid cap': HOND, PLUG, SERV; HOND rows circled. | OK | none | none |
| 8 | IMG-280c995802cd (VB-R-2025-06-b) | Discord crop with a question about RCAT (display names not reproduced). | OK | none | none |
| 9 | IMG-34c869a28864 (VB-R-2024-12-a) | QBTS 2m, 12 Dec 2024, to 09:50. Line 4.03; red line ~4.195 with a circle on the 09:48 bar; next high ~4.32. Tag 4.07. | minor errors | none | 2.2M bar and flush one bar early (09:32, 09:34-09:36) |
| 10 | IMG-43285ffc40e5 (VB-R-2025-10-d) | GPUS 2m, 9 Oct 2025, to 09:52. Line 0.55; ellipse on the last lower wick (~0.50 to ~0.46). | minor errors | none | printed 0.53 tags not recorded |
| 11 | IMG-4b0b80b99074 (VB-S-2025-11-a) | Trade Ideas pricing page. Not a chart. | OK | none | none |
| 12 | IMG-62c8bdfb2480 (VB-R-2024-08-a) | LI 2m, 28 Aug 2024, to ~11:27. Areas 1 (~19.2), 2 (~18.5-18.0), 3 (~17.5) with red sell and green buy arrows. Tag 17.75. | MATERIAL ERROR | Marker role: green arrows (covers of shorts 1 and 2) called 'entry' | window ends ~11:27, not ~11:50; the day's -15% called a gap; capture 'intraday' taken from the cursor clock |
| 13 | IMG-643dcf785213 (VB-R-2024-12-a) | QBTS 2m, 12 Dec 2024, to 09:40. Line 4.03; drawn stroke from ~4.185 to ~4.11 is a projection. Tag 4.07. | MATERIAL ERROR | Leak missed: shows_outcome 'no', though tag 4.07 is a later price near the drawn target | 2.2M bar is 09:32, not 09:30 |
| 14 | IMG-6a18986812e0 (VB-R-2025-09-b) | NFE 2m, 8 Sep 2025, full day. Circle ~1.53 on the ~13:45 breakdown; morning low ~1.27; close ~1.39. | minor errors | none | morning low ~1.27, not ~1.33 |
| 15 | IMG-6b7668209570 (VB-R-2024-10-a) | TIGR 2m, 2 Oct 2024, to 11:36. Red line ~7.90-7.95, circle on the ~11:04 break; low ~7.27. Tag 8.31. Outcome shown. | minor errors | none | 8.62 is the ~10:06 high, not a premarket or opening high; circle called 'entry' of a team member; the text names Lance and Oliver missed it |
| 16 | IMG-757c30b40699 (VB-R-2025-03-a) | QBTS 2m, 19 Mar 2025, to 12:38, Bollinger bands. Red line ~10.83, circle on the break; low ~9.82. Outcome shown. | minor errors | none | break is 09:40-09:42, not ~09:45; line runs to ~10:18, not ~09:55 |
| 17 | IMG-8354b2a977ae (VB-R-2025-01-b) | SERV daily, 4 Nov 2024 to 7 Jan 2025. Line 20.29; oval at the 7 Jan open under the 6 Jan low. Tag 18.50. Outcome shown. | MATERIAL ERROR | Leak understated: the complete 7 Jan bar is called in progress, shows_outcome 'partial' (borderline) | window starts 4 Nov, not 4 Dec |
| 18 | IMG-958a38400bb4 (VB-R-2024-11-a) | RUN 2m and daily, 6-8 Nov 2024. Red line ~11.2-11.4, circle at the 8 Nov open break. Outcome shown. | minor errors | none | circle on the break merged with the line as 'level' |
| 19 | IMG-95fcb9ab4406 (VB-R-2024-11-d) | MSTR 1m on a social post, 21 Nov 2024, third party. Sells ~535-510, buys ~440-428. Tag 486.52. Outcome shown. | MATERIAL ERROR | Marker role: the green stack at the low (the cover) called 'entry' | none |
| 20 | IMG-98aa738acfba (VB-R-2025-04-a) | UAA 2m under a Patreon banner, 3 Apr 2025. Two black lines. | OK | none | none |
| 21 | IMG-9d401f26595b (VB-R-2025-11-a) | SNDK daily, 10 Jul to 13 Nov 2025. Line 267.75; no hand marks; close 236.77. Outcome shown. | OK | none | none |
| 22 | IMG-9e6164b9e910 (VB-R-2024-09-b) | Two schematics, circle at the breakdown. | OK | none | none |
| 23 | IMG-a3d7ee4394ce (VB-R-2024-08-a) | IQ 2m, 22-23 Aug 2024, to 09:44. Red line ~2.51, circle at the ~09:34 bars; low ~2.31. Tag 2.35. Outcome shown. | minor errors | none | capture 'intraday' taken from the cursor clock |
| 24 | IMG-b4e57a91a6ce (VB-R-2025-07-a) | CRCL daily and 2m, 24 Jun 2025. Line and circle ~245 on the ~13:15 break; low ~221. Outcome shown. | minor errors | none | drawn daily curve starts at ~130, not ~100 |
| 25 | IMG-be9e3d361edd (VB-S-2024-12-a) | Chat bubble asking for the case-study slide. | OK | none | none |
| 26 | IMG-c0a9bf2d0d64 (VB-R-2024-10-a) | BEKE daily, 7 Aug to 7 Oct 2024. Line 26.0; last bar opens 25.89, low ~22.96. | OK | none | none |
| 27 | IMG-c99a74635594 (VB-R-2025-01-e) | IREN 2m, 24-27 Jan 2025, to 09:40. Circle ~10.55 at the last low. Outcome not shown. | minor errors | none | platform 'unknown' (DAS); VWAP called missing, but drawn; last bar 09:40, not 09:36 |
| 28 | IMG-d51e6eaedb67 (VB-S-2025-01-a) | Discord member-list crop (names not reproduced). | OK | none | none |
| 29 | IMG-d9c1dcb1a57f (VB-R-2025-05-d) | WOLF 1m, 21 May 2025, to 13:17. Lines 1.00 and 0.95; circles ~0.95, ~1.00, ~1.05; run to ~1.40. Outcome shown. | OK | none | none |
| 30 | IMG-e9be7efadb58 (VB-S-2025-07-a) | Discord crop of Oliver's review posts with WULF and SES 2m charts. | OK | none | none |

## Error rates (blind sample)

| Measure | Result |
|---|---|
| Records with a material error | 4 of 30 (13%, 95% Wilson interval 5-30%); 4 of the 21 images that are charts (19%, 8-40%) |
| Material errors by type | marker role 2, outcome leakage 2 (one borderline, IMG-8354b2a977ae) |
| Wrong ticker, direction, timeframe, chart date or category; invented values | 0 of 30 |
| Minor errors | 20 in 14 records: bar times or window limits 7, price levels or moves 5, platform, indicator or tag missing 4, capture timing 2, role wording or attribution 2 |
| Records without any error | 15 of 30 |

- IMG-958a38400bb4 is counted as minor because the merged role is incomplete rather than wrong. Counted as material, the rate is 5 of 30 (17%).
- Both v1 pilot records in the sample (IMG-8354b2a977ae, IMG-c99a74635594) have errors. Among the 28 v2 records, 3 have a material error (11%).
- ACR-PILOT found a material error in 1 of 15 records. Both samples are small, so the difference does not show a change in quality.

## Systematic problems

Counts come from field and text searches over `01_Data/Chart_Records.jsonl`. I did not open the images listed as "not opened".

1. **Later prices not treated as leaks.** Of 782 DAS records, 296 have a price tag that does not match the last bar and 408 have a status line later than the last bar. Nine of these still say `shows_outcome` "no". IMG-643dcf785213 is fixed here. Not opened: IMG-150a2dafbcf2, IMG-bb6025705609, IMG-0649fa9d4a8b, IMG-1b82df226adb, IMG-fb4653b0c62f, IMG-6c0087ec3afe, IMG-ffac1f898018, IMG-0d6140eb40b5. Check them before any blind exercise. A further 18 records still call the tag unknown, stale or unmatched in `uncertainty`; ESC-VB-R-2024-10-d-02 now settles its meaning.
2. **`capture_timing` is a guess.** 187 DAS records say "intraday" although every linked message was posted with the market closed; in 137 of them the status line is later than the last bar. In 10, the tag equals the one on an after-close capture of the same ticker and date. Treat the field as unknown unless a message says otherwise.
3. **Sell and buy arrows share one "entry" role.** Five records. Two are fixed (IMG-62c8bdfb2480, IMG-95fcb9ab4406). Not opened: IMG-e379598c191f, IMG-d3f5f8566a5c, IMG-f11c7e42e224.
4. **"T" read without Oliver's legend.** He defines T as take profit or target three times (R-20241108-007, R-20250107-024, R-20250107-047). IMG-d5737c5263bc called it a level, which reversed the trade, and IMG-e7ea39a00feb called it an exit. Not opened: IMG-393874842025 and IMG-d7c288ec99b7 (level), IMG-0c5b241d82a3 (unknown).
5. **Bar times drift** on DAS 2-minute charts, usually by one or two bars, in a few cases by more than ten minutes. Use chart-read times as approximate unless a correction row says they were measured.
6. **v1 pilot records outside the pilot's own sample.** 11 records show a DAS legend but have platform "unknown" (batches VB-R-2025-01-a and VB-R-2025-01-e; IMG-c99a74635594 is fixed).
7. **Last bar called incomplete.** 13 records posted with the market closed do this, most of them only as a possibility. IMG-8354b2a977ae stated it as fact and is fixed.
8. **Privacy.** The record of IMG-68b9201016f3 quoted a room member's handle. The correction row replaces the text and leaves `old` empty on purpose. The handle is still in the batch file of VB-R-2024-09-b, which I may not edit.

## What I did not check

- The 14 images marked "not opened" above.
- Nine escalated charts were read on zoomed crops (QSI, PSKY, TH, CRML, ESPR, ONMD, WOLF, SMR, MNSO); the others at normal size.
- The position of the status-line bar was measured by hand on 18 charts only.
- Trade and evidence records were checked only where they rest on a mark I corrected.
- I did not search again for the reply missing in ESC-VB-S-2025-01-a-01.

## Notes for the coordinator

- **Applying the files.** Run `merge_extraction.py`. In a read-only simulation all chart rows survived and no text row overlapped another corrections file. The merge applies files in alphabetical order, so ACR-02 runs before ACR-PILOT and P5-COORD; if a later file changes the same field, that file wins.
- **Most consequential text corrections.** EV-R-20250625-015-a (ONMD entry level is 0.55, not ~0.64), TRD-20241028-PHUN-01 (short, his own example) and TRD-20240924-MNSO-01 (win, read from his fill marks).
- **Read as taken by inference.** TRD-20240828-LI-01 to -03 now have status "taken" because DAS execution arrows stand at each numbered area of his own chart. No fill price, size or result is readable.
- **Documents that still describe these rows as open:**
  - `SET-ANTI.md` lines 102 and 218, `SET-BREAKDOWN-SHORT.md` lines 498 and 663: the PSKY bars are settled; prices remain axis readings. Line 663 also covers MNSO, whose diamonds are his own fills.
  - `SET-BREAKOUT-LONG.md` lines 113 and 399, `SET-OPENING-RANGE-BREAK.md` line 97, `SET-RANGE-AT-TOP-BREAKOUT.md` line 387: the SMR mapping is checked (INFERRED, MEDIUM-HIGH). RLAY's up-move is the 09:30-09:34 leg.
  - `SET-CAPITULATION-SHORT.md` line 224: the ESPR marks are mapped; the entry point stays undocumented.
  - `Exceptions_and_Contradictions.md` line 255: IMG-98602e8cf340 has now been read. It shows point 4, daily resistance at 1.93-2.09.
  - `Psychology.md` lines 87 and 389: the CRML alert is 26.5 as stated; the drawn line marks the ~26.2 low.
  - `Strategy_Evolution.md` line 397: the 8k long is most likely NIO.
- **Not changed, for the evidence auditor.** TRD-20250224-TH-01 has result "unknown", but R-20250226-009 ('these two trade earn more') supports a win. For TRD-20251015-CRML-01 a stop-out near 26.6 is only an inference from the drawing.
