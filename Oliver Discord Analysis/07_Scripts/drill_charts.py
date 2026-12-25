#!/usr/bin/env python3
"""Cut the drill charts of the learning system from the source images.

  python drill_charts.py                 # render every chart named in 08_Intermediate/Drills/*.jsonl
  python drill_charts.py --only D03 P02a # render some of them
  python drill_charts.py --task P8-DRILL-1
  python drill_charts.py --check         # exit code 1 if a file is missing, differs from a fresh cut, or is not used

A drill chart is a cut-out: it ends at the bar on which the question is asked, and labels that would give the
answer away are covered. The source images stay untouched. Each spec line holds one chart (`id`, `img_id`, `crop`,
`masks`) or a pair (`a` and `b`, each with these fields). `crop` and `masks` are [left, top, right, bottom] as
fractions of the source image (0 to 1). Needs Pillow.
"""
from __future__ import annotations

import argparse
import sys

from PIL import Image, ImageDraw

from common import DATA, INTERMEDIATE, OUTPUT_DIR, from_rel, read_jsonl
from render_media import CACHE

SPECS = INTERMEDIATE / "Drills"
OUT = OUTPUT_DIR / "04_Manual_Mastery" / "Replay_Exercises" / "charts"
MAX_WIDTH = 1500


def chart_paths():
    paths = {}
    for name in ("Chart_Records.jsonl", "Chart_Records_Holdout.jsonl"):
        for r in read_jsonl(DATA / name):
            paths[r["img_id"]] = from_rel(r["path"])
    return paths


def charts(task=None):
    for spec in sorted(SPECS.glob("P8-DRILL-*.jsonl")):  # the answer keys lie in the same folder
        if task and spec.stem != task:
            continue
        for row in read_jsonl(spec):
            for part in ([row] if "img_id" in row else [row["a"], row["b"]]):
                yield part


def border_colour(im, box):
    """The most common colour on the frame around a mask, so that the patch blends in."""
    x0, y0, x1, y1 = box
    ring = []
    for x in range(max(0, x0 - 2), min(im.width, x1 + 2), 3):
        ring += [im.getpixel((x, y)) for y in (max(0, y0 - 2), min(im.height - 1, y1 + 1))]
    for y in range(max(0, y0 - 2), min(im.height, y1 + 2), 3):
        ring += [im.getpixel((x, y)) for x in (max(0, x0 - 2), min(im.width - 1, x1 + 1))]
    return max(set(ring), key=ring.count)


def cut(part, paths):
    src = paths[part["img_id"]]
    rendered = CACHE / "renders" / f"{part['img_id']}.png"
    with Image.open(rendered if rendered.exists() else src) as im:
        im = im.convert("RGB")
    w, h = im.size
    draw = ImageDraw.Draw(im)
    for m in part.get("masks") or []:
        box = (round(m[0] * w), round(m[1] * h), round(m[2] * w), round(m[3] * h))
        draw.rectangle(box, fill=tuple(part["fill"]) if part.get("fill") else border_colour(im, box))
    c = part["crop"]
    im = im.crop((round(c[0] * w), round(c[1] * h), round(c[2] * w), round(c[3] * h)))
    if im.width > MAX_WIDTH:
        im = im.resize((MAX_WIDTH, round(im.height * MAX_WIDTH / im.width)), Image.LANCZOS)
    return im.quantize(128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--task")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    paths, bad, n, seen = chart_paths(), [], 0, set()
    OUT.mkdir(parents=True, exist_ok=True)
    for part in charts(a.task):
        name = f"{part['id']}.png"
        if name in seen:
            bad.append(f"{name}: used twice")
        seen.add(name)
        if a.only and part["id"] not in a.only:
            continue
        im = cut(part, paths)
        if a.check:
            if not (OUT / name).exists():
                bad.append(f"{name}: missing")
            else:
                with Image.open(OUT / name) as old:
                    if old.size != im.size or old.convert("RGB").tobytes() != im.convert("RGB").tobytes():
                        bad.append(f"{name}: differs from a fresh cut")
        else:
            im.save(OUT / name, optimize=True)
        n += 1
    if a.check and not a.only and not a.task:
        bad += [f"{p.name}: no spec uses it" for p in sorted(OUT.glob("*.png")) if p.name not in seen]
    print(f"{n} charts {'checked' if a.check else 'cut'}; {len(bad)} problems")
    for b in bad:
        print("  " + b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
