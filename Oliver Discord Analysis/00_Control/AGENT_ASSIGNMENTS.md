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
| DE-01 | data-engineer | sonnet | medium | general-purpose+def | 2026-12-12T18:56 | 2026-12-12T19:08 | VERIFIED | HKT confirmed HIGH; derived files are copies of review log; overrides applied (19-Drc typo, preamble merge) |
| FI-01 | file-indexer | haiku | low | custom | 2026-12-12T18:52 | 2026-12-12T18:52 | PENDING | custom agent type not loadable in running session (created mid-session); relaunching as general-purpose+def per D-009 |
| FI-01 | file-indexer | haiku | low | general-purpose+def | 2026-12-12T18:52 | 2026-12-12T18:55 | VERIFIED | Counts match manifest; found HEIC mislabelled as .jpg (fixed in manifest + rendered); docx type label fixed |
| IA-PILOT | independent-auditor | opus | high | general-purpose+def | 2026-12-12T20:07 | 2026-12-12T20:27 | COMPLETED | PASS WITH FIXES: 56/68 checks passed; fixes folded into prompts v2 |
| TB-R-2025-01-a | journal-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:16 | 2026-12-12T20:04 | COMPLETED | validate PASS; quote_fail 0 |
| TB-R-2025-01-b | journal-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:16 | 2026-12-12T20:04 | COMPLETED | validate PASS; quote_fail 0 |
| TB-S-2025-01-a | trading-room-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:16 | 2026-12-12T20:04 | COMPLETED | validate PASS; quote_fail 0 |
| VB-R-2024-08-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:07 | 2026-12-12T20:27 | COMPLETED | validate PASS (v3 prompt) |
| VB-R-2024-09-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:07 | 2026-12-12T20:27 | COMPLETED | validate PASS (v3 prompt) |
| VB-R-2024-09-b | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:07 | 2026-12-12T20:27 | COMPLETED | validate PASS (v3 prompt) |
| VB-R-2024-09-c | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:07 | 2026-12-12T20:27 | COMPLETED | validate PASS (v3 prompt) |
| VB-R-2024-10-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T20:07 | 2026-12-12T20:27 | COMPLETED | validate PASS (v3 prompt) |
| VB-R-2025-01-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T18:56 | 2026-12-12T19:08 | COMPLETED | 20/20 inspected; validate PASS |
| VB-R-2025-01-b | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T18:56 | 2026-12-12T19:08 | COMPLETED | 20/20 inspected; validate PASS |
| VB-R-2025-01-c | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:08 | 2026-12-12T19:15 | COMPLETED | validate PASS |
| VB-R-2025-01-d | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:08 | 2026-12-12T19:15 | COMPLETED | validate PASS |
| VB-R-2025-01-e | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:08 | 2026-12-12T19:15 | COMPLETED | validate PASS |
| VB-R-2025-01-f | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:08 | 2026-12-12T19:15 | COMPLETED | validate PASS |
| VB-S-2025-01-a | visual-chart-analyst | sonnet | high | general-purpose+def | 2026-12-12T19:08 | 2026-12-12T19:15 | COMPLETED | validate PASS |

## Status counts

- COMPLETED: 18
- PENDING: 132
- VERIFIED: 2
