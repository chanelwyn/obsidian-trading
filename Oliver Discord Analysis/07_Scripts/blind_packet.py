"""Rebuild the blind-test chart packet from the archive screenshots.

Every hand-set number is in 06_Validation/Blind_Test/Packet_Spec.json. A chart is made in five steps:
prepare the source pixels (recipe), remove marks, cut at the last known bar, draw new axes, and reduce to
64 colours. Text drawing and resampling depend on the Pillow build; the spec names the versions used.

    python blind_packet.py --out DIR    write the charts into DIR
    python blind_packet.py --check      rebuild in a temporary folder and compare pixels with the packet
    python blind_packet.py --cases      rebuild CASES.md from Packet_Facts.json and compare the text

The committed packet is never written. Exit code 1 means a difference (or a refused folder).
"""
from __future__ import annotations

import argparse
import math
import sys
import tempfile
from pathlib import Path

from common import DATA, VALIDATION, from_rel, read_json, read_jsonl

try:
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # keep the help text usable without the libraries
    np = Image = ImageDraw = ImageFont = None

BLIND = VALIDATION / "Blind_Test"
PACKET = BLIND / "Packet"

WHITE, BLACK, GREY = (255, 255, 255), (0, 0, 0), (226, 226, 226)
UP, DOWN, VOLUME = (0, 255, 0), (255, 0, 0), (90, 90, 90)
FILLS = {"white": WHITE, "grey": GREY}


# ---------------------------------------------------------------- pixel helpers

def near(a, colour, tolerance):
    """Mask of pixels within a tolerance of a colour in every channel."""
    return np.abs(a - np.array(colour)).max(2) <= tolerance


def channels(a):
    """Red, green and blue planes as signed integers."""
    return [a[..., k].astype(int) for k in range(3)]


def grow(mask, steps=1):
    """Widen a mask by one pixel up, down, left and right, a number of times."""
    for _ in range(steps):
        z = mask.copy()
        z[1:] |= mask[:-1]
        z[:-1] |= mask[1:]
        z[:, 1:] |= mask[:, :-1]
        z[:, :-1] |= mask[:, 1:]
        mask = z
    return mask


def fill_vertically(a, mask):
    """Replace masked pixels with the nearest unmasked pixel above or below."""
    h, w = mask.shape
    out = a.copy()
    row = np.arange(h)[:, None] * np.ones((1, w), int)
    col = np.arange(w)[None, :] * np.ones((h, 1), int)
    up = np.maximum.accumulate(np.where(mask, -1, row), 0)
    down = np.minimum.accumulate(np.where(mask, 10**9, row)[::-1], 0)[::-1]
    to_up = np.where(up >= 0, row - up, 10**9)
    to_down = np.where(down < 10**9, down - row, 10**9)
    source = np.clip(np.where(to_up <= to_down, up, down), 0, h - 1)
    out[mask] = out[source, col][mask]
    return out


def fill_column_gaps(columns, width=5):
    """Close short gaps (hidden by grid lines or bars) in a mask of shaded columns."""
    columns = columns.copy()
    start = 0
    while start < len(columns):
        if not columns[start]:
            end = start
            while end < len(columns) and not columns[end]:
                end += 1
            if start > 0 and end < len(columns) and end - start <= width:
                columns[start:end] = True
            start = end
        else:
            start += 1
    return columns


def session_background(shaded, height):
    """A white panel with grey columns outside regular hours."""
    return np.where(shaded[None, :, None], np.uint8(GREY), np.uint8(WHITE)).repeat(height, 0).astype(np.uint8)


def assemble(source, rows, volume_rows, right_x, price, volume):
    """Put recoloured price and volume panels back into a white image of the source size."""
    full = np.full_like(source, 255)
    full[rows[0]:rows[1], :right_x] = price
    full[volume_rows[0]:volume_rows[1], :right_x] = volume
    return full


# ---------------------------------------------------------------- recipes for other platforms

def shaded_columns(a, colours):
    """Columns where at least 30% of the pixels have one of the session-shading colours."""
    found = np.zeros(a.shape[1], bool)
    for colour in colours:
        found |= near(a.astype(int), colour, 2).mean(0) > 0.30
    return fill_column_gaps(found)


