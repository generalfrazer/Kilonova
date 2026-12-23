"""Flight scenes for Kilonova: an original white delta-wing jet and the physics around it.

Installed into tools/reachmora/engine/flight.py by tools/kilonova-engine/apply.py.
No airline liveries, logos or real photos (CLAUDE.md rules 11 and 12).

In story.json:  {"kind": "flight", "scene": "waves", "s": [22, 23], "super_at": "faster"}
All shared fields work too (labels, stamp, tag, lower_third, polaroid, chars such as Newt).

scene      what it shows                                    extra fields (every *_at is a cue)
fly        the jet in the sky                               sky: day|high|dusk, craft: jet|x59, x, y, size,
                                                            pitch (degrees, + = nose up), fly_in, ground: true
clocks     two wall clocks with the jet between them        left/right: {"name", "h", "m", "text", "at"}
speedbar   a speed line with the speed of sound marked      go_at, sound_text, jet_text, mach (default 2.04), max
delta      blueprint, seen from above                       wing_at
nose       nose-up over the runway, with the sight line     see_at, down_at, up_at
heat       the skin heats up, then the airframe stretches   hot_at, hot_text, stretch_at, stretch_text
waves      pressure waves; pile into a cone past Mach 1     super_at, ground: true (houses hear it)
carpet     the boom's path over land, from above            width_at, width_text
ocean      North Atlantic map                               ban_at (shades the US), route_at
fleet      a grid of jets, one per aircraft or option       count, cols, lit (list of {"n", "color", "text", "at"})
card       a quiet dark card (no sound effect), for sober moments text, sub, sub_at
chain      a calm cause-and-effect diagram, 2-4 steps       steps: [{"pic": strip|tire|wing|tank, "text", "at"}]

New icons for icon/counter/props: jet, jettop, x59, tire, fuel, ticket, seat.
"""
import math

import skia

from .kit import *
from .props import ICONS, arrow, draw_prop

WHITE, BODY, SHADE, PANEL = '#FFFFFF', '#F4F6FA', '#C9D2E0', '#8D99AE'
BLUE, GRID = '#1D3B66', '#5F86BD'


def _path(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q) if len(q) == 2 else p.cubicTo(*q)
    if close: p.close()
    return p


# ------------------------------------------------------------------ aircraft (nose points right)
HINGE = (318, -4)
SIDE_BODY = [(-520, -20), (-300, -34, -60, -38, 240, -38), (282, -38, 300, -34, 318, -28), (318, 24), (-200, 26, -330, 22, -520, -20)]
SIDE_NOSE = [(314, -29), (380, -18, 460, -2, 530, 9), (460, 18, 390, 23, 314, 24)]


def jet_side(c, x, y, s=1.0, pitch=0.0, droop=0.0, stretch=1.0, heat=0.0, lw=LW):
    """Side view, about 1050 px long at s = 1. droop: 0 (nose up) to 1 (nose lowered)."""
    w = lw / max(s, .3) if s < 1 else lw
    c.save(); c.translate(x, y); c.rotate(-pitch); c.scale(s * stretch, s)
    shape(c, _path([(-270, -32), (-330, -60, -400, -140, -432, -168), (-486, -168), (-498, -24)]), BODY, w)       # fin
    line(c, -452, -160, -462, -30, w * .6, PANEL)
    for ex in (-330, -215): rect(c, ex, 24, ex + 100, 62, SHADE, w, r=6); rect(c, ex + 82, 30, ex + 100, 56, '#5B667A', 0)
    body = _path(SIDE_BODY); shape(c, body, BODY, w)
    c.save(); c.clipPath(body, True); c.drawRect(skia.Rect(-540, 2, 330, 60), fp(SHADE)); c.restore(); c.drawPath(body, ink(w))
    c.save(); c.translate(*HINGE); c.rotate(12.5 * droop); c.translate(-HINGE[0], -HINGE[1])
    nose = _path(SIDE_NOSE); shape(c, nose, BODY, w)
    c.save(); c.clipPath(nose, True); c.drawRect(skia.Rect(300, 6, 540, 60), fp(SHADE)); c.restore(); c.drawPath(nose, ink(w)); c.restore()
    shape(c, _path([(268, -37), (292, -35), (312, -27), (312, -16), (274, -16)]), '#27324A', w * .6)                   # cockpit window
    for i in range(24): c.drawCircle(-300 + i * 22, -16, 4.2, fp('#5B667A'))
    shape(c, _path([(214, 14), (40, 10, -180, 14, -392, 30), (-404, 40), (-180, 42, 40, 32, 214, 14)]), '#DDE4EE', w)  # wing edge-on
    if heat > 0:
        whole = skia.Op(body, nose, skia.PathOp.kUnion_PathOp)
        c.save(); c.clipPath(whole, True)
        sh = linear(530, 0, -520, 0, [hx('#D7263D', 235 * heat), hx('#F0803C', 210 * heat), hx('#F6D77A', 165 * heat), hx('#F6D77A', 70 * heat)], [0, .22, .6, 1])
        c.drawRect(skia.Rect(-540, -60, 545, 60), sp(sh)); c.restore(); c.drawPath(whole, ink(w))
    c.restore()


