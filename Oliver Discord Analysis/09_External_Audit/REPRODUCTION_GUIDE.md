---
title: Reproduction guide
type: audit
status: final
version: 1.0
phase: 9
holdout_status: includes_holdout
source_revision: 42f680f4f13a4145918362d4f4d87f0d69590d54
tags: [oliver-research, audit]
---
# Reproduction guide

What can be rebuilt by script, what can only be read again, and how to do both. Works on Windows, macOS and Linux.

## 1. Requirements

- Git, and Python 3.11 or newer. The pipeline uses the standard library only.
- For the picture checks: Pillow, and numpy for the blind-test packet: `python -m pip install -r requirements.txt` in `07_Scripts/`. The packet was made with Pillow 13.0.0, numpy 2.5.3 and FreeType 2.14.3. With another Pillow `blind_packet.py --check` can report differences in drawn text; all other checks do not depend on it.
- Only to look at PDFs, the video and one HEIC photo again: `pdftoppm`, `pdftotext`, `ffmpeg` and `pillow-heif` (`render_media.py`). Without them a rebuild keeps the recorded page counts, playing times and picture sizes.
- Windows needs nothing extra. Git may write other line ends into the archive there; the scripts allow for that. `.gitattributes` keeps those of this folder.

Tested on Linux with Python 3.11, 3.12 and 3.13, and with the Windows builds of Python 3.13 and Git 2.56 running under Wine: same files after a rebuild, all 18 checks pass. Not run on a real Windows PC or on macOS.

Use `python3` where `python` is missing. Paths hold spaces, so keep the quotation marks.

## 2. Check the evidence

```bash
git diff --stat 474f553 HEAD -- "Oliver Discord Achive"      # must print nothing
git rev-parse "HEAD:Oliver Discord Achive"                    # 42f680f4f13a4145918362d4f4d87f0d69590d54
cd "Oliver Discord Analysis/07_Scripts"
python incremental_update.py --strict                         # exit code 0: every file and message as recorded
```

`474f553` is the last commit before the project began. `00_Control/SOURCE_MANIFEST.json` holds the SHA-256 of all 1,493 files.

## 3. Rebuild

```bash
python run_all.py build --from-source
git status --short                                            # must print nothing
```

This reads the archive again and rebuilds the message data, sessions and holdout list, merges the records of the agents, and builds the index, the generated pages, the chart library, the replays, the assistant data and the tables in this folder. It takes under a minute.

## 4. Run the checks

```bash
python run_all.py check            # all
python run_all.py check --quick    # without the four slow ones
```

| Check | What it proves |
|---|---|
| `validate.py --all-batches` | every record has the right form, every message and picture of a batch is covered, and quotes match the message |
| `check_methodology.py --all` | every ID in the documents exists; later evidence stands only in marked places |
| `check_quotes.py --strict` | words in double quotation marks occur in the archive |
| `fill_support_timing.py --check` | the timing line of each principle matches the evidence it cites |
| `doc_counts.py --check` | numbers quoted in the documents match the records |
| `check_links.py` | no broken link |
| `build_assistant.py`, `build_chart_library.py`, `build_replays.py`, `build_audit_pack.py`, `integrate_later_evidence.py`, `rule_check.py`, each with `--check` | the generated files equal a fresh build |
| `freeze_framework.py --verify` | the frozen framework in Git has the recorded hashes |
| `blind_score.py --check` | the blind-test scores follow from the stored answers and marks |
| `privacy_scan.py --strict` | no student name from the logs appears in the outputs |
| `incremental_update.py --strict` | the archive is as recorded |
| `drill_charts.py --check`, `blind_packet.py --check --cases` | the exercise charts can be cut again from the archive, pixel for pixel |

They prove form, not truth. That a record says what the message means has to be judged by reading.

## 5. Repeat the reading

The records were written by AI models. A second run will not give the same words. To test one batch:

1. Take a batch, for example `00_Control/batches/TB-R-2025-03-a.json` (text) or `VB-R-2025-03-a.json` (pictures).
2. Read the role in `.claude/agents/`, the prompt in `00_Control/prompts/` and `00_Control/RESEARCH_SCHEMA.md`.
3. Write your own records before you open ours in `08_Intermediate/`.
4. Compare: which ideas are missing on either side, and which readings differ?

`python show.py --batch TB-R-2025-03-a` prints all messages of a batch.

## 6. Repeat the blind test

The order can be checked in Git. Each step was committed before the next one started. A squash merge or a shallow clone does not hold these commits. `git fetch origin 5efd851835a9c6ae9895f9b23431411aed732ab0` brings the frozen one back.

| Step | Commit |
|---|---|
| Test rules and frozen framework | `5efd851`, recorded in `05e5b31` |
| Cases drawn by seed | `897304b` |
| Charts, instructions and answer key | `9272cc5` |
| Answers of the three readers | `99bfd02` |
| Marks and scores | `beec552` |

To let another model or person take the test, give them only the folder `06_Validation/Blind_Test/Packet/` and, if they may use the framework, a copy made with `python freeze_framework.py --export DIR`. The key is `Blind_Test/Answer_Key.json`. Seventeen cases have a doubtful point; see `Found_Later.json`.

## 7. Update with a new export

1. Commit the new export into `Oliver Discord Achive/`.
2. Run `python incremental_update.py`. It lists new, changed and missing sources, the records that depend on them, and the steps in order.
3. Follow the steps. Message IDs and pseudonyms stay as they are.