def light_platform(source, recipe):
    """Recolour a scanner-platform screenshot (style a or b) to plain candles and shading."""
    rows, volume_rows, right_x, style = (recipe[k] for k in ("price_rows", "volume_rows", "right_x", "style"))
    a = source[rows[0]:rows[1], :right_x]
    r, g, b = channels(a)
    if style == "a":
        red = (r >= 45) & (g <= 14) & (b <= 18) & (r - g >= 40)
        shaded = shaded_columns(a, [(255, 245, 244), (254, 244, 243)])
    else:
        red = (((np.abs(r - 244) <= 8) & (np.abs(g - 39) <= 5) & (np.abs(b - 23) <= 3))
               | ((np.abs(r - 172) <= 10) & (np.abs(g - 37) <= 5))
               | ((r > 60) & (r < 150) & (g < 30) & (b < 24) & (r - g > 45)))
        shaded = shaded_columns(a, [(254, 249, 245)])
    green = g - np.maximum(r, b) >= 45
    dark = (np.maximum(np.maximum(r, g), b) <= 78) & ~red & ~green
    marks = grow((np.abs(r - 230) <= 6) & (np.abs(g - 27) <= 6) & (np.abs(b - 27) <= 6), 2)
    if style == "a":
        marks &= ~red & ~green & ~dark
    else:
        pure = np.maximum(np.maximum(r, g), b) <= 30
        for colour in ((244, 39, 23), (172, 37, 26), (70, 253, 31), (57, 178, 31)):
            pure |= near(a.astype(int), colour, 3)
        marks &= ~pure
    out = session_background(shaded, a.shape[0])
    out[red] = DOWN
    out[green] = UP
    out[dark] = BLACK
    out = fill_vertically(out, marks)
    v = source[volume_rows[0]:volume_rows[1], :right_x].astype(int)
    volume = session_background(shaded, v.shape[0])
    volume[(v[..., 2] - v[..., 0] >= 40) & (v.max(2) < 190)] = VOLUME
    full = assemble(source, rows, volume_rows, right_x, out, volume)
    for x0, y0, x1, y1 in recipe.get("fill_white_red", []):
        patch = full[y0:y1, x0:x1]
        patch[(patch >= 250).all(2)] = DOWN
    return full


def dark_platform(source, recipe):
    """Recolour a dark-theme intraday screenshot to plain candles and shading."""
    rows, volume_rows, right_x = recipe["price_rows"], recipe["volume_rows"], recipe["right_x"]
    a = source[rows[0]:rows[1], :right_x].astype(int)
    teal = near(a, (15, 136, 147), 4) | near(a, (11, 140, 153), 4)
    shaded = fill_column_gaps(teal.mean(0) > 0.3)
    out = session_background(shaded, a.shape[0])
    out[near(a, (204, 201, 204), 22)] = BLACK
    out[near(a, (139, 191, 118), 14) | near(a, (183, 219, 168), 16)] = UP
    out[near(a, (185, 42, 13), 14) | near(a, (228, 68, 34), 14)] = DOWN
    out[near(a, (255, 0, 2), 40) | near(a, (255, 0, 43), 20)] = VOLUME
    for x0, y0, x1, y1 in recipe["blank"]:
        out[y0 - rows[0]:y1 - rows[0], x0:x1] = session_background(shaded[x0:x1], y1 - y0)
    v = source[volume_rows[0]:volume_rows[1], :right_x].astype(int)
    volume = session_background(shaded, v.shape[0])
    volume[near(v, (139, 191, 118), 14) | near(v, (185, 42, 13), 14)] = VOLUME
    return assemble(source, rows, volume_rows, right_x, out, volume)


def dark_daily(source, recipe):
    """Recolour a dark-theme daily chart to plain candles."""
    right_x, (v0, v1) = recipe["right_x"], recipe["volume_rows"]
    a = source[:, :right_x].astype(int)
    full = np.full_like(source, 255)
    out = full[:, :right_x]
    out[near(a, (255, 252, 255), 30) | near(a, (204, 201, 204), 22)] = BLACK
    out[near(a, (139, 191, 118), 16)] = UP
    out[near(a, (185, 42, 13), 16)] = DOWN
    for x0, y0, x1, y1 in recipe["blank"]:
        out[y0:y1, x0:x1] = WHITE
    volume = full[v0:v1, :right_x]
    bars = volume.min(2) < 200
    volume[:] = WHITE
    volume[bars] = VOLUME
    return full


