---
title: Decisions
type: control
status: active
---
# Decisions

Each decision records what was chosen, why, and the evidence. Later decisions may supersede earlier ones; superseded entries stay for history.

## D-001 Source and output locations (2026-12-12)
- Repository `chanelwyn/obsidian-trading` (an Obsidian vault). The brief's "obsidia-trading/Oliver Discord Archive" resolves to folder `Oliver Discord Achive/` (spelling as committed).
- SOURCE = `Oliver Discord Achive/`; OUTPUT = `Oliver Discord Analysis/` (sibling folder, so SOURCE and OUTPUT never overlap). Scripts accept `OLIVER_SOURCE_DIR` if the folder is renamed.
- Initial state: commit `474f553f0a8716999701158be59c5b036b40181f`, clean working tree, SOURCE tree hash `42f680f4f13a4145918362d4f4d87f0d69590d54` (`00_Control/SOURCE_REVISION.json`).

## D-002 Branch and publishing (2026-12-12)
- All work on `claude/project-thread-et2igl`; incremental commits; pushed to origin; a pull request is opened for review. No merge to `main` without Chan's approval. No force-push or history rewrite.

## D-003 Time zone of Discord timestamps: HKT (UTC+8) (2026-12-12)
- Evidence: in-person classes were advertised for Saturdays 1:00-4:00 pm in Tsim Sha Tsui (S-20241022-001, S-20241201-002); Oliver's follow-ups "大家覺得今日圖表教學點？" (S-20241207-001, 17:33) and "Today easy right ?" (S-20241214-001, 17:30) fit HKT, not UK time. Review posts cluster 10:00-15:00 local, i.e. after the US close in Hong Kong; live student-room traffic peaks 21:00-03:00 local, i.e. US regular hours in HKT. Oliver states he trades from Hong Kong (R-20240905-001: "呢日唔係香港無trade 到").
- Confidence: HIGH after DE-01 (2026-12-12): 16 independent live-trading episodes quoting ET clock times or the open fit only HKT (e.g. S-20250926-001, S-20251002-002, R-20251023-033); Oliver's scanner remark at S-20241231-004/005 falls inside US regular hours in HKT. If ever disproved, only `parse_messages.py` constants change and all derived timestamps are regenerated.
- ET conversion uses `America/New_York` (DST-aware). Session phases: PRE 04:00-09:30, RTH 09:30-16:00, AH 16:00-20:00 ET.

## D-004 Identifier scheme (2026-12-12)
- Message IDs `{S|R}-YYYYMMDD-NNN` use the HKT posting date and order within that day; they stay stable when new messages are appended. Image IDs use content hashes, so duplicates share one ID and every reference is kept in `Attachments.csv`. Full table in `RESEARCH_SCHEMA.md`.

## D-005 Privacy (2026-12-12)
- Student handles are replaced with `STU-###` pseudonyms (order of first appearance; reproducible by `parse_messages.py`). The raw mapping is not stored in outputs. Oliver is `OLIVER`. Personal details (family, addresses, account details) are paraphrased or omitted from research and teaching materials.

## D-006 Review header date corrections (2026-12-12)
- Four header dates are corrected through `00_Control/session_overrides.json` (source text untouched): `8-Jan-2024` -> 2025-01-08 and `5-jan-2025` -> 2026-01-05 (year typos, 366-367 day lags), `16-Jan-2025` posted before the 16 Jan session opened -> 2025-01-15, and `19-Drc-2024` (month typo the header pattern missed) -> 2024-12-19. Reasons are recorded per entry.
- Preamble rule (DE-01): a headerless block of <= 2 messages that ends <= 5 minutes before a dated block is merged into that block (4 cases, e.g. a lone image posted a minute before `16-Jan-2025`). Other headerless blocks keep their own ID; journal analysts assign their trading dates in `blocks.jsonl` (DE-01 C3 proposals are hints, not decisions).

