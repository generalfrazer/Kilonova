"""Video tapes, recorders and a 1970s living room for Kilonova.

Installed into tools/reachmora/engine/tapes.py by tools/kilonova-engine/apply.py.
Drawn from scratch: plain cassettes and unbranded recorders, sized from published
measurements. Names appear as plain lettering, never as logos (CLAUDE.md rules 10-12).
Betamax is always orange and VHS is always teal, so every picture and chart reads the same way.

In story.json:  {"kind": "tapes", "scene": "pair", "s": [18, 19], "size_at": "wider"}
All shared fields work too (labels, stamp, tag, lower_third, chars such as Newt).

scene    what it shows                                       extra fields (every *_at is a cue)
room     a 1970s living room: TV, recorder, wall clock       show: show|movie|snow|game, rec_at, play_at, missed_at
pair     the two cassettes at true relative size             beta_at, vhs_at, size_at, book_at, hours_at (1 hour), hours2_at (2 hours), same_at (tape width)
misfit   a cassette that doesn't fit the other machine       try_at
reels    tape running from reel to reel                      half_at (half speed), plain: true (no caption)
hours    recording-time race, drawn to scale                 steps: [{"who": beta|vhs, "hours", "text", "at"}]
picture  the same picture from both machines                 zoom_at, soft: true (second one a little less sharp), names: [left, right]
family   companies gathering around each format              beta, vhs (counts), beta_at, vhs_at
solo     one machine, partners looking on                    join_at, back_at
supply   machines going out from one factory to partners     go_at
factory  monthly capacity, one box = 5,000 machines          beta, vhs (thousands), beta_at, vhs_at
share    each year's new machines, split by format           years: [{"year", "beta", "at"}]
shelf    a rental store's shelf filling with one format      steps: [{"beta": 0-1, "at"}]
growth   Betamax machines made per year, 1975 to 1984        vhs_at (adds VHS on the same scale), best_at, fall_at (1985 to 1988), still: true (columns already up)
three00  300 VHS machines for one Betamax                    fill_at
court    a courthouse and a five-to-four vote                vote_at
finish   a line of years                                     start, end, step, marks: [{"year", "text", "at", "who"}]

New icons for icon/counter/props: beta, vhs, vcr, remote, disc, stream, football, partners, shelf, repeat, factory2.
"""
import math
import random

import skia

from .kit import *
from .props import ICONS, arrow

ORANGE, TEAL, MUSTARD, COCOA, CREAMY, AVOCADO = '#E07A35', '#2F9C95', '#E3A63A', '#3A231B', '#F6E9CF', '#8A9645'
SHELL, SHELL_L, WOOD, WOOD_D = '#2A2C36', '#454957', '#9A5F35', '#6B3F22'
TAU = 2 * math.pi
WHO = dict(beta=(ORANGE, "BETAMAX"), vhs=(TEAL, "VHS"))
# Machines made per year in thousands (research.md, section 4)
MADE = {1975: (20, 0), 1976: (175, 110), 1977: (424, 339), 1978: (594, 878), 1979: (851, 1336), 1980: (1489, 2922), 1981: (3020, 6478),
        1982: (3717, 9417), 1983: (4572, 13645), 1984: (6042, 23464), 1985: (3387, 40977), 1986: (1106, 29553), 1987: (669, 39767), 1988: (148, 44761)}


def _full(c, paint): c.drawRect(skia.Rect(-900, -700, W + 900, H + 700), paint)


def note(c, s, x, y, size, v=CREAMY, a=1.0, align='center', max_w=900, stroke=0):
    label(c, s, x, y, fit_size(s, size, max_w), v, align=align, skew=-.05, alpha=a, stroke=stroke)


# ------------------------------------------------------------------ parts
def cassette(c, x, y, s, who, t=0.0, fill=.5, rot=0.0, text=True, lw=LW):
    """A plain cassette from above. Real proportions: Betamax 15.6 x 9.6 cm, VHS 18.7 x 10.2 cm. s = pixels per cm."""
    w, h = (15.6, 9.6) if who == "beta" else (18.7, 10.2); col_, name = WHO[who]; k = max(1.2, min(lw, s * .3))
    c.save(); c.translate(x, y); c.rotate(rot); X, Y = w * s / 2, h * s / 2
    rect(c, -X, -Y, X, Y, SHELL, k * 1.2, r=.5 * s); line(c, -X + .5 * s, -Y + .75 * s, X - .5 * s, -Y + .75 * s, k * .7, SHELL_L)
    rect(c, -X + .9 * s, -.2 * s, X - .9 * s, Y - .8 * s, col_, k * .8, r=.3 * s)
    yy = -Y + 2.6 * s
    if who == "vhs":  # two windows, one per reel
        for sx, f in ((-1, fill), (1, 1 - fill)): _window(c, sx * w * .25 * s, yy, 2.6 * s, 1.35 * s, s, f, t, k)
    else:
        _window(c, 0, yy, 5.4 * s, 1.35 * s, s, fill, t, k, two=True)
    if text: label(c, name, 0, Y - 1.75 * s, fit_size(name, 2.5 * s, (w - 3) * s), CREAMY, align='center', skew=0)
    c.restore()


