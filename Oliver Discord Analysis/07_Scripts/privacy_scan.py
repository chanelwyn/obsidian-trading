"""Check that no student handle from the source logs appears in the research outputs.

Handles are read from the source logs at run time, are never written to disk, and are never printed:
hits are reported as pseudonym (STU-###), file and line number only. Matching ignores case and needs a
word boundary on both sides, so a handle inside a longer word is not reported. Handles of four letters
or fewer, and handles listed as ordinary words by --common, are reported separately as "possible".

  python privacy_scan.py            # scan every tracked or new (not git-ignored) text file in the output folder
  python privacy_scan.py --strict   # exit code 1 when a definite hit is found

Standard library only.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import parse_messages as pm  # noqa: E402
from common import CHANNELS, CONTROL, DATA, OUTPUT_DIR, REPO_ROOT, read_json, read_jsonl  # noqa: E402

TEXT_SUFFIXES = {".md", ".json", ".jsonl", ".csv", ".txt", ".py", ".yaml", ".yml"}


def handles() -> dict[str, str]:
    """Raw handle -> pseudonym as used in Messages.jsonl (memory only)."""
    manifest = {f["path"]: f for f in read_json(CONTROL / "SOURCE_MANIFEST.json")["files"]}
    records = [r for code in ("S", "R") for r in pm.parse_channel(code, CHANNELS[code], manifest)]
    known = pm.learn_pseudonyms(*pm.match_messages(read_jsonl(DATA / "Messages.jsonl"), records))
    return {r["author"]: known.get(r["author"], "STU-new") for r in records if r["author_role"] == "student"}


def candidate_files() -> list[Path]:
    r = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--",
                        OUTPUT_DIR.name, ".claude", "CLAUDE.md"], cwd=REPO_ROOT, capture_output=True, check=True)
    files = [REPO_ROOT / p for p in r.stdout.decode("utf-8").split("\0") if p]
    return [f for f in files if f.suffix.lower() in TEXT_SUFFIXES and f.exists()]


def variants(handle: str) -> set[str]:
    """The handle itself, and the handle without leading or trailing punctuation, digits kept."""
    v = {handle, handle.strip("._-")}
    return {x for x in v if len(x) >= 3}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--common", default="", help="comma-separated pseudonyms whose handle is an ordinary word")
    a = ap.parse_args()
    common = {x.strip() for x in a.common.split(",") if x.strip()}
    pats = []
    for h, pseudo in handles().items():
        forms = variants(h)
        if not forms:
            continue
        alt = "|".join(re.escape(x) for x in sorted(forms, key=len, reverse=True))
        weak = len(h) <= 4 or pseudo in common
        pats.append((pseudo, weak, re.compile(rf"(?<![A-Za-z0-9_])(?:{alt})(?![A-Za-z0-9_])", re.I),
                     [x.casefold() for x in forms]))
    # the repository's own owner/name slug is an address, not a mention of a room member
    remote = subprocess.run(["git", "remote", "get-url", "origin"], cwd=REPO_ROOT, capture_output=True,
                            text=True).stdout.strip()
    slug = "/".join(re.sub(r"\.git$", "", remote).replace(":", "/").split("/")[-2:])
    definite, possible = [], []
    files = candidate_files()
    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace")
        folded = text.casefold()
        here = [p[:3] for p in pats if any(x in folded for x in p[3])]  # quick look before the line search
        for n, line in enumerate(text.splitlines() if here else [], 1):
            if slug.count("/") == 1:
                line = line.replace(slug, "")
            for pseudo, weak, rx in here:
                k = len(rx.findall(line))
                if k:
                    (possible if weak else definite).append((pseudo, f.relative_to(REPO_ROOT).as_posix(), n, k))
    for title, rows in (("DEFINITE", definite), ("POSSIBLE (short or common word)", possible)):
        print(f"{title}: {len(rows)} lines")
        for pseudo, path, n, k in rows[:200]:
            print(f"  {pseudo}  {path}:{n}  x{k}")
    print(f"handles checked: {len(pats)} | files scanned: {len(files)}")
    return 1 if a.strict and definite else 0


if __name__ == "__main__":
    sys.exit(main())
