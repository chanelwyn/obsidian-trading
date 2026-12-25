---
task: IA-PILOT
role: independent-auditor
model: opus
effort: high
scope: TB-R-2025-01-a, TB-R-2025-01-b, TB-S-2025-01-a, DB-S-01 (pilot text extraction, January 2025)
verdict: PASS WITH FIXES
items_checked: 68
items_passed: 56
items_failed: 12
analysis_findings: 9
corrections_file: Oliver Discord Analysis/08_Intermediate/Agent_Reports/IA-PILOT_corrections.jsonl
corrections: 38 (11 major, 27 minor, 0 critical)
holdout_used: false
---
# IA-PILOT: independent audit of the January 2025 pilot text extraction

## 1. Method and sample

**Sources checked against:** `01_Data/Messages.jsonl` via `07_Scripts/show.py` (`--msg/--ids/--img`), the original images under `Oliver Discord Achive/` (opened with the Read tool), PDF text and page renders in `08_Intermediate/_cache/pdf/`. No holdout material, rulebook, monthly summaries or JSON knowledge base were opened.

**Sampling (reproducible):** script `/tmp/oliver/IA-PILOT/sample.py`, `random.seed(7)`, one RNG stream in this order:
1. Evidence, stratified per batch. Priority pool = `type` in {rule, trade_action, answer, correction}; other pool = everything else. Each pool's IDs were sorted, then `random.sample`. Quotas: TB-R-a 8 priority + 4 other, TB-R-b 5 + 3, TB-S 3 + 2, DB-S-01 3 + 2 (30 items, 19 priority).
2. Trades: all 80 trade records, sorted by (batch, trade_id). 7 drawn from `status == taken`, 3 from the rest.
3. Coverage: 3 drawn from the sorted set of (batch, session_id) with a trading date in TB-R-a, TB-R-b and TB-S.

Blocks: all 21 `blocks.jsonl` rows (census, not sample). Analyses: all four `analysis.md` files read in full; every principle's cited evidence was looked up, and 12 of the cited TB-R-a items were checked against message text.

**Images opened (11):** IMG-b3ef86b72075, IMG-17675d796ad8 (SES 3 Jan), IMG-e7a3cb762fff (QBTS 2 Jan), IMG-6af71b8d3de0 (RR screenshot), IMG-453adc487644 (ASTS), IMG-c4358cb02d86 (APLD), IMG-27d4c5aa57fe (OKLO), IMG-b3d3ac69437f (EDU), IMG-e85d356fb2b7 (alert lists), IMG-89b399376c83 (student tape question), RGTI playbook page 1 (`_cache/pdf/ATT-a5cec3ae6e73e9c8/page-01.png`).

**Automated checks on every sampled evidence item:** quote fragments (split on `...`, `|`, `/`) must occur in the cited message text; every `chart_ids` entry tested against the cited messages' `image_ids`.

## 2. Results: evidence items (30)

Check codes: Q quote fidelity, T translation, A author, C classification + confidence, TC temporal class, D trading_date/session_id, CH chart association, TK tickers.

