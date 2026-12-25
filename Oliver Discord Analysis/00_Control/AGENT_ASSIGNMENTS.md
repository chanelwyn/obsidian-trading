---
title: Agent Assignments
type: control
generated_by: 07_Scripts/task.py
---
# Agent Assignments

Generated from `TASK_QUEUE.json`. One row per agent run. `via` = how the agent was launched (`custom` = project agent type from `.claude/agents/`; `general-purpose+def` = general-purpose agent with model/effort override that was told to follow the role file).

| Task | Role | Model | Effort | Via | Started | Finished | Status | Note |
|---|---|---|---|---|---|---|---|---|
| ACR-PILOT | advanced-chart-reviewer | opus | max | general-purpose+def | 2026-12-12T19:16 | 2026-12-12T20:04 | COMPLETED | 10 escalations: 2 confirmed, 7 corrected, 1 unresolved; QA 15 records: 1 record with material misread, 24 minor |
| DB-S-01 | trading-room-analyst | sonnet | high | general-purpose+def | 2026-12-12T18:56 | 2026-12-12T19:08 | COMPLETED | 6 docs (voice msg inaccessible), 71 evidence, 26 trades; validate PASS |
| DB-S-02 | trading-room-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| DB-S-02 | trading-room-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| DB-S-03 | trading-room-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| DB-S-03 | trading-room-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| DB-S-04 | trading-room-analyst | sonnet | high | custom | 2026-12-13T08:04 | 2026-12-13T12:54 | COMPLETED | validate PASS (wave 7) |
| DB-S-05 | trading-room-analyst | sonnet | high | custom | 2026-12-13T08:04 | 2026-12-13T12:54 | COMPLETED | validate PASS (wave 7) |
| DE-01 | data-engineer | sonnet | medium | general-purpose+def | 2026-12-12T18:56 | 2026-12-12T19:08 | VERIFIED | HKT confirmed HIGH; derived files are copies of review log; overrides applied (19-Drc typo, preamble merge) |
| FI-01 | file-indexer | haiku | low | custom | 2026-12-12T18:52 | 2026-12-12T18:52 | PENDING | custom agent type not loadable in running session (created mid-session); relaunching as general-purpose+def per D-009 |
| FI-01 | file-indexer | haiku | low | general-purpose+def | 2026-12-12T18:52 | 2026-12-12T18:55 | VERIFIED | Counts match manifest; found HEIC mislabelled as .jpg (fixed in manifest + rendered); docx type label fixed |
| IA-PILOT | independent-auditor | opus | high | general-purpose+def | 2026-12-12T20:07 | 2026-12-12T20:27 | COMPLETED | PASS WITH FIXES: 56/68 checks passed; fixes folded into prompts v2 |
| P5-ACR02 | advanced-chart-reviewer | opus | max | custom | 2026-12-24T08:12 | 2026-12-24T08:49 | COMPLETED | audit and chart review finished 24 Dec |
| P5-CONTRAST | contrastive-analyst | opus | max | custom | 2026-12-17T14:13 | 2026-12-17T19:20 | COMPLETED | agent cut off after drafting 28 pairs; assembled by build_comparative_cases.py (D-018) |
| P5-CTX | methodology-researcher | opus | max | custom | 2026-12-13T17:57 | 2026-12-17T04:05 | COMPLETED | check_methodology PASS; TAX assembled by build_taxonomy.py |
| P5-DH | methodology-researcher | opus | max | custom | 2026-12-17T19:20 | 2026-12-17T19:46 | COMPLETED |  |
| P5-ENC-A | methodology-researcher | opus | max | custom | 2026-12-17T04:08 | 2026-12-17T04:33 | COMPLETED | check_methodology PASS (wave B) |
| P5-ENC-B | methodology-researcher | opus | max | custom | 2026-12-17T04:08 | 2026-12-17T04:33 | COMPLETED | check_methodology PASS (wave B) |
| P5-ENC-C1 | methodology-researcher | opus | max | custom | 2026-12-17T04:08 | 2026-12-17T04:33 | COMPLETED | check_methodology PASS (wave B) |
| P5-ENC-C2 | methodology-researcher | opus | max | custom | 2026-12-17T04:08 | 2026-12-17T04:33 | COMPLETED | check_methodology PASS (wave B) |
| P5-ENC-D | methodology-researcher | opus | max | custom | 2026-12-17T04:33 | 2026-12-17T09:33 | COMPLETED | check_methodology PASS (wave C) |
| P5-ENC-E | methodology-researcher | opus | max | custom | 2026-12-17T04:33 | 2026-12-17T09:33 | COMPLETED | check_methodology PASS (wave C) |
| P5-ENC-F | methodology-researcher | opus | max | custom | 2026-12-17T04:33 | 2026-12-17T09:33 | COMPLETED | check_methodology PASS (wave C) |
| P5-ENTRY | methodology-researcher | opus | max | custom | 2026-12-17T14:13 | 2026-12-17T19:20 | COMPLETED | check_methodology PASS (wave D) |
| P5-EVO | chronology-analyst | sonnet | high | custom | 2026-12-17T14:13 | 2026-12-17T19:20 | COMPLETED | check_methodology PASS (wave D) |
| P5-EXC | methodology-researcher | opus | max | custom | 2026-12-17T19:20 | 2026-12-17T19:46 | COMPLETED |  |
| P5-EXIT | methodology-researcher | opus | max | custom | 2026-12-17T14:13 | 2026-12-17T19:20 | COMPLETED | check_methodology PASS (wave D) |
| P5-GLOSS | chronology-analyst | sonnet | high | custom | 2026-12-17T19:20 | 2026-12-17T19:46 | COMPLETED |  |
| P5-MASTER | methodology-researcher | opus | max | custom | 2026-12-17T19:47 | 2026-12-17T20:14 | COMPLETED | check_methodology PASS; 60 master rules; CON-330..331 |
| P5-NOTRADE | methodology-researcher | opus | max | custom | 2026-12-17T04:33 | 2026-12-17T09:33 | COMPLETED | check_methodology PASS (wave C) |
| P5-PSY | risk-and-psychology | opus | high | custom | 2026-12-13T17:57 | 2026-12-13T22:55 | COMPLETED | check_methodology PASS (wave A) |
| P5-RISK | risk-and-psychology | opus | high | custom | 2026-12-13T17:57 | 2026-12-13T22:55 | COMPLETED | check_methodology PASS (wave A) |
| P5-SEL | methodology-researcher | opus | max | custom | 2026-12-13T17:57 | 2026-12-17T04:05 | COMPLETED | check_methodology PASS; TAX assembled by build_taxonomy.py |
| P5-TAX | methodology-researcher | opus | max | custom | 2026-12-13T17:57 | 2026-12-17T04:05 | COMPLETED | check_methodology PASS; TAX assembled by build_taxonomy.py |
| P6-AUD-A | independent-auditor | opus | high | custom | 2026-12-24T08:12 | 2026-12-24T08:49 | COMPLETED | audit and chart review finished 24 Dec |
| P6-AUD-B | independent-auditor | opus | high | custom | 2026-12-24T08:12 | 2026-12-24T08:49 | COMPLETED | audit and chart review finished 24 Dec |
| P6-AUD-C | independent-auditor | opus | high | custom | 2026-12-24T08:12 | 2026-12-24T08:49 | COMPLETED | audit and chart review finished 24 Dec |
| P6-BLIND-E1 | reader (type in Run_Record) | opus |  | custom | 2026-12-24T13:48 | 2026-12-24T14:01 | COMPLETED | reader with the framework, two instances; details in 06_Validation/Blind_Test/Run_Record.json; registered afterwards on  |
| P6-BLIND-E2 | reader (type in Run_Record) | sonnet |  | custom | 2026-12-24T13:48 | 2026-12-24T14:01 | COMPLETED | reader with the framework, two instances; details in 06_Validation/Blind_Test/Run_Record.json; registered afterwards on  |
| P6-BLIND-E3 | reader (type in Run_Record) | sonnet |  | custom | 2026-12-24T13:48 | 2026-12-24T14:01 | COMPLETED | control reader without the framework, two instances; details in 06_Validation/Blind_Test/Run_Record.json; registered aft |
| P6-JUDGE-1 | independent-auditor | opus |  | custom | 2026-12-24T14:03 | 2026-12-24T14:07 | COMPLETED | blind judge 1; registered afterwards on 24 December; times from commits and file dates |
| P6-JUDGE-2 | sonnet agent (type not recorded) | sonnet |  | custom | 2026-12-24T14:03 | 2026-12-24T14:07 | COMPLETED | blind judge 2; registered afterwards on 24 December; times from commits and file dates |
| P6-RC-1 | sonnet agent (type not recorded) | sonnet |  | custom | 2026-12-24T14:12 | 2026-12-24T14:16 | COMPLETED | 06_Validation/Rule_Check/RC1.jsonl; registered afterwards on 24 December; times from commits and file dates |
| P6-RC-2 | sonnet agent (type not recorded) | sonnet |  | custom | 2026-12-24T14:12 | 2026-12-24T14:16 | COMPLETED | 06_Validation/Rule_Check/RC2.jsonl; registered afterwards on 24 December; times from commits and file dates |
| P6-RC-3 | sonnet agent (type not recorded) | sonnet |  | custom | 2026-12-24T14:12 | 2026-12-24T14:16 | COMPLETED | 06_Validation/Rule_Check/RC3.jsonl; registered afterwards on 24 December; times from commits and file dates |
| P6-RC-4 | sonnet agent (type not recorded) | sonnet |  | custom | 2026-12-24T14:12 | 2026-12-24T14:16 | COMPLETED | 06_Validation/Rule_Check/RC4.jsonl; registered afterwards on 24 December; times from commits and file dates |
| P6-RC-AUDIT | independent-auditor | opus |  | custom | 2026-12-24T14:17 | 2026-12-24T14:21 | COMPLETED | 40 sampled verdicts re-checked; registered afterwards on 24 December; times from commits and file dates |
| P7-CMP-1 | sonnet agent (type not recorded) | sonnet |  | custom | 2026-12-24T14:12 | 2026-12-24T14:27 | COMPLETED | 08_Intermediate/Comparison/CMP-1.md; registered afterwards on 24 December; times from commits and file dates |
| P7-CMP-2 | sonnet agent (type not recorded) | sonnet |  | custom | 2026-12-24T14:12 | 2026-12-24T14:27 | COMPLETED | 08_Intermediate/Comparison/CMP-2.md; registered afterwards on 24 December; times from commits and file dates |
| P7-CON | sonnet agent (type not recorded) | sonnet |  | custom | 2026-12-24T18:03 | 2026-12-24T18:07 | COMPLETED | first run stopped by the usage limit at 14:34Z; registered afterwards on 24 December; times from commits and file dates |
| P7-ESCH | agent (type not recorded) | sonnet |  | custom | 2026-12-24T18:03 | 2026-12-24T18:10 | COMPLETED | first run stopped by the usage limit at 14:34Z; registered afterwards on 24 December; times from commits and file dates |
| P7-EVO | chronology-analyst | sonnet | high | custom | 2026-12-24T23:12 | 2026-12-25T00:00 | COMPLETED | 27 evolution rules rated; 13 word rows; IDs and quotes checked |
| P7-NEW | methodology-researcher | opus | high | custom | 2026-12-24T18:52 | 2026-12-24T23:05 | COMPLETED | both documents complete; stopped by the usage limit at 19:32Z before the taxonomy entry, which the coordinator wrote |
| P7-SUP | contrastive-analyst | opus |  | custom | 2026-12-24T18:03 | 2026-12-24T18:42 | COMPLETED | first run stopped by the usage limit at 14:34Z; Support_After_a_Fall.md; registered afterwards on 24 December; times fro |
| P8-ACCEPT-H | general-purpose | haiku |  | custom | 2026-12-25T00:14 | 2026-12-25T00:29 | COMPLETED |  |
| P8-ACCEPT-H2 | general-purpose | haiku |  | custom | 2026-12-25T00:39 | 2026-12-25T01:00 | COMPLETED |  |
| P8-ACCEPT-H3 | general-purpose | haiku |  | custom | 2026-12-25T00:58 | 2026-12-25T04:04 | COMPLETED |  |
| P8-ACCEPT-H4 | general-purpose | haiku |  | custom | 2026-12-25T05:01 | 2026-12-25T05:04 | COMPLETED |  |
| P8-ACCEPT-H5 | general-purpose | haiku |  | custom | 2026-12-25T05:13 | 2026-12-25T05:16 | COMPLETED |  |
| P8-ACCEPT-S | general-purpose | sonnet |  | custom | 2026-12-25T00:14 | 2026-12-25T00:29 | COMPLETED |  |
| P8-ACCEPT-S2 | general-purpose | sonnet |  | custom | 2026-12-25T00:39 | 2026-12-25T01:00 | COMPLETED |  |
| P8-ACCEPT-S3 | general-purpose | sonnet |  | custom | 2026-12-25T00:58 | 2026-12-25T04:04 | COMPLETED |  |
| P8-ACCEPT-S4 | general-purpose | sonnet |  | custom | 2026-12-25T05:01 | 2026-12-25T05:04 | COMPLETED |  |
| P8-ACCEPT-S5 | general-purpose | sonnet |  | custom | 2026-12-25T05:13 | 2026-12-25T05:16 | COMPLETED |  |
| P8-AI-A | knowledge-architect | sonnet | high | custom | 2026-12-24T18:52 | 2026-12-24T23:05 | COMPLETED | draft; ID, quotation, link and privacy checks pass; coordinator review follows |
| P8-AI-B | knowledge-architect | sonnet | high | custom | 2026-12-24T18:52 | 2026-12-24T23:05 | COMPLETED | draft; ID, quotation, link and privacy checks pass; coordinator review follows |
| P8-DRILL-1 | education-designer | sonnet | high | custom | 2026-12-24T23:12 | 2026-12-25T00:00 | COMPLETED | 24 charts, 21 setups; six stock-days also used in P8-DRILL-2, to be replaced |
| P8-DRILL-1R | education-designer | sonnet | high | custom | 2026-12-25T00:14 | 2026-12-25T00:29 | COMPLETED |  |
| P8-DRILL-2 | education-designer | sonnet | high | custom | 2026-12-24T23:12 | 2026-12-25T00:00 | COMPLETED | 12 pairs, 24 charts, all opened |
| P8-EDU-A | education-designer | sonnet | high | custom | 2026-12-24T18:52 | 2026-12-24T23:05 | COMPLETED | draft; ID, quotation, link and privacy checks pass; coordinator review follows |
| P8-EDU-B | education-designer | sonnet | high | custom | 2026-12-24T18:52 | 2026-12-24T23:05 | COMPLETED | draft; ID, quotation, link and privacy checks pass; coordinator review follows |
| P8-KEYS-1 | education-designer | sonnet |  | custom | 2026-12-25T00:39 | 2026-12-25T01:00 | COMPLETED |  |
| P8-KEYS-2 | education-designer | sonnet |  | custom | 2026-12-25T00:39 | 2026-12-25T01:00 | COMPLETED |  |
| P8-LIB-1 | visual-chart-analyst | sonnet | high | custom | 2026-12-24T18:52 | 2026-12-24T23:05 | COMPLETED | draft; ID, quotation, link and privacy checks pass; coordinator review follows |
| P8-LIB-2 | visual-chart-analyst | sonnet | high | custom | 2026-12-24T18:52 | 2026-12-24T23:05 | COMPLETED | draft; ID, quotation, link and privacy checks pass; coordinator review follows |
| P8-PACK | data-engineer | sonnet | medium | custom | 2026-12-24T23:12 | 2026-12-25T00:00 | COMPLETED | 49 of 49 charts reproduced pixel by pixel |
| P9-ACR-V | advanced-chart-reviewer | opus |  | custom | 2026-12-25T05:38 | 2026-12-25T06:51 | COMPLETED | 36 of 140 library entries checked on the pictures: 9 pass, 16 minor, 10 partial, 1 fail; 9 material; fixes applied |
| P9-ACR-V2 | advanced-chart-reviewer | opus |  | custom | 2026-12-25T06:58 | 2026-12-25T11:28 | COMPLETED | 35 of the other 104 library entries: 3 pass, 26 with a detail to fix, 6 partly wrong; 4 material; 109 edits, all checked |
| P9-ACR-V3 | advanced-chart-reviewer | opus |  | custom | 2026-12-25T06:58 | 2026-12-25T11:28 | COMPLETED | 35 entries: 1 pass, 30 with a detail to fix, 3 partly wrong, 1 on the wrong page; 2 material; 133 edits, all checked by  |
| P9-ACR-V4 | advanced-chart-reviewer | opus |  | custom | 2026-12-25T06:58 | 2026-12-25T11:28 | COMPLETED | 34 entries: 27 with a detail to fix, 5 partly wrong, 2 on the wrong page; 7 material; 141 edits, all checked by the coor |
| P9-AUD-D1 | independent-auditor | opus |  | custom | 2026-12-25T04:11 | 2026-12-25T04:23 | COMPLETED |  |
| P9-AUD-D2 | independent-auditor | opus |  | custom | 2026-12-25T04:11 | 2026-12-25T04:23 | COMPLETED |  |
| P9-AUD-E | independent-auditor | opus |  | custom | 2026-12-25T04:11 | 2026-12-25T04:23 | COMPLETED |  |
| P9-AUD-F | independent-auditor | opus |  | custom | 2026-12-25T04:11 | 2026-12-25T04:23 | COMPLETED |  |
| P9-IDS | data-engineer | sonnet | medium | custom | 2026-12-25T00:14 | 2026-12-25T00:29 | COMPLETED |  |
| P9-INC | data-engineer | sonnet | medium | custom | 2026-12-24T23:12 | 2026-12-25T00:00 | COMPLETED | tests on mutated copies passed; no script yet applies an ID remap |
| P9-LEAK-1 | journal-analyst | sonnet |  | custom | 2026-12-25T04:23 | 2026-12-25T04:34 | COMPLETED |  |
| P9-LEAK-2 | journal-analyst | sonnet |  | custom | 2026-12-25T04:23 | 2026-12-25T04:34 | COMPLETED |  |
| TB-R-2024-08-a | journal-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:31 | 2026-12-12T20:42 | COMPLETED | validate PASS (wave 2) |
| TB-R-2024-09-a | journal-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| TB-R-2024-10-a | journal-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| TB-R-2024-10-b | journal-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| TB-R-2024-10-b | journal-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| TB-R-2024-11-a | journal-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| TB-R-2024-11-a | journal-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| TB-R-2024-11-b | journal-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| TB-R-2024-11-b | journal-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| TB-R-2024-12-a | journal-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| TB-R-2024-12-a | journal-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| TB-R-2025-01-a | journal-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:16 | 2026-12-12T20:04 | COMPLETED | validate PASS; quote_fail 0 |
| TB-R-2025-01-b | journal-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:16 | 2026-12-12T20:04 | COMPLETED | validate PASS; quote_fail 0 |
| TB-R-2025-02-a | journal-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| TB-R-2025-02-a | journal-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| TB-R-2025-02-b | journal-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| TB-R-2025-02-b | journal-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| TB-R-2025-03-a | journal-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| TB-R-2025-03-a | journal-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| TB-R-2025-04-a | journal-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| TB-R-2025-04-a | journal-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | outputs complete; agent stopped by usage limit before its report; coordinator assembled report from output files; valida |
| TB-R-2025-05-a | journal-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS (wave 8) |
| TB-R-2025-05-b | journal-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS (wave 8) |
| TB-R-2025-06-a | journal-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS (wave 8) |
| TB-R-2025-07-a | journal-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS (wave 8) |
| TB-R-2025-07-b | journal-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS (wave 8) |
| TB-R-2025-08-a | journal-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS (wave 8) |
| TB-R-2025-09-a | journal-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS; agent's writes of analysis.md and report refused ('subagents must return findings as text'); coordinator  |
| TB-R-2025-09-b | journal-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS; agent's writes of analysis.md and report refused ('subagents must return findings as text'); coordinator  |
| TB-R-2025-10-a | journal-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS (wave 8) |
| TB-R-2025-10-b | journal-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS (wave 8) |
| TB-R-2025-10-c | journal-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS (wave 8) |
| TB-R-2025-11-a | journal-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS (wave 8) |
| TB-S-2024-07-a | trading-room-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:31 | 2026-12-12T20:42 | COMPLETED | validate PASS (wave 2) |
| TB-S-2024-09-a | trading-room-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:31 | 2026-12-12T20:42 | COMPLETED | validate PASS (wave 2) |
| TB-S-2024-10-a | trading-room-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:31 | 2026-12-12T20:42 | COMPLETED | validate PASS (wave 2) |
| TB-S-2024-12-a | trading-room-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| TB-S-2024-12-a | trading-room-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS; agent's Write tool refused .md files, coordinator copied its drafts (analysis.md, report) into place unch |
| TB-S-2025-01-a | trading-room-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:16 | 2026-12-12T20:04 | COMPLETED | validate PASS; quote_fail 0 |
| TB-S-2025-02-a | trading-room-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| TB-S-2025-03-a | trading-room-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| TB-S-2025-06-a | trading-room-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| TB-S-2025-07-a | trading-room-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| TB-S-2025-07-a | trading-room-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS; agent's Write tool refused .md files, coordinator copied its drafts (analysis.md, report) into place unch |
| TB-S-2025-08-a | trading-room-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| TB-S-2025-08-a | trading-room-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS; agent's Write tool refused .md files, coordinator copied its drafts (analysis.md, report) into place unch |
| TB-S-2025-09-a | trading-room-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS (wave 8) |
| TB-S-2025-10-a | trading-room-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS (wave 8) |
| TB-S-2025-11-a | trading-room-analyst | sonnet | high | custom | 2026-12-13T12:54 | 2026-12-13T13:09 | COMPLETED | validate PASS (wave 8) |
| TBH-R-2025-12-a | journal-analyst | sonnet | high | custom | 2026-12-24T09:20 | 2026-12-24T13:13 | COMPLETED | validate PASS (holdout text wave 1) |
| TBH-R-2025-12-b | journal-analyst | sonnet | high | custom | 2026-12-24T13:05 | 2026-12-24T13:13 | COMPLETED | validate PASS (holdout text wave 1) |
| TBH-R-2026-01-a | journal-analyst | sonnet | high | custom | 2026-12-24T13:05 | 2026-12-24T13:13 | COMPLETED | validate PASS (holdout text wave 1) |
| TBH-R-2026-02-a | journal-analyst | sonnet | high | custom | 2026-12-24T13:05 | 2026-12-24T13:13 | COMPLETED | validate PASS (holdout text wave 1) |
| TBH-R-2026-03-a | journal-analyst | sonnet | high | custom | 2026-12-24T13:05 | 2026-12-24T13:13 | COMPLETED | validate PASS (holdout text wave 1) |
| TBH-R-2026-04-a | journal-analyst | sonnet | high | custom | 2026-12-24T13:05 | 2026-12-24T13:13 | COMPLETED | validate PASS (holdout text wave 1) |
| TBH-S-2025-12-a | trading-room-analyst | sonnet | high | custom | 2026-12-24T13:13 | 2026-12-24T13:21 | COMPLETED | validate PASS (holdout text wave 2) |
| TBH-S-2026-01-a | trading-room-analyst | sonnet | high | custom | 2026-12-24T13:13 | 2026-12-24T13:21 | COMPLETED | validate PASS (holdout text wave 2) |
| TBH-S-2026-02-a | trading-room-analyst | sonnet | high | custom | 2026-12-24T13:13 | 2026-12-24T13:21 | COMPLETED | validate PASS (holdout text wave 2) |
| TBH-S-2026-03-a | trading-room-analyst | sonnet | high | custom | 2026-12-24T13:13 | 2026-12-24T13:21 | COMPLETED | validate PASS (holdout text wave 2) |
| TBH-S-2026-03-b | trading-room-analyst | sonnet | high | custom | 2026-12-24T13:13 | 2026-12-24T13:21 | COMPLETED | validate PASS (holdout text wave 2) |
| TBH-S-2026-04-a | trading-room-analyst | sonnet | high | custom | 2026-12-24T13:13 | 2026-12-24T13:21 | COMPLETED | validate PASS (holdout text wave 2) |
| TBH-S-2026-05-a | trading-room-analyst | sonnet | high | custom | 2026-12-24T13:13 | 2026-12-24T13:21 | COMPLETED | validate PASS (holdout text wave 2) |
| TBH-S-2026-06-a | trading-room-analyst | sonnet | high | custom | 2026-12-24T13:13 | 2026-12-24T13:21 | COMPLETED | validate PASS (holdout text wave 2) |
| VB-R-2024-08-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:07 | 2026-12-12T20:27 | COMPLETED | validate PASS (v3 prompt) |
| VB-R-2024-09-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:07 | 2026-12-12T20:27 | COMPLETED | validate PASS (v3 prompt) |
| VB-R-2024-09-b | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:07 | 2026-12-12T20:27 | COMPLETED | validate PASS (v3 prompt) |
| VB-R-2024-09-c | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:07 | 2026-12-12T20:27 | COMPLETED | validate PASS (v3 prompt) |
| VB-R-2024-10-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:07 | 2026-12-12T20:27 | COMPLETED | validate PASS (v3 prompt) |
| VB-R-2024-10-b | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:31 | 2026-12-12T20:42 | COMPLETED | validate PASS (wave 2) |
| VB-R-2024-10-c | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:31 | 2026-12-12T20:42 | COMPLETED | validate PASS (wave 2) |
| VB-R-2024-10-d | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:31 | 2026-12-12T20:42 | COMPLETED | validate PASS (wave 2) |
| VB-R-2024-10-e | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:31 | 2026-12-12T20:42 | COMPLETED | validate PASS (wave 2) |
| VB-R-2024-11-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:31 | 2026-12-12T20:42 | COMPLETED | validate PASS (wave 2) |
| VB-R-2024-11-b | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:31 | 2026-12-12T20:42 | COMPLETED | validate PASS (wave 2) |
| VB-R-2024-11-c | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| VB-R-2024-11-d | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:31 | 2026-12-12T20:42 | COMPLETED | validate PASS (wave 2) |
| VB-R-2024-12-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| VB-R-2024-12-b | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| VB-R-2024-12-c | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:31 | 2026-12-12T20:42 | COMPLETED | validate PASS (wave 2) |
| VB-R-2025-01-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T18:56 | 2026-12-12T19:08 | COMPLETED | 20/20 inspected; validate PASS |
| VB-R-2025-01-b | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T18:56 | 2026-12-12T19:08 | COMPLETED | 20/20 inspected; validate PASS |
| VB-R-2025-01-c | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:08 | 2026-12-12T19:15 | COMPLETED | validate PASS |
| VB-R-2025-01-d | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:08 | 2026-12-12T19:15 | COMPLETED | validate PASS |
| VB-R-2025-01-e | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:08 | 2026-12-12T19:15 | COMPLETED | validate PASS |
| VB-R-2025-01-f | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:08 | 2026-12-12T19:15 | COMPLETED | validate PASS |
| VB-R-2025-02-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| VB-R-2025-02-b | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| VB-R-2025-02-c | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| VB-R-2025-02-d | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| VB-R-2025-03-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| VB-R-2025-03-a | visual-chart-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| VB-R-2025-03-b | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| VB-R-2025-03-b | visual-chart-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| VB-R-2025-03-c | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| VB-R-2025-03-c | visual-chart-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| VB-R-2025-04-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| VB-R-2025-04-a | visual-chart-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| VB-R-2025-04-b | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| VB-R-2025-04-b | visual-chart-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| VB-R-2025-04-c | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| VB-R-2025-04-c | visual-chart-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| VB-R-2025-05-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| VB-R-2025-05-a | visual-chart-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| VB-R-2025-05-b | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| VB-R-2025-05-b | visual-chart-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| VB-R-2025-05-c | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| VB-R-2025-05-c | visual-chart-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| VB-R-2025-05-d | visual-chart-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| VB-R-2025-05-d | visual-chart-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| VB-R-2025-05-e | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| VB-R-2025-05-e | visual-chart-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| VB-R-2025-06-a | visual-chart-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| VB-R-2025-06-a | visual-chart-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| VB-R-2025-06-b | visual-chart-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| VB-R-2025-06-b | visual-chart-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| VB-R-2025-06-c | visual-chart-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| VB-R-2025-06-c | visual-chart-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| VB-R-2025-07-a | visual-chart-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| VB-R-2025-07-a | visual-chart-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| VB-R-2025-07-b | visual-chart-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| VB-R-2025-07-b | visual-chart-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| VB-R-2025-07-c | visual-chart-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| VB-R-2025-07-c | visual-chart-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| VB-R-2025-07-d | visual-chart-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| VB-R-2025-07-d | visual-chart-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| VB-R-2025-07-e | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:56 | 2026-12-12T21:55 | PENDING | interrupted: account usage limit at ~21:03Z; partial records kept (03-a 5, 03-b 5, 04-a 10) for resume |
| VB-R-2025-07-e | visual-chart-analyst | sonnet | high | custom | 2026-12-12T21:55 | 2026-12-12T22:08 | COMPLETED | validate PASS (wave 4 rerun, custom agents) |
| VB-R-2025-08-a | visual-chart-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| VB-R-2025-08-a | visual-chart-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| VB-R-2025-08-b | visual-chart-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| VB-R-2025-08-b | visual-chart-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| VB-R-2025-09-a | visual-chart-analyst | sonnet | high | custom | 2026-12-13T07:52 | 2026-12-13T08:04 | COMPLETED | validate PASS (wave 6) |
| VB-R-2025-09-b | visual-chart-analyst | sonnet | high | custom | 2026-12-13T07:52 | 2026-12-13T08:04 | COMPLETED | validate PASS (wave 6) |
| VB-R-2025-09-c | visual-chart-analyst | sonnet | high | custom | 2026-12-13T07:52 | 2026-12-13T08:04 | COMPLETED | validate PASS (wave 6) |
| VB-R-2025-09-d | visual-chart-analyst | sonnet | high | custom | 2026-12-13T07:52 | 2026-12-13T08:04 | COMPLETED | validate PASS (wave 6) |
| VB-R-2025-09-e | visual-chart-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| VB-R-2025-09-e | visual-chart-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| VB-R-2025-10-a | visual-chart-analyst | sonnet | high | custom | 2026-12-13T07:52 | 2026-12-13T08:04 | COMPLETED | validate PASS (wave 6) |
| VB-R-2025-10-b | visual-chart-analyst | sonnet | high | custom | 2026-12-13T07:52 | 2026-12-13T08:04 | COMPLETED | validate PASS (wave 6) |
| VB-R-2025-10-c | visual-chart-analyst | sonnet | high | custom | 2026-12-13T07:52 | 2026-12-13T08:04 | COMPLETED | validate PASS (wave 6) |
| VB-R-2025-10-d | visual-chart-analyst | sonnet | high | custom | 2026-12-13T07:52 | 2026-12-13T08:04 | COMPLETED | validate PASS (wave 6) |
| VB-R-2025-10-e | visual-chart-analyst | sonnet | high | custom | 2026-12-13T07:52 | 2026-12-13T08:04 | COMPLETED | validate PASS (wave 6) |
| VB-R-2025-10-f | visual-chart-analyst | sonnet | high | custom | 2026-12-13T07:52 | 2026-12-13T08:04 | COMPLETED | validate PASS (wave 6) |
| VB-R-2025-10-g | visual-chart-analyst | sonnet | high | custom | 2026-12-13T07:52 | 2026-12-13T08:04 | COMPLETED | validate PASS (wave 6) |
| VB-R-2025-10-h | visual-chart-analyst | sonnet | high | custom | 2026-12-13T07:52 | 2026-12-13T08:04 | COMPLETED | validate PASS (wave 6) |
| VB-R-2025-10-i | visual-chart-analyst | sonnet | high | custom | 2026-12-12T22:09 | 2026-12-13T02:51 | PENDING | interrupted: account usage limit at ~22:10Z within a minute of start; no outputs |
| VB-R-2025-10-i | visual-chart-analyst | sonnet | high | custom | 2026-12-13T02:51 | 2026-12-13T07:51 | COMPLETED | validate PASS (wave 5) |
| VB-R-2025-11-a | visual-chart-analyst | sonnet | high | custom | 2026-12-13T08:04 | 2026-12-13T12:54 | COMPLETED | validate PASS (wave 7) |
| VB-S-2024-12-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| VB-S-2025-01-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:08 | 2026-12-12T19:15 | COMPLETED | validate PASS |
| VB-S-2025-07-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| VB-S-2025-08-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:42 | 2026-12-12T20:56 | COMPLETED | validate PASS (wave 3) |
| VB-S-2025-09-a | visual-chart-analyst | sonnet | high | custom | 2026-12-13T08:04 | 2026-12-13T12:54 | COMPLETED | validate PASS (wave 7) |
| VB-S-2025-09-b | visual-chart-analyst | sonnet | high | custom | 2026-12-13T08:04 | 2026-12-13T12:54 | COMPLETED | validate PASS (wave 7) |
| VB-S-2025-09-c | visual-chart-analyst | sonnet | high | custom | 2026-12-13T08:04 | 2026-12-13T12:54 | COMPLETED | validate PASS (wave 7) |
| VB-S-2025-10-a | visual-chart-analyst | sonnet | high | custom | 2026-12-13T08:04 | 2026-12-13T12:54 | COMPLETED | validate PASS (wave 7) |
| VB-S-2025-10-b | visual-chart-analyst | sonnet | high | custom | 2026-12-13T08:04 | 2026-12-13T12:54 | COMPLETED | validate PASS (wave 7) |
| VB-S-2025-11-a | visual-chart-analyst | sonnet | high | custom | 2026-12-13T08:04 | 2026-12-13T12:54 | COMPLETED | validate PASS (wave 7) |
| VBH-R-2025-12-a | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:02 | 2026-12-24T09:08 | COMPLETED | validate PASS (holdout wave 1) |
| VBH-R-2025-12-b | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:02 | 2026-12-24T09:08 | COMPLETED | validate PASS (holdout wave 1) |
| VBH-R-2025-12-c | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:02 | 2026-12-24T09:08 | COMPLETED | validate PASS (holdout wave 1) |
| VBH-R-2025-12-d | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:02 | 2026-12-24T09:08 | COMPLETED | validate PASS (holdout wave 1) |
| VBH-R-2026-01-a | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:02 | 2026-12-24T09:14 | COMPLETED | validate PASS (holdout wave 2) |
| VBH-R-2026-01-b | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:02 | 2026-12-24T09:14 | COMPLETED | validate PASS (holdout wave 2) |
| VBH-R-2026-02-a | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:02 | 2026-12-24T09:14 | COMPLETED | validate PASS (holdout wave 2) |
| VBH-R-2026-03-a | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:14 | 2026-12-24T09:20 | COMPLETED | validate PASS (holdout wave 3) |
| VBH-R-2026-03-b | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:14 | 2026-12-24T09:20 | COMPLETED | validate PASS (holdout wave 3) |
| VBH-R-2026-03-c | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:14 | 2026-12-24T09:20 | COMPLETED | validate PASS (holdout wave 3) |
| VBH-R-2026-04-a | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:02 | 2026-12-24T09:14 | COMPLETED | validate PASS (holdout wave 2) |
| VBH-S-2025-12-a | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:14 | 2026-12-24T09:20 | COMPLETED | validate PASS (holdout wave 3) |
| VBH-S-2026-01-a | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:14 | 2026-12-24T09:20 | COMPLETED | validate PASS (holdout wave 3) |
| VBH-S-2026-02-a | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:14 | 2026-12-24T09:20 | COMPLETED | validate PASS (holdout wave 3) |
| VBH-S-2026-03-a | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:20 | 2026-12-24T13:04 | COMPLETED | validate PASS; agent stopped by usage limit after its outputs were complete |
| VBH-S-2026-03-b | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:20 | 2026-12-24T13:05 | COMPLETED | validate PASS; coordinator wrote the 03-b report and the single 03-c record after the usage limit |
| VBH-S-2026-03-c | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:20 | 2026-12-24T13:05 | COMPLETED | validate PASS; coordinator wrote the 03-b report and the single 03-c record after the usage limit |
| VBH-S-2026-05-a | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:20 | 2026-12-24T13:04 | COMPLETED | validate PASS; agent stopped by usage limit after its outputs were complete |
| VBH-S-2026-06-a | visual-chart-analyst | sonnet | high | custom | 2026-12-24T09:20 | 2026-12-24T13:04 | COMPLETED | validate PASS; agent stopped by usage limit after its outputs were complete |

## Status counts

- COMPLETED: 227
- VERIFIED: 2