def redraw(recipe, pitch):
    """Draw a chart again from bars read off a small picture; also return its layout, open x and price axis."""
    scale, width_px = 4, pitch // 2 - 3
    top_row, bottom_row = recipe["rows"]
    premarket = recipe["premarket_ohlc"]
    bars = premarket + recipe["regular_ohlc"]
    volumes = ([recipe["premarket_volume"]] * len(premarket)
               + [recipe["volume_base_row"] - y for y in recipe["regular_volume_tops"]])
    width = (len(bars) + 1) * pitch + 20
    height, volume_height = (bottom_row - top_row) * scale, 260
    volume_top = height + 20
    image = Image.new("RGB", (width, volume_top + volume_height), WHITE)
    draw = ImageDraw.Draw(image)
    open_edge = 10 + len(premarket) * pitch
    draw.rectangle((0, 0, open_edge, height), fill=GREY)
    draw.rectangle((0, volume_top, open_edge, volume_top + volume_height), fill=GREY)
    for k, (bar, volume) in enumerate(zip(bars, volumes)):
        x = 10 + k * pitch + pitch // 2
        o, high, low, c = [(row - top_row) * scale for row in bar]
        draw.line((x, high, x, low), fill=BLACK, width=2)
        if abs(o - c) < scale * 0.5:
            draw.line((x - width_px, o, x + width_px, o), fill=BLACK, width=2)
        else:
            draw.rectangle((x - width_px, min(o, c), x + width_px, max(o, c)),
                           fill=UP if c < o else DOWN, outline=BLACK, width=2)
        tall = int(volume / max(volumes) * (volume_height - 16))
        draw.rectangle((x - width_px, volume_top + volume_height - tall, x + width_px, volume_top + volume_height),
                       fill=VOLUME)
    layout = {"price_rows": [0, height], "volume_rows": [volume_top, volume_top + volume_height], "right_x": width}
    p = recipe["price_scale"]
    price = lambda row: p["price"] - (row - p["row"]) / p["rows_per_step"] * p["step"]
    axis = [(0, price(top_row)), (height, price(bottom_row))]
    return np.asarray(image), layout, open_edge + pitch // 2, axis


# ---------------------------------------------------------------- cleaning a panel

def remove_marks(panel, keep_lines, line_fraction=0.55, light=True):
    """Remove red annotations, the pale watermark and long lines; return panel, background map and mark mask."""
    r, g, b = channels(panel)
    column = np.where((panel == 226).all(2).sum(0) > (panel == 255).all(2).sum(0), 226, 255)
    background = np.repeat(column[None, :], panel.shape[0], 0)
    candle_red = ((r == 255) | (r == 225)) & (g == 0) & (b == 0)
    candle_green = (r == 0) & (g == 255) & (b == 0)
    black = (r < 60) & (g < 60) & (b < 60)
    marks = (r - g > 18) & (r - b > 18) & ~candle_red
    marks = marks | (grow(marks) & ~candle_red & ~candle_green & ~black)
    out = fill_vertically(panel, marks)
    if light:
        pale = out.astype(int).min(2) > 105
        out[pale] = background[pale][:, None]
    if not keep_lines:
        rows = (out.astype(int).max(2) < 60).mean(1) > line_fraction
        if rows.any():
            out = fill_vertically(out, np.repeat(rows[:, None], panel.shape[1], 1))
    return out, background, marks


def components(mask):
    """8-connected components: a label image and, per label, area and bounding box."""
    h, w = mask.shape
    labels = np.zeros((h, w), np.int32)
    parent = [0]

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    previous = []
    for y in range(h):
        edges = np.flatnonzero(np.diff(np.concatenate(([0], mask[y].view(np.uint8), [0])).astype(np.int8)))
        current = []
        for a, b in zip(edges[::2], edges[1::2]):
            touching = {find(label) for (pa, pb, label) in previous if pa <= b and pb >= a}
            if touching:
                label = min(touching)
            else:
                label = len(parent)
                parent.append(label)
            for other in touching:
                parent[other] = label
            labels[y, a:b] = label
            current.append((a, b, label))
        previous = current
    labels = np.array([find(k) for k in range(len(parent))])[labels]
    ys, xs = np.nonzero(labels)
    ids, n = labels[ys, xs], len(parent)
    x0, y0 = np.full(n, 10**9), np.full(n, 10**9)
    x1, y1 = np.full(n, -1), np.full(n, -1)
    np.minimum.at(x0, ids, xs)
    np.maximum.at(x1, ids, xs)
    np.minimum.at(y0, ids, ys)
    np.maximum.at(y1, ids, ys)
    return labels, np.bincount(ids, minlength=n), x0, x1, y0, y1