| # | Evidence ID | Batch | Checks | Result | Evidence looked at | Correction |
|---|---|---|---|---|---|---|
| 1 | EV-R-20250111-003-a | TB-R-a | Q T A C TC D CH | PASS | R-20250111-002..006; IMG-800d3cc3d013 is in R-20250111-002, the image right before | none. Note: the three short areas are circled after the session, so "not hard to short these three area" is a hindsight-flavoured teaching line; PRE_DECISION with `retrospective_account: true` is acceptable |
| 2 | EV-R-20250107-021-a | TB-R-a | Q A TC D CH | PASS | R-20250107-019..025; opened IMG-b3ef86b72075: three bars with the same ~2.20 high, 01-03 header | none (flush wick is ~2.14, summary says ~2.17; immaterial) |
| 3 | EV-R-20250116-029-a | TB-R-a | Q T A C TC D CH | PASS | R-20250116-028..033; translation of 好多時跌左4成7成 etc. correct; header 16-Jan posted before the 16 Jan open, so the date is 15 Jan (D-006) | none |
| 4 | EV-R-20250106-014-a | TB-R-a | Q A TC D CH | PASS | R-20250106-013..016; plan chart IMG-1e8bdcb90f95 in R-20250106-013 | none |
| 5 | EV-R-20250106-018-a | TB-R-a | Q A TC CH | PASS | Opened IMG-e7a3cb762fff: line ~8.74, failed bounce circled at about 09:32, drop to ~7.9 | none |
| 6 | EV-R-20250107-005-a | TB-R-a | Q A C TC D CH | PASS | R-20250107-001..012; SES daily and premarket charts follow at -011/-012 | none |
| 7 | EV-R-20250114-007-a | TB-R-a | CH TK | **FAIL** | R-20250114-002..014: the statement follows the KULR L2 image (R-..-002); the QBTS L2 (R-..-012) comes after it | chart_ids to IMG-3b91cb9ca123, tickers to KULR; move QBTS L2 to EV-R-20250114-013-a |
| 8 | EV-R-20250122-013-a | TB-R-a | Q A TC D CH | PASS | R-20250122-009..018; opened IMG-b3d3ac69437f: red 'St' line at ~45.1 | none |
| 9 | EV-R-20250114-013-a | TB-R-a | Q A C TC | PASS | R-20250114-012..014 | add the omitted chart IMG-5339798bca99 / QBTS (see #7) |
| 10 | EV-R-20250107-051-a | TB-R-a | Q T A C CH | PASS | R-20250107-049..058; translation of 出入點 lines correct | none |
| 11 | EV-R-20250106-001-a | TB-R-a | Q A TC D | PASS | R-20250106-001..002 | none |
| 12 | EV-R-20250106-020-a | TB-R-a | Q A TC | PASS | R-20250106-020/021 and IMG-e7a3cb762fff (low ~7.9 after his ~8.5 cover) | none |
| 13 | EV-R-20250128-024-a | TB-R-b | Q A TC CH | PASS | R-20250128-017..030; NVDA chart IMG-30c6931f1fbf in -023 | none |
| 14 | EV-R-20250123-017-a | TB-R-b | Q A C | PASS | R-20250123-013..017 | none |
| 15 | EV-R-20250124-025-a | TB-R-b | Q A TC CH | PASS | Opened IMG-453adc487644: DAS ASTS 2-min, circle at ~19.5 on the 09:30 bar, AH drop 22 Jan | none |
| 16 | EV-R-20250130-013-a | TB-R-b | TK | **FAIL** | R-20250130-013..018 and R-20250107-052 ("lance 既drc"): DRC is the cited trader's recap, not a ticker | tickers [] and summary rewritten; remove DRC from SES-20250128 |
| 17 | EV-R-20250123-014-a | TB-R-b | Q A TC CH | PASS | R-20250123-013..017 | none |
| 18 | EV-R-20250201-011-a | TB-R-b | Q A D | PASS | R-20250201-001..011 (posted Saturday HKT; 31 Jan session) | none |
| 19 | EV-R-20250131-005-a | TB-R-b | Q A TC CH | PASS | R-20250131-001..009; pre-open plan chart IMG-21b47209825b | none |
| 20 | EV-R-20250123-024-a | TB-R-b | Q A C CH | PASS | R-20250123-018..024 | none |
| 21 | EV-S-20250105-006-b | TB-S | TC | **FAIL** | S-20250105-001..014: an answer to "why did you play SES at ~75"; TB-S analysis.md calls it retrospective; DB-S-01 duplicate (EV-S-20250105-006-a) is RETROSPECTIVE/HIGH, this one is PRE_DECISION/MEDIUM | RETROSPECTIVE / true; keep one canonical record |
| 22 | EV-S-20250115-004-b | TB-S | Q A C | PASS | S-20250114-004..S-20250115-008 | none |
| 23 | EV-S-20250102-003-a | TB-S | T | **FAIL** | S-20250102-001..004: question "係唔係有人扮你?" (is someone impersonating you?) | translation of 'Keep 住有' = "there keep being [such accounts]"; ESC-TB-S-02 can close |
| 24 | EV-S-20250115-007-b | TB-S | Q A C | PASS | S-20250115-007 | none |
| 25 | EV-S-20250111-001-a | TB-S | Q A C | PASS | Opened IMG-89b399376c83: student's hypothetical; conclusion is the student's and is marked UNVERIFIED | none |
| 26 | EV-S-20241231-004-a | DB-S-01 | Q T A C TC D | PASS | S-20241229-001..S-20241231-011; opened IMG-e85d356fb2b7 (QBTS, QUBT, RGTI listed) | none |
| 27 | EV-S-20250105-006-a | DB-S-01 | Q T A | PASS (duplicate) | same messages as #21 | duplicate of TB-S items; drop at merge (counted once under #21) |
| 28 | EV-S-20241230-001-a | DB-S-01 | Q A | PASS | S-20241229-001, S-20241230-001 | none |
| 29 | EV-S-20250115-010-c | DB-S-01 | C TC (D) | **FAIL** | RGTI playbook p1 image and text.txt; Oliver R-20250109-002/003 ("8-Jan ... QBTS RGTI QUBE pre market drop 30%") | classification UNVERIFIED (student document); remove "reviewed session is the day after this candle"; RETROSPECTIVE; trading date of the two RGTI student trades unresolved (escalate) |
| 30 | EV-S-20250116-007-a | DB-S-01 | Q A C | PASS | S-20250116-005..007 | none (POST_OUTCOME on an acknowledgement is meaningless; see instruction I-6) |

## 3. Results: trades (10)

| # | Trade ID | Chart opened | Result | Evidence looked at | Correction / note |
|---|---|---|---|---|---|
| 1 | TRD-20241002-TIGR-01 | n/a (text-only slide) | PASS | Share deck text: "2-Oct-2024 TIGR Daily Capitulation Opening range breakdown Short A+" under "Bouncy ball example: Me" | direction stated; `taken` rests on the "Me" heading (MEDIUM). See analysis finding F-9 |
| 2 | TRD-20250103-SES-02 | yes (2 images) | PASS | IMG-17675d796ad8: L circle ~2.20 at ~09:34, T circle ~2.44 at ~09:40; IMG-b3ef86b72075 | prices supported (approximate, basis chart); "about four minutes later" is about 5-6 one-minute bars, immaterial |
| 3 | TRD-20250116-RR-01 | yes (screenshot) | PASS | IMG-6af71b8d3de0 text: "try so many short breakdown 2.78 / stop so many time 2.80 ... ideal case is long 2.79, and flip to short 2.77" | prices, loss and hindsight split correct. Date still open (ESC-01): screenshot stamped "yesterday 11:11" points to 15 Jan; the 16-Jan header and a student PDF title ("Jan 16 2025, RR 2.78 Crazy hold bid", `_cache/pdf/ATT-0bbe584920c64b65`) point to 16 Jan. Keep LOW |
| 4 | TRD-20241007-TIGR-01 | n/a | PASS | deck text "7-Oct-2024 TIGR Daily over extended Breakdown Day low 13 Short A+" | as #1 |
| 5 | TRD-20250123-ASTS-01 | yes | PASS | IMG-453adc487644; R-20250124-024..027 | entry null with ~19.5 note is correct; outcome "win" supported, P&L ambiguity is in a related record (see corrections on EV-R-20250124-027-a) |
| 6 | TRD-20240531-SMMT-01 | n/a | **FAIL** (schema) | deck text "31-May-2024 SMMT Capitulation" | direction "unknown" to "unclear" (vocabulary) |
| 7 | TRD-20250127-APLD-01 | yes | **FAIL** (outcome) | IMG-c4358cb02d86 (DAS APLD 2-min 1/27, circle ~7.5 near 10:55, fall to ~7.0); R-20250128-022/029/030 | APLD not named in the text; "4k more" is aggregate. result to unknown |
| 8 | TRD-20250115-QBTS-03 | n/a (PDF text) | PASS | `_cache/pdf/ATT-fedeae7a35367373/text.txt`: "short at 6.11 and take profit at 5.89"; grades B/B | none |
| 9 | TRD-20250114-SERV-01 | no (chart records only) | PASS | R-20250116-002..021 | `unclear`/LOW correct; no execution stated |
| 10 | TRD-20250127-OKLO-01 | yes | **FAIL** (status) | IMG-27d4c5aa57fe (only an up-arrow on the V bounce); R-20250128-007 "mainly 都係打反彈", -014 "D long 我都係食個快" | status to unclear; direction long (INFERRED, LOW) |

Charts were opened for 6 trades (SES, RR, ASTS, APLD, OKLO; plus QBTS/EDU evidence charts). Plan / execution / hindsight separation was correct in all 10; RR's ideal execution is correctly kept in `hindsight_notes`.

## 4. Results: blocks (21 of 21)

All PASS. Header blocks: posting lag 1-3 days, header date before posting date, chart dates agree where checked. Special cases verified:

| Block | Assigned | Check |
|---|---|---|
| RB-20250101-01 (headerless) | 2024-12-31, general_commentary | posted 2025-01-01 12:04 HKT = 12-31 23:04 ET; "琴日呢隻係例子" + QSI two-panel 12/31/2024; correct |
| RB-20250106-02 | 2025-01-03 | header 3-Jan; body posted 6 Jan 11:00 ET (during the 6 Jan RTH), but SES charts are dated 01-03; correct |
| RB-20250109-01 | 2025-01-08 | header "8-Jan-2024" year typo (D-006); FUBO charts 8 Jan; correct |
| RB-20250116-02 | 2025-01-15 | header "16-Jan-2025" posted 16 Jan 00:32 ET, before that session; LICY 2-min chart visibly 15 Jan; correct |
| RB-20250117-01 | 2025-01-16 | preamble RR screenshot merged; date of the RR episode itself is open (ESC-01), block date correct |
| RB-20250129-01 (headerless) | [] announcement | "我唔係好夠時間做review 遲D補返"; no content; [] is acceptable (it refers to the 28 Jan review posted 30 Jan) |

## 5. Results: analysis.md (4 files, 9 findings)

| # | File | Finding | Type | Correction |
|---|---|---|---|---|
| F-1 | TB-R-a | Principle 1 (first prior-bar-low break = best short day) rated HIGH with no counterexample beside it; the same batch has FUBO 8 Jan, where the first break was a false breakdown traded long (EV-R-20250109-011-a, -014-a), and ARBE/QBTS breakdowns he passed on | missing counterexample | CONTEXT_DEPENDENT, MEDIUM, cite counter-evidence inline |
| F-2 | TB-R-a | Principle 7 (low-float pullback, 4 steps) HIGH from three examples Oliver chose after reviewing (R-20250117-004), no executions or outcomes | selection bias / over-confidence | MEDIUM with selection note |
| F-3 | TB-R-b | "EA and ASTS longs each stated as over ~2k" (also in EV-R-20250124-027-a and SES-20250123); text says "both of these made over 2k very soon" | outcome over-stated | "both ... over 2k (each or combined not stated)" |
| F-4 | TB-R-b | Principle 2 is CONTEXT_DEPENDENT HIGH from a single case (EA) | unsupported generalisation | MEDIUM |
| F-5 | TB-R-b | Principle 3 (over-extended gap-down at long-term support: long the opening drive) cites ASTS, which was an AH drop and premarket-range breakout, not that context | evidence does not support claim | cite EA only |
| F-6 | TB-S | Reasoning-chains section says the SES answers are retrospective, but the evidence records say PRE_DECISION / false | internal inconsistency (temporal) | align records (corrections #21) |
| F-7 | TB-S | 17 Jan: RR "homework" attribution called unverified, but Oliver's own review (R-20250117-001..003) confirms it; principle 3 HIGH from one line Oliver calls possibly confusing | missed cross-check / over-confidence | verified; MEDIUM |
| F-8 | DB-S-01 | Principle 1: "bouncy ball is described as 'Daily over extended'" but only 3 of 5 bouncy-ball entries say so | over-generalisation | restate with counts |
| F-9 | DB-S-01 | Share deck (19 hand-picked examples, 9 "A+", no losers, no executions) produces 15 `taken` trade records; no selection or survivorship caveat | survivorship / selection bias | add caveat; exclude from trade statistics |

What the analyses did well: losses and bad days are reported (13 Jan ACB "狂輸", 16 Jan no winning trade, AVGO slippage, EDU half stopped, RGTI student loss), student claims stay UNVERIFIED in the student batches, missed and rejected trades get their own sections, and hindsight (QSI "which haven't happened", RR ideal flip, UPS "7k 8k day") is labelled. No student claim was presented as Oliver's.

## 6. Results: coverage (3 sessions)

| Session (batch) | Result | What was checked |
|---|---|---|
| SES-20250114 (TB-S) | PASS | All 21 S-channel messages with ET date 2025-01-14: every Oliver text message cited (S-20250114-002/003, S-20250115-004..007); S-20250115-001 is empty; uncited items are student logistics or thanks |
| SES-20250108 (TB-R-a) | PASS | RB-20250109-01, 35 messages: every Oliver text message cited; the 5 uncited messages are image-only and each image appears in some `chart_ids` |
| SES-20250106 (TB-R-a) | PASS | RB-20250107-01, 30 messages: same result (8 uncited image-only messages, header) |

No substantive Oliver statement was missed. Content-level note: EV-R-20250109-014-a joins a during-session decision ("still need to wait $5") with a general retrospective generalisation ("i saw so many time ...") and labels both PRE_DECISION (see I-5).

## 7. Error rates by type

Evidence (n = 30 items; 5 items failed = 16.7%; the item-level rate counts #29 once):

| Check | Applicable | Failed | Rate | Items |
|---|---|---|---|---|
| Quote fidelity | 30 | 0 | 0% | none |
| Translation (Cantonese / Chinese present) | 8 | 1 | 12.5% | #23 |
| Author attribution | 30 | 0 | 0% | none |
| Classification / confidence | 30 | 1 | 3.3% | #29 |
| Temporal class | 30 | 2 | 6.7% | #21, #29 |
| Trading date / session | 30 | 0 confirmed (1 unresolved) | 0% | #29 open |
| Chart association | 17 with charts | 1 | 5.9% | #7 |
| Tickers | 30 | 2 | 6.7% | #7, #16 |

Other areas:

| Area | Checked | Passed | Failed | Rate |
|---|---|---|---|---|
| Trades | 10 | 7 | 3 (outcome 1, status/direction 1, vocabulary 1) | 30% (all minor) |
| Blocks | 21 | 21 | 0 | 0% |
| Analysis files | 4 | 0 | 4 (9 findings: bias/counterexample 3, over-confidence 3, over-statement 1, inconsistency 1, unsupported citation 1) | 100% of files |
| Coverage sessions | 3 | 3 | 0 | 0% |

Total: 68 items checked (30 evidence, 10 trades, 21 blocks, 4 analyses, 3 coverage), 56 passed, 12 failed (5 evidence, 3 trades, 4 analysis files, each with at least 2 of the 9 findings). No critical error, no temporal leakage of holdout data, and no student statement attributed to Oliver.

## 8. Systematic issues

1. **Chart-to-message linkage is not machine-checkable.** In TB-R-a/b, 140 of 145 `chart_ids` refer to images posted in separate messages that are not in the record's `message_ids` (Oliver posts images as their own messages). Most are the adjacent image and correct, but 13 are 4-7 messages away, and the one sampled far link (#7) was wrong. The validator cannot detect this.
2. **Confidence and generality inflate at the analysis layer.** Single-case or hand-picked teaching examples are rated HIGH (F-2, F-4, F-7), counterexamples that sit in the same batch are kept in a separate "contradictions" section instead of next to the principle (F-1), and curated example sets (the Share deck, the "3 examples", Oliver's selected review charts) have no selection or survivorship caveat (F-9). Ambiguous P&L is firmed up ("each over 2k", aggregate "4k" given to APLD as a win).
3. **Overlap and temporal-class drift between the student-room and document batches.** TB-S and DB-S-01 extracted the same 5 Jan messages twice, with different temporal classes (PRE_DECISION, RETROSPECTIVE, POST_OUTCOME) and confidence. Non-trade chatter gets arbitrary classes. Student-document facts are labelled OBSERVED (5 records), a class the schema reserves for Oliver's behaviour.
4. Smaller recurring risks: jargon read as tickers (DRC); slang translated as an instruction ('Keep 住有'); the `direction` and `status` vocabulary is not fixed (`unknown` vs `unclear`, `watched` used where participation is unknown).

## 9. Instruction changes for the remaining ~35 text batches

- **I-1 Chart linkage.** When `chart_ids` is non-empty, add the image-bearing message ID(s) to `message_ids`, or use a new field `chart_message_ids`. Link an image only to the text directly before or after it that refers to it ("this", "here", the ticker). If the gap is more than 2 messages, state why in `confidence_reason`. Coordinator: extend `validate.py` to flag `chart_ids` whose message lies outside ±2 of the cited messages.
- **I-2 Tickers.** Put a symbol in `tickers` only if it is a ticker on a chart, in an alert list or used as a stock name in the text. Known jargon is not a ticker: DRC (the cited trader's recap), ACB/FADF (venues), SSR, EV, ORB. If unsure, leave it out and note it.
- **I-3 Outcome wording.** Copy P&L wording as written. Never turn "both" into "each" or split an aggregate into per-ticker results. A per-ticker `outcome.result` needs a per-ticker statement or a chart exit mark; otherwise use `unknown` and put the aggregate in `pnl_note`.
- **I-4 Analysis confidence and counterexamples.** HIGH needs at least two independent sessions or one explicit rule plus a consistent example from another session. Teaching examples Oliver picked after the fact, slide indexes and single-day cases are MEDIUM at most. For each candidate principle, search the batch's own evidence for cases where the condition held and Oliver did the opposite or passed, and cite them on the same line as `counter:`. Each analysis.md gets a "Selection effects" bullet: what Oliver chose to show, what he said he will not show (e.g. "scalping i dont want to state", real execution charts), and whether any losing examples appear.
- **I-5 Temporal class for teaching and chat.** RETROSPECTIVE + `retrospective_account: true` for explanations of a past trade or general lessons drawn from it. PRE_DECISION only for plans, levels or bias that the text dates before the decision. Split mixed records: a during-session decision and a later generalisation become two evidence items. Housekeeping or acknowledgement messages are not extracted as evidence; if needed for a Q&A pair, cite them only in `qa_pairs.jsonl`.
- **I-6 Batch ownership of chat.** TB-S batches own every chat message. Document batches (DB-*) cite chat only through `documents.jsonl.posting_message_id` and `qa_pairs` and do not create evidence for chat messages. Before writing, grep the sibling batch outputs for the same message IDs.
- **I-7 Student material.** Student documents and screenshots are UNVERIFIED regardless of how legible they are; note "visible on student chart" in `classification_notes`. Do not infer a student trade's date from the student's own chart; if the title date conflicts with Oliver's dated review, keep the title date, set LOW and escalate.
- **I-8 Translation.** Translate Cantonese in the context of the question being answered. Common particles and verb forms (keep住 = continually, 有 = there is/are, 食 = take profit, 琴日 = yesterday) are glossed literally. Mark an item as ambiguous only after reading the preceding question.
- **I-9 Fixed vocabularies.** `direction`: long | short | both | unclear. `status`: use `watched` only when the text says he did not trade it ("I just watch", "no trade"); otherwise `unclear`. Example-index entries (slides, lists) get `status: unclear` plus `"source_kind": "example_index"` so they are excluded from trade statistics (coordinator to confirm).
- **I-10 Cross-channel checks.** When a screenshot or student post refers to an Oliver instruction (homework, alert, call), look for the matching Oliver message in the other channel's batch window before calling it unverified.

## 10. Open items handed back

- ESC-TB-R-2025-01-a-01 (RR 2.78 date): still unresolved; evidence on both sides listed in section 3, #3.
- New escalation needed: RGTI student playbook trading date (EV-S-20250115-010-c; TRD-20250108-RGTI-01/02).
- ESC-TB-S-2025-01-a-02 ('Keep 住有') can be closed with the corrected translation.
