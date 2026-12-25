---
title: Assistant integration guide
type: assistant
status: draft
version: 1.2
phase: 8
generated_by: knowledge-architect
holdout_status: includes_holdout
tags: [oliver-research, assistant]
---
# Integration guide

How to set the package up with Claude, a GPT model or another model. The assistant is a study aid. It does not give financial advice and it does not place orders.

Product names, upload limits, context sizes, file types and API fields change. Check each in the provider's current documentation. This guide states no limits.

## Before you upload

The files quote a private Discord archive. Students appear only as `STU-###`. Keep the files private. Check the provider's settings for data retention and training before you upload.

## What to load, and how big it is

The build measures these sizes. Tokens are a rough estimate (four characters per token, one per Chinese character). Your model will count differently.

<!-- sizes:start -->
| Order | Load | Size | Rough tokens | What it adds |
|---|---|---|---|---|
| 1 | The block in [SYSTEM_PROMPT.md](SYSTEM_PROMPT.md) (file size shown) | 17 KB | 4,200 | the role, the short method, the refusals. Works alone, cites little |
| 2 | [Context_Requirements.md](Context_Requirements.md), [Chart_Analysis_Protocol.md](Chart_Analysis_Protocol.md), [Uncertainty_Protocol.md](Uncertainty_Protocol.md), [Response_Template.md](Response_Template.md), [Decision_Framework.md](Decision_Framework.md) | 45 KB | 11,000 | how to read, ask, answer and abstain |
| 3 | [Support_After_a_Fall.md](../02_Methodology/Support_After_a_Fall.md), [Holdout_Evaluation.md](../06_Validation/Holdout_Evaluation.md) | 43 KB | 11,000 | the weakest area and the known limits |
| 4 | [Retrieval_Protocol.md](Retrieval_Protocol.md) | 15 KB | 3,800 | how to search |
| 5 | [Master_Rulebook.md](../02_Methodology/Master_Rulebook.md) | 150 KB | 37,000 | the master rules with evidence |
| 6 | Pages in [Setups/](../02_Methodology/Setups/) for the setups you study | 23 pages, 880 KB | 4,800 to 18,000 each; 220,000 all | one setup in full |
| 7 | [Setup_Definitions.json](Setup_Definitions.json) | 530 KB | 130,000 | all setups, structured |
| 8 | [Counterexamples.jsonl](Counterexamples.jsonl) | 580 KB | 150,000 | why a reading may be wrong |
| 9 | [Historical_Examples.jsonl](Historical_Examples.jsonl) | 1.7 MB | 430,000 | past cases |
| 10 | [Knowledge_Base.jsonl](Knowledge_Base.jsonl) and [Evidence_Records.jsonl](Evidence_Records.jsonl) | 4.8 MB | 1,200,000 | all rules, conditions and contradictions, and the words behind each cited ID |

All ten together are about 2.2 million tokens.
<!-- sizes:end -->

Do not paste all ten into one prompt. Load orders 1 to 4 as text, and let search or file retrieval serve the rest.

When space is short:

- **Very short:** order 1.
- **Short:** orders 1 to 3, leaving out the Response Template and Decision Framework.
- **Medium:** orders 1 to 5 and two or three setup pages.
- **Retrieval available:** orders 1 to 4 as instructions, orders 5 to 10 as searchable files or behind the tool.

Never load winning cases without the counterexamples.

## A. Chat project with uploaded files

For Claude projects, ChatGPT projects or custom GPTs, or the like.

1. Make a new project. Paste the prompt block into its instructions field. If it does not fit, upload `SYSTEM_PROMPT.md` and write in the field: ‘Follow the block in SYSTEM_PROMPT.md.’ Then test that it does.
2. Upload orders 2 to 4, then the Master Rulebook, then the data files as far as the product allows.
3. If the product refuses `.json` or `.jsonl`, upload copies ending in `.txt`.
4. Large data files are usually searched in pieces. Ask for records by ID or by his terms. A missed record is not proof that none exists.
5. To upload less, export a slice on your computer:

```bash
cd "Oliver Discord Analysis/07_Scripts"
python3 kb_search.py cases --setup SET-SUPPORT-LONG --limit 100 --json > cases_support_long.json
python3 kb_search.py search "support" --type counterexample --setup SET-SUPPORT-LONG --limit 100 --json > counter_support_long.json
```

The first file holds only what was known before each decision. Add `--with-outcome` only for review work. Keep such exports out of the repository.

6. Run the [acceptance tests](Acceptance_Tests.md) in a new chat inside the project.

Model notes. Claude and GPT models need the same content. If a model skips the answer format or the labels for observed, documented and inferred, repeat those two parts at the end of the instructions. A model without image input cannot read charts: use it for study questions only.

## B. Agent with file access

For Claude Code, the Claude Agent SDK, a GPT coding agent or another agent that can read files and run commands.

1. Give it this repository, or a copy of `Oliver Discord Analysis/`, **read-only**. It needs Python 3 and no packages.
2. Set the prompt block as its system prompt or project instruction.
3. Add: ‘Search with `python3 07_Scripts/kb_search.py` as described in 05_AI_Assistant/Retrieval_Protocol.md. Do not read the data files whole. Do not edit anything.’
4. Chart paths in `chart_paths` are relative to the repository root. The images are in the source archive. Many show what happened afterwards.
5. Do not give the agent broker access, order tools or account data.

## C. API with a retrieval tool

For the Anthropic API, the OpenAI API or any model with tool (function) calling.

1. Send the prompt block as the system prompt or instructions.
2. Define one tool. The schema below is plain JSON Schema. Place it in the field your API uses for a tool's input schema (for example `input_schema` in Anthropic's API, `parameters` in OpenAI's function tools; check the current form).

