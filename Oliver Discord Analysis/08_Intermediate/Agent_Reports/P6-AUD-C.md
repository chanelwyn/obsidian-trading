---
task: P6-AUD-C
role: independent-auditor
model: claude-opus-5-6
effort: UNKNOWN (not visible to the agent)
verdict: PASS WITH FIXES
claims_checked: 87
passed: 43
passed_minor: 28
partial: 13
failed: 3
cannot_check: 0
material_findings: 10
holdout_used: false
---

# P6-AUD-C: principles, numbers, weak contradictions and coverage

## Verdict

PASS WITH FIXES. 71 of 87 claims (82%) pass, 28 of those with a small fix. Ten findings are material: seven principles and three contradiction verdicts. No cited evidence ID was missing, and no holdout record was opened.

## Method and sample

The sample came from the coordinator's pack C:

- 30 high-impact principles and 29 random principles;
- 20 numeric lines;
- the 7 contradiction verdicts that the exceptions review had called weak;
- the 67 Oliver messages that no evidence record cites (one summary verdict).

For each principle I read the original messages behind the cited evidence, compared every quote with a script, checked dates and posting times, and searched Oliver's training messages by keyword for counterexamples. The searches are not exhaustive. I recomputed the counts from `01_Data/` or `setup_taxonomy.json` and matched quoted figures to the original messages. I opened 15 images.

## Results by part

| Part | Claims | PASS | PASS_MINOR | PARTIAL | FAIL | Material |
|---|---|---|---|---|---|---|
| 1 High-impact principles | 30 | 13 | 12 | 5 | 0 | 3 |
| 2 Random principles | 29 | 14 | 9 | 6 | 0 | 4 |
| 3 Numeric lines | 20 | 15 | 3 | 1 | 1 | 0 |
| 4 Weak contradiction verdicts | 7 | 0 | 4 | 1 | 2 | 3 |
| 5 Uncited messages | 1 | 1 | 0 | 0 | 0 | 0 |
| **All** | **87** | **43** | **28** | **13** | **3** | **10** |

Part 4 was chosen because it was weak, so its rate says nothing about the rest of the register. The random principles are the fairest guide: 4 of 29 (14%) had a material fault.

## Results by document

| Document | PASS | PASS_MINOR | PARTIAL | FAIL |
|---|---|---|---|---|
| Entry_Logic | 4 | 1 | 1 | 0 |
| Exceptions_and_Contradictions | 0 | 1 | 1 | 0 |
| Exit_Logic | 2 | 1 | 1 | 0 |
| Market_Context | 2 | 1 | 2 | 1 |
| Master_Rulebook | 1 | 0 | 0 | 0 |
| No_Trade_Conditions | 7 | 5 | 0 | 0 |
| Psychology | 1 | 2 | 3 | 0 |
| Risk_Management | 2 | 5 | 2 | 1 |
| Setup_Taxonomy and Setups/ | 4 | 4 | 0 | 1 |
| Stock_Selection | 7 | 2 | 3 | 0 |
| Strategy_Evolution | 4 | 3 | 0 | 0 |
| Trade_Management | 3 | 2 | 0 | 0 |
| Trading_Glossary | 5 | 1 | 0 | 0 |
| Uncited messages | 1 | 0 | 0 | 0 |

## Error types

One claim can carry several.

| Type | Claims | Rate of 87 |
|---|---|---|
| QUOTE | 14 | 16% |
| NUMERIC | 11 | 13% |
| EVIDENCE | 9 | 10% |
| MISSING_COUNTER | 7 | 8% |
| STRENGTH | 6 | 7% |
| OVERREACH | 6 | 7% |
| TEMPORAL | 5 | 6% |
| CHART | 2 | 2% |
| CLASS | 1 | 1% |

## Material findings

