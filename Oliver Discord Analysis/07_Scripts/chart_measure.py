"""Supplementary chart measurement (OCR + pixels). Never a substitute for looking at the image.

  python chart_measure.py axis  <image> [--strip 0.14]          # OCR right price axis -> ticks + fitted scale
  python chart_measure.py price <image> --y 312 --y 400          # pixel rows -> prices (uses the fitted axis)
  python chart_measure.py hlines <image> [--color red] [--min-len 0.25]   # long horizontal drawn lines -> y, price
  python chart_measure.py ocr   <image> [--box x0,y0,x1,y1]      # OCR text in a region (status lines, labels)
Needs Pillow; OCR needs the tesseract binary + pytesseract (optional: commands degrade with a message).
Outputs are approximate; report them as read_method "axis_measured" with the fit residual.
"""
from __future__ import annotations

import argparse
import math
import re
import sys

import os

from PIL import Image, ImageOps

os.environ.setdefault("OMP_THREAD_LIMIT", "1")  # tesseract: avoid CPU contention between parallel agents

try:
    import pytesseract
except ImportError:  # pragma: no cover
    pytesseract = None

NUM_RE = re.compile(r"^\$?-?\d{1,6}(?:[.,]\d{1,4})?[KMB]?$")


def load(path):
    try:
        import pillow_heif
        pillow_heif.register_heif_opener()
    except ImportError:
        pass
    return Image.open(path).convert("RGB")


def axis_ticks(img, strip=0.14, keep_bottom=False):
    if pytesseract is None:
        sys.exit("pytesseract/tesseract not installed")
    w, h = img.size
    x0 = int(w * (1 - strip))
    crop = img.crop((x0, 0, w, h))
    gray = ImageOps.grayscale(crop)
    if sum(gray.histogram()[i] * i for i in range(256)) / (gray.size[0] * gray.size[1]) < 110:
        gray = ImageOps.invert(gray)
    scale = 3 if h < 700 else 2  # large DAS screenshots OCR well at x2 and much faster
    big = gray.resize((gray.size[0] * scale, gray.size[1] * scale))
    data = pytesseract.image_to_data(big, config="--psm 11 -c tessedit_char_whitelist=0123456789.$,-KMB",
                                     output_type=pytesseract.Output.DICT)
    ticks = []
    for txt, top, hgt, conf in zip(data["text"], data["top"], data["height"], data["conf"]):
        t = txt.strip().replace(",", "")
        if not t or not NUM_RE.match(t) or t.endswith(("K", "M", "B")):
            continue
        try:
            v = abs(float(t.replace("$", "")))  # a leading '-' is usually the tick mark
        except ValueError:
            continue
        y = (top + hgt / 2) / scale
        if float(conf) >= 40 and (keep_bottom or y <= 0.82 * h):  # bottom pane is usually volume
            ticks.append((round(y, 1), v, float(conf)))
    return ticks


def fit(ticks, log=False, tol_px=4.0, min_span=30):
    pts = [(y, math.log(v) if log else v) for y, v, _ in ticks if (v > 0 or not log)]
    if len(pts) < 2:
        return None
    best = None
    # robust: every pair defines a candidate scale; inliers lie within tol_px pixels of it
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            (y1, v1), (y2, v2) = pts[i], pts[j]
            if abs(y2 - y1) < min_span or v1 == v2:
                continue
            a = (v2 - v1) / (y2 - y1)
            if a >= 0:  # price must fall as y grows
                continue
            b = v1 - a * y1
            inl = [(y, v) for y, v in pts if abs((v - b) / a - y) <= tol_px]
            span = max(y for y, _ in inl) - min(y for y, _ in inl)
            key = (len(inl), span)
            if best is None or key > best[0]:
                best = (key, inl)
    if best is None:
        return None
    inl = best[1]
    ys = [p[0] for p in inl]
    vs = [p[1] for p in inl]
    n = len(ys)
    my, mv = sum(ys) / n, sum(vs) / n
    sxx = sum((y - my) ** 2 for y in ys) or 1
    a = sum((y - my) * (v - mv) for y, v in zip(ys, vs)) / sxx
    b = mv - a * my
    resid_px = max(abs((v - b) / a - y) for y, v in zip(ys, vs)) if a else float("inf")
    return {"a": a, "b": b, "log": log, "inliers": n, "span_px": round(max(ys) - min(ys), 1),
            "max_resid_px": round(resid_px, 2), "ticks_used": [(round(y, 1), round(math.exp(v) if log else v, 4)) for y, v in inl]}


