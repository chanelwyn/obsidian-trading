---
title: Evidence Audit
type: validation
status: final
version: 1.0
phase: 6
task_ids: [P6-AUD-A, P6-AUD-B, P6-AUD-C, P5-ACR02]
date: 2026-12-24
holdout_status: pre_freeze
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, validation, audit]
---
# Evidence Audit

## Result

Independent auditors re-checked **245 claims** from the Phase 5 documents against the original messages and charts, before the framework was frozen. All three audits passed with fixes.

| Verdict | Claims | Share |
|---|---|---|
| Correct as written | 118 | 48% |
| Correct, small wording fault | 81 | 33% |
| Partly right | 43 | 18% |
| Wrong | 3 | 1% |

- 38 of the 46 partly right or wrong claims were **material**: they changed how strong a rule looks, or what a case shows.
- No quoted trade, price or message was invented. The faults were in strength, wording, missing exceptions and timing.
- 222 text corrections and 141 data corrections were applied. The framework that was frozen for the blind test is the corrected one.

A sample cannot prove the rest is clean. Section 4 lists what was then checked across all documents by script.

## 1. Method

- **Sample.** `07_Scripts/build_audit_sample.py` (seed 20261224) drew the claims and printed each one beside the messages it cites. The sample is in [Audit_Sample.json](Audit_Sample.json).
  - Pack A: all 60 master rules and the 17 hierarchy and reasoning principles.
  - Pack B: the mandatory conditions, triggers, stops and examples of all 22 setups.
  - Pack C: 59 detailed principles (30 high-impact, 29 random), 20 claims that contain numbers, 7 contradiction verdicts that looked weak, and the 67 longer Oliver messages that no evidence record cites.
- **Independence.** The auditors were separate agents that had not written the documents. They were told to try to refute each claim, searched for counterexamples themselves, and opened 40 or more images.
- **Coordinator check.** I re-read the original messages for the most material findings (FLNC, HIMS, the made-up number series, BITF, NIO, TAL, IQ, FUBO and the win-rate statements). All agreed with the auditors.
- **Charts.** The chart reviewer decided 19 open chart questions and re-read 30 chart records blind, without seeing the old record first.
- **Holdout.** Not opened. Everything here concerns training material (US trading dates to 2025-11-30).

## 2. Results by pack

| Pack | Claims | Correct | Small fault | Partly right | Wrong | Material |
|---|---|---|---|---|---|---|
| A. Master rules, hierarchy, reasoning | 77 | 23 | 34 | 20 | 0 | 18 |
| B. Setups | 81 | 52 | 19 | 10 | 0 | 10 |
| C. Detailed principles, numbers, contradictions | 87 | 43 | 28 | 13 | 3 | 10 |

Error types (one claim can have several): timing 37, strength overstated 30, exception missing 27, weak evidence 26, wording inside quotation marks 25, conclusion too broad 22, number 20, classification 6, chart reading 3, biased example 1.

## 3. Main findings and what was done

| # | Finding | Example | Action |
|---|---|---|---|
| 1 | **Defaults were called mandatory.** | Five gates were presented as equal. Only lost access to a stock removes a trade every time. | 12 master rules relabelled. [Decision_Hierarchy.md](../02_Methodology/Decision_Hierarchy.md) now separates *mandatory* from *strong default*. |
| 2 | **Exceptions were lost when rules were condensed.** | The x2-volume rule for capitulations lacked his own exception: "if you wait vol x2, then you will miss" (BITF, R-20251015-042). | Exception restored in the master rule, the summary, the setup map and the open questions. |
| 3 | **After-the-fact accounts were described as live.** | ‘Written before the open’ was said of posts made after the close. | Every support-timing line now separates accounts of the decision, after-the-fact statements and messages posted live. |
| 4 | **Three cases were misread.** | FLNC was described as passed; he bought it and lost. HIMS was described as a failed short; it was a good short covered too early. | Corrected in every document that used them. |
| 5 | **An invented example was read as his results.** | "Lose 0.03, win 0.20" is his illustration of a random series. | Removed as evidence of results. |
| 6 | **Translations and summaries stood in double quotation marks.** | ‘not my usual approach’ | House rule added: double marks for words found in the archive, single marks for translations and condensed wording. |
| 7 | **Three contradictions were closed too early.** | CON-043, CON-103, CON-122 | Reopened. |
| 8 | **Later prices leaked into the ‘known before the decision’ cells.** | CPRI, WOLF, RDDT, IONQ | Corrected, plus five rows found on the follow-up pass. |