1. **KR-0120, opening-drive checklist.** Marked mandatory at HIGH. Oliver states the checklist once and opens it with "Normally if the stock" (EV-R-20240922-001-b); the other dates are examples. Two counterexamples were missing: on 2025-02-06 the gap-down stocks all drove up (EV-R-20250208-031-a), and VRT on 2024-10-23 gapped down and broke out over premarket resistance (EV-R-20241024-011-a). Change to strong preference, MEDIUM.
2. **KR-0214, breakdown shorts need "huge potential".** Marked mandatory at HIGH for the whole family. The key quote is introduced as "actually this is stupid lance short every breakdown setup" (R-20250130-009), and the second statement concerns bouncy-ball breakdowns only. SNAP on 2025-04-30 was shorted although he did not expect a big drop (EV-R-20250501-018-a, EV-R-20250501-024-a). Change to strong preference, MEDIUM.
3. **KR-0223, premarket over-extension and missing gap.** HIGH rests on four dates described as "stated in premarket (contemporaneous)". All four posts came after those sessions. Change to MEDIUM and drop the premarket wording.
4. **KR-0103, earnings cycle.** "既機會有幾大" means "how big is the chance". The document turned a question into a prediction ("a good chance", "likely"). `SET-OPENING-DRIVE.md` line 67 translates it correctly.
5. **KR-0410, invalidation exits.** "He wrote the disproof down in advance" is unsupported. SNAP is a replay ("play back my thinking", R-20250501-026), BEKE is a review, and the FUBO line was posted at 22:25 ET after the session.
6. **KR-0615, adding against the move.** The block says his scale-ins were small with a defined stop. CAN on 2025-07-15 was "heavy size , around 60-70k" (EV-R-20250716-018-a) with no numeric stop. A learner would take the wrong risk picture from it.
7. **KR-0822, written review.** "Almost every session" is wrong. The review channel covers 217 of 322 US sessions from 2024-08-19 to 2025-11-28, 67%.
8. **CON-043, size after losses.** Change EXPLAINED to OPEN. It has the same evidence and tension as CON-062, which is OPEN, and Oliver never states the split.
9. **CON-103, "back side".** Change to OPEN. The gap-up-day explanation covers SMMT only. He uses intraday markers without that condition on 2024-09-30 (EV-R-20241001-012-a) and 2025-10-07 (EV-R-20251008-046-a).
10. **CON-122, holding up while peers fall.** Change to OPEN. The TAL and TME shorts have no documented result, and four days later he regretted shorting the front side (EV-R-20241001-014-a). A change of method explains the pair as well as daily position does.

CON-140, CON-217, CON-230 and CON-261 stay EXPLAINED. The first three have better support in Oliver's own words than the documents use. CON-261 should be LOW, not MEDIUM.

One non-material FAIL: `SET-CAPITULATION-LONG.md` line 173 gives TNYA a "54% collapse into 1.00". The -53.65% on the chart is the 11:30 status line at 1.335. The fall from about 3.4 premarket to 1.00 is about 71%. Four data records repeat the error and are in the corrections file.

## Systematic patterns

- **Paraphrase inside quotation marks.** This is the most common fault (14 claims) and is heaviest in `Risk_Management.md`. The sense is usually right, but a reader cannot tell his words from the researcher's. A script that matches every quoted string against `Messages.jsonl` would find the rest.
- **After-the-fact accounts described as live.** KR-0211, KR-0223, KR-0410 and KR-1115 use "in premarket", "in advance" or "live" for posts made after the session. Search all documents for these words and compare `posted_et` with the trading date.
- **Example dates counted as rule statements.** KR-0120 and KR-0214 reach HIGH by adding consistent examples to one or two direct statements.
- **Stale counts.** `Trades.jsonl` now has 283 taken and 95 missed trades. The documents still say 282 and 94 in these places, and sub-counts need a rerun. My edits fix only the two sampled lines.
  - Market_Context: 86
  - Exit_Logic: 23, 141, 304
  - Trade_Management: 23, 244
  - Psychology: 24, 94, 294, 334
  - Discretionary_Reasoning: 180
  - Risk_Management: 41, 43, 106, 144, 430
  - No_Trade_Conditions: 33, 240, 301, 314, 367
  - Entry_Logic: 28, 288, 589
  - Master_Rulebook: 740
- **Same claim, different rating.** KR-1107 (LOW) calls "CS" unexplained, while KR-0209 and KR-0706 are HIGH on the same issue. Oliver writes "Charles Schwab" in R-20250703-008.

## Bias checks

### Selection and survivorship

- Of 283 taken trades, 98 are wins, 26 losses, 6 mixed, 2 scratch and 151 (53%) have no documented result.
- Wins are 98 of the 132 documented results (74%), or 79% of wins plus losses. **This is not a win rate.** Oliver's own figures are far lower: about 30-35% earlier and 40-50% in a recent month (S-20250927-005, S-20250927-011), and "only 3x%" (R-20250507-045). Daily platform cards from one week show 50%, 50% and 42%.
- The basis of the 132 results is 100 stated, 22 inferred and 10 read from charts. 20 of the 22 inferred results are wins.
- All 95 missed, 39 hypothetical, 11 watched and 7 rejected trades have unknown results.
- Mistakes are recorded for 24 of 26 losses but only 17 of 98 wins, so the mistake catalogue mainly describes losses.
- Reviews cover 217 of 322 sessions, and he says reviews stop during losing streaks (EV-R-20250329-026-a).

