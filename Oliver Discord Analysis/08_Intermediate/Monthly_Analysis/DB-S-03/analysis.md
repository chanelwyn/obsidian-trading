---
batch_id: DB-S-03
split: training
kind: document
documents: 2
---
# DB-S-03 analysis: two STU-001 earnings-day playbook documents

Scope: two student PDFs (VFC 29-Jan-2025, 15 pp; FLNC 11-Feb-2025, 25 pp), both authored by STU-001. Everything inside them is student material (UNVERIFIED, I-7). Oliver's only reply is general feedback on the FLNC document (S-20250212-002..005); there is no Oliver reply on VFC. Chat messages are cited through `documents.jsonl` and `qa_pairs.jsonl`, not extracted (I-6). Dates: posting 2025-01-30 / 2025-02-12 HKT; trading 2025-01-29 / 2025-02-11 ET; chart dates are the same sessions (daily charts end on the session bar).

## Document 1: VFC In-play after Earnings Jan 29, 2025 (ATT-deb5f8ea72cc29de)
Author STU-001, posted S-20250130-001 (08:56 ET on 2025-01-30, the day after). Purpose: self-review of a losing long. Structure: recap, 3-question daily template, premarket plan, a timestamped sequence of Level 2 / time-and-sales / 2-minute screenshots with narration, graded review.

Page notes:
- p1 recap and a daily chart: long decline to a low in the lower teens, then a long climb with a near-vertical final leg; red line far below price. Student: main failure was not seeing over-extension; "Capitulation should have been an easy play" (EV-S-20250130-001-a, -b).
- p2 template answers (upward; volume and price change high; very far from the EMA) and a premarket 2-minute chart with a spike to the premarket high.
- p3 plan "Long the stock past 28.5" (Level 2 header shows PM H 28.50, DAY H 28.50) and the hindsight alternatives: short the first red bar, or short below the premarket low near 26, aiming at the 20MA.
- p4-5 time-and-sales at 09:30:36 (green prints at 27.99) and a zoomed 2-minute chart (axis 27.50-28.20): green through 28, then red presses back to 27.75.
- p6-8 entry: Level 2 around 28.5, "no tape to support buy"; buy 28.5, filled 28.47; at 09:33:01 a 9046-share green print at 28.55 and bid 28.60 / ask 28.70.
- p9-10 hold reasoning: bid holds with minimal ask pressure; 29 passes without green prints ("signal two").
- p11 daily chart, last tag 28.91 (+2.32, 8.73%); student says about 25% above the 20ma (estimate, not measured).
- p12-13 at 09:34:11-09:34:17 red prints with ask pressure at 28.45-28.53 (marked Bid); student held ("PERFECT spot to short").
- p14 exit sold 28.3, filled 28.29, about 09:35:40 (about -0.18 per share from the stated prices; size unstated).
- p14-15 review: in play yes; daily over-extended; chart setup yes; tape confirmation no; exit signals missed; management D.

Reasoning chain (all student): pre-decision plan = premarket-high break; during = entry on Level 2 without tape, hold through red prints; post = loss; retrospective = fade the extension to the 20MA. The student's own checklist required tape confirmation and he admits it was missing, so the trade broke his own rule.

## Document 2: FLNC In-Play after Earnings +26 (ATT-fa3f96f3ff1acfc7)
Author STU-001, posted S-20250212-001 with "no plan survives contact with the market". Purpose: self-review plus (implicitly) a request for Oliver's playbook review. Trading date 2025-02-11 inferred from the page-1 broker clock (22:32-22:35, equal to 09:32-09:35 ET if HKT) and Oliver's own FLNC remarks in R-20250212-015/-016 (date header 11-Feb-2025 at R-20250212-001).

Page notes:
- p1 recap, theme "Wait for tape", and a broker execution list: Sold 150 at 7.27, Bought 150 at 7.07 (+28.77 printed), Bought 100 at 7.04, Sold 100 at 7 (-4.09 printed).
- p2 daily chart (last 7.71, -41.01%, steady slide from over 20) and template answers.
- p3 premarket 2-minute chart to the 7.5 low (Level 2 later shows PM L 7.47); Plan A buy a bounce near 7.5, Plan B short the second drop; a student paraphrase attributed to Oliver on first-touch bounces (EV-S-20250212-001-d, LOW, escalated).
- p4-7 09:30:25-09:30:44: bid 171 at 7.55 against ask 197, then a 286-share bid at 7.50 ("READY FINGERS"), then the bid vanishes and prints reach 7.47.
- p8-13 09:30:57-09:31:49: price 7.40, 7.37, 7.30; the student could not buy the rebound ("technical problems"); tape at 09:31:41 shows prints near 7.65-7.71, then red returns. This sits against the recap line that the bounce "did not happen" (INFERRED tension).
- p14-15 09:32:20 bid 722 at 7.37 vs ask 232 at 7.38; large 7.37 prints at the bid up to 1000; "Then I missed it".
- p16-18 trade 1: short at 7.30 plan, filled 7.27; ask size 136 circled at 7.21; down to 7, dip through, rebound; covered 7.05, filled 7.07 at 09:33:44.
- p18-22 new plan at the $7 whole number (three-point tape checklist), "Honestly no tape but worth trying, stoploss at 7", long 7.04, stopped at 7 (the 99-share EDGX bid circled on p22).
- p23-25 review: trade 1 C++; trade 2 D, "Really shouldn't have started this trade, especially without tape"; size smaller because "really guessing" (page 1 shows 100 versus 150 shares).

## Oliver's feedback (via qa_pairs only)
QA-S-20250212-001: Oliver says the detail of the work is "same as mine", predicts profitability, and suggests adding the ideal price and moment, entry, exit and sizing. The student replies that sizing is random (about $1000 a trade, risk about $20-30). This is general guidance on documentation, not a comment on FLNC or VFC decisions. S-20250213 messages (Oliver: take the trade that makes most sense to you) follow a student comment on "feeling" and may or may not refer to the document.

## Candidate observations (student-sourced, no principle promoted)
- Student rule: confirm the chart setup with tape (red prints failing, bid support, green prints) before entry; both documents grade trades low when tape was missing. UNVERIFIED; Oliver elsewhere talks about tape, but nothing here confirms the student's version.
- Student rule: over-extension from the 20ema argues for fading a gap-up rather than buying the premarket-high break (VFC). Single session, student hindsight, MEDIUM at best; selection bias (the student chose to review a loss).
- Student claim attributed to Oliver: first touch of a whole number or premarket low after a gap down has a high bounce chance. Counterexample directly under it: the FLNC session itself, where the first touches at 7.5 and 7 did not give a tradeable bounce, and Oliver (cross-channel) says the daily chart had no support and capitulation EV was low (R-20250212-012, -040). Partial support: R-20241107-010/-011 (strong market, gap-down names bounce). Conditional; escalated (ESC-DB-S-03-01).

## Terminology
Capitulation / capitulation play (student use: short an over-extended stock toward the 20ma; Oliver's own direction conventions unresolved, ESC-DB-S-01-02); ask pressure / bid support / red print / green print (tape language); hidden bid; 仆街唔好喊 = "if you blow up, do not whine" (coarse); 20ema / 20ma; Level 2; time and sales; "fight for price" (checklist item marked N/A, meaning undefined here).

## Contradictions and open questions
- FLNC recap versus pages 11-12 (bounce "did not happen" vs a rebound to about 7.7 that could not be traded).
- Template origin (ESC-DB-S-03-02, linked to ESC-DB-S-01-01).
- Clock zone of the execution list (HKT inferred); broker platform unnamed.
- No size or dollar P&L for VFC.