def candle_colour(a):
    """Mask of strongly red or green pixels."""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return ((r > 200) & (g < 60) & (b < 60)) | ((g > 200) & (r < 60) & (b < 60))


def remove_specks(panel, background, marks, bar_x, pitch, body_width, scale):
    """Clear leftovers of removed marks that do not sit on a bar position."""
    h, w = marks.shape
    off_bar_distance = lambda x: np.abs((x - bar_x) / pitch - np.round((x - bar_x) / pitch)) * pitch
    close = grow(marks, 5 * scale)
    between = (off_bar_distance(np.arange(w)) > body_width / 2 + 1)[None, :].repeat(h, 0)
    for stray in (close & between & candle_colour(panel.astype(int)), marks & between):
        panel[stray] = background[stray][:, None]
    a = panel.astype(int)
    ink = np.abs(a - background[..., None]).max(2) > 40
    labels, area, x0, x1, y0, y1 = components(ink)
    coloured = np.zeros(len(area), bool)
    coloured[np.unique(labels[candle_colour(a)])] = True
    touched = np.zeros(len(area), bool)
    touched[np.unique(labels[close & ink])] = True
    width, height = x1 - x0 + 1, y1 - y0 + 1
    centred = off_bar_distance((x0 + x1) / 2) <= 1.5 * scale
    dash = (height <= 4 * scale) & (np.abs(width - body_width) <= 3 * scale) & centred
    wick = (width <= 3 * scale) & centred & (height > 4 * scale)
    kill = touched & ~coloured & ~dash & ~wick & (area < 260 * scale * scale)
    kill[0] = False
    gone = kill[labels]
    panel[gone] = background[gone][:, None]
    return panel


def measured_body_width(source):
    """Median candle body width of a standard screenshot, with a margin for the outline."""
    h, w, _ = source.shape
    layout = screenshot_layout(w)
    y0, y1 = layout["price_rows"]
    r, g, b = channels(source[y0 + 2:y1 - 2, :layout["right_x"] - 2])
    bodies = (((r == 0) & (g == 255) & (b == 0)) | (((r == 255) | (r == 225)) & (g == 0) & (b == 0))).sum(0) >= 2
    edges = np.flatnonzero(np.diff(np.concatenate(([0], bodies.view(np.uint8), [0])).astype(np.int8)))
    return float(np.median(edges[1::2] - edges[::2])) + (2 if w > 3000 else 1)


def screenshot_layout(width):
    """Price rows, volume rows and right edge of the two standard screenshot sizes."""
    if width > 3000:
        return {"price_rows": [50, 1528], "volume_rows": [1588, 1928], "right_x": 3744}
    return {"price_rows": [25, 764], "volume_rows": [794, 963], "right_x": 1868}


# ---------------------------------------------------------------- composing a chart

def with_headroom(panel, background, margin_min):
    """Cut or pad a price panel so that the same margin lies above and below the bars; also return the top offset."""
    used = np.where((np.abs(panel.astype(int) - background[..., None]).max(2) > 40).sum(1) >= 1)[0]
    first, last = used.min(), used.max()
    margin = max(margin_min, int(0.07 * (last - first)))
    top, bottom = max(0, first - margin), min(panel.shape[0], last + margin)
    pad_top, pad_bottom = margin - (first - top), margin - (bottom - last)
    pad = lambda n: np.repeat(background[0][None, :], n, 0)[..., None].repeat(3, 2).astype(np.uint8)
    out = panel[top:bottom]
    if pad_top > 0:
        out = np.vstack([pad(pad_top), out])
    if pad_bottom > 0:
        out = np.vstack([out, pad(pad_bottom)])
    return out, top - max(pad_top, 0)


