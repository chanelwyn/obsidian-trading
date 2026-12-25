"""Inventory every file under SOURCE and write 00_Control/SOURCE_MANIFEST.json
plus 00_Control/SOURCE_REVISION.json.

Deterministic: same source tree -> same manifest (apart from generated_at), also with the line ends Git for
Windows writes. Picture sizes, PDF pages and playing times need Pillow, pillow-heif, pdfinfo and ffprobe; where
one is missing, the values recorded for the same contents are kept.
Usage: python build_manifest.py
"""
from __future__ import annotations

import codecs
import os
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    CONTROL, EXCLUDE_DIRS, EXCLUDE_FILES, SOURCE_DIR, SOURCE_DIRNAME,
    attachment_id, git, image_id, keep_stamps, log_event, now_iso, read_json, rel, sha1_text, sha256_bytes, stored_bytes, write_json,
)

try:
    from PIL import Image  # optional
except Exception:  # pragma: no cover
    Image = None

MANIFEST = CONTROL / "SOURCE_MANIFEST.json"
MEASURED = ("width", "height", "pdf_pages", "media_ok", "duration_s", "streams")  # needs a tool that may be missing


def sniff(path: Path) -> str:
    with open(path, "rb") as f:
        head = f.read(64)
    if head.startswith(b"version https://git-lfs"):
        return "git-lfs-pointer"
    if head.startswith(b"\x89PNG"):
        return "image/png"
    if head[:3] == b"\xff\xd8\xff":
        return "image/jpeg"
    if head[:4] == b"GIF8":
        return "image/gif"
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        return "image/webp"
    if head.startswith(b"%PDF"):
        return "application/pdf"
    if head.startswith(b"PK\x03\x04"):
        import zipfile
        try:
            with zipfile.ZipFile(path) as z:
                if any(n.startswith("word/") for n in z.namelist()):
                    return "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        except zipfile.BadZipFile:
            pass
        return "application/zip"
    if head.startswith(b"OggS"):
        return "audio/ogg"
    if head[4:8] == b"ftyp":
        brand = head[8:12]
        if brand in (b"heic", b"heix", b"hevc", b"heim", b"heis", b"mif1", b"msf1", b"avif"):
            return "image/avif" if brand == b"avif" else "image/heic"
        return "video/quicktime" if b"qt" in brand else "video/mp4"
    try:
        codecs.getincrementaldecoder("utf-8")().decode(head)  # the 64 bytes may end inside a character
        return "text/plain"
    except UnicodeDecodeError:
        return "application/octet-stream"


EXT_EXPECT = {
    ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".pdf": "application/pdf",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document", ".ogg": "audio/ogg", ".mov": "video/quicktime",
    ".txt": "text/plain", ".md": "text/plain", ".json": "text/plain", ".py": "text/plain",
    ".html": "text/plain", ".lti": "text/plain",
}


def classify(relpath: str, mime: str) -> tuple[str, str, str | None]:
    """Return (role, lineage, channel)."""
    name = relpath.split("/")[-1]
    inner = relpath[len(SOURCE_DIRNAME) + 1:]
    if inner.startswith("Oliver MTJ - Trading - my-students.txt_Files/"):
        return "attachment", "primary:discord_attachment", "S"
    if inner.startswith("Oliver MTJ - Trading - oliver-review.txt_Files/"):
        return "attachment", "primary:discord_attachment", "R"
    if name == "My_Students_CLEAN.txt":
        return "discord_log", "primary:discord_export_cleaned", "S"
    if name == "Oliver_Review_CLEAN.txt":
        return "discord_log", "primary:discord_export_cleaned", "R"
    if inner.startswith("Oliver_Monthly_MD/"):
        return "derived_summary", "derived:Oliver_Review_CLEAN.txt via run_montly_parser.py", "R"
    if name == "oliver_monthly_kb.json":
        return "derived_kb", "derived:Oliver_Review_CLEAN.txt via run_montly_parser.py", "R"
    if name == "Master_Trading_System_Rulebook.md":
        return "existing_rulebook", "secondary:unknown-provenance summary (not independent evidence)", None
    if name.endswith(".py"):
        return "processing_script", "tooling", None
    return "other", "unknown", None


