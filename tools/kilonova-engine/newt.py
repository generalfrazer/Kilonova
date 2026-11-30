"""Newt, Kilonova's mascot, as a cast member in the ReachMora engine.

Installed into tools/reachmora/engine/newt.py by tools/kilonova-engine/apply.py.
Newt is drawn from its master drawings (PNG renders of assets/mascot/*.svg in
assets/mascot/png/), never redrawn from scratch (CLAUDE.md).

In story.json:
    "cast": {"newt": {"kind": "newt"}}
    {"id": "newt", "x": 1400, "expr": "pointing", "face": -1,
     "beats": [{"at": "hydrogen", "expr": "insight"}]}

expr: calm | insight | curious | thinking | surprised | pointing.
Without expr, the engine's emotion/pose fields map to the nearest expression.
The pointing beam aims right; face <= -0.5 mirrors Newt so it aims left.
Newt floats (no legs): enter/exit/walk glide instead of walking.
Don't use Newt as a crowd highlight or a table "hand" (those draw people).
"""
import math
import os

import skia

from .kit import K, OS, LINEAR, W, fp, ease, ease_out, lerp

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))   # tools/reachmora/engine -> repo root
PNG_DIR = os.environ.get("RM_NEWT", os.path.join(REPO, "assets", "mascot", "png"))
EXPRESSIONS = ("calm", "insight", "curious", "thinking", "surprised", "pointing")
SPRITE, CX, CY, R = 1200, 600, 640, 328   # PNG size, body centre and body radius in PNG pixels
BODY_R = 120                               # body radius in design pixels at s = 1
LIFT = 330                                 # body centre height above the floor line at s = 1

FROM_POSE = dict(point="pointing", present="pointing", present_left="pointing", hold="pointing",
                 celebrate="insight", think="thinking", shrug="curious", facepalm="thinking", stressed="thinking")
FROM_EMOTION = dict(neutral="calm", calm="calm", happy="calm", smile="calm", confident="calm", tired="calm",
                    smug="calm", greedy="calm", thinking="thinking", worried="thinking", nervous="thinking",
                    sad="thinking", angry="thinking", embarrassed="curious", shocked="surprised", excited="insight")

_RAW, _SIZED = {}, {}


def _read_png(path):
    try:
        img = skia.Image.open(path)
    except Exception:
        img = skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(path))
    if img is None:
        raise SystemExit(f"Could not read Newt drawing {path}")
    return img.makeRasterImage() if hasattr(img, "makeRasterImage") else img


def _load(expr):
    if expr not in _RAW:
        path = os.path.join(PNG_DIR, f"newt-{expr}.png")
        if not os.path.exists(path):
            raise SystemExit(f"Newt drawing missing: {path}. Set RM_NEWT to the folder with "
                             "newt-<expression>.png (see tools/kilonova-engine/README.md).")
        _RAW[expr] = _read_png(path)
    return _RAW[expr]


def _surface_image(img, px):
    surf = skia.Surface(px, px)
    c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    c.drawImageRect(img, skia.Rect(0, 0, px, px), LINEAR)
    return surf.makeImageSnapshot()


def _sized(expr, px):
    """The drawing pre-scaled to about px pixels (cached). Halving first keeps the downscale smooth."""
    px = max(32, int(math.ceil(px / 16.0)) * 16)
    key = (expr, px)
    if key not in _SIZED:
        img = _load(expr); w = img.width()
        while w // 2 >= px:
            w //= 2; img = _surface_image(img, w)
        _SIZED[key] = _surface_image(img, px)
    return _SIZED[key]


def draw(c, x, cy, s, expr="calm", flip=False, squash=0.0):
    """Draw Newt with its body centre at (x, cy). s = 1 gives a body radius of BODY_R design pixels."""
    expr = expr if expr in EXPRESSIONS else "calm"
    k = BODY_R * s / R
    img = _sized(expr, SPRITE * k * OS * 1.15)   # a little extra resolution for the camera push-in
    c.save(); c.translate(x, cy)
    c.scale((-1.0 if flip else 1.0) * (1 + squash), 1 - squash)
    c.drawImageRect(img, skia.Rect(-CX * k, -CY * k, (SPRITE - CX) * k, (SPRITE - CY) * k), LINEAR)
    c.restore()


def expression(a, t):
    """Newt's expression at time t: the latest explicit expr, else mapped from pose/emotion."""
    st = dict(expr=a.d.get("expr"), pose=a.base["pose"], emotion=a.base["emotion"], face=a.base["face"]); tb = a.sh.t0
    for b in a.beats:
        if t < b["t"]:
            break
        tb = b["t"]
        if ("pose" in b or "emotion" in b) and "expr" not in b:
            st["expr"] = None
        for key in ("expr", "pose", "emotion", "face"):
            if key in b:
                st[key] = b[key]
    expr = st["expr"] or FROM_POSE.get(st["pose"]) or FROM_EMOTION.get(st["emotion"], "calm")
    return expr, st["face"], tb


def actor_draw(a, c, t):
    """Stands in for Actor.draw when the cast look has kind == "newt"."""
    sh = a.sh; t0, t1 = sh.t0, sh.t1
    expr, face, tb = expression(a, t)
    x = a.x
    if a.walk:
        u = K(t, t0 + .1, max(.5, (t1 - t0) - .4)); x = lerp(a.walk[0], a.walk[1], ease(u))
    elif a.enter:
        u = K(t, t0, 1.1); x0 = -260 if a.enter == "left" else W + 260; x = lerp(x0, a.x, ease_out(u))
    if a.exit:
        u = K(t, t1 - 1.1, 1.0); x1 = -300 if a.exit == "left" else W + 300
        if u > 0:
            x = lerp(x, x1, u * u)
    bob = 7 * math.sin(t * 1.7 + a.ph)                       # slow float
    if a.mouth_at(t) == "open":
        bob -= 3                                             # tiny lift while Newt "speaks"
    sq = .05 * math.sin(K(t, t0, .26) * math.pi) + (.05 * math.sin(K(t, tb, .26) * math.pi) if tb > t0 else 0)
    cy = a.y - LIFT * a.s + bob * a.s
    if sh.dark_ok:                                           # soft floor shadow
        w_ = 70 * a.s
        c.drawOval(skia.Rect(x - w_, a.y - 12 * a.s, x + w_, a.y + 12 * a.s), fp((0, 0, 0), 70, blur=8))
    draw(c, x, cy, a.s, expr, flip=face <= -0.5, squash=sq)
    a.head = (x, cy - 0.3 * BODY_R * a.s)