## D-007 Holdout reservation (2026-12-12)
- Holdout = everything with trading date (dated review blocks) or ET posting date (all else) on/after **2025-12-01**: 46 of 244 dated review sessions (18.9%), 1,550 messages (905 review, 645 student room), 283 unique images, 1 document. Training = 5,684 messages, 1,166 unique images.
- Why this cut: inside the 15-20% target, five months of coverage (Dec 2025 - Apr 2026), and it sits in a natural gap (no dated review session 2025-11-14 to 2025-11-30). Strictly chronological: later student-room teaching is also held out, because it could leak later methodology into the frozen framework.
- Trade-off: 54% of student-room messages fall after the cut (the room was busiest in 2026). They are processed after the freeze and fully integrated in Phase 7.
- No duplicate image crosses the boundary. Details: `06_Validation/Holdout_Manifest.json`.

## D-008 Independence from existing summaries (2026-12-12)
- `Master_Trading_System_Rulebook.md`, `oliver_monthly_kb.json` and `Oliver_Monthly_MD/` are derived material and span the holdout period. They are excluded from research until Phase 7 and never counted as independent evidence.
- Lineage verified by script (DE-01): 5,543 of 5,545 monthly-MD blocks and all 6,032 JSON KB entries occur verbatim in `Oliver_Review_CLEAN.txt` (the 2 misses are parser front-matter artefacts). The MD folder lacks November 2024 (487 review entries) and three files were renamed/merged by hand. They add no independent evidence.
- The user's own vault notes (setup cards, replay lists) are also excluded until the Phase 7 comparison.

## D-009 Agent configuration (2026-12-12)
- 14 project agents in `.claude/agents/` with the requested model and effort (all requested values are supported: models opus/sonnet/haiku, effort low-max). The coordinator runs on Opus 5.5 with effort set to max at the user's request.
- If project agent types are not loadable in the running session, agents are launched as `general-purpose` with the same model and effort override and told to follow their role file. Launch mechanism is logged per run in `AGENT_ASSIGNMENTS.md`.
- Update 2026-12-12 21:54Z: the project agent types became loadable after the session restarted. From Phase 4 wave 4 (rerun) onwards agents are launched as their own type (`via = custom`), so model and effort come from the definition files.
- Usage limits: the account's 5-hour usage limit stopped wave 4 at about 21:03Z (see `ERROR_LOG.jsonl`). Agents write progressively and reruns resume from existing records, so an interruption loses at most the images or blocks in progress.

## D-010 Documentation conventions (2026-12-12)
- UK English; YAML front matter; heading levels not skipped; the vault's notation standard (`Project Standards -1/Notation Standard.md`) for abbreviations.
- Standard relative Markdown links instead of Obsidian wikilinks so pages render on GitHub and in Obsidian. Images are linked, never copied.

## D-011 Visual inspection unit (2026-12-12)
- One visual record per unique image (1,450 unique of 1,453 image files; updated after FI-01). Batches of 20 (review channel) and 15 (student room) images, grouped by channel and month, chronological. Seven images with misleading or missing extensions are included by content type.
- PDF pages (174 pages, 13 PDFs) are rendered to a git-ignored cache for inspection as documents; the 9.6 s student video is inspected by frames. The 91 s voice message cannot be transcribed (no offline speech model reachable): logged as inaccessible. A file first classed as a truncated MP4 named `.jpg` is a HEIC photo (found by FI-01); it is rendered to the cache and inspected like the other images.

## D-012 Pilot month (2026-12-12)
- Pilot = January 2025 (training): 114 review images, 3 student images, 508 review messages, 80 student-room messages, and the January student playbooks (document batch DB-S-01). Chosen for density of text, charts, reviews and student homework.

