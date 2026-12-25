---
task: P9-AUD-D2
role: independent-auditor
model: claude-opus-5-6
effort: UNKNOWN
verdict: PASS WITH FIXES
claims_checked: 58
passed: 35
passed_minor: 9
partial: 14
failed: 0
cannot_check: 0
material_findings: 6
holdout_used: true
---
# Audit D2: contradictions, later evidence and rule-check verdicts

## Method

All 58 claims of pack D, parts 2 to 4, were read beside the original messages: 18 contradictions written or settled after the freeze (all), 8 leaning verdicts, 18 ‘Later evidence’ lines and 14 ‘supported’ verdicts (random draws). For doubtful claims I read the whole review around the cited post and searched the later posts for chasing, offerings, swings, bouncy balls and news. I opened 17 charts or screenshots. The test for ‘settled’ is the project's own: a condition that he states himself, or keeps to on several dates.

## Results

| Part | Claims | PASS | PASS_MINOR | PARTIAL | FAIL |
|---|---|---|---|---|---|
| 2 contradictions | 26 | 15 | 5 | 6 | 0 |
| 3 later-evidence lines | 18 | 11 | 3 | 4 | 0 |
| 4 rule checks | 14 | 9 | 1 | 4 | 0 |
| **All** | **58** | **35** | **9** | **14** | **0** |

Error types (a claim can have more than one): OVERREACH 10, EVIDENCE 7, MISSING_COUNTER 6, CLASS 2, QUOTE 1, TEMPORAL 1, STRENGTH 1. Eight rows are marked material. They are six findings, because two contradictions were also drawn in part 3.

## Material findings

1. **CON-181 (no chase) leans, it is not settled.** The later posts add more of side A, which was already consistent before the freeze. The cited IBRX post repeats the regret of side B: shorting early on the news was the easiest trade (R-20260325-048). He did not short because he had not seen the news and judged the move over-extended (R-20260325-049). How to tell a one-way move beforehand is still unanswered.
2. **CON-120 (capitulation with news): settled stands, the example is one-sided.** He says that he waited for a doubled-volume bar (R-20260325-016). His list of lots in the same review says that the first two of four lots came before that bar, without a stop (R-20260325-031).
3. **CON-204: the same fault**, and ‘knowing of the FDA warning’ hides that he had not seen the news when he first looked.
4. **CON-249 (gap-up runners) is still open.** The note itself says that IRBT is not the pattern of the March rule. He also bought its dip and not the break (R-20251208-012).
5. **CON-420: NU (2024-11-14) is on the wrong side.** He calls waiting for the short his mistake and says that he should have bought 14.01 (R-20241115-019). Only NFE is left on side B.
6. **SET-BOUNCE-SHORT-M1 is not confirmed by TPET.** The rule needs a big run and then a crash (R-20250917-021). He names the run, a first red day and a gap down, no crash. His first marked short is the break of the premarket low right after the open (IMG-8145dc1bc805).

## Patterns

- **‘Leans’ is given too easily.** The faulty ones are CON-249, CON-277, CON-215 and CON-301. In each case the note itself admits that the evidence does not touch the question. The leaning verdicts outside this sample deserve the same test: does the later post choose between the two sides? CON-301 is ‘leans’ in the register but ‘open’ in row 9 of the question table in the master rulebook.
- **‘Supported’ from absence or from a near neighbour.** KR-0019 (participation), SET-ANTI-M5 (silence), KR-0075 (changed plans counted as flips), SET-BOUNCE-SHORT-M1.
- **‘Settled’ is mostly earned.** Six of seven stand: CON-082, CON-127, CON-160 and CON-250 rest on conditions in his own words; CON-120 and CON-204 do too, on one review date.

## Effects on counts

- With all status edits, the register reads 6 settled, 19 leaning, 17 open and 11 without new evidence (53).
- If both verdicts in RC4 change to ‘not seen’, the totals in `06_Validation/Holdout_Evaluation.md` (52 supported, 11 not seen) become 50 and 13. `strength` must become `none` for both, and the lists `support` must be emptied. `Holdout_Rule_Check.md` and the tables in the setup documents copy these rows.
- `05_AI_Assistant/Knowledge_Base.jsonl` repeats the notes and needs a rebuild. The file behind the notes, `08_Intermediate/Synthesis/P7-CON/con_updates.jsonl`, was not checked.

## Not checked

Leaning, open and ‘no new evidence’ verdicts outside the draw; other rule-check verdicts; charts of the cases that passed on text alone. Prices were read from his words or the charts, not from market data.