def pdf_pages(path: Path) -> int | None:
    try:
        out = subprocess.run(["pdfinfo", str(path)], capture_output=True, encoding="utf-8", errors="replace",
                             timeout=30).stdout
        m = re.search(r"^Pages:\s+(\d+)", out, re.M)
        return int(m.group(1)) if m else None
    except Exception:
        return None


def media_probe(path: Path) -> dict:
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type",
                            "-of", "json", str(path)], capture_output=True, encoding="utf-8", errors="replace", timeout=60)
        if r.returncode != 0 or not r.stdout.strip():
            return {"media_ok": False, "error": (r.stderr.strip().splitlines() or ["ffprobe failed"])[-1][:200]}
        import json as _json
        d = _json.loads(r.stdout)
        return {"media_ok": True, "duration_s": round(float(d.get("format", {}).get("duration", 0) or 0), 2),
                "streams": sorted({s.get("codec_type") for s in d.get("streams", [])})}
    except Exception as e:  # ffprobe missing
        return {"media_ok": None, "error": str(e)[:200]}


def main() -> None:
    if not SOURCE_DIR.is_dir():
        sys.exit(f"SOURCE not found: {SOURCE_DIR}")
    tracked = {}
    ls = git("ls-files", "-s", "-z", "--", SOURCE_DIRNAME)
    for entry in ls.split("\0"):
        if not entry:
            continue
        meta, path = entry.split("\t", 1)
        tracked[path] = meta.split()[1]
    recorded = {r["sha256"]: r for r in read_json(MANIFEST)["files"]} if MANIFEST.exists() else {}

    files = []
    for dirpath, dirnames, filenames in os.walk(SOURCE_DIR, followlinks=False):
        dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDE_DIRS)
        for fn in sorted(filenames):
            if fn in EXCLUDE_FILES:
                continue
            p = Path(dirpath) / fn
            rp = rel(p)
            mime = sniff(p)
            data = stored_bytes(p, mime)
            ext = p.suffix.lower()
            role, lineage, channel = classify(rp, mime)
            rec = {
                "source_id": "SRC-" + sha1_text(rp)[:10],
                "path": rp,
                "name": fn,
                "extension": ext or None,
                "size_bytes": len(data),
                "sha256": sha256_bytes(data),
                "content_type": mime,
                "extension_matches_content": (EXT_EXPECT.get(ext) == mime) if ext in EXT_EXPECT else None,
                "role": role,
                "lineage": lineage,
                "channel": channel,
                "git_tracked": rp in tracked,
                "git_blob": tracked.get(rp),
                "lfs_pointer": mime == "git-lfs-pointer",
                "readable": bool(data) and mime != "git-lfs-pointer",
            }
            if role == "attachment":
                rec["attachment_id"] = attachment_id(fn)
            if mime.startswith("image/"):
                rec["image_id"] = image_id(rec["sha256"])
                if Image is not None:
                    try:
                        if mime == "image/heic":
                            try:
                                import pillow_heif  # optional HEIC support
                                pillow_heif.register_heif_opener()
                            except ImportError:
                                rec["readable"] = False
                                rec["error"] = "HEIC image; install pillow-heif to decode"
                                raise RuntimeError("no heic decoder")
                        with Image.open(p) as im:
                            rec["width"], rec["height"] = im.size
                    except Exception as e:  # corrupted image or missing decoder
                        rec["readable"] = False
                        rec.setdefault("error", f"PIL: {e}")
            if mime == "application/pdf":
                rec["pdf_pages"] = pdf_pages(p)
            if mime.startswith(("audio/", "video/")):
                rec.update(media_probe(p))
                if rec.get("media_ok") is False:
                    rec["readable"] = False
            before = recorded.get(rec["sha256"], {})
            if any(rec.get(k) is None and before.get(k) is not None for k in MEASURED):  # a tool is missing here
                rec.update({k: before[k] for k in MEASURED if k in before}, readable=before["readable"])
                rec.pop("error", None)
            files.append(rec)

    by_hash = defaultdict(list)
    for r in files:
        by_hash[r["sha256"]].append(r["path"])
    for r in files:
        group = by_hash[r["sha256"]]
        r["duplicate_of"] = group[0] if len(group) > 1 and group[0] != r["path"] else None
        r["duplicate_group_size"] = len(group)

    def count(pred):
        return sum(1 for r in files if pred(r))

    images = [r for r in files if r["content_type"].startswith("image/")]
    counts = {
        "total_files": len(files),
        "unique_contents": len(by_hash),
        "duplicate_files": count(lambda r: r["duplicate_of"] is not None),
        "duplicate_groups": sum(1 for v in by_hash.values() if len(v) > 1),
        "images_total": len(images),
        "images_unique": len({r["sha256"] for r in images}),
        "images_by_extension_png_jpg_jpeg": count(lambda r: r["extension"] in (".png", ".jpg", ".jpeg")),
        "images_with_misleading_or_missing_extension": count(
            lambda r: r["content_type"].startswith("image/") and r["extension"] not in (".png", ".jpg", ".jpeg")),
        "pdfs": count(lambda r: r["content_type"] == "application/pdf"),
        "attachments": count(lambda r: r["role"] == "attachment"),
        "discord_logs": count(lambda r: r["role"] == "discord_log"),
        "monthly_markdown": count(lambda r: r["role"] == "derived_summary"),
        "lfs_pointers": count(lambda r: r["lfs_pointer"]),
        "unreadable": count(lambda r: not r["readable"]),
        "untracked_in_git": count(lambda r: not r["git_tracked"]),
        "by_role": {k: count(lambda r, k=k: r["role"] == k) for k in sorted({r["role"] for r in files})},
        "by_content_type": {k: count(lambda r, k=k: r["content_type"] == k)
                            for k in sorted({r["content_type"] for r in files})},
    }
    head = git("rev-parse", "HEAD")
    manifest = {
        "generated_at": now_iso(),
        "generator": "07_Scripts/build_manifest.py",
        "source_dir": SOURCE_DIRNAME,
        "git_head": head,
        "source_tree": git("rev-parse", f"HEAD:{SOURCE_DIRNAME}"),
        "counts": counts,
        "files": files,
    }
    write_json(MANIFEST, keep_stamps(MANIFEST, manifest, "generated_at", "git_head"))

    revision_path = CONTROL / "SOURCE_REVISION.json"
    status = git("status", "--porcelain", "--", SOURCE_DIRNAME)
    revision = {
        "recorded_at": now_iso(),
        "repository": "chanelwyn/obsidian-trading",
        "branch": git("rev-parse", "--abbrev-ref", "HEAD"),
        "initial_commit": head,
        "source_dir": SOURCE_DIRNAME,
        "source_tree_hash": manifest["source_tree"],
        "source_dir_clean": status == "",
        "source_file_count": len(files),
        "manifest_content_hash": sha1_text("".join(f"{r['path']}\t{r['sha256']}\n" for r in files)),
    }
    if revision_path.exists():
        import json
        prev = json.loads(revision_path.read_text(encoding="utf-8"))
        prev.setdefault("history", [])
        if prev.get("manifest_content_hash") != revision["manifest_content_hash"]:
            prev["history"].append({k: prev[k] for k in ("recorded_at", "initial_commit", "source_tree_hash",
                                                           "manifest_content_hash") if k in prev})
            prev.update({k: v for k, v in revision.items() if k != "initial_commit"})
            prev["current_commit"] = head
        revision = prev
    write_json(revision_path, revision)
    log_event("build_manifest", files=len(files), unique=len(by_hash), head=head)
    print({k: v for k, v in counts.items() if not isinstance(v, dict)})


if __name__ == "__main__":
    main()
