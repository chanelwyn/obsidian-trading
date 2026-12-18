# DB-S-01 analysis: documents in the my-students channel (Dec 2024 - Jan 2025)

Batch: 6 documents (1 Oliver slide deck, 1 Oliver scanner layout, 1 Oliver voice message, 3 student playbooks). Pages viewed: 37 (7 + 10 + 15 + 5); LTI read in full as XML; voice message inaccessible. Evidence IDs are anchored to the posting message. Student text is `STU-###` evidence of student belief only; classification `UNVERIFIED` unless it is a directly visible fact.

## Summary of what the batch shows
- Oliver's own material is thin on reasoning but rich on labels and tools: the deck gives his raw setup labels and example dates, the LTI gives his exact scanner thresholds, the chat replies give his stock-selection logic for the quantum names.
- No Oliver comment on any student playbook exists in the room. He explicitly says he replies in detail only at the monthly live (EV-S-20250115-005-a) and offers a playbook review there (EV-S-20250116-005-a). Student playbooks therefore document students' interpretation, not Oliver's feedback.
- Three student documents share one template (3 daily questions and a 7-step review with letter grades), probably class-taught (ESC-DB-S-01-01).

## Candidate principles (Oliver-sourced only)
1. Capitulation and bouncy-ball setups are taught through dated example lists with an A+ grade for cleanest examples; bouncy ball is described as 'Daily over extended' (EV-S-20241214-002-f, -g, -h). EXPLICIT (labels), INFERRED (A+ meaning), MEDIUM.
2. Stock selection for the quantum theme was by following a sector for about a month in non-earnings season, not by scanner (EV-S-20241231-004-a, EV-S-20241231-009-a). EXPLICIT, HIGH. Scope: 2024-12-30 and similar theme days.
3. Watchlist with price alerts at levels and 'prior bar low' alerts on the day's focus names (QBTS, RGTI) (EV-S-20241231-009-a). OBSERVED, MEDIUM.
4. Float/price ratio is a characterisation of spread/slippage risk and stock 'character', golden around 10, 20-100 better than below 3, but not a hard filter (EV-S-20250105-006-a, -010-a). EXPLICIT, HIGH for the statements; one source and the voice message is missing, so overall MEDIUM.
5. Tape-execution techniques (hold bid, refresh ECN, hunt order) are a distinct teaching topic Oliver planned to film (EV-S-20241215-001-a). EXPLICIT, HIGH; content not given.
6. Calibration advice: compare your own picks with his over 1-3 months (EV-S-20241231-010-a). EXPLICIT, HIGH.

## Document 1: ATT-b3a6dea5a2b6f6f1 'Share' (Oliver, posted 2024-12-14 20:25 HKT, Saturday)
Context: students asked for 'today case study slide' (image IMG-be9e3d361edd, Oliver: 'this is what people ask'). STU-003 guessed the wanted material was refresh ECN / hold bid / hunt order; Oliver replied he may film that next week.
Page notes (text-only slides, no charts):
- p1 title 'Share' only.
- p2 'Capitulation example: Me' May 2024: IOVA 10-May ('.46 hold ask at bottom'), FGEN 7-May, NVAX 13-May ('Capitulation to last day pre market high'), MPW 13-May.
- p3 same heading: HIMS 20-May, SMMT 31-May, HUMA 31-May (1).
- p4 same heading: HUMA 31-May (2), M 11-Dec 'A+', DELL 27-Nov 'SSR Capi Bounce', HIMS 27-Nov 'A+', QBTS 11-Dec 'A+'.
- p5 'Capitulation example: Lance': DERM 18-Oct-2019, AXSM 1-Oct-2019, both A+.
- p6 'Bouncy ball example: Me': PHUN 28-Oct 'Bouncy ball Breakdown'; TIGR 7-Oct 'Daily over extended Breakdown Day low 13 Short A+'; TIGR 2-Oct 'Daily Capitulation Opening range breakdown Short A+'.
- p7 'Bouncy Ball example: Lance': CLVS 2-Dec-2019 'Daily over extended chart So Good A+'; AGRX 6-Nov-2019 'Daily Over extended A+'.
Observations: 19 entries, 9 'A+', direction stated only for the two TIGR shorts. 15 entries are Oliver's, recorded as `taken` with MEDIUM confidence (heading 'Me' only); 4 Lance entries `unclear`. Open: label semantics (ESC-DB-S-01-02). Oliver's QBTS 11-Dec-2024 'Capitulation A+' and the students' Jan 2025 quantum playbooks are different sessions.