## D-013 DAS status line and capture timing (2026-12-12 22:10Z)
- Many DAS status lines show a time earlier than the last drawn bar, so the status line reflects the bar under the cursor or a selected bar, not necessarily the latest bar. Records made before addendum v3.1 may set `later_than_last_bar: true` on this basis. At merge, `shows_outcome` is kept as recorded (review charts are post-session captures in any case), and the status-line time is not used as capture time. Blind holdout evaluation treats every review-channel chart as post-outcome material.
- Agents of type `trading-room-analyst` may be refused when writing `.md` files (seen once, TB-S-2024-12-a/2025-07-a/2025-08-a). The coordinator then copies the agent's drafts into place unchanged and notes it in the task history.
- The same refusal hit `journal-analyst` for TB-R-2025-09-a/b: the coordinator wrote `analysis.md` and the batch reports from the agent's returned notes and output files, marked `report_written_by: coordinator`.

## D-014 Phase 5 synthesis design (2026-12-13)
- Synthesis agents read compact digests (`08_Intermediate/Synthesis/*.tsv`, built by `07_Scripts/build_digests.py`, git-ignored) and look up records with `07_Scripts/query.py` and original text with `show.py`, instead of loading the raw JSON. Shared rules: `prompts/synthesis_v1.md`.
- Each document owner gets a fixed KR and CON number range (listed in `TASK_QUEUE.json` task descriptions and `PROJECT_STATE.md`), so IDs stay stable without renumbering. `CON-001..019` belong to the setup taxonomy.
- Setup encyclopedia: one file per setup under `02_Methodology/Setups/`, with `Setup_Encyclopedia.md` as the index, because 22 setups with 27 fields each would make one unreadable page.
- Synthesis agents may resolve escalations in their area in `08_Intermediate/Synthesis/<TASK_ID>/escalations.md`; the merge script is to read these verdicts.
- `07_Scripts/check_methodology.py` checks every methodology document: ID ranges, unknown or superseded evidence IDs, holdout IDs, block completeness.

## D-015 Usage limits and the setup taxonomy assembly (2026-12-17)
- Observed: a 5-hour window holds about 1M opus subagent tokens (about 2.3M sonnet). The weekly cap was hit on 2026-12-13 at 23:11Z and reset on 2026-12-17 at 04:00Z, so work paused for three days. Phase 5 waves are sized at about 4-5 opus agents, and Chan is asked how to pace the remaining phases against the weekly cap.
- P5-TAX was cut off by the weekly cap after writing its complete pattern and metadata files but before writing the outputs. The coordinator copied those files into `08_Intermediate/Synthesis/P5-TAX/` and wrote `07_Scripts/build_taxonomy.py`, which computes the counts and renders `setup_taxonomy.json` and `Setup_Taxonomy.md` from them. Definitions, features, key evidence, confidence and contradictions are the agent's; the coordinator added only counts, layout and boilerplate text.

## D-016 Chart escalation review moved to Phase 6 (2026-12-17)
- The 20 open chart escalations and the next visual QA sample (task P5-ACR02, advanced-chart-reviewer) are run with the Phase 6 independent audit instead of in Phase 5, to keep Phase 5 within about half of a weekly usage allowance. Synthesis tasks resolved some chart-related escalations on the way (verdicts in `08_Intermediate/Synthesis/*/escalations.md`).

## D-017 Placeholder support-timing lines (2026-12-17)
- P5-CTX and P5-SEL were cut off by the weekly cap after writing their documents with `{{T}}` / `{{TIMING}}` placeholders on every "Support timing" line; their notes say these lines were to be computed by script from each block's Evidence line. `07_Scripts/fill_support_timing.py` does exactly that (contemporaneous, retrospective and live-posted counts; period by trading date) and adds a note to each document. `check_methodology.py` now fails on unfilled placeholders.

