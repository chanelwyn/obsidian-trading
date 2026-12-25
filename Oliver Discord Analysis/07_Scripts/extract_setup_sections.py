#!/usr/bin/env python3
"""Extract numbered sections from every setup entry into one compact file for downstream synthesis tasks.

Usage: python3 extract_setup_sections.py --sections 9,10,11,12 --out "../08_Intermediate/Synthesis/setup_sections_entry.md"
Output is a working file (git-ignored digests folder); cite evidence IDs from it, not the file itself.
"""
import argparse
import re

from common import METHOD


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sections", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    want = {int(x) for x in a.sections.split(",")}
    parts = []
    for f in sorted((METHOD / "Setups").glob("SET-*.md")):
        body = f.read_text(encoding="utf-8")
        got = [(int(m.group(1)), m.group(0).strip()) for m in
               re.finditer(r"^## (\d{1,2})\. [^\n]*\n.*?(?=^## |\Z)", body, re.M | re.S) if int(m.group(1)) in want]
        if got:
            parts.append(f"# {f.stem}\n\n" + "\n\n".join(t for _, t in sorted(got)))
    with open(a.out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n\n".join(parts) + "\n")
    print(a.out, sum(len(p) for p in parts), "chars from", len(parts), "entries")


if __name__ == "__main__":
    main()