def _window(c, x, y, a, b, s, f, t, k, two=False):
    c.save(); c.translate(x, y); p = rect(c, -a, -b, a, b, '#11131A', k * .8, r=.4 * s); c.save(); c.clipPath(p, True)
    for hx_, q in (((-a * .62, f), (a * .62, 1 - f)) if two else ((0, f),)):
        c.drawCircle(hx_, 0, (1.1 + 1.9 * math.sqrt(max(0, q))) * s, fp('#5A3A2A')); c.drawCircle(hx_, 0, .85 * s, fp('#F4F1E6'))
        for i in range(3): r = t * 1.6 + i * TAU / 3; line(c, hx_, 0, hx_ + .7 * s * math.cos(r), .7 * s * math.sin(r), max(1, .22 * s), INK)
    c.restore(); c.drawPath(p, ink(k * .8)); c.restore()


def recorder(c, x, y, s=1.0, who=None, rec=False, t=0.0, slot=0.0, clock_="12:00"):
    """An unbranded front-loading recorder, about 620 px wide at s = 1. (x, y) = center."""
    c.save(); c.translate(x, y); c.scale(s, s); w = LW / max(.45, s) if s < 1 else LW; stripe = WHO[who][0] if who else MUSTARD
    rect(c, -310, -78, 310, 78, '#C9CCD2', w, r=12); rect(c, -310, 20, 310, 78, WOOD, w, r=8); rect(c, -310, 8, 310, 24, stripe, w * .7)
    rect(c, -282, -54, 60, -8, '#15171E', w, r=6)
    if slot > 0: rect(c, -272, -48, 50, -14, stripe, w * .6, r=3)
    rect(c, 88, -54, 210, -8, '#15171E', w, r=6); label(c, clock_, 149, -17, 38, '#7CF2C4', align='center', skew=0)
    circ(c, 258, -31, 20, RED if rec and (t * 1.6) % 1 < .62 else '#6E2226', w * .8)
    for i in range(5): rect(c, -270 + i * 66, 38, -218 + i * 66, 64, CREAMY, w * .7, r=5)
    c.restore()


def screen(c, x, y, w, h, show, t, a=1.0):
    """What's on TV: our own little programs."""
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2), 34, 34)); c.save(); c.clipPath(p, True)
    c.drawPath(p, fp('#11131A')); c.translate(x, y); k = w / 520
    if show == "show":
        c.drawRect(skia.Rect(-w, -h, w, h), fp('#7DB8D8')); c.drawCircle(150 * k, -90 * k, 46 * k, fp('#F9D65C'))
        poly(c, [(-300 * k, 170 * k), (-120 * k, -20 * k), (40 * k, 170 * k)], '#5B8F57', 4); poly(c, [(-60 * k, 170 * k), (110 * k, 30 * k), (320 * k, 170 * k)], '#77A85E', 4)
        u = (t * 60) % 700 - 350; poly(c, [((u - 60) * k, 120 * k), ((u + 60) * k, 120 * k), ((u + 40) * k, 150 * k), ((u - 40) * k, 150 * k)], RED, 4); poly(c, [(u * k, 20 * k), ((u + 50) * k, 108 * k), (u * k, 108 * k)], CREAMY, 4)
    elif show == "movie":
        c.drawRect(skia.Rect(-w, -h, w, h), fp('#1B2350')); c.drawCircle(-120 * k, -70 * k, 60 * k, fp('#F4F1E6'))
        for i in range(9): bh = (70 + (i * 53) % 110) * k; c.drawRect(skia.Rect((-270 + i * 62) * k, h / 2 - bh, (-216 + i * 62) * k, h / 2), fp('#0B0E22'))
        for yy in (-1, 1): c.drawRect(skia.Rect(-w, yy * h / 2 - (34 * k if yy > 0 else 0), w, yy * h / 2 + (34 * k if yy < 0 else 0)), fp('#000000'))
    elif show == "game":
        c.drawRect(skia.Rect(-w, -h, w, h), fp('#4E8B4B'))
        for i in range(-4, 5): line(c, i * 66 * k, -h / 2, i * 66 * k, h / 2, 5 * k, '#FFFFFF', 200)
        for i in range(10): q = t * 1.3 + i * 1.7; circ(c, (-210 + (i * 97) % 420 + 24 * math.sin(q)) * k, (-110 + (i * 61) % 220 + 14 * math.cos(q)) * k, 17 * k, ORANGE if i % 2 else CREAMY, 4 * k)
        c.save(); c.translate(120 * k * math.sin(t * .9), -20 * k + 40 * k * math.cos(t * 1.1)); c.scale(.16 * k, .16 * k); _ic_football(c, t, {}); c.restore()
    elif show == "snow":
        rng = random.Random(int(t * 12)); c.drawRect(skia.Rect(-w, -h, w, h), fp('#6C7078'))
        for _ in range(260): q = rng.uniform(5, 26); xx, yy = rng.uniform(-w / 2, w / 2), rng.uniform(-h / 2, h / 2); c.drawRect(skia.Rect(xx, yy, xx + q, yy + 5), fp(rng.choice(('#FFFFFF', '#2A2C36', '#B9BDC4')), 170))
    c.restore(); c.drawPath(p, fp('#FFFFFF', 0)); c.drawPath(p, ink(LW * 1.2))