## D-018 Comparative cases assembled from drafts (2026-12-17)
- P5-CONTRAST (contrastive-analyst) was cut off by the 5-hour cap after drafting all 28 pairs and the README, with placeholders for links and index tables. The drafts are kept in `08_Intermediate/Synthesis/P5-CONTRAST/drafts/`. `07_Scripts/build_comparative_cases.py` resolves the placeholders (setup entries, methodology documents, original images by relative path, never copies), generates the README counts, category index and summary table, and writes `comparative_cases.jsonl`. All analysis and wording are the agent's.
- Coordinator corrections from synthesis findings are applied through `08_Intermediate/Agent_Reports/P5-COORD_corrections.jsonl` after checking each against the original messages (re-dated 2024-12-26 student-room exchange to the 2024-12-23 session; corrected two misread summaries).

## D-019 Phase 5 close (2026-12-17)
- The master rulebook condenses rather than repeats: 60 master rules (KR-0001..0089, gaps left per stage) each give the rule, its strength (mandatory / preference / discretionary / context-dependent) and the detailed KR IDs that carry the evidence. CON-330..339 are reserved for contradictions found while condensing (two used).
- Wave E verdicts were applied only after checking the original messages: BURU 2025-10-14 (breakdown short taken, win inferred from "I capscreen my win"; capitulation long missed), the IMG-e9103aeee7b4 relation text (the small long was the gap-down exhaustion case, ticker unstated), and phrases shown in quotes that are translations of Cantonese (marked as translated). "but if break, then long" was confirmed verbatim in a live-chat screenshot (IMG-01201cbc0cd0) and kept.
- Setup periods before 2024-08-19 come from 12 historical example trades on slides Oliver posted (S-20241214-002); the encyclopedia index now says so.
- Work pauses after Phase 5 for Chan's review, following the recommended pacing option; a draft PR is opened for review and nothing is merged.

## D-020 Restart of work, model change and pacing (2026-12-24)
- Chan wrote "Continue" on 2026-12-24 08:08Z after the Phase 5 pause. Read as: carry on with Phases 6-9 at the "full speed" pace chosen on 2026-12-13. The weekly limit reset at 2026-12-24 04:00Z.
- The coordinator now runs on Claude Opus 5.6 (earlier phases: earlier Claude models, see the commit trailers). Agent roles and effort settings are unchanged.

## D-021 Capture time and visible outcome of charts (2026-12-24)
- `capture_timing` "intraday" is kept only when a linked message was posted in the premarket or regular session. Otherwise `merge_extraction.py` sets it to "unknown" (226 training records): nothing in the archive shows when such a screenshot was taken.
- `shows_outcome` is at least "partial" when a price tag or status line is later than the last bar. For blind exercises, crop off the right axis strip and the bottom status line (ACR-02).

## D-022 Phase 6 audit: how the findings were handled (2026-12-24)
- Three independent auditors (P6-AUD-A, -B, -C) checked 245 claims; the advanced chart reviewer (P5-ACR02) checked 19 escalations and 30 chart records. Their edits were applied with `07_Scripts/apply_doc_edits.py` after a check of the most material findings against the original messages. Summary: `06_Validation/Evidence_Audit.md`.
- The auditors' systematic findings were then applied outside the sample too, by script or by a full read: strength labels (new link type "strong default"), support timing, quotation marks, stale counts, "known before the decision" cells and claims of live posting.

## D-023 Quotation marks (2026-12-24)
- "Double marks" are reserved for wording found in the archive (messages, text on images, slides). ‘Single marks’ mark a translation, a condensed statement or a label. `07_Scripts/check_quotes.py --strict` enforces this for every research document; `--fix` changes the marks, never the words.

## D-024 Support timing (2026-12-24)
- The word "contemporaneous" was dropped because readers took it to mean "posted live". Lines now read: decision-time accounts, after the fact, posted live, number of dates. All are computed by `07_Scripts/fill_support_timing.py` from the evidence each block cites.
- Counts quoted in the text come from `07_Scripts/doc_counts.py` (`01_Data/Document_Counts.json`), and `--check` finds stale ones.

