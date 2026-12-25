---
task: P6-AUD-A
role: independent-auditor
model: claude-opus-5-6
effort: not recorded
verdict: PASS WITH FIXES
claims_checked: 77
passed: 23
passed_minor: 34
partial: 20
failed: 0
cannot_check: 0
material_findings: 18
holdout_used: false
---
# P6-AUD-A: audit of the master rules, hierarchy and reasoning principles

## Verdict

PASS WITH FIXES. The method described is recognisably Oliver's: citations resolve, most quotes are exact and no rule is invented outright. The weak part is strength. The documents call things mandatory that he treats as defaults, and they leave out his own exceptions. 18 of the 77 claims need a material correction before the framework is frozen.

## Method and sample

- **Sample:** a census, not a sample. All 60 master rules (KR-0001 to KR-0089), 10 hierarchy principles (KR-0900 to KR-0909) and 7 reasoning principles (KR-1000 to KR-1006).
- **Evidence:** each claim was compared with its cited evidence records. The original messages were read in context for the claims that change a decision; the `checked` field lists the IDs, and for clear passes these are mainly the cited records.
- **Timing:** the posting time of every cited record was compared with market hours on its trading date by script.
- **Counterexamples:** keyword searches of Oliver's messages, weighted to mandatory and HIGH rules. The `counter_search` field says so where no separate search was made.
- **Images opened:** IMG-79dcf1a0a44b (2025-05-21 watchlist), IMG-b07c81557104 (max-stop post), IMG-38be4c4c410e (FLNC daily). All three support the readings used here.
- **Recounts:** trades by status, direction and month, timed entries, "EV" and probability terms, and session flags.

## Results

| Document | Claims | PASS | PASS_MINOR | PARTIAL | FAIL | Material |
|---|---|---|---|---|---|---|
| Master_Rulebook.md | 60 | 14 | 28 | 18 | 0 | 17 |
| Decision_Hierarchy.md | 10 | 5 | 4 | 1 | 0 | 1 |
| Discretionary_Reasoning.md | 7 | 4 | 2 | 1 | 0 | 0 |
| **All** | **77** | **23** | **34** | **20** | **0** | **18** |

A claim can carry several error types.

| Error type | Claims | Rate | In material findings |
|---|---|---|---|
| TEMPORAL | 26 | 34% | 12 |
| MISSING_COUNTER | 14 | 18% | 11 |
| STRENGTH | 13 | 17% | 12 |
| EVIDENCE | 13 | 17% | 4 |
| OVERREACH | 12 | 16% | 7 |
| QUOTE | 9 | 12% | 2 |
| NUMERIC | 5 | 6% | 0 |
| CLASS, CHART, BIAS | 0 | 0% | 0 |

## Material findings

1. **KR-0002 and KR-0909, the five gates.** They are presented as equally mandatory. Only lost access (a broker ban, no borrow, no fill under SSR) consistently removes a trade. The daily-side filter is one sentence about bouncy-ball breakdowns (S-20251001-006). Early entries are endorsed. The loss budget exists only from 2025-04-29 and was breached. One-page item 2 and the key findings of Decision_Hierarchy.md repeat the claim.
2. **KR-0022, tradability.** Wide spread and slippage normally shrink or slow a trade: CORT "this stock with crazy spread" was bought (R-20250402-010), WRD and SMMT were traded small.
3. **KR-0024, the daily sets the side.** Counterexample: FUBO on 2025-01-08 was bought above $5 on the day it broke the prior daily bar low (R-20250109-012 to 019).
4. **KR-0025, room.** The rule says the daily "ruled out" a FLNC capitulation long. He took it and lost on that entry; the EV remark is the lesson (R-20250212-009 to 012).
5. **KR-0026, back side.** "Only in such states" does he short every setup. NFE on 2025-09-08 was a weak downtrend, not an over-extended stock (R-20250909-009, 010).
6. **KR-0028, news.** "We need a real news catalyst to day trade that day" is about a dull market day, not breakout longs. R-20250520-015 supports the breakout point. "Every candidate" is not supported.
7. **KR-0029, gap-downs.** The news check is worded as his practice. It is a lesson drawn after he shorted ZONE without checking (R-20251111-007 to 011).
8. **KR-0036, levels.** "Every trade needs a level" and "none recorded" go further than "no man land ... ignore". FLNC was bought with "no any support" on the daily.
9. **KR-0037, opening drive.** A checklist that opens "Normally if the stock" is typed as a mandatory condition.
10. **KR-0046, structure first.** "A retest for a breakout" has no support: no message of his mentions a retest, and TLRY was bought on the first break (R-20250710-019). The stage table repeats it.
11. **KR-0047, volume x2.** His own exception of 2025-10-14 is missing: crowded or very large names rarely reach x2, and on BITF "if you wait vol x2, then you will miss" (R-20251015-037 to 046). KR-1111 has it. The master rule, one-page item 10, the setup map, the change table and the latest-view paragraph do not.
12. **KR-0048, chasing.** The confidence reason says all five records were written before or during the decision. None was, and three of them are chases he took. Accepted chases are missing: NIO, TAL and IQ (R-20250405-018), GPUS at +1.7k (R-20251010-013 to 015) and JOBY (R-20250805-010). His own rule is narrower: "any over extended run into S/R level, don't chase".
13. **KR-0055, wait for the trigger.** Labelled mandatory, yet he recommends entering PDD "before breakout" (R-20250528-011), and the document lists early entry as an open question. It is a strong default.
14. **KR-0059, entry near the stop.** No cited record shows a trade removed. KR-0320 rates the same rule as a preference, MEDIUM.
15. **KR-0071, invalidation exits.** The series "Lose 0.03, win 0.20 ..." is presented as his per-share results. He says it is made up: "this is just random, I just put it as example" (R-20241101-028 to 030). Mandatory fits a broken stop, not a stall, and the NAK trade he held in hope is missing (R-20250718-024).
16. **KR-0074, re-entry.** "He never chases the old price back" is false: ATYR at 1.14 after missing 1.12, BYND at 1.87 after missing 1.85.
17. **KR-0076, halts.** Leaving is one of three cases. He held half of NFE into a halt and held PTIX through one. The NFE quote joins two clauses.