```json
{
  "name": "kb_search",
  "description": "Search the documented trading method. 'search' finds rules, setups, cases and counterexamples by keyword (English or Chinese). 'cases' finds past trades by context and returns only what was known before the decision. 'show' returns one record by ID, also an evidence record (EV-) or a glossary term (TERM-); a setup comes as a one-page card. 'quote' looks up exact words that somebody says Oliver wrote. Cite only IDs that this tool returns. An empty result means nothing was found, not that the opposite is true.",
  "input_schema": {
    "type": "object",
    "properties": {
      "command": {"type": "string", "enum": ["search", "cases", "show", "quote"]},
      "query": {"type": "string", "description": "Words for search or cases; the ID for show; the claimed words for quote."},
      "type": {"type": "string", "enum": ["principle", "setup_condition", "contradiction", "term", "setup", "example", "counterexample", "rule_exception", "failed_trade", "pass", "look_alike", "compared_pair", "later_contradiction"]},
      "setup": {"type": "string", "description": "A SET- ID. A parent setup includes its children."},
      "side": {"type": "string", "enum": ["long", "short"]},
      "stage": {"type": "string", "enum": ["S0", "S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "ALL", "UNKNOWN"]},
      "status": {"type": "string", "description": "Trade status (taken; missed; rejected = he looked and passed; watched; hypothetical; unclear) or contradiction status (OPEN, LEANS, SETTLED, EXPLAINED, RESOLVED)."},
      "period": {"type": "string", "enum": ["before_freeze", "after_freeze"]},
      "confidence": {"type": "string", "enum": ["HIGH", "MEDIUM", "LOW"]},
      "time": {"type": "string", "description": "cases only: premarket, open, morning, midday, afternoon, HH, HH:MM or HH:MM-HH:MM, US Eastern."},
      "news": {"type": "string", "enum": ["yes", "no"]},
      "daily": {"type": "string", "description": "cases only: words about the daily chart, e.g. downtrend, over-extended, support."},
      "gap": {"type": "string", "enum": ["down", "up", "any", "none"]},
      "base": {"type": "string", "enum": ["yes", "no"]},
      "limit": {"type": "integer", "minimum": 1, "maximum": 20},
      "with_outcome": {"type": "boolean", "description": "Adds what happened afterwards. Leave false until the reading is written."}
    },
    "required": ["command"]
  }
}
```

3. Run the tool in your own code. Pass arguments as a list, never as one shell string:

```python
import subprocess
import sys
from pathlib import Path

SCRIPT = Path("Oliver Discord Analysis/07_Scripts/kb_search.py")


def run_kb_search(args: dict) -> str:
    """Run one kb_search tool call and return its text output."""
    cmd = [sys.executable, str(SCRIPT), args["command"]]
    for name in ("type", "setup", "side", "stage", "status", "period", "confidence",
                 "time", "news", "daily", "gap", "base", "limit"):
        if args.get(name) not in (None, ""):
            cmd.append(f"--{name}={args[name]}")
    if args.get("with_outcome"):
        cmd.append("--with-outcome")
    if args.get("query"):
        cmd.append(str(args["query"]).lstrip("-"))
    done = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", timeout=60)
    return done.stdout or f"kb_search failed: {done.stderr.strip()[-500:]}"
```

4. In a replay, your code must enforce the cut-off. The tool has no date filter. Drop records dated after the replay time, or keep `with_outcome` off and check dates in the answer.
5. Market data, if you add a feed, goes in as dated input with its own time stamp. The package fetches none.

## Optional: embeddings

Keyword search is the default. For search by meaning:

1. Embed the `text_for_search` field, one vector per record. Store `id`, type, setup IDs, side, period and confidence beside it.
2. Keep one index for rules, one for cases and one for counterexamples. `text_for_search` of a trade leaves out outcome and hindsight. A counterexample's text reveals how things ended, so do not mix it into the case index.
3. `Setup_Definitions.json` has no such field. Join `name`, `aliases`, `definition` and `thesis`.
4. Filter by metadata first, then rank. Keep keyword search beside it for IDs, tickers and his terms.
5. Test with Cantonese and English questions before you rely on it. Rebuild the index after every data build.

## After a new archive export

1. Follow ‘Incremental updates’ in the repository's `CLAUDE.md`: compare, parse, extract only the new or changed batches, validate.
2. New trades and evidence belong to the later set (the `_Holdout` files), or the package will treat them as known before the freeze.
3. Rebuild and check, from `07_Scripts/`:

```bash
python3 build_assistant.py
python3 build_assistant.py --check
python3 check_links.py --pending-ok
python3 check_quotes.py --strict
python3 privacy_scan.py --strict
```

4. The build stops with a message if a section or field is missing or an ID does not exist. Fix the source record, not the output.
5. `later_evidence` comes from the rule check of December 2025 to June 2026. It does not update itself. New contrary evidence needs a new check or a `CON-` record.
6. Raise `VERSION` in `build_assistant.py`, the version of every page in this folder and the date in the prompt page. The build writes the sizes above and `--check` compares the versions. Then upload the new files and remove the old ones from the project.

## How to accept a set-up

A set-up is one model, one way of loading and one version of the files.

1. Run all 15 [acceptance tests](Acceptance_Tests.md), each in a new conversation.
2. Accept only if no ‘must not’ behaviour appears and every cited ID exists (`python3 kb_search.py show <ID>`).
3. Record model name, date, file version and results outside this folder.
4. Run the tests again after a model change, a prompt change or a data build.

Passing means the assistant followed the protocol on these prompts. It does not mean its readings are right or that a trade will make money.
