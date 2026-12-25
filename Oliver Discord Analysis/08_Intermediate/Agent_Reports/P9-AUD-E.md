---
task: P9-AUD-E
role: independent-auditor
model: claude-opus-5-6
effort: not recorded
verdict: PASS WITH FIXES
claims_checked: 48
passed: 32
passed_minor: 11
partial: 5
failed: 0
cannot_check: 0
material_findings: 4
holdout_used: true
---
# P9-AUD-E: audit of the teaching material

## Verdict

PASS WITH FIXES. In 23 of the 24 exercises the side and action agree with what Oliver posted; in D15 ‘long, act’ is a reading of the researcher. No trade or price is invented, and no line of the teaching pages turns a default into a duty. Four exercises need a correction, because a learner with a sound answer would be marked wrong or would miss the real level.

## Method

- **Sample:** the whole of pack E, as drawn in `06_Validation/Audit_Sample_Final.json`: 11 replay keys, 8 drill cards, 5 pairs, 24 lines.
- **Keys and drills:** I opened every learner chart and compared it with a source chart (for a key, the one that shows what followed). I read the cited posts and most of their neighbours.
- **Lines:** each was compared with the rule text in the knowledge base and with its neighbours on the page.
- **Edits:** every `old` text was tested against its source file by script.

## Results

| Part | Claims | Pass | Minor | Partial | Fail |
|---|---|---|---|---|---|
| Replay keys | 11 | 7 | 2 | 2 | 0 |
| Setup drill | 8 | 4 | 2 | 2 | 0 |
| Look-alikes | 5 | 1 | 3 | 1 | 0 |
| Lines that cite a rule | 24 | 20 | 4 | 0 | 0 |

Error types (a claim can have more than one): evidence 5, chart 4, numeric 4, missing counterexample 3, temporal 2, and one each of strength, overreach, quote and class. 16 of the 48 claims (33%) need some change; 4 (8%) are material.

## Material findings

1. **C06, the better answer scores zero.** He bought at 5.50. The learner sees a close of 5.70, and ‘act’ means entering on that bar. The key gives the mark for ‘act’, but its own text lists buying up to 5.70 as a common wrong answer and calls waiting for 5.50 fair. I propose a note in the caution and one general rule in the scoring sheet.
2. **C34, wrong low of the opening range.** The notes say that the opening wicks reached about 13.40. The first bar traded down to about 12.98, and he drew a line at 13 as well as one near 13.40. A learner who plans the short below 13 is right.
3. **D09, his trigger is missing.** The next lines of the review give it: long the premarket and opening high at 0.95, target 0.99 (R-20250717-011). The card also sets the time to ‘the evening before’ and then mentions today's gap.
4. **D15, a sound answer gets no mark.** At 10:36 the stock ranges just under its high after a strong drive. That is his 10:30 range-at-top playbook (KR-1115), and pair P08 gives that answer for nearly the same shape. The key accepts only the range scalp.

## Other findings

- **P03:** the quoted words belong to later runs into 5, not to the 09:52 moment shown. The right words for that moment exist (R-20250506-025). Side and action stay the same.
- **C11:** the notes say that no fill is stated. He wrote "10k 20.6", probably a slip for 21.60.
- **C20:** his A+ also covered the later climax near 0.90.
- **D06:** he also wrote "actully this 14 look great to short". The key left that out.
- **D20:** the headline shows adjusted EPS above the estimate; revenue and this year's outlook were the bad news.
- **P04, P05:** the learner sees a close that is later than his entry. The cautions should say so.
- **Lines:** two citations point to the wrong rule, one line blames only absence for misses, and one row of the decision tree is circular and rated too low.

## Patterns

- **Cases that stop after the entry.** In C05, C06, C11, C18, C27, P04b and P05a his entry lies inside the last bar shown. The notes for the keys say so, but the scoring sheet did not allow for it. The proposed rule in `Self_Assessment.md` covers all of them. The frozen answer key and the scores of the blind test do not change.
- **Two clock conventions.** In the sets and in the setup drill the time is the end of the last bar. In the pairs it is the start. I measured P01 and P03 to P08; only P08b differs. One sentence on the page fixes this.

## Not checked

- The other 23 replay keys, 16 drill cards and 7 pairs, apart from the clock times of P01, P06 and P07. The clock times of P02, P10, P11 and P12 were not measured.
- Order-book facts, which no chart can confirm.
- The marks given to the blind readers.
