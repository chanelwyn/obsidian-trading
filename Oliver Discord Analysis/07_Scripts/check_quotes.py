"""Check that text in double quotation marks is really Oliver's (or a student's) wording.

House rule for the research documents:
  "double marks"  = wording that occurs in the archive (messages, text on images, slides).
  ‘single marks’  = a translation from Cantonese, a condensed or paraphrased statement, or a label.

Every double-quoted string of --min characters or more is compared with the training messages, the text the
chart records read off images, and the text extracted from slides. Case, spacing, punctuation and Markdown
marks are ignored. "..." and [insertions] split a quotation into fragments; every fragment must occur in one
run of neighbouring messages by the same author, one image or one document.

  python check_quotes.py [paths...]          # list double-quoted strings that are not in the archive
  python check_quotes.py --fix [paths...]    # change their marks to ‘single’ (no words change)
  python check_quotes.py --strict            # exit code 1 if any remain

Default paths: 02_Methodology, 03_Visual_Library, 04_Manual_Mastery, 05_AI_Assistant, 06_Validation, README.md.
The check shows that the words exist in the archive, not that the cited message is the right one.
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, OUTPUT_DIR, read_jsonl  # noqa: E402

DIRS = ["02_Methodology", "03_Visual_Library", "04_Manual_Mastery", "05_AI_Assistant", "06_Validation", "09_External_Audit"]
# an opening mark is not preceded by a word character and is followed by text; a closing mark is the reverse
QUOTE_RE = re.compile(r'(?<![\w"])"(?=[^\s"])([^"\n]*?[^\s"])"(?![\w"])|“([^”\n]{2,600}?)”')
SPLIT_RE = re.compile(r"\.\.\.+|…|\[[^\]]*\]|\s/\s")
CODE_RE = re.compile(r"`[^`\n]*`|\]\([^)\n]*\)")


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s).lower().replace("’", "'")
    return re.sub(r"[^\w%+$<>=]+", "", s)


@lru_cache(None)
def corpus() -> tuple[list[str], str]:
    """(units to match all fragments in, one big text for a fast first test)."""
    units: list[str] = []
    run: list[str] = []
    prev = None
    for m in read_jsonl(DATA / "Messages.jsonl"):
        if m["et_date"] >= "2025-12-01" and not (DATA / "Evidence_Holdout.jsonl").exists():
            continue
        key = (m["conversation_id"], m["author"])
        if key != prev and run:
            units.append("".join(run))
            run = []
        run.append(norm(m["text"]))
        prev = key
    units.append("".join(run))
    for name in ("Chart_Records.jsonl", "Chart_Records_Holdout.jsonl"):
        if (DATA / name).exists():
            for r in read_jsonl(DATA / name):
                units.append(norm(json.dumps([r.get("visible"), r.get("non_chart_note")], ensure_ascii=False)))
    for p in sorted((OUTPUT_DIR / "08_Intermediate" / "Monthly_Analysis").glob("DB-*/*.jsonl")):
        units.append(norm(p.read_text(encoding="utf-8")))
    return units, "\n".join(units)


def known(q: str, units: list[str], big: str) -> bool:
    frags = [f for f in (norm(x) for x in SPLIT_RE.split(q)) if len(f) >= 3]
    if not all(f in big for f in frags):
        return False
    return len(frags) < 2 or any(all(f in u for f in frags) for u in units)


def review(text: str, units: list[str], big: str, minimum: int = 8) -> tuple[str, list[tuple[int, str]], int]:
    """(text with corrected marks, [(line, quotation that is not in the archive)], number of quotations found)."""
    lines, rows, found, fence = text.split("\n"), [], 0, False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fence = not fence
        if fence or line.lstrip().startswith("```") or (i < 30 and re.match(r"^\w+: ", line)):
            continue
        hidden = [m.span() for m in CODE_RE.finditer(line)]

        def one(m):
            nonlocal found
            q = m.group(1) or m.group(2)
            if any(s <= m.start() < e for s, e in hidden) or len(norm(q)) < minimum:
                return m.group(0)
            if known(q, units, big):
                found += 1
                return m.group(0)
            rows.append((i + 1, q))
            return f"‘{q}’"

        lines[i] = QUOTE_RE.sub(one, line)
    return "\n".join(lines), rows, found


def honest_marks(text: str) -> str:
    """For the scripts that generate documents: the same text, with double marks only around archive wording."""
    return review(text, *corpus())[0]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--min", type=int, default=8)
    ap.add_argument("--fix", action="store_true")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--out", help="write the unmatched quotations as JSON Lines")
    a = ap.parse_args()
    if a.paths:
        paths = [q for p in map(Path, a.paths) for q in (sorted(p.rglob("*.md")) if p.is_dir() else [p])]
    else:
        paths = [q for d in DIRS for q in sorted((OUTPUT_DIR / d).rglob("*.md"))] + sorted(OUTPUT_DIR.glob("*.md"))
    units, big = corpus()
    n_ok = 0
    rows = []
    for p in paths:
        text = p.read_text(encoding="utf-8")
        new, missing, found = review(text, units, big, a.min)
        n_ok += found
        rows += [{"doc": p.name, "line": n, "quote": q} for n, q in missing]
        if a.fix and new != text:
            p.write_text(new, encoding="utf-8", newline="\n")
    if a.out:
        Path(a.out).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8", newline="\n")
    elif not a.fix:
        for r in rows:
            print(f"{r['doc']}:{r['line']}: \"{r['quote'][:160]}\"")
    print(f"documents: {len(paths)} | quotations found in the archive: {n_ok} | not found: {len(rows)}"
          + (" (marks changed)" if a.fix else ""))
    return 1 if a.strict and rows and not a.fix else 0


if __name__ == "__main__":
    sys.exit(main())
