#!/usr/bin/env python3
"""Draw an episode's thumbnails from thumbnail.json files.

    python tools/cloud/thumbnails.py E02-concorde        (with the video engine's Python)

Reads   episodes/<episode>/thumbnail.json            -> thumbnail.png, 1280 x 720 (Thumbnail 1, the default)
        episodes/<episode>/thumbnail-2.json, -3.json -> thumbnail-2.png, thumbnail-3.png, 1280 x 720
        episodes/<episode>/shorts/S*/thumbnail.json  -> thumbnail.png, 1080 x 1920

thumbnail.json:
    {"lines": [["WHY DID", "white"], ["IT STOP?", "beam"]],      3-5 big words in all, honest, no logos
     "note": "Twice the speed of sound. Retired in 2003.",       optional small line, full videos only
     "back": [...], "front": [...]}                              drawings behind / in front of the words

A drawing is one of (positions in pixels, colours are brand names or #hex):
    {"icon": "clock", "x": 900, "y": 400, "s": 1.5, "rot": 0}    any engine icon, jets included
    {"newt": "curious", "x": 1130, "y": 140, "s": 0.7}           Newt, from the master drawings
    {"jet": "side", "x": 790, "y": 460, "s": 0.8, "heat": 1}     side | top | x59
    {"line": [x0, y0, x1, y1], "w": 12, "color": "beam"}
    {"circle": [x, y, r], "w": 7, "color": "neutron"}            add "fill": "gold" to fill it
    {"rect": [x0, y0, x1, y1], "fill": "#4C6E58"}
    {"poly": [[x, y], [x, y], [x, y]], "fill": "forged"}
Add "grid": [columns, rows, dx, dy] to a rect to repeat it, e.g. 300 small boxes for "1 to 300".
"""
import json
import random
import struct
import sys
import tempfile
import zlib
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "tools" / "reachmora"))
FONTS = REPO / "assets" / "brand" / "fonts"
FULL_VIDEO = ("thumbnail.json", "thumbnail-2.json", "thumbnail-3.json")  # YouTube's Dynamic Thumbnails takes three
COLORS = dict(white="#FFFFFF", neutron="#CFE3FF", glow="#9CC8FF", forged="#E8B84A", gold="#E8B84A", beam="#F6D77A",
              ink="#141413", space="#0F1222", paper="#EDE7DA", red="#C8242C")


def color(v):
    return COLORS.get(v, v)


def woff_to_ttf(data):
    """The brand fonts are WOFF files: a TrueType font with zlib-packed tables."""
    flavor, _, count = struct.unpack(">4xIIH", data[:14])
    tables = [struct.unpack(">4sIIII", data[44 + 20 * i:64 + 20 * i]) for i in range(count)]
    power = 1
    while power * 2 <= count:
        power *= 2
    shift = power.bit_length() - 1
    head = struct.pack(">IHHHH", flavor, count, power * 16, shift, count * 16 - power * 16)
    offset, entries, body = 12 + 16 * count, b"", b""
    for tag, start, packed, size, check in tables:
        raw = data[start:start + packed]
        raw = zlib.decompress(raw) if packed < size else raw
        entries += struct.pack(">4sIII", tag, check, offset + len(body), size)
        body += raw + b"\0" * (-size % 4)
    return head + entries + body


def load_font(skia, name):
    path = Path(tempfile.gettempdir()) / f"kilonova-{name}.ttf"
    path.write_bytes(woff_to_ttf((FONTS / f"{name}.woff").read_bytes()))
    face = skia.Typeface.MakeFromFile(str(path))
    if face is None:
        sys.exit(f"STOP: couldn't load the brand font {name}")
    return face