def best_fit(ticks):
    cands = [f for f in (fit(ticks), fit(ticks, log=True)) if f]
    return max(cands, key=lambda f: (f["inliers"], f["span_px"], -f["max_resid_px"])) if cands else None


def to_price(f, y):
    v = f["a"] * y + f["b"]
    return math.exp(v) if f["log"] else v


COLORS = {
    "red": lambda r, g, b: r > 150 and g < 100 and b < 100,
    "green": lambda r, g, b: g > 140 and r < 110 and b < 120,
    "blue": lambda r, g, b: b > 150 and r < 100 and g < 150,
    "yellow": lambda r, g, b: r > 180 and g > 170 and b < 110,
    "white": lambda r, g, b: r > 215 and g > 215 and b > 215,
    "magenta": lambda r, g, b: r > 150 and b > 150 and g < 100,
}


def hlines(img, color, min_len, strip, max_gap=3):
    w, h = img.size
    plot_w = int(w * (1 - strip))
    px = img.load()
    test = COLORS[color]
    rows = []
    for y in range(h):
        run = best = gap = 0
        for x in range(plot_w):
            if test(*px[x, y]):
                run += 1 + gap
                gap = 0
                best = max(best, run)
            elif run and gap < max_gap:
                gap += 1
            else:
                run = gap = 0
        if best >= min_len * plot_w:
            rows.append((y, best))
    groups = []
    for y, n in rows:
        if groups and y - groups[-1][-1][0] <= 2:
            groups[-1].append((y, n))
        else:
            groups.append([(y, n)])
    return [(sum(y for y, _ in g) / len(g), max(n for _, n in g)) for g in groups]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["axis", "price", "hlines", "ocr"])
    ap.add_argument("image")
    ap.add_argument("--strip", type=float, default=0.14, help="right-hand axis strip as fraction of width")
    ap.add_argument("--y", type=float, action="append", default=[])
    ap.add_argument("--color", default="red", choices=sorted(COLORS))
    ap.add_argument("--min-len", type=float, default=0.04, help="minimum line length as fraction of width")
    ap.add_argument("--line-strip", type=float, default=0.05, help="right-hand strip excluded from line search")
    ap.add_argument("--box")
    ap.add_argument("--keep-bottom", action="store_true", help="also use ticks in the bottom 18%% (no volume pane)")
    a = ap.parse_args()
    img = load(a.image)
    if a.cmd == "ocr":
        if pytesseract is None:
            sys.exit("pytesseract/tesseract not installed")
        if a.box:
            img = img.crop(tuple(int(v) for v in a.box.split(",")))
        img = img.resize((img.size[0] * 2, img.size[1] * 2))
        print(pytesseract.image_to_string(img, config="--psm 6").strip())
        return
    ticks = axis_ticks(img, a.strip, a.keep_bottom)
    f = best_fit(ticks)
    if f:
        f["reliability"] = "low (2 ticks)" if f["inliers"] < 3 else ("medium" if f["inliers"] < 4 else "high")
    if a.cmd == "axis":
        print(f"image {img.size[0]}x{img.size[1]}; OCR ticks (y, value, conf): {ticks}")
        print("fit:", f if f else "no reliable fit (read the axis by eye)")
        return
    if not f:
        sys.exit("no reliable axis fit; measure by eye and mark read_method 'estimate'")
    if a.cmd == "price":
        for y in a.y:
            print(f"y={y:.1f} -> price ~{to_price(f, y):.4g} (fit inliers {f['inliers']}, span {f['span_px']}px, max resid {f['max_resid_px']}px)")
    elif a.cmd == "hlines":
        for y, n in hlines(img, a.color, a.min_len, a.line_strip):
            print(f"{a.color} line y={y:.1f} len={n}px -> price ~{to_price(f, y):.4g}")


if __name__ == "__main__":
    main()