Three claims were wrong outright: one price fall on TNYA (about 71% from the premarket high, not 54%), and the "explained" verdicts of CON-043 and CON-103.

## 4. Checks run across all documents afterwards

| Check | Script | Result |
|---|---|---|
| Quotations exist in the archive | `check_quotes.py --strict` | 5,680 found; 781 that were not verbatim now carry single marks |
| Counts quoted in the text match the data | `doc_counts.py --check` | 31 checked, 0 stale |
| Support-timing lines match the cited evidence | `fill_support_timing.py --check` | 314 recomputed; 25 had wrong numbers |
| IDs exist, no holdout IDs, block format | `check_methodology.py --all` | 0 errors |
| Links | `check_links.py` | 1,984 links, 0 broken |
| No student handle in any output | `privacy_scan.py` | 0 personal hits; one nickname and two @mentions masked |

A quotation check shows that the words exist, not that the cited message is the right one. The sampled claims were checked for that by hand.

## 5. Bias

**Hindsight.** This is the main limit of the archive.

- 2,186 of Oliver's evidence records have a trading date; only 97 (4%) were posted in the premarket or regular session of that day.
- 435 records describe what he knew or did at decision time; 43 of them were posted live.
- 226 of 315 principles cite nothing posted before the close.

**Selection and survivorship.**

- 287 trades are recorded as taken: 99 wins, 26 losses, 6 mixed, 2 scratch and 154 with no stated result. **This is not a win rate.** His own figures are "my win rate only 3x%" (R-20250507-045), "around 30-35%" and then "40-50%" for one month (S-20250927-005, S-20250927-011).
- Reviews cover 217 of the 322 US sessions in the period, and he says that he stops writing during losing streaks (EV-R-20250329-026-a).
- Several setups show wins and no losses. The bouncy ball shows 8 and 0, beside his own "many loss from bouncy ball short chinese name" (EV-R-20241010-001-d).
- Only 7 rejected trades are recorded, so what he passes on is known mostly from what he says, not from cases.

**Concentration.** Twelve principles rest on one or two dates (KR-0206, 0309, 0403, 0404, 0411, 0509, 0801, 0826, 0829, 1107, 1119, 1122). Each support-timing line now shows the number of dates. KR-0801, KR-0309 and KR-1122 matter most, because they act as warnings against a trade.

**Students.** One principle cites student evidence (KR-0604, one item of six), so student opinion is not a source of bias in the rules.

## 6. Data corrections

- 93 chart-field and 30 text-field corrections from the chart reviewer, 3 text corrections from the auditors, and 15 chart corrections by the coordinator. Every change keeps its reason in `corrections_applied`.
- Four of the 30 blind-checked chart records had a material error: two gave a drawn mark the wrong role, and two called a chart free of outcome when it showed a later price. 15 had no fault and the rest small ones.
- Two rules were added at merge: `shows_outcome` is at least `partial` when a price tag or status line is later than the last bar, and `capture_timing` is `unknown` when every linked message was posted with the market closed (226 records).
- Five trade records changed: LI (three) and PHUN are now taken, and the MNSO short is a win.

## 7. What was not checked

- 179 detailed principles and most setup statements, which fell outside the sample. The scripts in section 4 cover them; no reader re-checked them.
- Most chart claims were checked through the chart records, not by opening the image again.
- Fills and profits. Only Oliver's own statements support them.
- Videos, Patreon and Evernote links that the archive only points to. His swing-trading journal is among them, so the swing method is likely under-documented.
- One 91-second voice message, which could not be transcribed here (OQ-002).

## 8. Files

- Auditor reports: [P6-AUD-A](../08_Intermediate/Agent_Reports/P6-AUD-A.md), [P6-AUD-B](../08_Intermediate/Agent_Reports/P6-AUD-B.md), [P6-AUD-C](../08_Intermediate/Agent_Reports/P6-AUD-C.md), [ACR-02](../08_Intermediate/Agent_Reports/ACR-02.md).
- Verdict on every claim: `08_Intermediate/Agent_Reports/P6-AUD-*_verdicts.jsonl`.
- Every text change with its reason: `08_Intermediate/Agent_Reports/doc_edits_applied.jsonl`.
- Prompt used: [audit_v1.md](../00_Control/prompts/audit_v1.md).