## D-025 Privacy (2026-12-24)
- `07_Scripts/privacy_scan.py` reads student handles from the source at run time, never prints or stores them, and searches every tracked output. One room member's nickname (three chart records) was replaced, and two @mentions in `Messages.jsonl` are now pseudonyms (`mentions_masked`).

## D-026 Freeze and test rules (2026-12-24)
- The rules of the blind test were written before the holdout was opened (`06_Validation/Holdout_Protocol.md`). The framework was frozen at commit `5efd851` and the freeze recorded in `05e5b31`; the first holdout image was read after that. `freeze_framework.py --verify` recomputes the hashes from Git at any time.
- The frozen files are not kept as a second copy. `--export` restores them, so the working documents could move on.

## D-027 Blind test: design and later doubts (2026-12-24, 2026-12-25)
- 34 decisions were drawn by seed from a list coded by hand before the draw. Three readers answered: Opus with the framework, Sonnet with it, Sonnet without it. Two judges marked without knowing the reader. Charts, key and answers were committed before the next step began.
- Reading: the framework helps with acting or waiting and with shorts; the gain on the side alone is not proven. No claim beyond agreement with his posted decisions is made.
- The final audit found doubtful points in 17 cases. Answers, key and scores stay as recorded. The effect is shown separately (`Blind_Test/Found_Later.json`).

## D-028 A rule for support after a fall, written after the test (2026-12-24)
- The test showed the gap, so 231 of his decisions at such places were compared and `02_Methodology/Support_After_a_Fall.md` was written. It used the same archive and has no blind test. Every page that uses it has to say so.

## D-029 How later evidence is shown (2026-12-24)
- Posts from December 2025 on never change a frozen rule without a trace. They stand in lines that start with "Later evidence", between `later-evidence` markers, or in documents marked `includes_holdout`. `check_methodology.py --all` enforces this. New principles from these posts have their own numbers (KR-1320 on).
- The conflict states carry both readings: at the freeze (in the method documents) and today (`06_Validation/Contradiction_Report.md`, knowledge base).

## D-030 Older rulebook, summaries and vault notes (2026-12-24)
- They were opened only after the test. 432 statements were compared (`06_Validation/Existing_Rulebook_Comparison.md`). None was taken over as evidence. Chan's own notes were not edited; suggested corrections are listed there.

## D-031 Learning charts and replays are cut-outs (2026-12-24)
- "Avoid duplicating large original images" is kept: pages link to the archive. Exceptions are the 48 drill charts and the blind-test packet, because an exercise must end at the moment of decision. They are cut and masked by script from a spec file and can be rebuilt.
- For three screenshots the chart library links to cropped copies, because their edge shows a private detail (D-005).

## D-032 Stable IDs and updates (2026-12-24)
- `parse_messages.py` keeps the message IDs and `STU-###` pseudonyms of the committed `Messages.jsonl`. A message that turns up later gets the next free number of its day, so a number does not say where a message stands: use file order or `posted_hkt`. Numbers of deleted messages are never used again (`Retired_IDs.json`).
- Counterexamples keep their `CX-` number in the same way (since 25 December 2026, `numbered()` in `build_assistant.py`). The older numbers of the final audit are translated at the end of `P9-AUD-F.md`.
- `incremental_update.py` reads the build graph in `DEPENDENCIES.json`, shows what a new export changes and what depends on it, and changes nothing itself.

## D-033 Final audit and re-reading of all trades (2026-12-25)
- 225 claims written after the freeze were audited (P9-AUD-D1, -D2, -E, -F). Faults were corrected everywhere they occurred, not only in the sample.
- The auditors found hindsight in ‘known before the decision’ fields, so all 792 trade records were read again: 340 fields in 272 trades changed.

## D-034 Assistant acceptance test (2026-12-25)
- Fifteen fixed prompts, two models, five rounds. After each round the package was repaired. Tuning stopped at version 1.2 because the same prompts had been used often enough to be learned.
- Known limits: marked by the coordinator, no model of another vendor tested.