This is 17 headings for 18 claims, because the first covers two.

## Systematic patterns

- **"Live" and "before the open" in confidence reasons.** The coding class for decision-time content was read as posting time. About 20 confidence lines say "live", "written before the open" or similar where every cited record was posted after the close. Edits are supplied for each. Ratings also lean on the word "contemporaneous" in KR-0030, KR-0040, KR-0057, KR-0062, KR-0063 and KR-0072. Their statements still hold.
- **Mandatory used for defaults.** Twelve claims are relabelled. Most rest on advice, a checklist or a hindsight lesson rather than on a trade he passed.
- **Condensing dropped exceptions.** The crowded-name exception, KR-0700's caveat on no-trade days, KR-0112's wider list and KR-0320's lower rating all exist in the detail documents but not here.
- **Quotes lifted from a narrower context.** Examples are the held-bid example in KR-0073, the "best capitulation" condition in KR-0006 and KR-0908, and the ROKU remark in KR-0071.
- **HIMS misread in five places** (KR-0003, KR-0024, KR-0901, KR-1005, chain 8). It was a well-priced short that he undervalued and covered early, not a failed one (R-20241106-021 to 027).

## Summary sections of the rulebook

- One-page items 2, 5, 8, 10, 12 and 13 go beyond their rules; edits are supplied. In item 7, "in this order" is the researcher's ordering, which the scope section already says.
- Setup map: the capitulation row lacked the crowded-name exception. The other rows were read without finding a further overstatement.
- Stable versus changed: the volume x2 row, the ANTI row (the lower-high idea dates from 2024-09-30) and the news row are corrected.
- Open questions: none asks when relative volume replaces x2. Consider adding this to question 5. No edit is supplied.

## Bias checks

- **Hindsight:** nearly all support is after-session review. Only 23 of the 77 claims cite any record posted before or during the session.
- **Survivorship:** 503 of 655 trades have no recorded result, and only 7 rejected trades exist, so "removes the trade" can rarely be observed. This is the main reason for lowering strength labels.
- **Selection:** the 28 comparative pairs were chosen where he explained a difference; the documents already say this.
- **Holdout:** not used. No `--allow-holdout` call was made and the log files were not opened.

## Follow-up outside this pack

The detail principles behind relabelled rules may need the same change: KR-0315, KR-0706, KR-0708, KR-0709, KR-0712 and KR-0713, plus the link-type lines and stage table of Decision_Hierarchy.md, which still say mandatory for the level, trigger and wrong side. These were not edited here.

## Not checked

- The pair counts ("7 of 28", "6 of 28"), "14 of 187" index dates, the 43 missed trades without a cause, "not being at the screen is the most common cause" and "three days after stating the rule" (KR-0018).
- "32 of the 86" in KR-0073 was not reproduced exactly; a loose search gave 30.
- Most chart claims were checked through the chart records, not the images.
- Fills and profits, which only Oliver's own statements support.
- No wrong data record was found, so there is no corrections file. This audit did not test the data records systematically.

## Files

- `P6-AUD-A_verdicts.jsonl`: 77 rows.
- `P6-AUD-A_doc_edits.jsonl`: 108 edits, 54 of them material. Each `old` string was tested to occur once in its document, with no overlaps, and to apply in sequence. No edit has been applied.