def jet_top(c, x, y, s=1.0, rot=0.0, fill=BODY, wing=None, lw=LW, a=1.0):
    """Top view, about 1050 px long at s = 1."""
    w = min(lw / s, 16) if s < 1 else lw
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if a < 1: c.saveLayerAlpha(None, int(255 * a))
    up = [(300, -20), (190, -34, 120, -52, 20, -96), (-90, -146, -190, -216, -268, -262), (-330, -262), (-380, -40)]
    shape(c, _path(up + [(-380, 40), (-330, 262), (-268, 262), (-190, 216, -90, 146, 20, 96), (120, 52, 190, 34, 300, 20)]), wing or SHADE, w)
    shape(c, _path([(530, 0), (430, -18, 360, -25, 260, -27), (-300, -27), (-400, -22, -470, -10, -525, 0), (-470, 10, -400, 22, -300, 27), (260, 27), (360, 25, 430, 18, 530, 0)]), fill, w)
    line(c, -500, 0, -300, 0, w, PANEL)
    if a < 1: c.restore()
    c.restore()


def x59_side(c, x, y, s=1.0, pitch=0.0, lw=LW):
    """A long-nosed experimental jet (generic, unmarked)."""
    w = lw / max(s, .3) if s < 1 else lw
    c.save(); c.translate(x, y); c.rotate(-pitch); c.scale(s, s)
    shape(c, _path([(-300, -30), (-390, -150), (-450, -150), (-452, -26)]), BODY, w); rect(c, -462, -160, -372, -146, SHADE, w, r=5)
    shape(c, _path([(-470, -42), (-300, -76, -160, -66, -60, -40), (120, -22, 360, -6, 620, 8), (360, 18, 100, 24, -120, 26), (-300, 28, -420, 20, -470, 8)]), BODY, w)
    shape(c, _path([(-120, -56), (-88, -52, -60, -44, -40, -36), (-104, -36)]), '#27324A', w * .6)
    shape(c, _path([(20, 12), (-150, 10, -290, 14, -400, 26), (-400, 36), (-240, 38, -80, 30, 20, 12)]), '#DDE4EE', w); c.restore()


# ------------------------------------------------------------------ icons (about 300 px wide around 0,0)
def _ic_tire(c, t, o):
    circ(c, 0, 0, 140, '#3A3D48', LW * 1.2); circ(c, 0, 0, 78, SHADE, LW); circ(c, 0, 0, 26, PANEL, LW * .8)
    for i in range(16): a = i * math.pi / 8; line(c, 116 * math.cos(a), 116 * math.sin(a), 136 * math.cos(a), 136 * math.sin(a), LW * .8)
    for i in range(6): a = i * math.pi / 3; c.drawCircle(52 * math.cos(a), 52 * math.sin(a), 7, fp(INK))


def _ic_fuel(c, t, o):
    rect(c, -100, -110, 100, 150, '#E8B84A', LW, r=18); rect(c, -60, -150, 10, -110, '#E8B84A', LW, r=8); rect(c, 34, -140, 84, -110, INK, 0, r=5)
    line(c, -62, -60, 62, 100, LW, '#8A6A22'); line(c, 62, -60, -62, 100, LW, '#8A6A22')


def _ic_ticket(c, t, o):
    c.save(); c.rotate(-8); rect(c, -170, -80, 170, 80, '#FFFFFF', LW, r=14); rect(c, -170, -80, 170, -36, '#9CC8FF', LW, r=0)
    for i in range(6): c.drawCircle(84, -20 + i * 18, 4, fp(INK))
    label(c, o.get("text", "ONE WAY"), -44, 32, 44, INK, align='center', skew=0); jet_top(c, 126, 22, .07, -90); c.restore()


def _ic_seat(c, t, o):
    rect(c, -70, -150, 40, 60, '#3E6CA8', LW, r=26); rect(c, -70, 40, 110, 100, '#3E6CA8', LW, r=20); rect(c, -60, -140, 30, -90, '#EDE7DA', LW * .8, r=16)
    rect(c, -30, 100, 70, 150, PANEL, LW, r=4); rect(c, 10, -20, 110, 4, '#27324A', LW * .8, r=8)