def volume_panel(panel, scale):
    """Clean the volume panel and cut off the empty rows above the tallest bar."""
    out, background, _ = remove_marks(panel, keep_lines=True, light=False)
    a = out.astype(int)
    lettering = (a.max(2) - a.min(2) < 70) & (a.min(2) > 45) & ~((a == 255).all(2) | (a == 226).all(2))
    lettering &= np.abs(a - 90).max(2) > 2
    out[lettering] = background[lettering][:, None]
    ink = np.abs(out.astype(int) - background[..., None]).max(2) > 40
    label_rows = 24 * scale
    used = np.where(ink[label_rows:].sum(1) >= 1)[0]
    top = used.min() + label_rows if len(used) else out.shape[0] - 10
    return out[max(0, top - 6 * scale) if top > label_rows + 1 else 0:]


def nice_step(span, ticks=9):
    """Round price step for about the wanted number of ticks."""
    raw = span / ticks
    magnitude = 10 ** math.floor(math.log10(raw))
    for factor in (1, 2, 2.5, 5, 10):
        if raw <= factor * magnitude:
            return factor * magnitude


def draw_price_axis(draw, font, axis, top_row, bottom_row, width, top, height):
    """Label prices on the right, using the two (source row, price) calibration points."""
    (ya, pa), (yb, pb) = axis
    price = lambda row: pa + (row - ya) * (pb - pa) / (yb - ya)
    high, low = price(top_row), price(bottom_row)
    step = nice_step(high - low)
    decimals = max(2, -math.floor(math.log10(step)) if step < 1 else 2)
    if step in (0.005, 0.0025) or step < 0.01 or abs(step - 0.025) < 1e-9:
        decimals = 3
    k = math.ceil(low / step)
    while k * step <= high:
        y = top + (high - k * step) / (high - low) * height
        draw.line((width, y, width + 6, y), fill=BLACK)
        if top + 6 < y < top + height - 6:
            draw.text((width + 9, y - 9), f"{k * step:.{decimals}f}", fill=BLACK, font=font)
        k += 1


def draw_time_axis(draw, font, chart, open_x, left, cut, width, baseline):
    """Mark 09:30 on every day of an intraday chart and every half hour of the last session."""
    minutes_per_bar, pitch = chart["bar_minutes"], chart["bar_spacing"]

    def tick(x, label):
        out_x = (x - left) / (cut - left) * width
        draw.line((out_x, baseline, out_x, baseline + 5), fill=BLACK)
        draw.text((min(out_x - 2, width - 40), baseline + 6), label, fill=BLACK, font=font)

    x, clock = open_x, 9 * 60 + 30
    if minutes_per_bar >= 5:
        day = 960 / minutes_per_bar * pitch
        while x - day > left:
            x -= day
        while x <= cut + 1:
            tick(x, "09:30")
            x += day
    while x <= cut + 1:
        if x >= left and x + pitch * 0.6 <= cut:
            if clock % 30 == 0:
                tick(x, f"{clock // 60:02d}:{clock % 60:02d}")
        x += pitch
        clock += minutes_per_bar


def title_of(name, chart):
    """Heading of a chart: the case and what kind of chart it is."""
    case, number = name.split("_chart")
    if "title" in chart:
        kind = chart["title"]
    elif chart["bar_minutes"] == 1440:
        kind = "daily chart" if number == "1" else "daily chart, last bar = the previous trading day"
    else:
        kind = f"{chart['bar_minutes']}-minute chart"
    return f"Case {case}  |  {kind}"


def price_axis_points(axis, strips):
    """The two (source row, price) calibration points of a chart."""
    if "line" in axis:
        intercept, slope = axis["line"]
        return [(row, intercept + slope * row) for row in axis["at_rows"]]
    if "read_on" in axis:
        strip = strips[axis["read_on"]]
        return [((y - 20) / strip["zoom"] + strip["top_row"], price) for y, price in axis["points"]]
    return axis["points"]


