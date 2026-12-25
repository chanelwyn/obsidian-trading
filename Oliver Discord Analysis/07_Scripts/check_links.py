#!/usr/bin/env python3
"""Check relative Markdown links in the research output and CLAUDE.md.

Usage: python3 check_links.py [--pending-ok] [paths...]
Default scope: every .md file under "Oliver Discord Analysis/" plus CLAUDE.md, except git-ignored working files
(caches, synthesis digests), agent drafts in folders named "drafts" and text parts in folders named "fragments",
whose links count from the document that they are built into.
A link is broken when its target file does not exist (case-sensitive, as on Linux and GitHub) or its
#anchor matches no heading in the target. With --pending-ok, links to files that are planned but not yet
written (listed in PENDING below) are reported as pending instead of broken. Exit code 1 on broken links.
"""
import argparse
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

from common import OUTPUT_DIR

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

REPO = OUTPUT_DIR.parent
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|!\[[^\]]*\]\(([^)\s]+)\)")
SKIP = {"_cache", "drafts", "fragments"}
PENDING_DIRS = ("03_Visual_Library", "04_Manual_Mastery", "05_AI_Assistant", "06_Validation", "09_External_Audit")
PENDING_FILES = {"Master_Rulebook.md", "Entry_Logic.md", "Exit_Logic.md", "Trade_Management.md",
                 "Discretionary_Reasoning.md", "Decision_Hierarchy.md", "Strategy_Evolution.md",
                 "Exceptions_and_Contradictions.md", "Trading_Glossary.md", "README.md", "EXECUTIVE_SUMMARY.md",
                 "CHANGELOG.md", "Later_Evidence.md", "SET-TRAPPED-GAP.md"}


def slug(h):
    h = unicodedata.normalize("NFKC", h).strip().lower()
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")


def anchors(path, cache={}):
    if path not in cache:
        text = path.read_text(encoding="utf-8", errors="replace")
        cache[path] = {slug(m.group(1)) for m in re.finditer(r"^#{1,6}\s+(.+?)\s*#*$", text, re.M)}
    return cache[path]


def exists_case_sensitive(p):
    try:
        rel = p.resolve().relative_to(REPO.resolve())
    except ValueError:
        return p.exists()
    cur = REPO
    for part in rel.parts:
        if not cur.is_dir() or part not in {c.name for c in cur.iterdir()}:
            return False
        cur = cur / part
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--pending-ok", action="store_true")
    a = ap.parse_args()
    if a.paths:
        files = [Path(p).resolve() for p in a.paths]
    else:
        cand = [f for f in sorted(OUTPUT_DIR.rglob("*.md")) if not SKIP & set(f.parts)]
        ignored = set(subprocess.run(["git", "-C", str(REPO), "check-ignore", "--stdin"], input="\n".join(
            str(f.relative_to(REPO)) for f in cand), capture_output=True, text=True).stdout.splitlines())
        files = [f for f in cand if str(f.relative_to(REPO)) not in ignored] + [REPO / "CLAUDE.md"]
    broken, pending, checked = [], [], 0
    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace")
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        text = re.sub(r"`[^`\n]*`", "", text)
        for m in LINK.finditer(text):
            target = m.group(1) or m.group(2)
            if re.match(r"^[a-z]+:", target) or target.startswith("#") and not target[1:]:
                continue
            checked += 1
            path_part, _, frag = target.partition("#")
            dest = f if not path_part else (f.parent / unquote(path_part))
            if path_part and not exists_case_sensitive(dest):
                rel = dest.resolve().relative_to(REPO.resolve()) if dest.resolve().is_relative_to(REPO.resolve()) else dest
                if a.pending_ok and (any(d in str(rel) for d in PENDING_DIRS) or dest.name in PENDING_FILES):
                    pending.append((f, target))
                else:
                    broken.append((f, target, "missing file"))
                continue
            if frag and dest.suffix == ".md" and slug(unquote(frag)) not in anchors(dest):
                broken.append((f, target, "missing anchor"))
    for f, t, why in broken:
        print(f"BROKEN  {f.relative_to(REPO)} -> {t} ({why})")
    for f, t in pending:
        print(f"pending {f.relative_to(REPO)} -> {t}")
    print(f"{checked} links checked in {len(files)} files: {len(broken)} broken, {len(pending)} pending")
    sys.exit(1 if broken else 0)


if __name__ == "__main__":
    main()
