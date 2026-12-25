---
task: P9-AUD-D1
role: independent-auditor
model: claude-opus-5-6
effort: not recorded
verdict: PASS WITH FIXES
claims_checked: 35
passed: 27
passed_minor: 3
partial: 5
failed: 0
cannot_check: 0
material_findings: 5
holdout_used: true
---
# P9-AUD-D1: audit of the later principles KR-1300 to KR-1342

## Verdict

PASS WITH FIXES. No principle is invented, and the quotes I compared are his words. The count table recounts. Five blocks need a material correction: two state a limit he did not set, one treats a coding effect as a finding, one gives a misleading order of entry, and one calls a default mandatory.

## Method

- **Claims:** a census of pack D, part 1. Every block was read against the printed messages, and I read further context where the excerpt was short or the claim changes a decision.
- **Recount:** the whole table ‘Conditions and counts’ from `cases.jsonl` (231 cases): all, forming, left out and trades taken.
- **Cases:** 21 chosen by purpose, not at random: 9 of the 11 full losses, 5 exceptions, 7 ordinary buys. That is weighted towards trouble, so the share of doubtful codings below is not an error rate for all 231.
- **Pictures opened:** 28, most as reduced contact sheets. IDs that carry a finding are in the `checked` field.
- **Counterexamples:** full searches of his posts for ‘backside’, SPY or QQQ, ‘offering’, ‘front side’ and DVLT. For the other claims I relied on the block's own exceptions and on context.

## Results

| Document | Claims | PASS | PASS_MINOR | PARTIAL | FAIL | Material |
|---|---|---|---|---|---|---|
| Support_After_a_Fall.md | 12 | 9 | 1 | 2 | 0 | 2 |
| Later_Evidence.md | 23 | 18 | 2 | 3 | 0 | 3 |
| **All** | **35** | **27** | **3** | **5** | **0** | **5** |

| Error type | Claims | Rate |
|---|---|---|
| MISSING_COUNTER | 3 | 9% |
| OVERREACH | 2 | 6% |
| STRENGTH | 2 | 6% |
| NUMERIC | 2 | 6% |
| BIAS, EVIDENCE, TEMPORAL | 1 each | 3% |
| QUOTE, CLASS, CHART | 0 | 0% |

A claim can carry several error types.

## Material findings

1. **KR-1305, volume climax.** The block limits the climax to a flush ‘without a named higher level’. The two losses from which he drew the lesson were bought at a daily level: NAK near 1.4 (R-20250718-014, -035) and UAMY at 11 to 11.3 (R-20251022-004 to -012). CON-421 on the same page says so. The title carries the same fault (‘most needed without a level’). I left the title alone because generated pages link to its anchor.
2. **KR-1307, weak premarket, 0 : 22.** Each case has one ‘reaction’ field. A weak premarket that he then bought is filed under ‘no selling at the open’. EA ("pre market is very classic weak price action", R-20250124-013) was bought and won; LICY (2025-01-15) and HIMS (2025-02-25) also had falling premarkets and were bought. The row is headed ‘known before the decision’, so a reader will take it as ‘he never buys after a weak premarket’. The preference itself stands on his words.
3. **KR-1326, capitulation in stages.** The block has him wait for the doubled-volume bar and then start with small lots. He writes that the first two lots on IBRX came before the volume climax, which is why they were small and had no stop (R-20260325-031). Only the third followed it. His own review is two-sided: R-20260325-016 says he waited for a doubled bar first. The order log puts lot 1 at 09:45:56, near the end of the 5.0M bar.
4. **KR-1338, back side.** The definition is his on eight dates. ‘Only when’ and ‘mandatory’ are too strong. On RR and DVLT (2025-10-07, missed trades) the first big red bar within the day could already be the sign (R-20251008-047). On FUBO (2025-01-08) the break was false and he bought (R-20250109-014). On PONY he called the turn early and corrected himself by this very test, which supports the rule as a default.
5. **KR-1339, index breakdown.** The block says the index ‘is no trigger’. Two of its own records say otherwise: on 2025-01-22 he waited for a red SPY bar before shorting (R-20250123-029); on 2025-05-06 he shorted "far before the breakdown" because SPY was dropping (R-20250507-012).