Wins and losses among taken trades (setups overlap, and small counts are not evidence of an edge):

| Setup | Wins | Losses |
|---|---|---|
| Capitulation (all) | 26 | 8 |
| Breakout long | 23 | 2 |
| Breakdown short | 16 | 2 |
| Capitulation long | 11 | 3 |
| Bouncy ball | 8 | 0 |
| Opening drive | 7 | 5 |
| Daily over-extended turn | 6 | 1 |
| Pullback long | 5 | 1 |
| Capitulation short | 4 | 1 |
| Second-day play | 4 | 0 |
| Opening-range break | 4 | 0 |
| Support long, opening-drive failed, range scalp | 3 each | 0 each |

The 8 to 0 for the bouncy ball sits beside his own "many loss from bouncy ball short chinese name" (EV-R-20241010-001-d). `SET-BOUNCY-BALL.md` already says so; the other setups with zero losses should carry the same warning.

### Hindsight

- Of 2,310 Oliver evidence records, 1,597 are RETROSPECTIVE and 278 POST_OUTCOME (81%).
- Of 2,186 dated records, 2,082 (95%) were posted after the 16:00 ET close of their session. For 277 of 283 taken trades every message came after the close.
- 226 of 315 principles cite evidence but none posted before the close; KR-1200 lists no evidence IDs in `principles.jsonl`. The gap includes 99 of 143 HIGH principles and 31 of 58 mandatory or disqualifying ones.
- I count 47 of 435 PRE_DECISION or DURING_EXECUTION records as posted before the close, plus 30 undated. The audit prompt says 43. The difference is not resolved; the conclusion is the same.

### Concentration

Counts use the trading dates of cited evidence.

- Twelve principles rest on one or two dates: KR-0206, KR-0309, KR-0403, KR-0404, KR-0411, KR-0509, KR-0801, KR-0826, KR-0829, KR-1107, KR-1119 and KR-1122.
- The worst are the three used as disqualifiers: **KR-0801** ("no chart, no trade"), **KR-0309** (fake tape) and **KR-1122** (large gap-downs), all MEDIUM. **KR-0829** is HIGH on two dates.
- 24 principles that are HIGH, mandatory or disqualifying take at least 60% of their citations from two dates: KR-0010, 0015, 0016, 0023, 0030, 0040, 0045, 0048, 0059, 0071, 0100, 0107, 0219, 0225, 0300, 0308, 0309, 0623, 0629, 0710, 0801, 0829, 1111 and 1122.
- Only one principle cites student evidence (KR-0604, 1 of 6 items), so student material is not a source of bias here.

## Coverage of uncited messages

No missed method content in the 67 messages. They are date headers, filler, GIFs, personal notes and links. I also scanned the other 287 uncited Oliver messages in training: 270 are headers, emoji or image-only posts, and 17 are short fillers.

Some method content is outside the archive: three Evernote links (R-20251121-001 and R-20251122-001, his swing journal, and R-20251125-001), one YouTube link (R-20251011-004) and a course link (R-20250522-046). The swing method is therefore likely under-documented.

## Applying the edits

- `P6-AUD-C_doc_edits.jsonl` has 80 edits. Every `old` string occurs exactly once in its document, and all 80 also apply in sequence after the edits from P6-AUD-A and P6-AUD-B.
- The edits tagged CON-043, CON-103, CON-122 and KR-1200 work as one set: they move the register from 62 EXPLAINED and 44 OPEN to 59 and 47. Apply all or none.
- After applying them, update `principles.jsonl` for KR-0120, KR-0214, KR-0223 and KR-0309, whose type or confidence changes.
- `P6-AUD-C_corrections.jsonl` has 4 minor corrections, all for TNYA.

## What I did not check

- Most cited charts. I opened 15 images; the fill charts for ELBM, NIO and RXRX and the CLSK chart behind Trade_Management line 88 were not among them.
- Patreon, Evernote and video content, which is outside the archive.
- The 256 principles outside this sample, except in the bias counts.
- Whether the numbers Oliver states about his own results are true. The archive cannot settle that.
- The coded catalogues in `Psychology.md`. My keyword counts are close (28 against 32; 47 against 45) but cannot reproduce a reader's coding.