ICONS.update(jet=lambda c, t, o: jet_side(c, 0, 0, .34, 4), jettop=lambda c, t, o: jet_top(c, 0, 0, .34, -90),
             x59=lambda c, t, o: x59_side(c, 0, 0, .32, 4), tire=_ic_tire, fuel=_ic_fuel, ticket=_ic_ticket, seat=_ic_seat)


# ------------------------------------------------------------------ backgrounds
def _full(c, paint): c.drawRect(skia.Rect(-900, -700, W + 900, H + 700), paint)


SKIES = dict(day=['#6FA9E8', '#A9D0FA', '#E4F0FC'], high=['#0F1222', '#27457E', '#9CC8FF'], dusk=['#1B2145', '#7A5A86', '#F0B27A'])


def bg_sky(c, name): _full(c, sp(linear(0, -100, 0, 1150, [hx(k) for k in SKIES.get(name, SKIES['day'])], [0, .6, 1])))


def bg_blueprint(c):
    _full(c, fp(BLUE))
    for i in range(-14, 48): line(c, i * 60, -700, i * 60, H + 700, 3 if i % 4 == 0 else 1.5, GRID, 70)
    for j in range(-12, 32): line(c, -900, j * 60, W + 900, j * 60, 3 if j % 4 == 0 else 1.5, GRID, 70)


def bg_paper(c): _full(c, sp(radial(960, 520, 1400, [hx('#F6F1E6'), hx('#EDE7DA'), hx('#CBC2AE')], [0, .55, 1])))


def clouds(c, t, speed, y0=660, n=6, a=235):
    for i in range(n):
        x = (i * 477 + 200 - t * speed * (1 + .25 * (i % 3))) % (W + 1000) - 500; y = y0 + (i * 137) % 330; k = .8 + .35 * (i % 3)
        p = skia.Path()
        for dx, dy, r in ((-120, 10, 58), (-46, -26, 82), (50, -14, 70), (124, 14, 50)): p.addCircle(x + dx * k, y + dy * k, r * k)
        p.addRect(skia.Rect(x - 130 * k, y + 8 * k, x + 130 * k, y + 66 * k)); c.drawPath(p, fp(WHITE, a))


def note(c, s, x, y, size, v=WHITE, a=1.0, align='center', max_w=900, stroke=0): label(c, s, x, y, fit_size(s, size, max_w), v, align=align, skew=-.08, alpha=a, stroke=stroke)


def dashed(c, x0, y0, x1, y1, v, w=8, a=255):
    p = ink(w, v, a); p.setPathEffect(skia.DashPathEffect.Make([22, 20], 0)); c.drawLine(x0, y0, x1, y1, p)


def tiny_house(c, x, y, s, v='#E8D6B0'):
    c.save(); c.translate(x, y); c.scale(s, s); rect(c, -40, -60, 40, 0, v, LW); poly(c, [(-54, -56), (0, -104), (54, -56)], '#B9574A', LW); rect(c, -12, -34, 12, 0, '#5A4630', LW * .6); c.restore()


# ------------------------------------------------------------------ North Atlantic, simplified coastlines (lon, lat)
AMERICA = [(-100, 75), (-80, 74), (-78, 62), (-70, 61), (-64, 59), (-57, 53), (-60, 50), (-66, 50), (-65, 48.5), (-60, 46.5), (-66, 44), (-70, 43.5), (-70, 41.7),
           (-74, 40.6), (-76, 37), (-75.7, 35.3), (-79, 33.2), (-81.3, 31), (-80.2, 26), (-82, 26), (-84, 30), (-90, 29.5), (-97, 27), (-97, 15), (-120, 15), (-120, 75)]
USA = [(-120, 48), (-95, 49), (-84, 46.5), (-82.5, 42.5), (-79, 43), (-75, 45), (-71, 45.2), (-67.5, 47.2), (-67, 44.7), (-70, 43.5), (-70, 41.7), (-74, 40.6), (-76, 37),
       (-75.7, 35.3), (-79, 33.2), (-81.3, 31), (-80.2, 26), (-82, 26), (-84, 30), (-90, 29.5), (-97, 27), (-120, 27)]
EUROPE = [(30, 75), (15, 68), (5, 62), (6, 58), (10, 57), (8, 54), (4, 52), (1.5, 50.2), (-1.5, 49), (-4.7, 48.4), (-1.2, 46), (-1.5, 43.5), (-9, 43.2), (-9.4, 38.7), (-8.8, 37),
          (-5.6, 36), (-6, 35.5), (-9.8, 31), (-13, 27.5), (-17, 21), (-17, 10), (30, 10)]
