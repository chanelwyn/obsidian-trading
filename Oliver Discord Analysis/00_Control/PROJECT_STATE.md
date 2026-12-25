---
title: Project State
type: control
status: active
updated: 2026-12-25T06:58Z
---
# Project State

Where the project stands and how to go on. The brief's requirements are in [BRIEF_REQUIREMENTS.md](BRIEF_REQUIREMENTS.md), choices in [DECISIONS.md](DECISIONS.md), changes to the method in [CHANGELOG.md](../CHANGELOG.md).

## Status

**Version 1.0 is complete.** All nine phases of the brief are done ([final report](../FINAL_REPORT.md)). The pull request waits for Chan; nothing is merged without their go-ahead.

| Phase | Result | Record |
|---|---|---|
| 1 to 3. Discovery, set-up, pilot | inventory, message data, 14 agent roles, pilot month January 2025 | `SOURCE_MANIFEST.json`, `RESEARCH_SCHEMA.md` |
| 4. Reading | 91 picture batches, 52 text batches and 5 document batches, all valid | [COVERAGE_REPORT.md](COVERAGE_REPORT.md) |
| 5. Method | 16 documents, 22 setups, 28 comparative pairs | `../02_Methodology/` |
| 6. Audit, freeze, blind test | 245 claims audited; frozen at `5efd851`; 34 blind cases; rules checked against the later posts | [Evidence_Audit.md](../06_Validation/Evidence_Audit.md), [Holdout_Evaluation.md](../06_Validation/Holdout_Evaluation.md) |
| 7. Integration | 35 new principles, one new setup, contradictions reviewed, older rulebook and vault notes compared | [Contradiction_Report.md](../06_Validation/Contradiction_Report.md), [Existing_Rulebook_Comparison.md](../06_Validation/Existing_Rulebook_Comparison.md) |
| 8. Production | learning system, chart library, assistant package 1.2 | `../03_Visual_Library/`, `../04_Manual_Mastery/`, `../05_AI_Assistant/` |
| 9. Finish | final audit of 225 claims, all 140 library entries checked on their pictures, every ‘gap’ checked, handoff pack, quality report | [Quality_Report.md](../06_Validation/Quality_Report.md), [AUDIT_HANDOFF.md](../09_External_Audit/AUDIT_HANDOFF.md) |

## Waiting for Chan

- Review and merge of the [pull request](https://github.com/chanelwyn/obsidian-trading/pull/1).
- The voice message of 91 seconds, if they want to listen to it (OQ-002).
- Suggested corrections to their own vault notes, listed in [Existing_Rulebook_Comparison.md](../06_Validation/Existing_Rulebook_Comparison.md). The notes were not touched.

## How to go on

**Any session.** Work on a branch, never on `main`. Read this page, then `DECISIONS.md` and `RESEARCH_SCHEMA.md`.

**After a change to a document or a record.**

```bash
cd "Oliver Discord Analysis/07_Scripts"
python3 run_all.py build
python3 run_all.py check
```

**After a new Discord export.** Commit it into `Oliver Discord Achive/`, run `python3 incremental_update.py`, follow its steps, and add an entry to `CHANGELOG.md`. Before the new posts are read, test the untested parts on them: the support guide (KR-1300 to KR-1311), the later principles (KR-1320 to KR-1342) and the trapped gap.

**After an interruption.** `python3 task.py summary` shows the tasks. A task IN_PROGRESS without complete outputs was interrupted: set it back to PENDING and run it again. A batch counts as done only when `validate.py --batch <id>` passes.

## Things that went wrong once

- Never run a command with the working directory inside `Oliver Discord Achive/`. A package download once wrote files there (`ERROR_LOG.jsonl`).
- Usage limits stop agents in the middle of their work. Outputs are written step by step, so a second start goes on where the first one stopped (D-015).
- Agents of some types cannot write `.md` files; the coordinator then stored their text unchanged (D-013).