## D-035 Ideas of students filed as Oliver's (2026-12-25)
- The status `student_trade` applies when every account of a trade comes from a student. Eight records were changed after a check of the authors of all evidence. Records with accounts from both stay Oliver's when his own message confirms the trade.

## D-036 Release state (2026-12-25)
- All documents carry `status: final` and `version: 1.0`; the assistant package has its own version. Generated pages take the number from `RELEASE` in `common.py`.
- The brief names `Trading_Sessions.jsonl`. The file is `01_Data/Sessions.jsonl`, and later months are in `Sessions_Holdout.jsonl`. The name was kept because scripts, records and documents refer to it.
- Data of the later months stays in separate `_Holdout` files after the test, so that anyone can repeat the split.
- `run_all.py` rebuilds everything or runs all checks. Time stamps are kept when nothing else changes, so a rebuild leaves `git status` clean.

## D-037 Repository visibility (2026-12-25)
- Chan was asked whether the repository should be private, because the archive on `main` shows the names and messages of 69 students and part of an account number (D-005 covers only the research outputs).
- **Answer of 25 December 2026: keep it public.** The settings stay as they are. Do not ask again.

## D-038 The word ‘gap’ and the DAS percentage (2026-12-25)
- ‘Gap’ is kept for a real step between two prices: against the close of the day before, inside the premarket, or at the bell. A first bar that runs on from the last premarket price is an opening drive or drop. Oliver's own words stay.
- All 491 chart records with the word were checked. 131 charts and 71 trade and evidence records were corrected (`08_Intermediate/Agent_Reports/P9-GAP.md`).
- The `%PRC` of the DAS status line compares with the last daily close before the picture was saved. It is not used as the change of the day unless the picture was saved on that day.

## D-039 The chart library checks itself against the trade records (2026-12-25)
- A reviewer opened 36 of the 140 pictures again. One entry was on the wrong page and nine findings were material (`08_Intermediate/Agent_Reports/P9-ACR-V.md`). That was too many for a sample, so three more reviewers opened the other 104. They found 13 more, and six entries moved (`P9-ACR-V2.md`).
- `build_chart_library.py` now compares the kind and the setup of each entry with the status, result and labels of its trade. An entry that differs for a good reason says so in `why_here`, and the page shows the line. Otherwise the build stops.
- A wrong reading is corrected where it was made: in the logged corrections of the chart or text record, and in every document that repeats it.

## D-040 PLUG on 7 October 2025 is a bouncy ball (2026-12-25)
- The record called it a lower-high short. In his list of plays (IMG-dfd2f9a574d4) he underlines ‘bouncy ball’, and the next post says "this is the case of plug". The remarks about lower highs just before are about RR and DVLT.
- Counts follow the new label: 73 bouncy-ball trades instead of 72, 20 bounce shorts instead of 21.

## D-041 Words for the state of an escalation (2026-12-25)
- A sentence that names an escalation and calls it open, unresolved or resolved must agree with `01_Data/Escalations*.jsonl`. `check_methodology.py` checks it. About 18 sentences were out of date.

## D-042 Same results on Windows (2026-12-25)
- A first run with the Windows builds of Python and Git failed 3 of 18 checks, and a rebuild changed six files. Reasons: Git for Windows writes CRLF line ends, Python there has no time zone data, and the tools that measure PDFs and recordings were missing.
- Text files of the archive are now measured and hashed with LF line ends. Without time zone data `common.py` uses the rules of Hong Kong and New York themselves (compared with the real data for every half hour from 2008 to 2036: no difference). Without a measuring tool the recorded value is kept. `.gitattributes` in this folder keeps LF line ends for the outputs, or Git on Windows would list every rebuilt file as changed.
- After that, a rebuild gives the same files and all 18 checks pass, also with Python 3.11.
