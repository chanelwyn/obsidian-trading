#!/usr/bin/env python3
"""Rebuild every generated file, or run every check, with one command. Works on Windows, macOS and Linux.

  python run_all.py build                # from the agents' tracked outputs to the documents, library and assistant data
  python run_all.py build --from-source  # also reads the archive again: manifest, messages, sessions, holdout list
  python run_all.py check                # all checks, several at a time; exit code 1 if one fails
  python run_all.py check --quick        # leaves out the four checks that open many images or the whole archive

A build after an unchanged checkout must leave `git status` clean. The chart checks need Pillow (drill_charts.py)
and numpy (blind_packet.py); everything else runs on the standard library (Python 3.11 or newer).
Full output of each step: 08_Intermediate/_cache/run_all/ (not tracked).
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOGS = HERE.parent / "08_Intermediate" / "_cache" / "run_all"

SOURCE = ["build_manifest.py", "parse_messages.py", "build_sessions.py", "holdout.py"]
BUILD = ["merge_extraction.py --include-holdout", "build_index.py --include-holdout", "build_digests.py", "build_taxonomy.py",
         "fill_support_timing.py", "rule_check.py", "integrate_later_evidence.py", "build_encyclopedia_index.py", "build_comparative_cases.py",
         "extract_principles.py", "build_replays.py", "build_assistant.py", "build_chart_library.py",
         "build_assistant.py",  # once more: the size table covers pages that the steps before may have changed
         "doc_counts.py", "validate.py --coverage", "build_audit_pack.py"]
CHECKS = ["validate.py --all-batches", "check_methodology.py --all", "check_quotes.py --strict", "fill_support_timing.py --check",
          "doc_counts.py --check", "check_links.py", "build_assistant.py --check", "build_chart_library.py --check",
          "build_replays.py --check", "integrate_later_evidence.py --check", "rule_check.py --check",
          "freeze_framework.py --verify", "blind_score.py --check", "build_audit_pack.py --check"]
SLOW = ["privacy_scan.py --strict", "incremental_update.py --strict", "drill_charts.py --check", "blind_packet.py --check --cases"]


def run(command: str) -> tuple[str, int, float, str]:
    """Run one script. Returns the command, its exit code, the seconds it took and its output."""
    start = time.monotonic()
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1", OLIVER_NO_LOG="1")
    done = subprocess.run([sys.executable, *command.split()], cwd=HERE, env=env, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")
    text = done.stdout + done.stderr
    LOGS.mkdir(parents=True, exist_ok=True)
    name = command.replace(".py", "").replace(" --", "_").replace("-", "_").replace(" ", "_")
    (LOGS / f"{name}.log").write_text(text, encoding="utf-8", newline="\n")
    return command, done.returncode, time.monotonic() - start, text


def report(result: tuple[str, int, float, str]) -> bool:
    command, code, seconds, text = result
    lines = [line for line in text.splitlines() if line.strip()]
    print(f"{'ok  ' if code == 0 else 'FAIL'} {command:45} {seconds:5.0f} s  {lines[-1][:110] if lines else ''}", flush=True)
    if code:
        print("\n".join("     " + line[:200] for line in lines[-12:]), flush=True)
    return code == 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=("build", "check"))
    ap.add_argument("--from-source", action="store_true", help="build: start with the archive itself")
    ap.add_argument("--quick", action="store_true", help="check: leave out the slow ones")
    ap.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 1), help="check: how many at a time")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if a.what == "build":
        for command in (SOURCE if a.from_source else []) + BUILD:
            if not report(run(command)):
                print("stopped at the first failure")
                return 1
        print("built. `git status` shows what changed.")
        return 0
    with ThreadPoolExecutor(max_workers=max(a.jobs, 1)) as pool:
        good = [report(r) for r in pool.map(run, ([] if a.quick else SLOW[::-1]) + CHECKS)]
    print(f"{sum(good)} of {len(good)} checks passed")
    return 0 if all(good) else 1


if __name__ == "__main__":
    sys.exit(main())