def draw(spec, out, w, h):
    import skia
    from engine import flight, gears, newt, tapes  # flight, gears and tapes also add their icons
    from engine.kit import circ, fp, hx, ink, line, linear, poly, sp
    from engine.props import ICONS
    bold, semi = load_font(skia, "InterDisplay-ExtraBold"), load_font(skia, "Inter-SemiBold")
    surface = skia.Surface(w, h)
    c = surface.getCanvas()
    c.drawRect(skia.Rect(0, 0, w, h), sp(linear(0, 0, 0, h, [hx("#0F1222"), hx("#1D3463")])))
    rng = random.Random(4)
    for _ in range(150):
        c.drawCircle(rng.random() * w, rng.random() * h, rng.choice((1, 1.5, 2.5)), fp("#FFFFFF", rng.randint(70, 220)))

    def art(items):
        for d in items:
            width, col = d.get("w", 8), color(d.get("color", "beam"))
            if "icon" in d:
                if d["icon"] not in ICONS:
                    sys.exit(f"STOP: unknown icon '{d['icon']}' in {out.parent}. Known: {', '.join(sorted(ICONS))}")
                c.save(); c.translate(d["x"], d["y"]); c.rotate(d.get("rot", 0)); c.scale(d.get("s", 1), d.get("s", 1))
                ICONS[d["icon"]](c, 0, d); c.restore()
            elif "newt" in d:
                newt.draw(c, d["x"], d["y"], d.get("s", 1), d["newt"], d.get("flip", False))
            elif "jet" in d:
                x, y, s = d["x"], d["y"], d.get("s", 1)
                if d["jet"] == "top": flight.jet_top(c, x, y, s, d.get("rot", 0))
                elif d["jet"] == "x59": flight.x59_side(c, x, y, s, d.get("pitch", 0))
                else: flight.jet_side(c, x, y, s, d.get("pitch", 0), d.get("droop", 0), 1, d.get("heat", 0))
            elif "line" in d: line(c, *d["line"], width, col, d.get("a", 255))
            elif "circle" in d:
                if "fill" in d: circ(c, *d["circle"], color(d["fill"]), width)
                else: c.drawCircle(*d["circle"], ink(width, col, d.get("a", 255)))
            elif "rect" in d:
                cols, rows, dx, dy = d.get("grid", (1, 1, 0, 0))
                for i in range(cols * rows):
                    c.drawRect(skia.Rect(*d["rect"]).makeOffset(i % cols * dx, i // cols * dy), fp(color(d.get("fill", "paper"))))
            elif "poly" in d: poly(c, [tuple(p) for p in d["poly"]], color(d.get("fill", "paper")), width)
            else: sys.exit(f"STOP: don't know how to draw {d} in {out.parent}")

    def text(s, x, y, size, col, face, max_w):
        font = skia.Font(face, size)
        if font.measureText(s) > max_w: font = skia.Font(face, size * max_w / font.measureText(s))
        c.drawString(s, x + 6, y + 7, font, fp("#000000", 200)); c.drawString(s, x, y, font, fp(col))

    art(spec.get("back", []))
    tall = h > w
    for i, (words, col) in enumerate(spec["lines"]):
        if tall: text(words, 70, 420 + i * 178, 190, color(col), bold, 940)
        else: text(words, 48, 150 + i * 122, 130, color(col), bold, spec.get("max_width", 760))
    if spec.get("note") and not tall: text(spec["note"], 52, 672, 46, color("neutron"), semi, 1170)
    art(spec.get("front", []))
    surface.makeImageSnapshot().save(str(out), skia.kPNG)


def make(episode):
    made = []
    for path, w, h in [(episode / name, 1280, 720) for name in FULL_VIDEO] + [
            (p, 1080, 1920) for p in sorted(episode.glob("shorts/*/thumbnail.json"))]:
        if path.exists():
            draw(json.loads(path.read_text(encoding="utf-8")), path.with_suffix(".png"), w, h)
            made.append(path.with_suffix(".png"))
    return made


if __name__ == "__main__":
    if len(sys.argv) != 2 or not (REPO / "episodes" / sys.argv[1]).is_dir():
        sys.exit("STOP: give one episode folder name, e.g. E02-concorde")
    for png in make(REPO / "episodes" / sys.argv[1]):
        print("drew", png.relative_to(REPO))