def tv(c, x, y, s, show, t):
    c.save(); c.translate(x, y); c.scale(s, s); line(c, -30, -232, -130, -330, 9); line(c, 30, -232, 130, -330, 9)
    rect(c, -390, -232, 390, 210, WOOD, LW * 1.3, r=26); rect(c, -360, -204, 220, 182, CREAMY, LW, r=34); screen(c, -70, -11, 520, 340, show, t)
    for yy in (-130, -30): circ(c, 304, yy, 40, '#C9CCD2', LW); a = t * .1 + yy; line(c, 304, yy, 304 + 26 * math.cos(a), yy + 26 * math.sin(a), LW)
    for i in range(6): line(c, 262, 60 + i * 20, 346, 60 + i * 20, 7, WOOD_D)
    c.restore()


def stripes(c, x, y, r0, w, a=255, cols=(ORANGE, MUSTARD, CREAMY, AVOCADO)):
    """A 1970s wall stripe: straight in from the left, then curving up."""
    for i, v in enumerate(cols):
        r = r0 + i * w; p = skia.Path(); p.moveTo(-900, y + r); p.lineTo(x, y + r); p.arcTo(skia.Rect(x - r, y - r, x + r, y + r), 90, -90, False); p.lineTo(x + r, -900); q = ink(w + 1, v, a); q.setStrokeCap(skia.Paint.kButt_Cap); c.drawPath(p, q)


def bg_cocoa(c):
    """Warm brown with faded wall stripes: the look of this story's charts."""
    _full(c, sp(radial(960, 480, 1350, [hx('#6A3E2C'), hx('#4A2B20'), hx('#24140F')], [0, .55, 1]))); stripes(c, 1560, 60, 330, 62, 34)


def tabletop(c, y=700):
    _full(c, fp('#E9C98F')); stripes(c, 1420, -80, 420, 74, 235); c.drawRect(skia.Rect(-900, y, W + 900, H + 700), fp(WOOD)); line(c, -900, y, W + 900, y, LW * 1.2)
    for i in range(6): line(c, -300 + i * 420 + (i % 2) * 90, y + 60 + (i * 67) % 260, 40 + i * 420, y + 60 + (i * 67) % 260, 5, WOOD_D, 150)


# ------------------------------------------------------------------ icons (about 300 px wide around 0,0)
def _ic_vcr(c, t, o): recorder(c, 0, 0, .52, o.get("who"), True, t)