## Document 2: ATT-e5ee714ab2a1077a Trade Ideas layout (Oliver, posted 2024-12-30 11:06 ET)
Requested by STU-014 on 2024-12-29; Oliver 'ok, but maybe later, so busy'. Decoded filters (names and values exact in evidence quotes):
- Capitulation Downside (w12): MinFloat 10,000,000; MinPrice 1; MinVol5D 2,000,000; MaxU5DP -10; sort MaxU20DP, local sort U5DP ascending. Capitulation Upside (w9): MinU5DP 10; MinFloat 1,000,000; same volume/price floors; local sort U5DP descending.
- Bouncy Ball (w10): MaxFCP -8, MinRV 1.5, MinFloat 10M, MinPrice 0.5, MaxPrice 300, MinTV 100,000, MinVol5D 500,000, sort MaxPV. Bouncy Ball (w20): MinFCP 4, MinFOP 3, MinRV 1.5, MinTV 300,000, sort MaxFOP.
- Second Day Play (w18): MinFCP 4/MaxFCP -4, MinRD 80/MaxRD -20, MinRV 2, MinVol5D 3,000,000, MinFloat 10M, sort MaxPV.
- Low float downtrend (w4): MaxFloat 50M, MaxFOP -1, MinRV 2, MinTV 1,000,000, price 1-100, sort MaxTV.
- Gappers > 4% low float (w7): MinGUP 3/MaxGUP -3 (name says 4), MinU0 111/MaxU0 50,000,000, MinTV 500,000, price 1-50, sort MaxFCP.
- Down Gappers (w15, w17), Volume Leaders (w1, w16, w19), Earning (w2: MinEarningD -1.25 to MaxEarningD 0.5, MinFloat 50M, MinPrice 5, sort MaxFCP).
- Alerts: Vol Price Spike (MinPUp1 0.5/MaxPUp1 -0.5, MinVol1 1000, MinVol 1,000,000, MinTV 500,000, MinFloat 20M, MinATR 0.2), Capitulation Mid cap (new high/low, MinPUp2 3/MaxPUp2 -3, MinUp2 2/MaxUp2 -2, MinRV 2, MinTV 1,000,000, MinFloat 20M), Small Capi upside (MinPUp10 5, MinPUp2 2, price >= 5) and downside (MaxPUp10 -5, MaxPUp2 -2).
- Charts: HOLO Daily (Volume, SMA, EMA), 2-minute 12/30/2024 (Volume, SMA, VWAP), 60-minute 12/30/2024 (Volume, EMA); premarket/postmarket and orders shown. Single-stock windows: MARA, IOVA. Not stated as trades.
Terminology: code meanings (FCP, FOP, GUP, U5DP, PUp, RD, PV, U0) are standard Trade-Ideas names, not defined in the file: interpretations are flagged. Inverted min/max pairs (e.g. FCP 4 / -4) appear to mean either direction.
Oliver's reply to STU-014: the day's traded names were not scanner output; all were non-earnings-season speculative ('炒股') quantum stocks followed for a month; then image of his 27/30-Dec alert lists (QBTS 11/10.7/10; RGTI 17.5/16/15 then 15.4; SES 2.7/2.1; BBAI 4.7; KULR 5.6/5; QSI 3.7/3.3), 'so crazy daily over extended', 'today alert prior bar low ! qbts rgti !'; advice to match own findings with his in 1-3 months.

## Document 3: ATT-da12e19ae371f56d voice message (Oliver, 2025-01-05 13:46 HKT) - INACCESSIBLE
Answer to STU-006 on SES float/price 75. Audio not transcribable; nothing asserted about it. Typed follow-ups: golden ratio around 10; 20-100 better than below 3; higher ratio means lower spread/slippage; still considers 75 and 3; the number tells the stock's character and helps beginners; a thick book lets him trade big size ('10格都可以食2k'); Friday had little choice. STU-006's paraphrase (dense book but large ATR) is student text. Tension between 'golden 10' and 'not a filter' recorded (ESC-DB-S-01-03). Trade TRD-20250103-SES-01 is LOW confidence (date inferred).

## Document 4: ATT-a5cec3ae6e73e9c8 RGTI Daily Capitulation Jan 08 2025 (STU-001, posted 2025-01-15 09:51 HKT)
Student's playbook, not Oliver's. Retrospective written about a session a week earlier.
- p1: recap and plan; daily chart: RGTI 1D with a steep run to about 20 and one large red candle (price 10.04, 8.35, -45.41%); hover box shows an older bar (open 7.56, close 7.38). Three-question template.
- p2: 2-minute premarket, falling from about 11 to about 9.4 with a bounce zone near 9.2-9.25 (red line), last 9.87. Comment 'holding strong with bounce at 9.2ish', stamp 9:31:45.
- p3: Level 2 (bid 9.13 x1, ask 9.14 x7, RVol 1.40, VWAP 10.19, ATR 4.00); trade 1 short 9.15 (executed 9.14).
- p4: 2-minute with a large red bar then green; close 9.25 (executed 9.276), 'gambling, HOPING'; chart at 9:33:04 shows price 9.1734.
- p5: Level 2 at the aligned moment: bid 9.10 under 1, ask 9.11 x34 (PACF 34, NSDQ 32, NQEX 32).
- p6: Time and Sales 09:33:03-04: red '@ Bid' prints at 9.10 (5000, 3084, 2600, 2251 ...); trade 2 short 9.11; 'obliterated the massive bid at 9'; down to 8.54.
- p7: Level 2 near 8.56 (bid 1 x 8.56, ask 8.56 x8) then 8.65 support; close 8.65 (executed 8.66).
- p8: closing 2-minute chart (9.4183 cursor, 8.65 low); review start. p9: checklist grades (trade 1 F, trade 2 C++). p10 blank.
Reasoning chain: selection (opened closest to bottom) -> daily template -> premarket support 9.2 -> early short on L2 expectation (loss) -> wait -> tape alignment (ask stacking, bid fading) -> short -> exit on consistent green prints/support. Lesson: plan and wait for tape; stop out when wrong. The line 'Just as Oliver said ...' is an unsourced paraphrase.
Trades: TRD-20250108-RGTI-01 (loss, about -0.136/share), TRD-20250108-RGTI-02 (win, about +0.45/share).

