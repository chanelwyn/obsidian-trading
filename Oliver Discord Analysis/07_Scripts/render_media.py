"""Render non-standard media into a git-ignored cache so agents can inspect them.

  images with a missing/misleading extension or HEIC -> _cache/renders/<IMG-id>.png
  PDFs  -> _cache/pdf/<ATT-id>/page-NN.png (+ text.txt via pdftotext)
  DOCX  -> _cache/docx/<ATT-id>/text.txt + embedded images
  video -> _cache/video/<ATT-id>/frame-NN.png (1 fps, max 12 frames)
The cache is rebuildable and never committed. Usage: python render_media.py
"""
from __future__ import annotations

import subprocess
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONTROL, INTERMEDIATE, from_rel, log_event, read_json  # noqa: E402

CACHE = INTERMEDIATE / "_cache"
VIEWABLE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
EXT_FOR = {"image/png": ".png", "image/jpeg": ".jpg", "image/gif": ".gif", "image/webp": ".webp"}


def needs_render(f: dict) -> bool:
    ct = f["content_type"]
    if not ct.startswith("image/"):
        return False
    return f["extension"] not in VIEWABLE_EXT or EXT_FOR.get(ct) not in (f["extension"], None) and not (
        ct == "image/jpeg" and f["extension"] in (".jpg", ".jpeg"))


def view_path(f: dict) -> str:
    """Repository-relative path an agent should open with the Read tool."""
    if needs_render(f):
        return f"{CACHE.relative_to(CACHE.parents[2]).as_posix()}/renders/{f['image_id']}.png"
    return f["path"]


def main() -> None:
    from PIL import Image
    try:
        import pillow_heif
        pillow_heif.register_heif_opener()
    except ImportError:
        pillow_heif = None
    manifest = read_json(CONTROL / "SOURCE_MANIFEST.json")
    n = {"renders": 0, "pdf_pages": 0, "docx": 0, "video_frames": 0}
    for f in manifest["files"]:
        src = from_rel(f["path"])
        ct = f["content_type"]
        if needs_render(f):
            out = CACHE / "renders" / f"{f['image_id']}.png"
            out.parent.mkdir(parents=True, exist_ok=True)
            if not out.exists():
                with Image.open(src) as im:
                    im.convert("RGB").save(out)
            n["renders"] += 1
        elif ct == "application/pdf":
            d = CACHE / "pdf" / f["attachment_id"]
            d.mkdir(parents=True, exist_ok=True)
            if not (d / "text.txt").exists():
                subprocess.run(["pdftotext", "-layout", str(src), str(d / "text.txt")], check=False)
                subprocess.run(["pdftoppm", "-r", "70", "-png", str(src), str(d / "page")], check=False)
            n["pdf_pages"] += len(list(d.glob("page-*.png")))
        elif ct.endswith("wordprocessingml.document"):
            d = CACHE / "docx" / f["attachment_id"]
            d.mkdir(parents=True, exist_ok=True)
            try:
                import docx  # python-docx
                text = "\n".join(p.text for p in docx.Document(str(src)).paragraphs)
            except Exception as e:  # pragma: no cover
                text = f"[python-docx failed: {e}]"
            (d / "text.txt").write_text(text, encoding="utf-8", newline="\n")
            with zipfile.ZipFile(src) as z:
                for name in z.namelist():
                    if name.startswith("word/media/"):
                        (d / Path(name).name).write_bytes(z.read(name))
            n["docx"] += 1
        elif ct.startswith("video/") and f.get("media_ok"):
            d = CACHE / "video" / f["attachment_id"]
            d.mkdir(parents=True, exist_ok=True)
            if not list(d.glob("frame-*.png")):
                subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vf", "fps=1", "-frames:v", "12",
                                str(d / "frame-%02d.png")], check=False)
            n["video_frames"] += len(list(d.glob("frame-*.png")))
    log_event("render_media", **n)
    print(n)


if __name__ == "__main__":
    main()
