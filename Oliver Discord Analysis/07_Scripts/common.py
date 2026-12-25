"""Shared paths, hashing, time-zone and JSONL helpers for the Oliver archive pipeline.

All paths written to outputs are repository-relative POSIX paths so the
research stays portable across Windows, macOS and Linux checkouts.
Standard library only (Pillow is optional and only used for image sizes).
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

SCRIPTS_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = SCRIPTS_DIR.parent
REPO_ROOT = OUTPUT_DIR.parent
OUTPUT_DIRNAME = OUTPUT_DIR.name  # "Oliver Discord Analysis"

# The archive folder is spelt "Achive" in the repository. Override with
# OLIVER_SOURCE_DIR (repo-relative) if it is ever renamed.
SOURCE_DIRNAME = os.environ.get("OLIVER_SOURCE_DIR", "Oliver Discord Achive")
SOURCE_DIR = REPO_ROOT / SOURCE_DIRNAME

CONTROL = OUTPUT_DIR / "00_Control"
DATA = OUTPUT_DIR / "01_Data"
METHOD = OUTPUT_DIR / "02_Methodology"
VISUAL = OUTPUT_DIR / "03_Visual_Library"
MASTERY = OUTPUT_DIR / "04_Manual_Mastery"
ASSISTANT = OUTPUT_DIR / "05_AI_Assistant"
VALIDATION = OUTPUT_DIR / "06_Validation"
INTERMEDIATE = OUTPUT_DIR / "08_Intermediate"
BATCH_DIR = CONTROL / "batches"

STUDENTS_LOG = SOURCE_DIR / "My_Students_CLEAN.txt"
REVIEW_LOG = SOURCE_DIR / "Oliver_Review_CLEAN.txt"
CHANNELS = {"S": STUDENTS_LOG, "R": REVIEW_LOG}
CHANNEL_NAMES = {"S": "my-students", "R": "oliver-review"}

OLIVER_HANDLE = "oliverhk"

RELEASE = "1.0"  # version in the front matter of the generated pages (the assistant package has its own)

HKT = ZoneInfo("Asia/Hong_Kong")  # Discord export time zone (see DECISIONS.md D-003)
ET = ZoneInfo("America/New_York")  # US market time, DST-aware
UTC = timezone.utc

EXCLUDE_DIRS = {".git", "__pycache__", "node_modules", ".trash", ".obsidian", OUTPUT_DIRNAME}
EXCLUDE_FILES = {".DS_Store", "Thumbs.db", "desktop.ini"}

ATT_ID_RE = re.compile(r"-([0-9a-f]{16})(\.[^./]+)?$")


def rel(path: os.PathLike | str) -> str:
    """Repository-relative POSIX path."""
    return Path(path).resolve().relative_to(REPO_ROOT).as_posix()


def from_rel(relpath: str) -> Path:
    return REPO_ROOT / Path(*relpath.split("/"))


def sha256_file(path: os.PathLike | str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha1_text(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


def attachment_id(filename: str) -> str | None:
    m = ATT_ID_RE.search(filename)
    return f"ATT-{m.group(1)}" if m else None


def image_id(sha256: str) -> str:
    return f"IMG-{sha256[:12]}"


def now_iso() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


def read_json(path: Path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def keep_stamps(path: Path, obj: dict, *stamps: str) -> dict:
    """Return obj with the time stamps of the existing file if nothing else differs, so a rebuild changes no tracked file."""
    if not path.exists():
        return obj
    old, new = read_json(path), json.loads(json.dumps(obj))
    if {k: v for k, v in old.items() if k not in stamps} != {k: v for k, v in new.items() if k not in stamps}:
        return obj
    return {**obj, **{k: old[k] for k in stamps if k in old}}


def write_jsonl(path: Path, records) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            n += 1
    return n


def read_jsonl(path: Path):
    out = []
    with open(path, encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise ValueError(f"{path}:{i}: {e}") from e
    return out


def append_jsonl(path: Path, record: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def git(*args: str) -> str:
    try:
        return subprocess.run(
            ["git", *args], cwd=REPO_ROOT, capture_output=True, text=True, check=True
        ).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""


def log_event(event: str, **fields) -> None:
    """Append one line to 00_Control/PROCESSING_LOG.jsonl (not when OLIVER_NO_LOG is set, as run_all.py does)."""
    if os.environ.get("OLIVER_NO_LOG"):
        return
    append_jsonl(CONTROL / "PROCESSING_LOG.jsonl", {"ts": now_iso(), "event": event, **fields})


def log_error(kind: str, **fields) -> None:
    append_jsonl(CONTROL / "ERROR_LOG.jsonl", {"ts": now_iso(), "kind": kind, **fields})


def et_phase(dt_et: datetime) -> str:
    """US equity session phase for an ET datetime (ignores exchange holidays)."""
    if dt_et.weekday() >= 5:
        return "WEEKEND"
    minutes = dt_et.hour * 60 + dt_et.minute
    if 4 * 60 <= minutes < 9 * 60 + 30:
        return "PRE"
    if 9 * 60 + 30 <= minutes < 16 * 60:
        return "RTH"
    if 16 * 60 <= minutes < 20 * 60:
        return "AH"
    return "CLOSED"


CJK_RE = re.compile(r"[㐀-鿿豈-﫿]")
LATIN_RE = re.compile(r"[A-Za-z]")


def language_tag(text: str) -> str:
    cjk = len(CJK_RE.findall(text))
    lat = len(LATIN_RE.findall(text))
    if cjk == 0 and lat == 0:
        return "none"
    if cjk == 0:
        return "en"
    if lat == 0 or cjk / max(1, cjk + lat / 4) > 0.8:
        return "zh-yue"
    return "mixed"