## Document 5: ATT-dfc71e731e3c699b MRNA Daily Capitulation Jan 13 2025 (STU-001, same post)
- p1: DAS-style 2-minute MRNA chart (price from about 41 to about 32.5) with a Trades window: B 32.79 x100, SS 33.26 x100 (route SMRT); recap 'overall D'.
- p2: daily down-trend from about 90 to the low 40s, EMA above price; close 42.25 / hover 42.94; template answers (downward, volume high, over-extended, news).
- p3: 2-minute premarket: about 41, news spike down to about 33.5-33.3, red level at 33.31; plan 'Short when stock drop pass 33.3'; spread up to 0.20.
- p4: Level 2 (bid 33.70, ask 33.94) and 2-minute chart after open; student waited past the first bar.
- p5-p6: bounce to about 35.3/34.9 (bid 34.89, ask 35.37); no pressure; 3-point list (stock not strong, spread wide, few prints).
- p7: Time and Sales 09:32:04 red '< Bid' prints at 33.64-33.77.
- p8: SSR reasoning; Level 2 09:33:12 bid 33.50 x15, ask 33.58.
- p9: 09:33:42 flood of '< Bid' prints at 33.50 (100-1000). p10: entry 33.26 (planned 33.30); chart with spike bar.
- p11: 09:35:01 green '> Ask' prints 32.46-32.53. p12: Level 2 bid 32.37 x1 (thin). p13: 09:36:08 green prints 32.07-32.09. p14: Level 2 bid 32.05/ask 32.10; chart low near 32.0; exit 32.79 executed.
- p15: self-review, entry well graded, exit D.
Trade: TRD-20250113-MRNA-01 (win about +0.47/share on 100 shares per the order list; student calls it bad execution). Lessons: spread slippage, recognise bottom support, tape existed but was not seen.

## Document 6: ATT-fedeae7a35367373 QBTS 15 JAN 2025 (STU-006, posted 2025-01-16 11:59 HKT)
- p1: daily and 1-minute charts with yellow annotations; background CPI gap-up; bounce short thesis. p2: thesis, selection by relative strength (modelled, per student, on Oliver's FUBO reading; unverified), three-question template. p3: first trade (long at 6.04 vs a believed seller at 6.05, cut; second long 5x after 5.99 held, exit stated at 6.08; ambiguous). p4: head-and-shoulders short at 6.11, target 5.89. p5: review, B/B, 'can cut loss more quickly'.
Charts: dark theme, yellow lines at the breakout level, circled top; axis labels unreadable. Plan vs actual: thesis was short but first two trades were longs.
Follow-ups by the same student: RGTI 'very tough' at 390m volume; tape reading 'chok' (chop/choke, unclear). Oliver's only reply: 'maybe monthly review, i can do some review on you guys playbook' (general).

## Cross-document themes
- Tape confirmation before entry (Level 2 + Time and Sales) is the main student lesson in RGTI and MRNA; the QBTS playbook claims tape confirmation without showing it.
- Spread/liquidity as a risk: Oliver (float/price ratio, spread and slippage) and STU-001 (MRNA spread) point at the same cost, but only Oliver's statements are evidence of his method.
- Quantum theme: Oliver tracked QBTS/RGTI from late December; two of the three student playbooks cover quantum names in the following weeks (RGTI 8-Jan, QBTS 15-Jan); the third is MRNA 13-Jan (news drop).

## Contradictions and open questions
- 'Golden ratio ~10' versus 'not a filter' (ESC-DB-S-01-03). Capitulation label directions (ESC-DB-S-01-02). Template origin (ESC-DB-S-01-01).
- S-20250115-001 is an empty Oliver message (no text or attachment in the archive); it follows STU-001's question about writing playbooks and cannot be interpreted.
- 'Today easy right ?' (S-20241214-001) has no stated referent; not used.
- No outcome beyond the students' own stated prices is available; student P&L values are per share only.

## Terminology (original / gloss)
炒股 speculative momentum stock; 密盤 thick/dense market; 食 take/earn; 格 tick; 刻意練習 deliberate practice; 估 guess; 9估 wild guess (slang); 琴日 yesterday; hold bid / refresh ECN / hunt order tape-execution techniques (undefined here); 'Capi' capitulation; SSR short-sale restriction (after a 10%+ fall from prior close, per student).