## Minor findings

- **KR-1301:** the 34 : 4 mixes in two measured-move areas and two shorts taken as the level broke.
- **KR-1323:** the bounce at the offering price is stated too weakly (R-20260130-019).
- **KR-1327:** ‘he broke the rule on HUMA and TTD’ turns a lesson after the loss into a rule that existed before.

## The count table and the cases behind it

**Recount.** Every ‘all’, ‘forming’, ‘left out’ and ‘taken’ cell that I recomputed matches. The index row matches if ‘peer recovered’ is left out. One input is out of date: NFE (2026-03-18) is still ‘taken’ in `cases.jsonl`, while the page and the current trade record say ‘unclear’. That moves 129 trades to 128 and four ‘taken’ cells by one.

| Case | Coded | Fair? |
|---|---|---|
| NAK 2025-07-17, buy, loss | fast leg, level held, no climax | Doubtful: he calls the fall to 1.45 slow and only the last drop fast (R-20250718-036, -037), and the level broke to 1.00 |
| UAMY 2025-10-21, buy, loss | fast leg, level held, no climax | Yes |
| HUMA 2026-03-20, buy, loss | climax, turn | Yes |
| GPUS 2025-10-09, buy, loss | level lost, climax | Yes; the next bar was larger, as noted |
| VSAT, CRML, BITF, short, loss | fast leg, only an intraday level | Yes, all three |
| RR 2025-09-25, short, loss | daily level, day 3 | Yes |
| ARVN 2025-05-01, short, loss | level held, firm premarket | Yes |
| GPUS 2025-10-09, short, won | fast leg, level held | Generous: 0.56 was sold as 0.55 gave way |
| PONY 2025-06-03, short | fast leg, level held | No: both marks sit below the 16.14 line; it belongs under ‘level lost’ |
| NFE 2026-03-18 | taken | Status wrong; the rest is fair |
| NU 2024-11-14, waited | base at the level | Yes |
| EA 2025-01-23, buy, won | open holds | Correct, but it hides the weak premarket |
| IBRX second leg, buy, won | level held, climax | No: the daily 7.79 was already lost; ‘held’ is his measured move |
| ASML 2024-10-15, buy | level held | Doubtful: 720 is his own projection and was never reached |
| ASTS, CAN, DCH, TLRY, HUMA 2025-10-07, buys | various | Yes, all five |

**Sensitivity.** With PONY and IBRX moved and ASML taken out, the main cell is 32 : 3 instead of 34 : 4, and ‘level lost, later in the day’ is 7 : 11 instead of 6 : 10. The conclusion on side does not change.

## Patterns

- **One field, several facts.** Place, premarket and reaction are single values, chosen with the decision known. Rows with a zero (0 : 22, 47 : 0, 0 : 19) partly restate how the case was coded. The page admits this for the reaction, not for the premarket. The ‘before the reaction is known’ figures in the section ‘Test’ use the same premarket field, so they are somewhat flattering too.
- **Limits go wrong more often than statements.** Three of the five material findings sit in ‘Applies when’, ‘Limits’ or the type, not in the main sentence.
- **‘Posted live 0’** also covers the plan for IRBT and KITT, which was posted before the session but outside premarket hours. The block text says so; only the count reads oddly.

## Not checked

- Cases beyond the 21, and the evidence for ‘ZONE’ and ‘APLD’ beyond their messages.
- Records cited but not printed in the pack, unless named in `checked`.
- The 9:28 ‘same watchlist’ note of KR-1335, which I could not read in the reduced picture.
- The contradictions CON-420 to CON-422 (part of D2), and the pages generated from these blocks. If KR-1305, KR-1307, KR-1326, KR-1338 or KR-1339 change, the knowledge base, checklists and answer keys that quote them need a rebuild.