def prepare(chart, images, strips):
    """Source pixels, layout, scale, last bar x, open x and price axis of one chart."""
    recipe = chart.get("recipe", {})
    kind = recipe.get("type")
    if kind == "redraw":
        source, layout, open_x, axis = redraw(recipe, chart["bar_spacing"])
        last_x = open_x + recipe["last_bar_index"] * chart["bar_spacing"]
        return source, layout, chart["scale"], last_x, open_x, axis
    source = np.asarray(Image.open(images[chart["image"]]).convert("RGB"))
    width = source.shape[1]
    scale = chart.get("scale") or (2 if width > 3000 else 1)
    layout = chart.get("layout") or screenshot_layout(width)
    if kind:
        source = {"light_platform": light_platform, "dark_platform": dark_platform,
                  "dark_daily": dark_daily}[kind](source, recipe)
        if "price_rows" in recipe:
            layout = recipe
    last_x = chart["last_bar_x"] - chart.get("bars_back", 0) * chart["bar_spacing"]
    return source, layout, scale, last_x, chart.get("open_x"), price_axis_points(chart["price_axis"], strips)


def render(name, chart, images, strips):
    """Build one finished chart image from its spec entry."""
    source, layout, scale, last_x, open_x, axis = prepare(chart, images, strips)
    body_width = chart.get("body_width")
    if body_width == "measured":
        body_width = measured_body_width(source)
    y0, y1 = layout["price_rows"]
    v0, v1 = layout["volume_rows"]
    pitch = chart["bar_spacing"]
    cut_x = last_x + pitch / 2
    cut = int(round(cut_x))
    left = max(chart.get("min_x", 4 * scale), int(cut - chart.get("bars", 150) * pitch))

    price, background, marks = remove_marks(source[y0 + 5:y1 - 1, left:cut].copy(),
                                            chart.get("keep_lines", False), chart.get("line_fraction", 0.55))
    if body_width:
        price = remove_specks(price, background, marks, last_x - left, pitch, body_width, scale)
    for x0, top, x1, bottom in chart.get("blank", []):
        columns = slice(max(0, x0 - left), max(0, x1 - left))
        rows = slice(max(0, top - (y0 + 5)), bottom - (y0 + 5))
        price[rows, columns] = background[rows, columns][..., None]
    price, offset = with_headroom(price, background, 12 * scale)
    top_row = (y0 + 5) + offset
    bottom_row = top_row + price.shape[0]
    volume = volume_panel(source[v0 + 2:v1, left:cut].copy(), scale)

    width = min(1400, max(900, int((cut - left) * (1.0 if scale == 1 else 0.62))))
    top, height, volume_height, axis_width, time_height = 30, 560, 130, 76, 26
    volume_top = top + height + 8
    bottom = volume_top + volume_height
    image = Image.new("RGB", (width + axis_width, bottom + time_height), WHITE)
    draw = ImageDraw.Draw(image)
    large, small = ImageFont.load_default(size=15), ImageFont.load_default(size=13)
    image.paste(Image.fromarray(price).resize((width, height), Image.LANCZOS), (0, top))
    image.paste(Image.fromarray(volume).resize((width, volume_height), Image.LANCZOS), (0, volume_top))
    draw.rectangle((0, top, width, top + height), outline=(120, 120, 120))
    draw.rectangle((0, volume_top, width, bottom), outline=(120, 120, 120))
    draw_price_axis(draw, large, axis, top_row, bottom_row, width, top, height)
    draw.text((6, volume_top + 2), "Volume", fill=VOLUME, font=small)
    draw.text((6, 6), title_of(name, chart), fill=BLACK, font=large)
    if open_x is not None:
        draw_time_axis(draw, small, chart, open_x, left, cut, width, bottom)

    for x0, y_top, x1, y_bottom, fill in chart.get("patches", []):
        draw.rectangle((x0, y_top, x1, y_bottom), fill=FILLS[fill])
    if "volume_label_at" in chart:
        draw.text(tuple(chart["volume_label_at"]), "Volume", fill=VOLUME, font=small)
    return image.quantize(64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)


# ---------------------------------------------------------------- commands

def build(folder):
    """Render every chart of the spec into a folder and return how many were written."""
    spec = read_json(BLIND / "Packet_Spec.json")
    images = {c["img_id"]: from_rel(c["path"]) for c in read_jsonl(DATA / "Chart_Records_Holdout.jsonl")}
    folder.mkdir(parents=True, exist_ok=True)
    for name, chart in spec["charts"].items():
        render(name, chart, images, spec["strips"]).save(folder / f"{name}.png", optimize=True)
    return len(spec["charts"])