def _ic_remote(c, t, o):
    c.save(); c.rotate(18); rect(c, -56, -150, 56, 150, SHELL, LW * 1.2, r=22); circ(c, 0, -100, 22, RED, LW * .8)
    for i in range(9): circ(c, -30 + (i % 3) * 30, -36 + (i // 3) * 46, 11, CREAMY, LW * .5)
    c.restore()


def _ic_disc(c, t, o):
    circ(c, 0, 0, 140, '#D5DAE4', LW * 1.2)
    for i, v in enumerate(('#F2B8C6', '#F6D77A', '#A9DDC8', '#9CC8FF')): p = skia.Path(); p.moveTo(0, 0); p.arcTo(skia.Rect(-128, -128, 128, 128), 200 + i * 22 + 8 * math.sin(t), 22, False); p.close(); c.drawPath(p, fp(v, 190))
    circ(c, 0, 0, 46, CREAMY, LW); circ(c, 0, 0, 18, COCOA, LW * .8)


def _ic_stream(c, t, o):
    rect(c, -160, -110, 160, 80, SHELL, LW * 1.2, r=14); rect(c, -142, -92, 142, 62, '#31507E', LW * .7, r=6); poly(c, [(-34, -66), (54, -15), (-34, 36)], CREAMY, LW); line(c, -70, 122, 70, 122, LW * 2); line(c, 0, 80, 0, 122, LW * 2)


def _ic_football(c, t, o):
    c.save(); c.rotate(-28); p = skia.Path(); p.moveTo(-150, 0); p.cubicTo(-80, -112, 80, -112, 150, 0); p.cubicTo(80, 112, -80, 112, -150, 0); p.close(); shape(c, p, '#9A4F28', LW * 1.2)
    line(c, -58, 0, 58, 0, LW * 1.4, CREAMY)
    for i in range(5): line(c, -46 + i * 23, -18, -46 + i * 23, 18, LW * 1.1, CREAMY)
    c.restore()


def _ic_partners(c, t, o):
    pts = [(0, 0)] + [(118 * math.cos(i * TAU / 5 - 1.57), 118 * math.sin(i * TAU / 5 - 1.57)) for i in range(5)]
    for q in pts[1:]: line(c, 0, 0, *q, LW * 1.4)
    for i, q in enumerate(pts): circ(c, *q, 46 if i == 0 else 34, TEAL if i == 0 else CREAMY, LW)


def _ic_shelf(c, t, o):
    rect(c, -160, -150, 160, 150, WOOD, LW * 1.2, r=6)
    for j in range(3):
        for i in range(9): rect(c, -144 + i * 32, -138 + j * 98, -116 + i * 32, -56 + j * 98, ORANGE if (i, j) in ((2, 0), (6, 1)) else TEAL, LW * .6)
        line(c, -156, -52 + j * 98, 156, -52 + j * 98, LW)


def _ic_repeat(c, t, o):
    for a in (20, 200): p = skia.Path(); p.addArc(skia.Rect(-120, -120, 120, 120), a, 130); c.drawPath(p, ink(LW * 5)); c.drawPath(p, ink(LW * 3, ORANGE))
    for a in (150, 330): q = math.radians(a); x, y = 120 * math.cos(q), 120 * math.sin(q); c.save(); c.translate(x, y); c.rotate(a + 90); poly(c, [(0, -44), (52, 0), (0, 44)], ORANGE, LW); c.restore()


def _ic_factory(c, t, o):
    for i, x in enumerate((-110, -50)): rect(c, x, -140, x + 34, 0, '#B05A3C', LW); [c.drawCircle(x + 17 + 8 * math.sin(t + j), -160 - j * 30, 16 + j * 5, fp(CREAMY, 170 - j * 45)) for j in range(3)]
    poly(c, [(-150, 130), (-150, -20), (-70, 20), (-70, -20), (10, 20), (10, -20), (90, 20), (90, -20), (150, 10), (150, 130)], o.get("fill", MUSTARD), LW * 1.2)
    for i in range(4): rect(c, -122 + i * 66, 52, -84 + i * 66, 92, COCOA, LW * .7)


ICONS.update(beta=lambda c, t, o: cassette(c, 0, 0, 17, "beta", t), vhs=lambda c, t, o: cassette(c, 0, 0, 17, "vhs", t), vcr=_ic_vcr, remote=_ic_remote, disc=_ic_disc, stream=_ic_stream,
             football=_ic_football, partners=_ic_partners, shelf=_ic_shelf, repeat=_ic_repeat, factory2=_ic_factory)


def make_kind(Shot, Actor):
    """Built this way so shots.py can register the kind without a circular import."""

    class Tapes(Shot):
        kind = "tapes"; vig = .4

        def __init__(self, *a):
            super().__init__(*a); sp_ = self.spec; self.scene = sp_.get("scene", "pair"); self.setname = None; self.night = False; self.dark_ok = False
            if not hasattr(self, "d_" + self.scene): raise SystemExit(f"shot {self.sh['k']}: unknown tapes scene '{self.scene}'")
            for d in sp_.get("chars", []): self.actors.append(Actor(self, d, d.get("x", 1600), d.get("y", 1040), d.get("s", .7), d.get("face", -.6)))
            self.q = {k[:-3]: self.cue(sp_[k]) for k in sp_ if k.endswith("_at")}
            for key in ("steps", "marks", "years"): setattr(self, key, [dict(d, t=self.cue(d.get("at"), .1 + .3 * i)) for i, d in enumerate(sp_.get(key, []))])
            self.events += [("pop", d["t"]) for d in self.steps + self.marks + self.years]
            soft = {"half", "zoom", "play", "fall", "go", "missed"}
            for k, q in self.q.items():
                if k not in soft: self.events.append(("tick" if k in ("rec", "try", "fill", "vote", "book") else "pop", q))

        def light_on(self): return False

        def on(self, key, t, d=.5, default=1.0):
            return default if key not in self.q else ease_out(K(t, self.q[key], d))

        def label_x(self): return super().label_x() if self.actors else 960
        def default_zoom(self): return 1.04
        def build_bg(self, c): self.info = {}; getattr(self, "b_" + self.scene, bg_cocoa)(c)

        def world(self, c, t):
            self.draw_bg(c); getattr(self, "d_" + self.scene)(c, t)
            for a in self.actors: a.draw(c, t)
            self.world_props(c, t)

        # --- room
        def b_room(self, c):
            _full(c, fp('#EBCF9B')); stripes(c, 1240, 40, 300, 84)
            c.drawRect(skia.Rect(-900, 880, W + 900, H + 700), fp('#A9562E')); line(c, -900, 880, W + 900, 880, LW * 1.2)
            for i in range(60): x, y = -100 + (i * 137) % 2200, 910 + (i * 53) % 170; line(c, x, y, x + 14, y - 12, 5, '#C4713F')
            rect(c, 330, 760, 1330, 900, WOOD, LW * 1.3, r=8)
            for x in (380, 1250): line(c, x, 900, x - 8, 960, LW * 2.6)
            line(c, 1610, 380, 1610, 940, LW * 2.4); poly(c, [(1520, 400), (1700, 400), (1660, 230), (1560, 230)], ORANGE, LW * 1.2); rect(c, 1540, 936, 1680, 960, COCOA, LW, r=8)

        def d_room(self, c, t):
            show = self.spec.get("show", "show"); m = self.on("missed", t, .3, 0); p = self.on("play", t, .3, 0)
            if m > 0: show = "snow"
            if p > 0: show = self.spec.get("play", "show")
            tv(c, 830, 420, .9, show, t)
            if self.spec.get("vcr", True): rec = "rec" in self.q and t > self.q["rec"] and p == 0; recorder(c, 760, 690, .9, self.spec.get("who"), rec, t, 1 if ("rec" in self.q and t > self.q["rec"]) else 0, self.spec.get("clock", "8:00"))
            x, y = 210, 250; circ(c, x, y, 104, CREAMY, LW * 1.4)
            for i in range(12): a = i * TAU / 12; line(c, x + 82 * math.cos(a), y + 82 * math.sin(a), x + 94 * math.cos(a), y + 94 * math.sin(a), 6)
            u = (t - self.t0) * .35; line(c, x, y, x + 72 * math.sin(u * 6), y - 72 * math.cos(u * 6), LW * 1.1); line(c, x, y, x + 46 * math.sin(4.19 + u * .5), y - 46 * math.cos(4.19 + u * .5), LW * 1.7)

        # --- pair
        def b_pair(self, c): tabletop(c, 720)

        def d_pair(self, c, t):
            s = 40; only = self.spec.get("only"); b, v, z, bk, hr, sm = self.on("beta", t), self.on("vhs", t), self.on("size", t, .5, 0), self.on("book", t, .5, 0), self.on("hours", t, .5, 0), self.on("same", t, .5, 0); y = 400
            if only == "beta":
                x = 640; self._drop(c, x, y, s, "beta", b, t)
                if bk > 0:
                    c.save(); c.translate(1330, y); c.scale(bk, bk); c.scale(.95, 1.42); rect(c, -216, -209, 216, 209, '#C94B3B', LW * 1.2, r=6); rect(c, -216, -209, -180, 209, '#8E2F25', LW); rect(c, -140, -150, 180, -50, CREAMY, LW)
                    for i in range(2): line(c, -110, -116 + i * 34, 150 - i * 70, -116 + i * 34, 7, '#8A7A5C')
                    c.drawCircle(20, 70, 62, fp(MUSTARD)); c.drawCircle(20, 70, 62, ink(LW)); c.restore(); note(c, "PAPERBACK BOOK", 1330, 830, 80, CREAMY, bk, stroke=12, max_w=560)
                return
            xb, xv = 520, 1370; self._drop(c, xb, y, s, "beta", b, t); self._drop(c, xv, y, s, "vhs", v, t)
            for who, x, w, k, txt in (("beta", xb, 15.6, z if b else 0, "15.6 CM (6.1 IN)"), ("vhs", xv, 18.7, z, "18.7 CM (7.4 IN)")):
                if k > 0:
                    q = w * s / 2 * k; line(c, x - q, 660, x + q, 660, 10, CREAMY); [line(c, x + e * q, 636, x + e * q, 684, 10, CREAMY) for e in (-1, 1)]; note(c, txt, x, 800, 88, CREAMY, k, stroke=14, max_w=700)
            for x, n, i in ((xb, 1, 0), (xv, 2, 1)):
                k = K(t, self.q.get("hours2" if i else "hours", 1e9), .4)
                if k > 0: note(c, f"{n} HOUR" + ("S" if n > 1 else ""), x, 850, 150 * back(k, 1.3), '#FFD98A' if n == 1 else '#9FE6DF', stroke=18, max_w=720)
            if sm > 0:
                for x in (xb, xv): c.drawRect(skia.Rect(x - 300 * sm, 690, x + 300 * sm, 741), fp('#5A3A2A')); c.drawRect(skia.Rect(x - 300 * sm, 690, x + 300 * sm, 741), ink(LW)); line(c, x - 290 * sm, 700, x + 290 * sm, 700, 4, '#8A6450')
                note(c, "SAME TAPE WIDTH: 12.7 MM (1/2 IN)", 945, 880, 84, CREAMY, sm, stroke=14, max_w=1500)

        def _drop(self, c, x, y, s, who, k, t):
            if k > 0: cassette(c, x, y - 500 * (1 - k), s, who, t * .5, .75, -3 * (1 - k))

        # --- misfit
        def b_misfit(self, c): tabletop(c, 760)

        def d_misfit(self, c, t):
            f = self.q.get("try", self.t0 + .4); recorder(c, 1250, 560, 1.35, "beta", False, t); u = K(t, f, .45); b = K(t, f + .45, .5)
            x = lerp(420, 640, ease(u)) - 90 * math.sin(math.pi * .5 * b) if u else 420; shakex = 7 * math.sin(t * 60) * (1 - b) if 0 < b < 1 else 0
            cassette(c, x + shakex, 520, 30, "vhs", 0, .7, -4 * b)
            note(c, "VHS TAPE", 420, 880, 80, '#9FE6DF', stroke=13); note(c, "BETAMAX MACHINE", 1250, 880, 80, '#FFD98A', stroke=13)
            if b > 0: k = back(b, 1.6); c.save(); c.translate(960, 250); c.scale(k, k); [line(c, -80 * e, -80, 80 * e, 80, 46) for e in (-1, 1)]; [line(c, -80 * e, -80, 80 * e, 80, 30, RED) for e in (-1, 1)]; c.restore()

        # --- reels
        def d_reels(self, c, t):
            h = self.q.get("half", 1e9); v0 = 1.9; ph = v0 * (min(t, h) - self.t0) + v0 / 2 * max(0, t - h); k = K(t, h, .3); f = min(.8, .12 + ph * .035)
            rL, rR = 95 + 175 * math.sqrt(1 - f), 95 + 175 * math.sqrt(f); y = 400; xl, xr = 520, 1400
            for x, r in ((xl, rL), (xr, rR)):
                circ(c, x, y, r, '#5A3A2A', LW * 1.2)
                for q in range(100, int(r) - 6, 20): c.drawCircle(x, y, q, ink(3, '#7A5442'))
                circ(c, x, y, 82, CREAMY, LW)
                for i in range(3): a = ph * 1.3 + i * TAU / 3; line(c, x, y, x + 60 * math.cos(a), y + 60 * math.sin(a), 20)
            by = 760; line(c, xl - rL + 14, y + 60, 330, by, 16); line(c, xr + rR - 14, y + 60, 1590, by, 16); rect(c, 330, by - 30, 1590, by + 30, '#7A4E38', LW)
            for i in range(-1, 22):  # marks on the moving tape
                x = 330 + ((i * 63 + ph * 150) % 1323); 
                if x < 1580: line(c, x, by - 20, x, by + 20, 7, '#C99B7E')
            for x in (330, 1590): circ(c, x, by, 44, '#C9CCD2', LW * 1.2)
            if self.spec.get("plain"): return
            note(c, "FULL SPEED", 960, 910, 100, CREAMY, 1 - k, stroke=15); note(c, "HALF SPEED = 2 HOURS", 960, 910, 110, '#FFD98A', k, stroke=16, max_w=1500)

        # --- hours
        def d_hours(self, c, t):
            x0, w = 520, 205  # pixels per hour
            for i in range(7): x = x0 + i * w; line(c, x, 230, x, 800, 5 if i else 10, CREAMY, 110 if i else 255); note(c, f"{i} H", x, 880, 66, CREAMY)
            for who, y in (("beta", 370), ("vhs", 640)):
                col_, name = WHO[who]; note(c, name, 270, y + 28, 92, col_ if who == "beta" else '#5CCBC3', stroke=13, max_w=400); val = 0; txt = ""
                for d in self.steps:
                    if d["who"] == who and t >= d["t"]: val = lerp(val, d["hours"], ease_out(K(t, d["t"], .6))); txt = d.get("text", "")
                if val > 0: rect(c, x0, y - 75, x0 + val * w, y + 75, col_, LW * 1.2, r=10); note(c, txt, x0 + 28, y + 26, 74, CREAMY, align='left', stroke=11, max_w=max(170, val * w - 50))

        # --- picture
        def b_picture(self, c): tabletop(c, 830)

        def d_picture(self, c, t):
            tv(c, 510, 500, 1.02, "show", t); tv(c, 1410, 500, 1.02, "show", t); z = self.on("zoom", t, .5, 0)
            if self.spec.get("soft"):  # a faint double image: a little less detail, exaggerated for the eye
                for dx, a in ((9, 110), (-9, 80)): c.saveLayerAlpha(None, a); screen(c, 1410 - 70 * 1.02 + dx, 500 - 11 * 1.02, 520 * 1.02, 340 * 1.02, "show", t); c.restore()
            nm = self.spec.get("names", ["BETAMAX", "VHS"]); note(c, nm[0], 510, 935, 100, '#FFD98A', stroke=15); note(c, nm[1], 1410, 935, 100, '#FFD98A' if self.spec.get("soft") else '#9FE6DF', stroke=15)
            if z > 0: k = back(z, 1.4); c.save(); c.translate(960, 480); c.scale(k, k); circ(c, 0, 0, 104, RED, LW * 1.3); note(c, "?", 0, 60, 180, '#FFFFFF'); c.restore()

        # --- family
        def d_family(self, c, t):
            for who, x, n in (("beta", 500, self.spec.get("beta", 12)), ("vhs", 1390, self.spec.get("vhs", 40))):
                k = K(t, self.q.get(who, self.t0 + .2), 1.4)
                if k <= 0: continue
                col_, name = WHO[who]; m = int(math.ceil(n * k)); y = 440
                for i in range(m):
                    ring_, base, cnt = (0, 0, 12) if i < 12 else (1, 12, 28); r = 190 if ring_ == 0 else 300; a = (i - base) * TAU / cnt - 1.57 + t * .05 * (1 if ring_ == 0 else -1)
                    px, py = x + r * math.cos(a), y + r * math.sin(a); line(c, x, y, px, py, 4, CREAMY, 90); circ(c, px, py, 27 if ring_ else 33, shade(col_, 1.25), LW * .8)
                circ(c, x, y, 112, col_, LW * 1.3); note(c, name, x, y + 20, 62, CREAMY, stroke=10, max_w=205); note(c, f"{m} COMPANIES" if k >= 1 else str(m), x, 890, 100, CREAMY, stroke=15, max_w=700)

        # --- solo: one maker and several partners
        def d_solo(self, c, t):
            j = self.on("join", t, .6, 0); r = self.on("back", t, .7, 0); recorder(c, 960, 330, .95, "beta", False, t); note(c, "SONY, 1974", 960, 520, 84, '#FFD98A', stroke=13)
            for i in range(3):
                x = 480 + i * 480; y = 780 - 40 * j + 70 * r; line(c, x, y - 78, lerp(x, 960, .45), lerp(y, 420, .45), 8, CREAMY, 190 * j * (1 - r)) if j > 0 else None
                c.save(); c.translate(x, y); c.scale(.5, .5); _ic_factory(c, t, {"fill": ['#C9CCD2', '#D9B48A', '#B9C58A', '#D99A84'][i]}); c.restore()
                if r > 0: note(c, "?", x + 110, y, 90, CREAMY, r, stroke=12)

        # --- supply
        def d_supply(self, c, t):
            g = self.q.get("go", self.t0 + .5); x, y = 370, 480; c.save(); c.translate(x, y); c.scale(1.15, 1.15); _ic_factory(c, t, {"fill": TEAL}); c.restore(); note(c, "JVC", x, 780, 110, '#9FE6DF', stroke=15)
            for i in range(3):
                px, py = 1530, 220 + i * 280; line(c, x + 200, y + 30, px - 130, py, 9, CREAMY, 120); c.save(); c.translate(px, py); c.scale(.55, .55); _ic_factory(c, t, {"fill": ['#C9CCD2', '#D9B48A', '#B9C58A'][i]}); c.restore()
                note(c, "PARTNER", px, py + 130, 56, CREAMY, stroke=10)
                if t > g: u = ((t - g) * .42 + i * .27) % 1; recorder(c, lerp(x + 230, px - 160, u), lerp(y + 20, py - 10, u), .34, "vhs", False, t)

        # --- factory
        def d_factory(self, c, t):
            for who, x, n in (("beta", 500, self.spec.get("beta", 65)), ("vhs", 1400, self.spec.get("vhs", 100))):
                k = K(t, self.q.get(who, self.t0 + .3), 1.3); m = int(round(n / 5 * k)); base = 730
                for i in range(m): row, cl = divmod(i, 5); recorder(c, x - 272 + cl * 136, base - row * 118, .205, who, False, t)
                line(c, x - 360, base + 40, x + 360, base + 40, LW * 1.4, CREAMY)
                if k > 0: note(c, f"{int(n * k):,},000 A MONTH" if k > .02 else "", x, 880, 88, CREAMY, stroke=14, max_w=760); note(c, self.spec.get(who + "_text", WHO[who][1]), x, 985, 72, '#FFD98A' if who == "beta" else '#9FE6DF', stroke=12, max_w=780)
            note(c, self.spec.get("title", "1 BOX = 5,000 MACHINES"), 960, 110, 60, CREAMY, stroke=9)

        # --- share
        def d_share(self, c, t):
            n = len(self.years); step = 1500 / max(1, n)
            for i, d in enumerate(self.years):
                k = K(t, d["t"], .5)
                if k <= 0: continue
                x = 960 + (i - (n - 1) / 2) * step; h, y1 = 560, 800; w = min(250, step * .3); b = h * d["beta"] / 100; u = ease_out(k)
                rect(c, x - w, y1 - h * u, x + w, y1, TEAL, LW * 1.3); rect(c, x - w, y1 - b * u, x + w, y1, ORANGE, LW * 1.3)
                if k >= 1: note(c, f"{d['beta']}%", x, y1 - b / 2 + 40, 118 if b > 130 else 80, CREAMY, stroke=15); note(c, f"{100 - d['beta']}%", x, y1 - b - (h - b) / 2 + 40, 118, CREAMY, stroke=15)
                note(c, str(d["year"]), x, 915, 104, CREAMY, k, stroke=14)
            note(c, "BETAMAX", 480, 130, 76, ORANGE, stroke=12); note(c, "VHS", 800, 130, 76, '#5CCBC3', stroke=12); note(c, "share of the two formats", 1330, 126, 52, CREAMY, stroke=9)

        # --- shelf
        def b_shelf(self, c):
            _full(c, fp('#E9C98F')); stripes(c, 1700, -160, 300, 74, 225); c.drawRect(skia.Rect(-900, 940, W + 900, H + 700), fp('#A9562E')); line(c, -900, 940, W + 900, 940, LW * 1.2)

        def d_shelf(self, c, t):
            x0, x1, y0 = 250, 1670, 130; rect(c, x0 - 30, y0 - 30, x1 + 30, 960, WOOD_D, LW * 1.4, r=8); b = self.spec.get("beta", .5); cols, rows = 26, 4; order = list(range(cols * rows)); random.Random(5).shuffle(order); lim = {}
            for d in self.steps:
                if t >= d["t"]: b = lerp(b, d["beta"], ease(K(t, d["t"], 1.4)))
            for r_, i in enumerate(order): lim[i] = r_ / len(order) < b
            wd = (x1 - x0) / cols
            for i in range(cols * rows):
                r_, cl = divmod(i, cols); x = x0 + cl * wd; y = y0 + r_ * 200; h = 150 if lim[i] else 162
                rect(c, x + 5, y + 176 - h, x + wd - 5, y + 176, ORANGE if lim[i] else TEAL, LW * .8, r=3); rect(c, x + 13, y + 176 - h + 24, x + wd - 13, y + 176 - h + 84, CREAMY, LW * .5)
                if cl == 0: rect(c, x0 - 28, y + 176, x1 + 28, y + 194, WOOD, LW)

        # --- growth
        def d_growth(self, c, t):
            v, f = self.on("vhs", t, 1.2, 0), self.on("fall", t, 1.2, 0); top = 6500 if v == 0 else lerp(6500, 24500, ease(v)); x0, base, h = 190, 850, 610
            yrs = [y for y in MADE if y <= 1984]; n = lerp(10, 14, ease(f)); step = 1580 / n; g0 = -99 if self.spec.get("still") else self.q.get("go", self.t0 + .2)
            line(c, x0 - 20, base, 1790, base, LW * 1.6, CREAMY)
            for i, y in enumerate(list(MADE) if f > 0 else yrs):
                b, a = MADE[y]; x = x0 + (i + .5) * step; u = ease_out(K(t, g0 + i * .16, .5)) * (f if y > 1984 else 1); two = v > 0; bw = step * (.36 if two else .33)
                if x > 1800: continue
                hb = h * b / top * u; xb = x - bw * .55 * v if two else x
                rect(c, xb - bw / (1 + v), base - hb, xb + bw / (1 + v), base, ORANGE, LW)
                if two: hv = min(h * a / top, h + 420) * v; rect(c, x + bw * .06, base - hv, x + bw * 1.04, base, TEAL, LW)
                note(c, str(y), x, base + 62, 50, CREAMY, u, max_w=step * .95)
                if y == 1984 and self.on("best", t, .4, 0) > 0: line(c, x - 330, 560, xb - 8, base - hb + 12, 6, '#FFD98A', 255 * self.on('best', t, .4, 0)) if two else None; note(c, "6.0 M", x - 440 if two else x, 580 if two else base - hb - 26, 76, '#FFD98A', self.on("best", t, .4, 0), stroke=12, max_w=230)
                if y == 1984 and v >= 1: note(c, "23.5 M", x + bw * .3, base - h * a / top - 26, 76, '#9FE6DF', stroke=12, max_w=260)
            line(c, x0 - 20, base, 1790, base, LW * 1.6, CREAMY)
            note(c, self.spec.get("title", "BETAMAX MACHINES MADE EACH YEAR"), 960, 118, 72, CREAMY, stroke=12, max_w=1500)

        # --- three00
        def d_three00(self, c, t):
            k = K(t, self.q.get("fill", self.t0 + .3), 1.8); m = int(300 * k); recorder(c, 290, 440, .72, "beta", False, t); note(c, "1", 290, 740, 170, '#FFD98A', stroke=18); note(c, "BETAMAX", 290, 840, 74, '#FFD98A', stroke=12)
            for i in range(m):
                r_, cl = divmod(i, 25); x, y = 620 + cl * 49.5, 175 + r_ * 45; c.drawRoundRect(skia.Rect(x - 21, y - 15, x + 21, y + 15), 4, 4, fp(TEAL)); c.drawRoundRect(skia.Rect(x - 21, y - 15, x + 21, y + 15), 4, 4, ink(3)); c.drawRect(skia.Rect(x - 11, y - 6, x + 11, y + 4), fp(SHELL))
            if k > 0: note(c, f"ABOUT {m} VHS" if k >= 1 else str(m), 1215, 840, 130, '#9FE6DF', stroke=17, max_w=1100)

        # --- court
        def b_court(self, c):
            _full(c, sp(linear(0, 0, 0, 1080, [hx('#8FB9C9'), hx('#EBD9AE')], [0, 1]))); c.drawRect(skia.Rect(-900, 900, W + 900, H + 700), fp('#B99A6B')); line(c, -900, 900, W + 900, 900, LW)

        def d_court(self, c, t):
            x = 960; poly(c, [(x - 470, 300), (x + 470, 300), (x, 90)], CREAMY, LW * 1.4); rect(c, x - 490, 300, x + 490, 352, CREAMY, LW * 1.2)
            for i in range(6): px = x - 410 + i * 164; rect(c, px - 34, 352, px + 34, 760, '#FFF7E4', LW); [line(c, px + d, 372, px + d, 742, 4, '#CDBB95') for d in (-14, 0, 14)]
            for i in range(3): rect(c, x - 500 - i * 40, 760 + i * 46, x + 500 + i * 40, 806 + i * 46, CREAMY, LW)
            v = self.q.get("vote")
            if v is not None:
                rect(c, 230, 440, 1690, 800, COCOA, LW * 1.3, r=22)
                for i in range(9):
                    k = pop(K(t, v + i * .09, .3)); yes = i < 5; px = 330 + i * 150 + (60 if not yes else 0)
                    if k > 0: circ(c, px, 530, 60 * k, '#4E9A5B' if yes else '#8B8F99', LW * 1.3)
                k = K(t, v + 1.0, .3); note(c, "5", 630, 755, 150, '#BDF2C4', k, stroke=18); note(c, "4", 1365, 755, 150, CREAMY, k, stroke=18)

        # --- finish
        def d_finish(self, c, t):
            a, b, st = self.spec.get("start", 1975), self.spec.get("end", 2017), self.spec.get("step", 10); x0, x1, y = 190, 1730, 540; X = lambda v: lerp(x0, x1, (v - a) / (b - a)); u = ease_out(K(t, self.t0 + .1, .8))
            line(c, x0, y, lerp(x0, x1, u), y, 18); line(c, x0, y, lerp(x0, x1, u), y, 9, CREAMY)
            for v in range(a + (-a) % st, b + 1, st): line(c, X(v), y - 18, X(v), y + 18, 8, CREAMY, 255 * u); note(c, str(v), X(v), y + 78, 50, CREAMY, u)
            for i, d in enumerate(self.marks):
                k = K(t, d["t"], .4)
                if k <= 0: continue
                up = d.get("up", i % 2 == 0); q = 1 if up else -1; x = X(d["year"]); col_ = {"beta": '#FFB36B', "vhs": '#5CCBC3'}.get(d.get("who"), CREAMY); hh = d.get("h", 190); line(c, x, y, x, y - q * hh * ease_out(k), 9, col_)
                circ(c, x, y, 22 * back(k, 1.4), col_, LW); tx = d.get("x", x); note(c, d["text"], tx, y - hh - 34 if up else y + hh + 84, d.get("size", 78), col_, k, stroke=13, max_w=min(1000, 2 * min(tx - 60, 1860 - tx)))

    return Tapes
