"""Freeze the reconstructed framework before the holdout is opened, or verify an existing freeze.

  python freeze_framework.py                 # write 06_Validation/Framework_Freeze.json (refuses if files differ from HEAD)
  python freeze_framework.py --verify        # recompute every hash from the frozen Git commit
  python freeze_framework.py --export DIR    # copy the frozen files (read from Git, not the working tree) to DIR

The freeze names the Git commit that holds the framework and the SHA-256 of each file in it, so the frozen
version can be recovered and checked after the working documents have moved on. Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import OUTPUT_DIR, REPO_ROOT, VALIDATION, now_iso, write_json  # noqa: E402

OUT = VALIDATION / "Framework_Freeze.json"
SCOPE = ["02_Methodology", "03_Visual_Library", "00_Control/RESEARCH_SCHEMA.md"]


def git_bytes(*args: str) -> bytes:
    return subprocess.run(["git", *args], cwd=REPO_ROOT, capture_output=True, check=True).stdout


def tree(commit: str) -> list[str]:
    paths = [f"{OUTPUT_DIR.name}/{s}" for s in SCOPE]
    out = git_bytes("ls-tree", "-r", "-z", "--name-only", commit, "--", *paths)
    return sorted(p for p in out.decode("utf-8").split("\0") if p)


def digest(files: list[dict]) -> str:
    h = hashlib.sha256()
    for f in files:
        h.update(f"{f['sha256']}  {f['path']}\n".encode("utf-8"))
    return h.hexdigest()


def hash_files(commit: str) -> list[dict]:
    out = []
    for p in tree(commit):
        b = git_bytes("show", f"{commit}:{p}")
        out.append({"path": p, "sha256": hashlib.sha256(b).hexdigest(), "bytes": len(b)})
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--export")
    a = ap.parse_args()
    if a.verify or a.export:
        fz = json.loads(OUT.read_text(encoding="utf-8"))
        try:
            files = hash_files(fz["git_commit"])
        except subprocess.CalledProcessError:
            print(f"The frozen commit is not in this copy (shallow clone or squash merge). Get it with: git fetch origin {fz['git_commit']}")
            return 1
        ok = files == fz["files"] and digest(files) == fz["framework_sha256"]
        print(f"frozen commit {fz['git_commit'][:12]}: {len(files)} files, "
              f"{'all hashes match' if ok else 'MISMATCH'}")
        if a.export and ok:
            root = Path(a.export)
            for f in files:
                dst = root / Path(f["path"]).relative_to(OUTPUT_DIR.name)
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(git_bytes("show", f"{fz['git_commit']}:{f['path']}"))
            print(f"exported to {root}")
        return 0 if ok else 1
    if OUT.exists():
        print("refused: a freeze already exists; the frozen version is never replaced")
        return 1
    paths = [f"{OUTPUT_DIR.name}/{s}" for s in SCOPE]
    dirty = git_bytes("status", "--porcelain", "--", *paths).decode("utf-8").strip()
    if dirty:
        print("refused: framework files differ from HEAD; commit them first\n" + dirty)
        return 1
    commit = git_bytes("rev-parse", "HEAD").decode().strip()
    files = hash_files(commit)
    write_json(OUT, {"frozen_at": now_iso(), "git_commit": commit, "scope": SCOPE,
                     "framework_sha256": digest(files), "file_count": len(files),
                     "bytes": sum(f["bytes"] for f in files),
                     "how_to_check": "python3 07_Scripts/freeze_framework.py --verify", "files": files})
    print(f"froze {len(files)} files at {commit[:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