def inside_packet(folder):
    """True if a folder is the committed packet or lies inside it (also on case-blind file systems)."""
    folder = folder.resolve()
    return any(p.exists() and p.samefile(PACKET) for p in (folder, *folder.parents))


def difference(made, committed):
    """Describe how two images differ in their pixels, or return None."""
    a, b = (np.asarray(Image.open(p).convert("RGB")) for p in (made, committed))
    if a.shape != b.shape:
        return f"size {a.shape[1]}x{a.shape[0]}, committed {b.shape[1]}x{b.shape[0]}"
    changed = (a != b).any(2)
    if not changed.any():
        return None
    ys, xs = np.nonzero(changed)
    return f"{changed.sum()} pixels differ inside [{xs.min()}, {ys.min()}, {xs.max()}, {ys.max()}]"


def check_charts():
    """Rebuild into a temporary folder and compare with the committed charts; return the number of problems."""
    with tempfile.TemporaryDirectory() as tmp:
        build(Path(tmp))
        made = {p.name: p for p in Path(tmp).glob("*.png")}
        committed = {p.name: p for p in (PACKET / "charts").glob("*.png")}
        problems = []
        for name in sorted(made.keys() | committed.keys()):
            if name not in committed:
                problems.append(f"{name}: not in the committed packet")
            elif name not in made:
                problems.append(f"{name}: not in the spec")
            elif text := difference(made[name], committed[name]):
                problems.append(f"{name}: {text}")
        for line in problems:
            print(line)
        print(f"{len(committed)} committed charts, {len(problems)} differences")
        return len(problems)


def cases_text():
    """CASES.md as built from the facts file and the bar length of each chart."""
    charts = read_json(BLIND / "Packet_Spec.json")["charts"]
    lines = [
        "# Cases", "",
        "Each case is one moment in one US stock. Names and dates are hidden. Times are New York time; "
        "the regular session opens at 09:30.", "",
        "- The charts end at the moment shown. The last bar is complete.",
        "- Grey background means before 09:30 or after 16:00. Green bars closed up, red bars closed down.",
        "- Thin lines are moving averages where the source chart had them. Some charts have none.",
        "- The lower panel is volume. It has no scale, so compare the bars with each other.",
        "- Daily charts end the day before.",
        "- The facts listed are all that is known besides the charts.", ""]
    for case, record in sorted(read_json(BLIND / "Packet_Facts.json").items()):
        minutes = charts[f"{case}_chart1"]["bar_minutes"]
        kind = "daily" if minutes == 1440 else f"{minutes}-minute"
        lines += [f"## {case}", "", f"- Time now: {record['time_now']}",
                  f"- Chart 1: `charts/{case}_chart1.png` ({kind} bars)"]
        if f"{case}_chart2.png" in record["charts"]:
            listed = charts[f"{case}_chart2"].get("listed_as", "daily bars, last bar = the previous trading day")
            lines.append(f"- Chart 2: `charts/{case}_chart2.png` ({listed})")
        lines += [f"- {fact['text']}" for fact in record["facts"]] + [""]
    return "\n".join(lines)


def check_cases():
    """Compare the rebuilt CASES.md with the committed one; return the number of problems."""
    same = cases_text() == (PACKET / "CASES.md").read_text(encoding="utf-8")
    print("CASES.md: identical" if same else "CASES.md: DIFFERS from the text built from Packet_Facts.json")
    return 0 if same else 1


def main():
    """Run the requested commands; print help when none is given."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", metavar="DIR", type=Path, help="write the charts into DIR")
    parser.add_argument("--check", action="store_true", help="compare rebuilt charts with the committed packet")
    parser.add_argument("--cases", action="store_true", help="rebuild CASES.md and compare the text")
    args = parser.parse_args()
    if not (args.out or args.check or args.cases):
        parser.print_help()
        return 0
    if (args.out or args.check) and np is None:
        parser.error("Pillow and numpy are needed to build charts")
    problems = 0
    if args.out:
        if inside_packet(args.out):
            print("Refused: --out must not be inside the committed packet.")
            return 1
        print(f"{build(args.out)} charts written")
    if args.check:
        problems += check_charts()
    if args.cases:
        problems += check_cases()
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