BRITAIN = [(-5.5, 50), (1.3, 51.2), (1.7, 52.7), (-1.5, 55), (-2, 57.6), (-5, 58.6), (-6, 56.5), (-3, 54.5), (-4.6, 53), (-5, 51.8), (-3, 51.4)]
IRELAND = [(-6, 52.2), (-10, 51.6), (-9.8, 54), (-7.5, 55.3), (-5.6, 54.4)]
CITIES = dict(london=(-0.3, 51.5), paris=(2.4, 48.8), newyork=(-73.8, 40.7), washington=(-77.4, 38.9))


def geo(lon, lat): return 250 + (lon + 74) * 17.6, 110 + (62 - lat) * 25.5


def land(c, pts, v, w=LW): shape(c, _path([geo(*p) for p in pts]), v, w)


def make_kind(Shot, Actor):
    """Built this way so shots.py can register the kind without a circular import."""

    class Flight(Shot):
        kind = "flight"; vig = .4

        def __init__(self, *a):
            super().__init__(*a); self.scene = self.spec.get("scene", "fly"); self.setname = None; self.night = False; self.dark_ok = False
            if not hasattr(self, "d_" + self.scene): raise SystemExit(f"shot {self.sh['k']}: unknown flight scene '{self.scene}'")
            for d in self.spec.get("chars", []): self.actors.append(Actor(self, d, d.get("x", 1600), d.get("y", 1040), d.get("s", .7), d.get("face", -.6)))
            sp_ = self.spec; self.q = {}
            for k in sp_:
                if k.endswith("_at"): self.q[k[:-3]] = self.cue(sp_[k])
            self.steps = [dict(d, t=self.cue(d.get("at"), .1 + .22 * i)) for i, d in enumerate(sp_.get("steps", []))]
            self.lit = [dict(d, t=self.cue(d.get("at"), .1 + .3 * i)) for i, d in enumerate(sp_.get("lit", []))]
            self.sides = [dict(sp_[k], t=self.cue(sp_[k].get("at"), .05 + .4 * i)) for i, k in enumerate(("left", "right")) if k in sp_]
            self.events += [("pop", d["t"]) for d in self.lit + self.sides]  # the chain diagram stays silent on purpose
            for k in ("wing", "hot", "stretch", "width", "route", "ban", "down", "up"):
                if k in self.q: self.events.append(("whoosh" if k in ("route", "down", "up") else "pop", self.q[k]))
            if "super" in self.q: self.events.append(("boom", self.q["super"]))

        def light_on(self): return False

        def on(self, key, t, d=.6, default=None):
            """0 to 1 from the cue '<key>_at'. Without that cue: always on from the start of the shot (or default)."""
            if key not in self.q: return 1.0 if default is None else default
            return ease_out(K(t, self.q[key], d))

        def label_x(self): return super().label_x() if self.actors else 960

        def default_zoom(self): return 1.04

        def build_bg(self, c):
            self.info = {}; getattr(self, "b_" + self.scene, lambda c_: bg_paper(c_))(c)

        def world(self, c, t):
            self.draw_bg(c); getattr(self, "d_" + self.scene)(c, t)
            for a in self.actors: a.draw(c, t)
            self.world_props(c, t)

        # --- fly
        def b_fly(self, c):
            bg_sky(c, self.spec.get("sky", "day"))
            if self.spec.get("ground"):
                c.drawRect(skia.Rect(-900, 900, W + 900, H + 700), fp('#7FA86B')); line(c, -900, 900, W + 900, 900, LW)
                for i in range(14): tiny_house(c, -200 + i * 170 + (i % 3) * 24, 930 + (i % 2) * 60, .8 + .2 * (i % 2), ['#E8D6B0', '#D9E2EC', '#EDE7DA'][i % 3])

        def d_fly(self, c, t):
            sp_ = self.spec; tt = t - self.t0; high = sp_.get("sky") == "high"
            if not sp_.get("ground"): clouds(c, t, 260, 800 if high else 640, a=150 if high else 235)
            x, y, s = sp_.get("x", 960), sp_.get("y", 470), sp_.get("size", 1.25)
            if sp_.get("fly_in"): x = lerp(-900, x, ease_out(tt / 1.5))
            y += 9 * math.sin(t * 1.4)
            for i in range(5):  # speed lines
                lx = x - 700 * s - ((t * 900 + i * 210) % 700); line(c, lx, y - 70 + i * 34, lx - 190, y - 70 + i * 34, 7, WHITE, 110)
            (x59_side if sp_.get("craft") == "x59" else jet_side)(c, x, y, s, sp_.get("pitch", 2.5))

        # --- clocks
        def b_clocks(self, c): bg_sky(c, self.spec.get("sky", "dusk"))

        def d_clocks(self, c, t):
            clouds(c, t, 90, 830, a=90)
            for x, d in zip((470, 1450), self.sides):
                k = back(K(t, d["t"], .45), 1.4)
                if k <= 0: continue
                c.save(); c.translate(x, 430); c.scale(k, k); circ(c, 0, 0, 235, '#FBF8F0', LW * 2)
                for i in range(12): a = i * math.pi / 6; line(c, 200 * math.sin(a), -200 * math.cos(a), 220 * math.sin(a), -220 * math.cos(a), LW * (1.6 if i % 3 == 0 else .9))
                am = d["m"] / 60 * 2 * math.pi; ah = (d["h"] % 12 + d["m"] / 60) / 12 * 2 * math.pi
                line(c, 0, 0, 105 * math.sin(ah), -105 * math.cos(ah), LW * 2.4); line(c, 0, 0, 165 * math.sin(am), -165 * math.cos(am), LW * 1.6); c.drawCircle(0, 0, 14, fp(RED))
                note(c, d["name"], 0, -268, 78, CREAM, stroke=12, max_w=640); note(c, d.get("text", ""), 0, 340, 104, LIME, stroke=14, max_w=640); c.restore()
            if len(self.sides) == 2:
                u = ease(K(t, self.sides[1]["t"] - 1.6, 1.6))
                jx = lerp(850, 1070, u)
                c.save(); c.translate(jx, 470 - 90 * math.sin(math.pi * u)); jet_side(c, 0, 0, .26, 8 * math.cos(math.pi * u)); c.restore()

        # --- speedbar
        def d_speedbar(self, c, t):
            sp_ = self.spec; m = sp_.get("mach", 2.04); mx = sp_.get("max", 2.4); x0, x1, y = 170, 1760, 640
            X = lambda v: x0 + (x1 - x0) * v / mx
            rect(c, x0, y - 26, x1, y + 26, '#FFFFFF', LW, r=26); go = self.on("go", t, 1.8, None if "go" in self.q else ease_out(K(t, self.t0 + .3, 1.8))); v = m * go
            if v > .02: rect(c, x0, y - 26, X(v), y + 26, GOLD if v < 1 else '#E07A3F', LW, r=26)
            line(c, X(1), y - 150, X(1), y + 92, LW * 1.6, RED); note(c, "SPEED OF SOUND", X(1), y + 160, 60, RED, max_w=620)
            note(c, sp_.get("sound_text", ""), X(1), y + 230, 52, INK, max_w=640)
            jet_side(c, X(v) - 60 if v > .25 else X(.25) - 60, y - 215, .42, 3)
            if go > .95 and sp_.get("jet_text"): note(c, sp_["jet_text"], X(m), y + 160, 66, INK, K(t, self.q.get("go", self.t0) + 1.7, .3), max_w=560)

        # --- delta
        def b_delta(self, c): bg_blueprint(c)

        def d_delta(self, c, t):
            u = ease_out(K(t, self.t0, .7)); jet_top(c, lerp(-700, 900, u), 540, 1.35, 0, wing=SHADE)
            w = self.on("wing", t, .7, 0)
            if w > 0:
                c.save(); c.translate(900, 540); c.scale(1.35, 1.35)
                for sg in (-1, 1):
                    p = _path([(300, sg * 26), (-268, sg * 262), (-380, sg * 262), (-380, sg * 26)]); c.drawPath(p, fp(GOLD, 95 * w)); c.drawPath(p, ink(7, LIME, 255 * w))
                c.restore()

        # --- nose
        def b_nose(self, c):
            bg_sky(c, "day"); c.drawRect(skia.Rect(-900, 880, W + 900, H + 700), fp('#7FA86B')); line(c, -900, 880, W + 900, 880, LW)
            poly(c, [(1000, 900), (W + 900, 900), (W + 900, 1010), (900, 1010)], '#596273', LW)
            for i in range(9): c.drawRect(skia.Rect(1060 + i * 150, 948, 1140 + i * 150, 962), fp(WHITE))

        def d_nose(self, c, t):
            up = self.on("up", t, .9, 0); dr = self.on("down", t, .8, 0) * (1 - up); pitch = lerp(11, 1, up)
            s = 1.75; x, y = 560, 560 + 8 * math.sin(t * 1.3)
            a = math.radians(-pitch); ex, ey = 312 * s, -30 * s; cx, cy = x + ex * math.cos(a) - ey * math.sin(a), y + ex * math.sin(a) + ey * math.cos(a)
            see = self.on("see", t, .5, 0) * (1 - up)
            tx, ty = 1690, 950                                                          # a point on the runway
            if see > 0:
                if dr > .7: dashed(c, cx, cy, lerp(cx, tx, see), lerp(cy, ty, see), LIME, 11)
                else:
                    k = .30; dashed(c, cx, cy, lerp(cx, tx, k * see), lerp(cy, ty, k * see), RED, 11)
            jet_side(c, x, y, s, pitch, dr)
            if see > .9 and dr < .3 and up == 0:
                bx, by = lerp(cx, tx, .30), lerp(cy, ty, .30); line(c, bx - 26, by - 26, bx + 26, by + 26, 15, RED); line(c, bx - 26, by + 26, bx + 26, by - 26, 15, RED)

        # --- heat
        def b_heat(self, c): bg_sky(c, "high")

        def d_heat(self, c, t):
            h = self.on("hot", t, 1.2, 1.0 if "stretch" in self.q and "hot" not in self.q else 0); st = self.on("stretch", t, 1.6, 0); s = 1.45; x, y = 900, 470
            for i in range(7):
                ly = y - 130 + i * 42; lx = 1900 - ((t * 1300 + i * 300) % 1900); line(c, lx, ly, lx - 150, ly, 6, WHITE, 70)
            jet_side(c, x, y, s, 0, 0, 1 + .05 * st, h)
            if h > .8 and self.spec.get("hot_text"):
                note(c, self.spec["hot_text"], 1560, y - 170, 88, LIME, K(t, self.q.get("hot", self.t0) + .5, .3), stroke=14, max_w=620); line(c, 1600, y - 140, 1650, y - 30, 8, LIME, 255 * h)
            if "stretch" in self.q and t >= self.q["stretch"] - .4:
                a = K(t, self.q["stretch"] - .4, .3); yy = y + 210; xa, xb = x - 520 * s * (1 + .05 * st), x + 530 * s * (1 + .05 * st)
                line(c, xa, yy, xb, yy, 9, LIME, 255 * a)
                for q, sg in ((xa, 1), (xb, -1)): line(c, q, yy - 40, q, yy + 40, 9, LIME, 255 * a); poly(c, [(q, yy), (q + 34 * sg, yy - 20), (q + 34 * sg, yy + 20)], LIME, 0)
                note(c, self.spec.get("stretch_text", ""), 960, yy + 130, 104, LIME, a, stroke=14, max_w=1300); note(c, "stretch exaggerated to show it", 960, yy + 200, 42, CREAM, a)

        # --- waves: real wave geometry. Each ring grows at the speed of sound from where it was made.
        def b_waves(self, c):
            bg_sky(c, "high")
            if self.spec.get("ground"):
                c.drawRect(skia.Rect(-900, 900, W + 900, H + 700), fp('#4C6E58')); line(c, -900, 900, W + 900, 900, LW)
                for i in range(9): tiny_house(c, 110 + i * 215, 960 + (i % 2) * 40, .95, ['#E8D6B0', '#D9E2EC', '#EDE7DA'][i % 3])

        def d_waves(self, c, t):
            cs = 230.0; ts = self.q.get("super", -1e9 if self.spec.get("ground") else 1e9); jx, jy = (1330, 330) if self.spec.get("ground") else (1220, 520)
            def dist(q):  # px flown by time q: Mach 0.55, ramping to Mach 2 over 0.8 s from super_at
                if ts < -1e8: return 2.0 * cs * q
                if q <= ts: return .55 * cs * q
                r = min(q - ts, .8); d = .55 * cs * ts + cs * (.55 * r + 1.45 * r * r / 1.6)
                return d + max(0, q - ts - .8) * 2.0 * cs
            n = int(t / .34)
            for i in range(24):
                te = (n - i) * .34; age = t - te; r = cs * age
                if 0 < r < 1700: c.drawCircle(jx - (dist(t) - dist(te)), jy, r, ink(7, '#CFE3FF', max(0, 210 - age * 34)))
            sup = 1.0 if ts < -1e8 else K(t, ts + .9, .5)
            if sup > 0:
                L = 2100 * sup
                for sg in (-1, 1): line(c, jx + 60, jy, jx + 60 - L * math.cos(math.radians(30)), jy + sg * L * math.sin(math.radians(30)), 17, LIME, 240)
            jet_side(c, jx - 110, jy, .33, 0)

        # --- carpet
        def b_carpet(self, c):
            _full(c, fp('#86AD72'))
            for i, (x, y, w, h, v) in enumerate(((-300, -100, 620, 420, '#94B87E'), (500, 60, 520, 330, '#7BA268'), (1200, -160, 700, 430, '#A2C08A'), (-100, 700, 700, 500, '#7BA268'), (800, 760, 560, 420, '#97BA80'), (1500, 640, 640, 460, '#7FA76C'))):
                c.drawRoundRect(skia.Rect(x, y, x + w, y + h), 40, 40, fp(v))
            for i in range(26):
                x = (i * 311) % 2000 - 40; y = (i * 197) % 1080
                for j in range(3): rect(c, x + j * 30, y + (j % 2) * 16, x + 22 + j * 30, y + 20 + (j % 2) * 16, ['#E8D6B0', '#D98E73', '#EDE7DA'][(i + j) % 3], 3)

        def d_carpet(self, c, t):
            u = K(t, self.t0 - .4, max(3.0, (self.t1 - self.t0) * .8)); x = lerp(-100, 1560, u); hw = 270
            p = _path([(-900, 540 - hw), (x - 420, 540 - hw), (x - 60, 540), (x - 420, 540 + hw), (-900, 540 + hw)]); c.drawPath(p, fp(GOLD, 120)); c.drawPath(p, ink(9, LIME))
            for i in range(9):
                q = x - 480 - i * 190 - (t * 60 % 190); line(c, q, 540 - hw + 22, q, 540 + hw - 22, 5, WHITE, 90)
            jet_top(c, x, 540, .42)
            w = self.on("width", t, .5, 0)
            if w > 0:
                line(c, 420, 540 - hw * w, 420, 540 + hw * w, 12, RED); arrow(c, (420, 540), (420, 540 - hw * w), RED, 40); arrow(c, (420, 540), (420, 540 + hw * w), RED, 40)
                note(c, self.spec.get("width_text", ""), 470, 565, 96, WHITE, w, align='left', stroke=15, max_w=900)

        # --- ocean
        def b_ocean(self, c):
            _full(c, fp('#24508A'))
            for i in range(40): x, y = (i * 283) % 2000 - 40, (i * 151) % 1100; line(c, x, y, x + 46, y, 4, '#5C8AC4', 90)
            for pts in (AMERICA, EUROPE, BRITAIN, IRELAND): land(c, pts, '#B9C99A')

        def d_ocean(self, c, t):
            b = self.on("ban", t, .5, 0)
            if b > 0:
                p = _path([geo(*q) for q in USA]); c.drawPath(p, fp(RED, 150 * b)); c.save(); c.clipPath(p, True)
                for i in range(-10, 40): line(c, -700 + i * 60, H + 100, -200 + i * 60, 0, 9, '#8E1A22', 110 * b)
                c.restore(); c.drawPath(p, ink(LW, RED, 255 * b))
            r = self.on("route", t, 2.2, 0)
            if r > 0:
                for a_, z_, lift in (("london", "newyork", 130), ("paris", "washington", 40)):
                    (ax, ay), (zx, zy) = geo(*CITIES[a_]), geo(*CITIES[z_]); P = lambda f: (lerp(ax, zx, f), lerp(ay, zy, f) - lift * math.sin(math.pi * f))
                    for i in range(0, 47):
                        if i / 46 <= r: c.drawCircle(*P(i / 46), 7, fp(LIME))
                    f = min(r, .999); q, q2 = P(f), P(max(0, f - .02)); jet_top(c, q[0], q[1], .13, math.degrees(math.atan2(q[1] - q2[1], q[0] - q2[0])))
                for k, nm, dx, dy, al in (("london", "LONDON", 16, -24, 'left'), ("paris", "PARIS", 22, 40, 'left'), ("newyork", "NEW YORK", 26, 12, 'left'), ("washington", "WASHINGTON", 26, 62, 'left')):
                    x, y = geo(*CITIES[k]); circ(c, x, y, 12, WHITE, LW * .8); note(c, nm, x + dx, y + dy, 52, WHITE, min(1, r * 3), align=al, stroke=11)

        # --- fleet
        def d_fleet(self, c, t):
            n = int(self.spec.get("count", 20)); cols = int(self.spec.get("cols", 10)); rows = math.ceil(n / cols); top = self.spec.get("top", 190)
            gx = min(170, 1640 / cols); gy = min(300, (820 - top + 60) / rows); s = min(gx / 560, gy / 1120) * 1.0; x0 = 960 - gx * (cols - 1) / 2; k = 0; own = {}
            for j, d in enumerate(self.lit):
                for _ in range(d["n"]): own[k] = j; k += 1
            for i in range(n):
                a = pop(K(t, self.t0 + .1 + .9 * i / n, .25))
                if a <= 0: continue
                x, y = x0 + (i % cols) * gx, top + (i // cols) * gy; d = self.lit[own[i]] if i in own else None; hot = d is not None and t >= d["t"]
                jet_top(c, x, y, s * a, -90, fill=d["color"] if hot else WHITE, wing=shade(d["color"], .8) if hot else SHADE, lw=4)
            m = [d for d in self.lit if d.get("text")]
            for j, d in enumerate(m):
                x = 960 if len(m) == 1 else 540 + 840 * j / (len(m) - 1)
                if t >= d["t"]: rect(c, x - 300, 846, x - 250, 896, d["color"], LW); note(c, d["text"], x - 226, 892, 62, INK, K(t, d["t"], .3), align='left', max_w=560)

        # --- card
        def b_card(self, c): _full(c, fp('#0F1222'))

        def d_card(self, c, t):
            sp_ = self.spec; txt = sp_.get("text", ""); lines = wrap(txt, 130, 1500, FONT_HAND); a = K(t, self.t0 + .2, .8); y = 540 - (len(lines) - 1) * 75 - (50 if sp_.get("sub") else -30)
            for i, ln in enumerate(lines): label(c, ln, 960, y + i * 150, 130, WHITE, font=FONT_HAND, align='center', skew=0, alpha=a)
            if sp_.get("sub"): label(c, sp_["sub"], 960, y + len(lines) * 150 - 10, fit_size(sp_["sub"], 70, 1500), CREAM, align='center', skew=0, alpha=self.on("sub", t, .8))

        # --- chain
        def b_chain(self, c): _full(c, fp('#E3E6EA'))

        def d_chain(self, c, t):
            n = len(self.steps); gap = 1640 / n; x0 = 140 + gap / 2
            for i, d in enumerate(self.steps):
                a = ease_out(K(t, d["t"], .5))
                if a <= 0: continue
                x = x0 + i * gap; c.save(); c.translate(x, 460 + 26 * (1 - a)); c.saveLayerAlpha(None, int(255 * a))
                hw = gap / 2 - 38; rect(c, -hw, -210, hw, 190, '#FBFAF7', LW, r=22); self.pic(c, d["pic"], min(1, hw / 190))
                lines = wrap(d["text"], 50, gap - 40)
                for j, ln in enumerate(lines): note(c, ln, 0, 266 + j * 58, 50, INK, max_w=gap - 30)
                c.restore(); c.restore()
                if i: arrow(c, (x - gap / 2 - 24, 450), (x - gap / 2 + 28, 450), '#5B667A', 38)

        def pic(self, c, name, s):
            c.save(); c.scale(s, s)
            if name == "strip":
                poly(c, [(-170, 60), (170, 60), (170, 130), (-170, 130)], '#596273', LW); c.save(); c.rotate(-10); rect(c, -95, 18, 95, 46, PANEL, LW, r=3); c.restore()
            elif name == "tire":
                c.save(); c.translate(0, -20); c.scale(.92, .92); _ic_tire(c, 0, {}); c.restore()
                line(c, 60, 60, 10, 10, 12, '#FBFAF7'); line(c, 60, 60, 10, 10, 5, INK)
                for px, py, r in ((130, -120, 20), (162, -60, 70), (112, -172, 50)): c.save(); c.translate(px, py); c.rotate(r); rect(c, -20, -11, 20, 11, '#3A3D48', LW * .8, r=4); c.restore()
            elif name == "wing":
                shape(c, _path([(-180, -60), (-60, -92, 90, -90, 180, -50), (90, -30, -60, -26, -180, -60)]), SHADE, LW)
                for px, py, r in ((-60, 62, 20), (10, 34, 60), (76, 70, 40)): c.save(); c.translate(px, py); c.rotate(r); rect(c, -20, -11, 20, 11, '#3A3D48', LW * .8, r=4); c.restore()
                arrow(c, (10, 130), (10, -10), '#5B667A', 34)
            else:
                rect(c, -150, -110, 150, 40, '#E8B84A', LW, r=26); line(c, -20, 40, 6, -10, LW, INK); line(c, 6, -10, 26, 40, LW, INK)
                for i in range(3): c.drawOval(skia.Rect(-6 + i * 9, 62 + i * 34, 14 + i * 9, 90 + i * 34), fp('#C08F2A'))
            c.restore()

    return Flight
