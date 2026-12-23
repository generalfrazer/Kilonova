"""Bronze gears and dials for Kilonova: an original drawing of an ancient geared machine.

Installed into tools/reachmora/engine/gears.py by tools/kilonova-engine/apply.py.
Drawn from scratch from published measurements and tooth counts. Not a copy of a museum
photo or of any research team's reconstruction (CLAUDE.md rules 10 and 11).

In story.json:  {"kind": "gears", "scene": "train", "s": [12, 14], "teeth": [48, 24]}
All shared fields work too (labels, stamp, tag, lower_third, polaroid, chars such as Newt).

scene      what it shows                                    extra fields (every *_at is a cue)
museum     the corroded machine on a museum plinth          eclipse_at (a dark Sun behind it)
skybox     Sun, Moon and stars rising out of a bronze box   open_at
dive       a sponge boat, a diver and a wreck               dive_at, depth_text, seabed: true (close on the wreck)
scrap      a corroded lump, then what someone saw in it     gear_at, letters_at
train      meshing gears with true ratios                   teeth: [48, 24], count: true, speed, sum: [{"text", "at"}]
pieces     82 fragments                                     count, text
survive    a box one-third filled, then 30 gears            third_at, gears_at
scan       X-rays through a turning fragment                reveal_at, text_at
whole      the box, front and back                          paper_at, front_at, back_at, handle_at
front      the front dial                                   cal_at, zod_at, hands_at, holes_at, holes, planets_at, bare
moon       the Moon's changing speed around Earth           slow_at
pinslot    a pin in a slot, two centers (real geometry)     pin_at, slot_at, center_at
spiral     a spiral dial                                    turns, cells, eclipses: true, go_at, center: true, x
games      the four-year games dial                         olympia_at
saros      eclipse, 223 moons, eclipse                      again_at, years_at, body: moon, text, sub
wheel      the damaged 223-tooth gear                       count_at
glyph      month cells with eclipse signs                   moon_at, sun_at, hour_at
sky        an eclipse over the horizon                      dark_at, cloud_at
timeline   dates on a line                                  start, end, marks: [{"year", "text", "at", "w"}]
jam        gears that catch                                 jam_at
plate      a bronze plate of engraved text                  glow_at
sphere     a bronze model of the sky                        planets_at
melt       bronze melted down                               pour_at
starwheel  stars turning into the teeth of a gear           gear_at

New icons for icon/counter/props: gear, gear223, scrap, jar, statue, ring, coins2, boat, handle, zodiac, darksun, tape, tv.
"""
import math
import random

import skia

from .kit import *
from .props import ICONS, arrow

BRONZE, BRIGHT, DARK, DEEP = '#C48A3A', '#E3B25C', '#7C5122', '#4E3216'
VERD, VERD_L, VERD_D = '#5E9C8B', '#8FC3B2', '#2F6459'
SEA, SEA_D, SEA_L = '#14505A', '#0A2B34', '#2C7F86'
STONE, STONE_D, BONE = '#D9CFB8', '#A8997A', '#F3ECDC'
SUN, MOON, SHADOW = '#F6C453', '#E9EDF2', '#1A1C28'
TAU = 2 * math.pi


def _full(c, paint): c.drawRect(skia.Rect(-900, -700, W + 900, H + 700), paint)


def _p(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q) if len(q) == 2 else p.cubicTo(*q)
    if close: p.close()
    return p


def note(c, s, x, y, size, v=BONE, a=1.0, align='center', max_w=900, stroke=0):
    label(c, s, x, y, fit_size(s, size, max_w), v, align=align, skew=-.06, alpha=a, stroke=stroke)


# ------------------------------------------------------------------ parts
def gear_path(r, n, depth, a0=0.0, a1=None):
    """Triangular teeth, as on the real fragments. a0..a1 draws only part of the rim."""
    p = skia.Path(); step = TAU / n; k0, k1 = 0, n
    if a1 is not None: k0, k1 = int(a0 / step), int(a1 / step)
    for k in range(k0, k1):
        for j, (f, q) in enumerate(((0, r - depth), (.5, r))):
            a = (k + f) * step; x, y = q * math.cos(a), q * math.sin(a)
            p.moveTo(x, y) if k == k0 and j == 0 else p.lineTo(x, y)
    return p


def gear(c, x, y, r, n, rot=0.0, fill=BRONZE, depth=None, spokes=4, lw=LW, hub=True, a=1.0):
    d = depth or max(5, min(30, TAU * r / n * .8)); c.save(); c.translate(x, y); c.rotate(math.degrees(rot))
    if a < 1: c.saveLayerAlpha(None, int(255 * a))
    p = gear_path(r, n, d); p.close(); inner = r - d - max(16, r * .13)
    if spokes and r > 90:
        for i in range(spokes):  # windows between the spokes
            q = skia.Path(); t0, t1 = TAU * i / spokes + .16, TAU * (i + 1) / spokes - .16; m = r * .27
            o, k = skia.Rect(-inner, -inner, inner, inner), skia.Rect(-m, -m, m, m)
            q.arcTo(o, math.degrees(t0), math.degrees(t1 - t0), True); q.arcTo(k, math.degrees(t1), math.degrees(t0 - t1), False); q.close()
            p.addPath(q)
        p.setFillType(skia.PathFillType.kEvenOdd)
    shape(c, p, fill, lw)
    c.drawCircle(0, 0, r - d - 5, ink(3, shade(fill, 1.25), 150))
    if hub: circ(c, 0, 0, max(12, r * .11), shade(fill, .72), lw * .8)
    if a < 1: c.restore()
    c.restore()


def blob(rng, r, n=16, wob=.22): return [((1 + rng.uniform(-wob, wob)) * r * math.cos(i * TAU / n), (1 + rng.uniform(-wob, wob)) * r * .82 * math.sin(i * TAU / n)) for i in range(n)]


def lump(c, x, y, s=1.0, seed=3, big=True, rot=0.0):
    """A corroded green-brown fragment. big: with the four-armed wheel showing through."""
    rng = random.Random(seed); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); w = LW / max(s, .35) if s < 1 else LW
    pts = blob(rng, 210); body = _p(pts); shape(c, body, VERD, w); c.save(); c.clipPath(body, True)
    for _ in range(46): c.drawCircle(rng.uniform(-220, 220), rng.uniform(-190, 190), rng.uniform(8, 34), fp(rng.choice((VERD_L, VERD_D, BRONZE, DARK)), rng.randint(60, 150)))
    c.drawPath(_p([(-260, 60), (-60, 110, 100, 90, 260, 20), (260, 260), (-260, 260)]), fp(SEA_D, 70)); c.restore(); c.drawPath(body, ink(w))
    if big:
        c.drawPath(gear_path(150, 60, 13, .5, 5.2), ink(w, DEEP, 230)); c.drawCircle(0, 0, 112, ink(w * .8, DEEP, 170))
        for i in range(4): a = .5 + i * TAU / 4; line(c, 22 * math.cos(a), 22 * math.sin(a), 112 * math.cos(a), 112 * math.sin(a), w * 1.7, DEEP, 210)
        c.drawCircle(0, 0, 20, fp(DEEP))
    c.restore()


# A few Greek capitals drawn as strokes (unit box 0..1), so no extra font is needed.
GREEK = dict(S=[(1, 0), (0, 0), (.55, .5), (0, 1), (1, 1)], H=[[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, .5), (1, .5)]], L=[(0, 1), (.5, 0), (1, 1)],
             E=[[(1, 0), (0, 0), (0, 1), (1, 1)], [(0, .5), (.8, .5)]], N=[(0, 1), (0, 0), (1, 1), (1, 0)], I=[(.5, 0), (.5, 1)], G=[(0, 1), (0, 0), (.9, 0)],
             P=[(0, 1), (0, 0), (1, 0), (1, 1)], T=[[(0, 0), (1, 0)], [(.5, 0), (.5, 1)]], D=[(.5, 0), (1, 1), (0, 1), (.5, 0)], M=[(0, 1), (0, 0), (.5, .6), (1, 0), (1, 1)],
             K=[[(0, 0), (0, 1)], [(1, 0), (0, .55), (1, 1)]], X=[[(0, 0), (1, 1)], [(1, 0), (0, 1)]])


def greek(c, k, x, y, h, v, w=8, a=255):
    g = GREEK[k]
    for st in (g if isinstance(g[0], list) else [g]):
        p = _p([(x + (px - .5) * h * .72, y + (py - .5) * h) for px, py in st], False); c.drawPath(p, ink(w, v, a))


def letters(c, x0, y0, x1, rows, h, v, seed=5, a=255, w=5, gap=1.7):
    rng = random.Random(seed)
    for j in range(rows):
        x = x0
        while x < x1:
            if rng.random() > .1: greek(c, rng.choice('SHLENIGPTDMKX'), x, y0 + j * h * gap, h, v, w, a)
            x += h * 1.12


def sun(c, x, y, r, a=1.0):
    for i in range(12): q = i * TAU / 12; line(c, x + r * 1.18 * math.cos(q), y + r * 1.18 * math.sin(q), x + r * 1.42 * math.cos(q), y + r * 1.42 * math.sin(q), max(4, r * .08), SUN, 255 * a)
    circ(c, x, y, r, SUN, max(3, min(LW, r * .1)))


def moon(c, x, y, r, dark=0.0):
    circ(c, x, y, r, MOON, max(3, min(LW, r * .1))); c.save(); p = skia.Path(); p.addCircle(x, y, r); c.clipPath(p, True)
    for dx, dy, q in ((-.35, -.2, .22), (.25, .3, .28), (.3, -.4, .13), (-.2, .5, .12)): c.drawCircle(x + dx * r, y + dy * r, q * r, fp('#C3CAD6'))
    if dark > 0: c.drawCircle(x + 2.3 * r * (1 - dark), y, r * 1.12, fp('#5A2A20', 225))
    c.restore(); c.drawCircle(x, y, r, ink(max(3, min(LW, r * .1))))


def darksun(c, x, y, r, k):
    """The Moon covering the Sun. k: 0 (clear) to 1 (covered)."""
    for q, al in ((1.9, 26), (1.55, 44), (1.28, 80)): c.drawCircle(x, y, r * q, fp('#FFF3CF', al * (.4 + .6 * k)))
    c.drawCircle(x, y, r, fp(SUN)); c.save(); p = skia.Path(); p.addCircle(x, y, r * 1.02); c.clipPath(p, True)
    c.drawCircle(x + 2.1 * r * (1 - k), y - .3 * r * (1 - k), r, fp(SHADOW)); c.restore(); c.drawCircle(x, y, r, ink(LW, '#FFF3CF' if k > .9 else INK))


def case(c, x, y, w=300, h=500, wood='#6E4A2A'):
    rect(c, x - w / 2 - 22, y - h / 2 - 22, x + w / 2 + 22, y + h / 2 + 22, wood, LW, r=10); rect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, BRONZE, LW * .8, r=4)


def spiral_pt(x, y, r0, r1, turns, f):  # f: 0..1 along the spiral, starting at the bottom, inside
    a = math.pi / 2 + f * turns * TAU; r = lerp(r0, r1, f); return x + r * math.cos(a), y + r * math.sin(a), a


def spiral(c, x, y, r0, r1, turns, cells, v=DEEP, w=5, ticks=True, a=255):
    gap = (r1 - r0) / turns; p = skia.Path(); n = int(turns * 72)
    for i in range(n + 1): q = spiral_pt(x, y, r0, r1, turns, i / n); p.moveTo(q[0], q[1]) if i == 0 else p.lineTo(q[0], q[1])
    c.drawPath(p, ink(w, v, a))
    if ticks:
        for i in range(cells + 1): px, py, q = spiral_pt(x, y, r0, r1, turns, i / cells); line(c, px, py, px - gap * .42 * math.cos(q), py - gap * .42 * math.sin(q), max(2, w * .5), v, a * .8)


def pointer(c, x, y, r, ang, v=RED, w=11, tip=None):
    ex, ey = x + r * math.cos(ang), y + r * math.sin(ang); line(c, x - r * .12 * math.cos(ang), y - r * .12 * math.sin(ang), ex, ey, w + 7, INK); line(c, x, y, ex, ey, w, v); circ(c, x, y, 15, shade(BRONZE, .8), LW * .8)
    if tip == 'sun': circ(c, ex, ey, 25, SUN, LW)
    if tip == 'moon': circ(c, ex, ey, 25, MOON, LW)


# Zodiac signs reduced to small stick constellations of our own, one per 30 degrees.
STICKS = [[(0, 0), (.5, .4), (1, .1)], [(0, .2), (.4, .8), (1, .5), (.8, 0)], [(0, 0), (.2, 1), (.8, 1), (1, 0)], [(0, .5), (.5, .5), (1, 0), (1, 1)], [(0, 1), (.3, .2), (.8, 0), (1, .6)], [(0, 0), (.4, .4), (.4, 1), (1, .8)]]


def dial(c, x, y, r, cal=1.0, zod=1.0, holes=0, holes_k=0.0):
    circ(c, x, y, r, BRIGHT, LW * 1.3)
    ro, rm, ri = r - 12, r * .82, r * .63
    if holes and holes_k > 0:
        p = skia.Path(); p.addCircle(x, y, r - 7); p.addCircle(x, y, rm); p.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(p, fp(DEEP))
        for i in range(int(holes * holes_k)): q = -math.pi / 2 + TAU * i / holes; c.drawCircle(x + (r * .905) * math.cos(q), y + (r * .905) * math.sin(q), 2.9 * r / 400, fp(BONE))
    else:
        for i in range(120): q = TAU * i / 120; k = .5 if i % 10 else 1; line(c, x + ro * math.cos(q), y + ro * math.sin(q), x + (ro - (ro - rm) * k) * math.cos(q), y + (ro - (ro - rm) * k) * math.sin(q), 3 if i % 10 else 5, DEEP, 255 * cal)
    c.drawCircle(x, y, rm, ink(LW, DEEP, 255 * max(cal, .25)))
    if zod > 0:
        p = skia.Path(); p.addCircle(x, y, rm - 3); p.addCircle(x, y, ri); p.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(p, fp('#20505C', 255 * zod))
        for i in range(12):
            q = TAU * i / 12; line(c, x + ri * math.cos(q), y + ri * math.sin(q), x + rm * math.cos(q), y + rm * math.sin(q), 5, BRIGHT, 255 * zod)
            m = q + TAU / 24; mx, my, k = x + (ri + rm) / 2 * math.cos(m), y + (ri + rm) / 2 * math.sin(m), (rm - ri) * .5
            pts = [(mx + (a - .5) * k, my + (b - .5) * k) for a, b in STICKS[i % 6]]
            for u, v in zip(pts, pts[1:]): line(c, *u, *v, 2.5, BONE, 170 * zod)
            for u in pts: c.drawCircle(*u, 4.2, fp(BONE, 255 * zod))
    circ(c, x, y, ri, shade(BRONZE, .92), LW)


# ------------------------------------------------------------------ icons (about 300 px wide around 0,0)
def _ic_jar(c, t, o):
    shape(c, _p([(-34, -150), (34, -150), (30, -96), (110, -60, 96, 60, 20, 150), (-20, 150), (-96, 60, -110, -60, -30, -96)]), '#C9754B', LW)
    for sg in (-1, 1): c.drawPath(_p([(sg * 32, -132), (sg * 104, -136, sg * 104, -70, sg * 74, -48)], False), ink(LW * 2.2)); c.drawPath(_p([(sg * 32, -132), (sg * 104, -136, sg * 104, -70, sg * 74, -48)], False), ink(LW * .9, '#C9754B'))
    line(c, -78, 0, 78, 0, LW, DEEP); line(c, -72, 26, 72, 26, LW, DEEP)


def _ic_statue(c, t, o):
    rect(c, -90, 96, 90, 150, STONE_D, LW, r=4)
    shape(c, _p([(-74, 96), (-96, 0, -70, -40, -30, -52), (30, -52), (70, -40, 96, 0, 74, 96)]), VERD, LW); circ(c, 0, -96, 48, VERD, LW)
    for i in range(7): q = math.pi + i * math.pi / 6; circ(c, 46 * math.cos(q), -108 + 40 * math.sin(q), 15, VERD_D, LW * .6)
    for k in (-34, 0, 34): line(c, k, -20, k * 1.3, 90, LW * .7, VERD_D)


def _ic_ring(c, t, o):
    c.drawOval(skia.Rect(-92, -40, 92, 144), ink(LW * 5)); c.drawOval(skia.Rect(-92, -40, 92, 144), ink(LW * 3, '#E8B84A')); poly(c, [(-52, -84), (52, -84), (72, -52), (0, 6), (-72, -52)], '#58B7A5', LW)
    line(c, -72, -52, 72, -52, LW * .7); line(c, -20, -52, 0, 4, LW * .6); line(c, 20, -52, 0, 4, LW * .6)


def _ic_coins2(c, t, o):
    for x, y, r in ((-62, 40, 0), (58, 56, 0), (0, -46, 0)): circ(c, x, y, 78, '#CBD0D6', LW); c.drawCircle(x, y, 60, ink(4, '#7C828C')); greek(c, 'SHL'[int(x > 0) + (2 if x == 0 else 0) if x != 0 else 2], x, y, 56, '#5C636E', 8)


def _ic_boat(c, t, o):
    line(c, 0, -150, 0, 50, LW * 1.6); poly(c, [(8, -140), (120, 20), (8, 20)], BONE, LW); poly(c, [(-8, -110), (-92, 20), (-8, 20)], '#D8784C', LW)
    shape(c, _p([(-150, 44), (150, 44), (120, 120, 60, 124, 0, 124), (-60, 124, -120, 120, -150, 44)]), '#8A5A32', LW); line(c, -138, 74, 138, 74, LW * .8, BONE)


def _ic_handle(c, t, o):
    rect(c, -140, -20, 40, 20, BRONZE, LW, r=8); c.save(); c.translate(40, 0); c.rotate(math.degrees(t * 1.6) % 360); rect(c, -16, -20, 16, 120, BRIGHT, LW, r=10); circ(c, 0, 116, 30, '#6E4A2A', LW); c.restore(); circ(c, 40, 0, 24, DARK, LW)


def _ic_tape(c, t, o):
    rect(c, -160, -95, 160, 95, o.get("fill", '#2B2E3A'), LW * 1.3, r=12); rect(c, -112, -66, 112, 16, '#EDE7DA', LW, r=6); rect(c, -92, -46, 92, -4, '#141821', LW * .8, r=20)
    for x in (-58, 58):
        circ(c, x, -25, 17, '#F4F6FA', LW * .7)
        for i in range(3): q = t * 1.5 + i * TAU / 3; line(c, x, -25, x + 13 * math.cos(q), -25 + 13 * math.sin(q), 4)
    line(c, -110, 48, 110, 48, LW, '#6B7080'); line(c, -110, 68, 40, 68, LW, '#6B7080')


def _ic_tv(c, t, o):
    line(c, -20, -110, -80, -160, LW * 1.2); line(c, 20, -110, 80, -160, LW * 1.2); rect(c, -165, -110, 165, 120, '#8A5A32', LW * 1.2, r=20); rect(c, -140, -84, 70, 94, '#9CC8FF', LW, r=26)
    for y in (-50, 6): circ(c, 116, y, 20, BONE, LW * .8)
    for i in range(4): line(c, 92, 46 + i * 14, 142, 46 + i * 14, 5)
    line(c, -100, 120, -116, 150, LW * 1.4); line(c, 100, 120, 116, 150, LW * 1.4)


def _ic_zodiac(c, t, o): dial(c, 0, 0, 150, .6, 1.0)


ICONS.update(gear223=lambda c, t, o: gear(c, 0, 0, 150, 223, 0, depth=5, lw=3), gear=lambda c, t, o: gear(c, 0, 0, 145, 24, t * .5), scrap=lambda c, t, o: lump(c, 0, 0, .7), jar=_ic_jar, statue=_ic_statue, ring=_ic_ring, coins2=_ic_coins2, boat=_ic_boat,
             handle=_ic_handle, tape=_ic_tape, tv=_ic_tv, zodiac=_ic_zodiac, darksun=lambda c, t, o: darksun(c, 0, 0, 100, 1.0), smoon=lambda c, t, o: moon(c, 0, 0, 120), ssun=lambda c, t, o: sun(c, 0, 0, 96))


# ------------------------------------------------------------------ backgrounds
def bg_slate(c, seed=2):
    """Deep teal with faint compass circles: the look of this story."""
    _full(c, sp(radial(960, 500, 1350, [hx('#1E626B'), hx(SEA), hx(SEA_D)], [0, .5, 1])))
    for x, y, r in ((300, 240, 420), (1650, 860, 520), (960, 540, 760)): c.drawCircle(x, y, r, ink(2.5, SEA_L, 90)); c.drawCircle(x, y, r * .72, ink(2, SEA_L, 60))


def bg_wall(c):
    _full(c, sp(linear(0, 0, 0, 1080, [hx('#C9BC9E'), hx('#E4DAC2'), hx('#B9AA89')], [0, .6, 1])))
    for x in (110, 1690): rect(c, x - 20, 60, x + 160, 110, BONE, LW); rect(c, x, 110, x + 140, 900, '#EFE6D2', LW); [line(c, x + 28 * k, 130, x + 28 * k, 890, 4, STONE_D) for k in range(1, 5)]
    c.drawRect(skia.Rect(-900, 900, W + 900, H + 700), fp('#8F7F60')); line(c, -900, 900, W + 900, 900, LW)


def bg_night(c, horizon=True):
    _full(c, sp(linear(0, 0, 0, 1080, [hx('#0B1026'), hx('#1C2A55'), hx('#47517F')], [0, .6, 1]))); rng = random.Random(8)
    for _ in range(170): c.drawCircle(rng.uniform(-100, W + 100), rng.uniform(-60, 800), rng.choice((1.5, 2, 3)), fp('#FFFFFF', rng.randint(80, 230)))
    if horizon: c.drawPath(_p([(-900, 900), (-200, 820, 300, 930, 800, 880), (1200, 830, 1700, 940, W + 900, 860), (W + 900, H + 700), (-900, H + 700)]), fp('#141D33'))


def bg_sea(c):
    _full(c, sp(linear(0, 190, 0, 1080, [hx('#3FA3A6'), hx('#17606A'), hx('#08242D')], [0, .45, 1]))); c.drawRect(skia.Rect(-900, -700, W + 900, 190), fp('#CFE6EC'))
    for i in range(7): x = 100 + i * 300; c.drawPath(_p([(x, 190), (x + 90, 190), (x - 60, 900), (x - 260, 900)]), fp('#FFFFFF', 15))
    c.drawPath(_p([(-900, 960), (-200, 900, 300, 990, 800, 950), (1300, 900, 1700, 980, W + 900, 930), (W + 900, H + 700), (-900, H + 700)]), fp('#0C2024'))


def make_kind(Shot, Actor):
    """Built this way so shots.py can register the kind without a circular import."""

    class Gears(Shot):
        kind = "gears"; vig = .42

        def __init__(self, *a):
            super().__init__(*a); sp_ = self.spec; self.scene = sp_.get("scene", "train"); self.setname = None; self.night = False; self.dark_ok = False
            if not hasattr(self, "d_" + self.scene): raise SystemExit(f"shot {self.sh['k']}: unknown gears scene '{self.scene}'")
            for d in sp_.get("chars", []): self.actors.append(Actor(self, d, d.get("x", 1600), d.get("y", 1040), d.get("s", .7), d.get("face", -.6)))
            self.q = {k[:-3]: self.cue(sp_[k]) for k in sp_ if k.endswith("_at")}
            self.marks = [dict(d, t=self.cue(d.get("at"), .1 + .3 * i)) for i, d in enumerate(sp_.get("marks", []))]
            self.sum = [dict(d, t=self.cue(d.get("at"), .1 + .3 * i)) for i, d in enumerate(sp_.get("sum", []))]
            self.events += [("pop", d["t"]) for d in self.marks + self.sum]
            soft = {"glow", "dark", "slow", "cloud", "go", "dive", "center"}
            for k, q in self.q.items():
                if k not in soft: self.events.append(("tick" if k in ("gear", "count", "gears", "holes", "jam") else "pop", q))

        def light_on(self): return False

        def on(self, key, t, d=.6, default=1.0):
            return default if key not in self.q else ease_out(K(t, self.q[key], d))

        def label_x(self): return super().label_x() if self.actors else 960
        def default_zoom(self): return 1.04
        def build_bg(self, c): self.info = {}; getattr(self, "b_" + self.scene, lambda c_: bg_slate(c_))(c)

        def world(self, c, t):
            self.draw_bg(c); getattr(self, "d_" + self.scene)(c, t)
            for a in self.actors: a.draw(c, t)
            self.world_props(c, t)

        # --- museum
        def b_museum(self, c): bg_wall(c)

        def d_museum(self, c, t):
            e = self.on("eclipse", t, 1.4, 0)
            if e > 0: c.save(); c.translate(960, 220); c.scale(e, e); darksun(c, 0, 0, 105, ease(K(t, self.q["eclipse"], 2.2))); c.restore()
            x = self.spec.get("x", 960); y = 650 if "eclipse" in self.q else 520
            rect(c, x - 190, y + 210, x + 190, 1010, STONE, LW); rect(c, x - 230, y + 168, x + 230, y + 220, BONE, LW, r=4)
            lump(c, x, y + 10, .82); c.drawRect(skia.Rect(x - 215, y - 180, x + 215, y + 166), fp('#FFFFFF', 34)); c.drawRect(skia.Rect(x - 215, y - 180, x + 215, y + 166), ink(LW, '#5B6B70')); line(c, x - 180, y - 20, x - 100, y - 150, 9, '#FFFFFF', 130)

        # --- skybox
        def b_skybox(self, c): bg_night(c, False)

        def d_skybox(self, c, t):
            u = self.on("open", t, 1.6, ease_out(K(t, self.t0 + .3, 1.6))); x, y = 960, 760
            for q, al in ((520, 20), (380, 30), (240, 50)): c.drawCircle(x, y - 60, q * u, fp(SUN, al))
            for i in range(26):
                a = math.pi * (1.06 + .88 * ((i * 37) % 26) / 26); r = (300 + (i * 83) % 330) * u; c.drawCircle(x + r * math.cos(a), y + r * math.sin(a), 4 + i % 4, fp('#FFFFFF', 230 * u))
            for f, r, k in ((1.28, 470, 'sun'), (1.72, 470, 'moon'), (1.5, 560, 'p1'), (1.12, 560, 'p2'), (1.88, 570, 'p3')):
                a = math.pi * (f + .012 * math.sin(t + r)); px, py = x + r * u * math.cos(a), y + r * u * .92 * math.sin(a)
                if u > .06: sun(c, px, py, 74 * u) if k == 'sun' else moon(c, px, py, 74 * u) if k == 'moon' else circ(c, px, py, 26 * u, {'p1': '#D8784C', 'p2': '#E9D8A6', 'p3': VERD_L}[k], LW * .8)
            poly(c, [(x - 230, y), (x + 230, y), (x + 180, y - 70), (x - 180, y - 70)], DEEP, LW); rect(c, x - 230, y, x + 230, y + 230, '#6E4A2A', LW * 1.2, r=6); rect(c, x - 200, y + 26, x + 200, y + 204, BRONZE, LW, r=4)
            gear(c, x - 70, y + 116, 66, 26, t * .8, BRIGHT, spokes=0); gear(c, x + 50, y + 116, 53, 21, -t * .8 * 26 / 21 + .1, BRIGHT, spokes=0)
            c.save(); c.translate(x + 230, y + 116); rect(c, 0, -12, 46, 12, DARK, LW, r=4); k = math.cos(t * 1.6); rect(c, 40, min(0, 80 * k), 62, max(0, 80 * k), BRIGHT, LW, r=6); circ(c, 51, 80 * k, 20, '#6E4A2A', LW); c.restore()

        # --- dive
        def b_dive(self, c):
            if self.spec.get("seabed"): _full(c, sp(linear(0, 0, 0, 1080, [hx('#1B6C75'), hx('#0E414B'), hx('#061B22')], [0, .5, 1])))
            else: bg_sea(c)

        def wreck(self, c, x, y, s):
            c.save(); c.translate(x, y); c.rotate(-7); c.scale(s, s); w = LW / s if s < 1 else LW
            shape(c, _p([(-330, -30), (-250, 70, 220, 90, 330, -70), (290, 60, 230, 120, 120, 130), (-200, 130), (-280, 110, -320, 50, -330, -30)]), '#5B4027', w)
            for i in range(7): k = -230 + i * 72; line(c, k, -26 + 6 * (i % 2), k + 10, 118, w * 1.3, '#38260F')
            line(c, 30, 40, 84, -190, w * 3, INK); line(c, 30, 40, 84, -190, w * 1.8, '#5B4027'); c.restore()

        def d_dive(self, c, t):
            if self.spec.get("seabed"):
                c.drawPath(_p([(-900, 820), (0, 760, 600, 880, 1100, 830), (1500, 790, 1700, 850, W + 900, 800), (W + 900, H + 700), (-900, H + 700)]), fp('#132F2E')); self.wreck(c, 900, 700, 1.35)
                for x, y, k, r in ((420, 860, 'jar', -70), (1390, 850, 'jar', 80), (1560, 900, 'statue', 64)): c.save(); c.translate(x, y); c.rotate(r); c.scale(.62, .62); ICONS[k](c, 0, {}); c.restore()
                lump(c, 1120, 900, .55, rot=8)
                for i in range(14): yy = (900 - (t * 60 + i * 97) % 900); c.drawCircle(300 + (i * 211) % 1400 + 8 * math.sin(t * 2 + i), yy, 5 + i % 4, ink(3, '#BFE5E5', 120))
                return
            u = ease(self.on("dive", t, 3.2, K(t, self.t0 + .3, 3.0))); x = 620
            for i in range(12): q = -200 + i * 200 + 20 * math.sin(t + i); c.drawPath(_p([(q, 190), (q + 50, 176, q + 90, 204, q + 140, 190)], False), ink(6, '#FFFFFF', 200))
            self.wreck(c, 760, 860, .95); c.save(); c.translate(x, 130 + 5 * math.sin(t * 1.4)); c.scale(.8, .8); _ic_boat(c, t, {}); c.restore()
            dy = lerp(260, 770, u); line(c, x + 40, 210, x + 40, dy - 50, 5, BONE)
            c.save(); c.translate(x + 40, dy); circ(c, 0, -22, 34, BRIGHT, LW); circ(c, 6, -22, 17, '#BFE5E5', LW * .8); rect(c, -32, 10, 32, 82, '#D9CFB8', LW, r=14)
            for sg in (-1, 1): line(c, sg * 30, 24, sg * 62, 48 + 10 * math.sin(t * 3 + sg), LW * 2.4); line(c, sg * 14, 82, sg * 20, 124 + 6 * math.sin(t * 3 - sg), LW * 2.8)
            c.restore()
            for i in range(6): yy = dy - 70 - (t * 120 + i * 60) % max(60, dy - 280); c.drawCircle(x + 78 + 10 * math.sin(t * 3 + i), yy, 6 + i % 3 * 2, ink(3, '#FFFFFF', 170))
            gx = 1130; line(c, gx, 190, gx, 846, 9, BONE)
            for i in range(10): line(c, gx, 190 + i * 72.9, gx + (46 if i % 3 == 0 else 26), 190 + i * 72.9, 7, BONE)
            line(c, gx - 60, dy, gx + 60, dy, 10, SUN)
            if self.spec.get("depth_text"): note(c, self.spec["depth_text"], gx + 80, 800, 96, SUN, K(t, self.q.get("dive", self.t0) + 2.0, .4), align='left', max_w=500, stroke=14)

        # --- scrap
        def d_scrap(self, c, t):
            x = self.spec.get("x", 800); g = self.on("gear", t, .5, 0); l = self.on("letters", t, .5, 0); lump(c, x, 540, 1.75)
            if g > 0:
                c.save(); c.translate(x, 540); c.scale(1.75, 1.75); c.drawPath(gear_path(150, 60, 13, .5, .5 + 4.7 * g), ink(9, SUN)); c.restore()
            if l > 0: letters(c, x + 110, 730, x + 330, 2, 40, '#FFF3CF', 9, 255 * l, 7); c.drawOval(skia.Rect(x + 70, 690, x + 370, 840), ink(8, SUN, 230 * l))

        # --- train
        def d_train(self, c, t):
            th = self.spec.get("teeth", [48, 24]); k = self.spec.get("k", 7.2); r = [n * k for n in th]; w0 = self.spec.get("speed", .5)
            total = 2 * sum(r) - 22 * (len(r) - 1); x = self.spec.get("x", 960) - total / 2; ang, om, px = 0.0, w0, None; y = self.spec.get("y", 500); cols = [BRONZE, BRIGHT, '#B06B3A', VERD]
            for i, n in enumerate(th):
                cx = x + r[i]; x += 2 * r[i] - 22
                if i: om = -om * th[i - 1] / n
                a = om * (t - self.t0) + (math.pi if i else 0) + (TAU / n * .5 if i else 0) + (TAU / th[0] * .0)
                gear(c, cx, y, r[i], n, a, cols[i % 4], depth=26); q = a + .4; circ(c, cx + r[i] * .62 * math.cos(q), y + r[i] * .62 * math.sin(q), 17, RED, LW * .8)
                if self.spec.get("count"): note(c, f"{n} TEETH", cx, y + max(r) + 92, 74, BONE, K(t, self.t0 + .2 + .3 * i, .3), stroke=12, max_w=520)
            for j, d in enumerate(self.sum):
                note(c, d["text"], d.get("x", 960), d.get("y", 1000 - 90 * (len(self.sum) - 1 - j)), d.get("size", 84), SUN, K(t, d["t"], .3), stroke=14, max_w=1500)

        # --- pieces
        def d_pieces(self, c, t):
            n = self.spec.get("count", 82); rng = random.Random(6); cols = 13; k = 0
            for i in range(n):
                a = pop(K(t, self.t0 + .1 + 1.3 * i / n, .25)); row, cl = divmod(i, cols); m = cols if row < n // cols else n % cols
                x = 960 + (cl - (m - 1) / 2) * 128 + rng.uniform(-14, 14); y = 190 + row * 104 + rng.uniform(-10, 10); s = rng.uniform(.13, .22) * (1.35 if i < 7 else 1); rot = rng.uniform(0, 360)
                if a > 0: lump(c, x, y, s * a, 20 + i, i < 7, rot)
            if self.spec.get("text"): note(c, self.spec["text"], 960, 1000, 116, SUN, K(t, self.t0 + 1.0, .3), stroke=15)

        # --- survive
        def d_survive(self, c, t):
            u = self.on("third", t, 1.0, 0); case(c, 400, 480, 330, 600, '#38261A'); rect(c, 235, 180, 565, 780, SEA_D, LW * .8, r=4); h = 600 / 3 * u
            c.save(); c.clipRect(skia.Rect(238, 780 - h, 562, 777)); rect(c, 235, 180, 565, 780, VERD, 0); rng = random.Random(2); [c.drawCircle(rng.uniform(235, 565), rng.uniform(560, 780), rng.uniform(8, 34), fp(rng.choice((BRONZE, VERD_L, VERD_D)), 150)) for _ in range(40)]; c.restore()
            line(c, 235, 780 - h, 565, 780 - h, LW, SUN, 255 * u); note(c, "ABOUT 1/3 SURVIVES", 400, 900, 78, SUN, u, stroke=13, max_w=640)
            if "gears" in self.q:
                for i in range(30):
                    a = pop(K(t, self.q["gears"] + .9 * i / 30, .25)); x, y = 840 + (i % 6) * 170, 190 + (i // 6) * 140
                    if a > 0: gear(c, x, y, (44 + (i * 17) % 22) * a, 18 + (i * 7) % 16, t * (.5 if i % 2 else -.6), [BRONZE, BRIGHT, '#B06B3A', VERD][i % 4], depth=11, spokes=0, lw=4)
                note(c, "30 GEARS", 1265, 900, 96, BONE, K(t, self.q["gears"] + .7, .3), stroke=13)

        # --- scan
        def d_scan(self, c, t):
            rv = self.on("reveal", t, 1.0, 0); tx = self.on("text", t, .8, 0); x, y = 960, 500
            rect(c, 150, 330, 420, 690, '#3D5560', LW * 1.2, r=16); rect(c, 420, 460, 480, 560, '#7E98A2', LW, r=6); note(c, "X-RAYS", 285, 520, 64, BONE, max_w=230)
            pulse = 60 + 30 * math.sin(t * 6); c.drawPath(_p([(480, 510), (1480, 190), (1480, 810)]), fp('#9CE0FF', pulse)); rect(c, 1480, 170, 1530, 830, '#7E98A2', LW, r=6)
            c.drawOval(skia.Rect(x - 250, 760, x + 250, 830), fp('#22343B')); c.drawOval(skia.Rect(x - 250, 760, x + 250, 830), ink(LW)); a = t * 24
            for i in range(8): q = math.radians(a + i * 45); line(c, x + 215 * math.cos(q), 795 + 26 * math.sin(q), x + 245 * math.cos(q), 795 + 31 * math.sin(q), 6, SUN)
            w = 1 - .22 * abs(math.sin(math.radians(a) * .5)) * (1 - rv); c.save(); c.translate(x, y); c.scale(w * 1.25, 1.25)
            c.saveLayerAlpha(None, int(255 * (1 - .8 * rv))); lump(c, 0, 0, 1.0); c.restore()
            if rv > 0:
                for gx, gy, r, n, sp in ((-60, -10, 118, 48, .3), (66, 48, 66, 27, -.53), (74, -72, 56, 23, -.6), (-108, -112, 40, 18, .8)):
                    c.save(); c.translate(gx, gy); c.rotate(math.degrees(t * sp)); p = gear_path(r, n, 11); p.close(); c.drawPath(p, fp('#9CE0FF', 60 * rv)); c.drawPath(p, ink(5, '#DDF6FF', 255 * rv)); c.drawCircle(0, 0, 10, ink(5, '#DDF6FF', 255 * rv)); c.restore()
            if tx > 0: letters(c, -140, 122, 150, 2, 24, SUN, 11, 255 * tx, 5, 1.5)
            c.restore()

        # --- whole
        def d_whole(self, c, t):
            f, b, h, pa = self.on("front", t, .5), self.on("back", t, .5), self.on("handle", t, .5), self.on("paper", t, .5, 0); y = 500
            xs = 960 if "back" not in self.q and "front" not in self.q else 640
            if pa > 0:
                x = 300; c.save(); c.translate(x, y + 34); rect(c, -170, -255 * 1.0, 170, 255, '#FFFFFF', LW, r=2)
                for i in range(9): line(c, -120, -190 + i * 44, 120 - (i % 3) * 40, -190 + i * 44, 6, '#B9C3CC')
                c.restore(); note(c, "SHEET OF PAPER", x, 880, 52, BONE, pa, stroke=9, max_w=400)
            for x, on, back_ in ((770, f, False), (1380, b, True)):
                case(c, x, y, 330, 566)
                if not back_:
                    if on > 0: c.save(); c.translate(x, y); c.scale(on, on); dial(c, 0, 0, 158); pointer(c, 0, 0, 104, t * .6, SUN, 8, None); pointer(c, 0, 0, 92, t * 2.1, MOON, 8, None); c.restore()
                    for yy in (y - 226, y + 226): letters(c, x - 128, yy - 18, x + 134, 2, 22, DEEP, 4, 200, 3.5, 1.7)
                elif on > 0:
                    for yy, tn, cells in ((y - 142, 5, 60), (y + 142, 4, 60)):
                        circ(c, x, yy, 134, BRIGHT, LW * .8); spiral(c, x, yy, 50, 122, tn, cells, DEEP, 4, False); pointer(c, x, yy, 112, t * (.5 if tn == 5 else -.6), RED, 7)
                note(c, "BACK" if back_ else "FRONT", x, 880, 74, BONE, on, stroke=12)
            if h > 0:
                hx0 = 957; c.save(); c.translate(hx0, y); rect(c, 0, -13, 56, 13, DARK, LW, r=4); k = math.cos(t * 2); rect(c, 46, min(0, 96 * k), 72, max(0, 96 * k), BRIGHT, LW, r=6); circ(c, 59, 96 * k, 24, '#6E4A2A', LW); c.restore(); note(c, "HANDLE?", 1070, 296, 60, SUN, h, stroke=11, max_w=260)

        # --- front
        def d_front(self, c, t):
            x, y, r = self.spec.get("x", 960), 500, self.spec.get("r", 410); h = self.on("hands", t, .6); hk = self.on("holes", t, 1.6, 0)
            dial(c, x, y, r, self.on("cal", t, .6), self.on("zod", t, .6), self.spec.get("holes", 0), hk)
            for key, rr in (("cal", .91), ("zod", .725)):
                if key in self.q:
                    g = 1 - K(t, self.q[key] + 1.6, .5); g = g if t > self.q[key] else 0; c.drawCircle(x, y, r * rr, ink(r * (.15 if key == "cal" else .17), '#FFF3CF', 120 * g))
            pk = self.on("planets", t, .6, 0)
            if pk > 0:
                for i, (v, sp) in enumerate((('#B8C0CC', 1.9), ('#EBD9A0', 1.2), ('#D8673E', .5), ('#D9A066', .2), ('#B9A97A', .12))):
                    rr = r * (.16 + .085 * i); c.drawCircle(x, y, rr, ink(5, DEEP, 210 * pk)); a = t * sp * .8 + i * 1.9; circ(c, x + rr * math.cos(a), y + rr * math.sin(a), 19 * pk, v, LW * .8)
            if h > 0 and not self.spec.get("bare"):
                a = -math.pi / 2 + .22 * (t - self.t0); pointer(c, x, y, r * .60 * h, a, SUN, 11, 'sun'); pointer(c, x, y, r * .5 * h, a * 1.0 + 1.1 + (t - self.t0) * .9, MOON, 11, 'moon')

        # --- moon
        def b_moon(self, c): bg_night(c, False)

        def d_moon(self, c, t):
            x, y, A, B, e = self.spec.get("x", 960), 500, 560, 330, .34; f = A * .5  # an exaggerated oval, equal-time dots
            def pos(M):
                E = M
                for _ in range(6): E = M + .5 * math.sin(E)
                return x + A * (math.cos(E) - .5) * .86 + f * .3, y + B * math.sin(E)
            c.drawPath(_p([pos(i * TAU / 90) for i in range(90)]), ink(4, '#9CC8FF', 90))
            for i in range(24): c.drawCircle(*pos(i * TAU / 24), 9, fp('#9CC8FF', 210))
            ex, ey = x - A * .43 + f * .3 + A * .43 * .55, y; ex = x + f * .3 + 0; circ(c, ex, ey, 92, '#3F86B8', LW); c.save(); p = skia.Path(); p.addCircle(ex, ey, 89); c.clipPath(p, True)
            for dx, dy, q in ((-40, -30, 44), (34, 24, 50), (20, -62, 26)): c.drawCircle(ex + dx, ey + dy, q, fp('#7DB07A'))
            c.restore(); c.drawCircle(ex, ey, 92, ink(LW)); m = pos((t - self.t0) * .95 + 2.6); moon(c, *m, 52)
            q = self.on("slow", t, .5, 0)
            note(c, "FASTER", pos(0)[0] - 10, y - 250, 78, SUN, q, stroke=13, max_w=400); note(c, "SLOWER", pos(math.pi)[0] + 60, y - 290, 78, '#9CC8FF', q, stroke=13, max_w=400)
            note(c, "exaggerated to show it", 960, 960, 44, BONE)

        # --- pinslot: gear 2 is driven only by the pin, so its uneven speed here is the real geometry
        def d_pinslot(self, c, t):
            x, y = self.spec.get("x", 760), 500; e, d = 86, 210; om = .95; a = om * (t - self.t0) - 1.2; x2, y2 = x + e, y
            px, py = x + d * math.cos(a), y + d * math.sin(a); b = math.atan2(py - y2, px - x2); R = math.hypot(px - x2, py - y2); rate = om * d * (d - e * math.cos(a)) / (R * R)
            s, p_, ce = self.on("slot", t, .5), self.on("pin", t, .5), self.on("center", t, .5)
            gear(c, x, y, 350, 50, a, BRONZE, depth=24, spokes=0, hub=False)
            if s > 0:
                c.save(); c.translate(x2, y2); c.rotate(math.degrees(b)); c.saveLayerAlpha(None, int(225 * s)); p = gear_path(330, 50, 24); p.close()
                sl = skia.Path(); sl.addRoundRect(skia.Rect(96, -25, 306, 25), 25, 25); p.addPath(sl); p.setFillType(skia.PathFillType.kEvenOdd); shape(c, p, '#4F9A8D', LW); c.restore(); c.restore()
            if p_ > 0: circ(c, px, py, 23 * back(p_, 1.3), RED, LW)
            for cx, cy, v in ((x, y, BRIGHT), (x2, y2, VERD_L)):
                if ce > 0 and (s > 0 or v == BRIGHT): circ(c, cx, cy, 15, v, LW); line(c, cx, cy - 30, cx, cy - 15, 5, INK, 255 * ce); line(c, cx, cy + 15, cx, cy + 30, 5, INK, 255 * ce)
            if s > .9 and self.spec.get("meter", True):
                mx = 1560; note(c, "SECOND GEAR", mx, 290, 62, VERD_L, stroke=11, max_w=520); rect(c, mx - 210, 330, mx + 210, 390, SEA_D, LW, r=30); u = min(1, max(0, (rate / om - .6) / 1.2)); q = mx - 180 + 360 * u
                circ(c, q, 360, 27, SUN if u > .4 else '#9CC8FF', LW); note(c, "SLOWER", mx - 130, 460, 52, '#9CC8FF', max_w=230); note(c, "FASTER", mx + 130, 460, 52, SUN, max_w=230)
                note(c, "offset exaggerated", mx, 540, 42, BONE)

        # --- spiral
        def d_spiral(self, c, t):
            sp_ = self.spec; x, y, r = sp_.get("x", 960), 505, 420; tn, n = sp_.get("turns", 5), sp_.get("cells", 235); circ(c, x, y, r, BRIGHT, LW * 1.4); r0, r1 = 150, r - 26; gap = (r1 - r0) / tn
            if sp_.get("eclipses"):  # one mark every six months or so, not a copy of the real sequence
                for i in range(2, n, 6): a_ = spiral_pt(x, y, r0, r1, tn, (i + .5) / n); c.drawCircle(a_[0] - gap * .25 * math.cos(a_[2]), a_[1] - gap * .25 * math.sin(a_[2]), 9, fp(SHADOW if i % 4 else '#A33A22'))
            spiral(c, x, y, r0, r1, tn, n, DEEP, 5); go = self.q.get("go", self.t0 + .3); u = min(.995, max(0, (t - go) / max(3.5, self.t1 - go - .3))) if t > go else 0; q = spiral_pt(x, y, r0, r1, tn, u)
            pointer(c, x, y, math.hypot(q[0] - x, q[1] - y), q[2], RED, 10); circ(c, q[0], q[1], 14, RED, LW * .8)

        # --- games
        def d_games(self, c, t):
            x, y, r = self.spec.get("x", 960), 500, 400; o = self.on("olympia", t, .4, 0); circ(c, x, y, r, BRIGHT, LW * 1.4); names = (("YEAR 1", "OLYMPIA"), ("YEAR 2", "NEMEA"), ("YEAR 3", "PYTHIA"), ("YEAR 4", "NEMEA"))
            if o > 0: p = skia.Path(); p.moveTo(x, y); p.arcTo(skia.Rect(x - r + 4, y - r + 4, x + r - 4, y + r - 4), -90, 90, False); p.close(); c.drawPath(p, fp('#FFF3CF', 220 * o))
            line(c, x - r, y, x + r, y, LW, DEEP); line(c, x, y - r, x, y + r, LW, DEEP)
            for i, (a, b) in enumerate(names):
                q = -math.pi / 4 - i * math.pi / 2; px, py = x + r * .6 * math.cos(q), y + r * .56 * math.sin(q); note(c, a, px, py - 14, 44, DARK, max_w=240); note(c, b, px, py + 44, 64, INK, max_w=250)
            q = -math.pi / 2 - .5 * (t - self.t0); end = -math.pi / 4  # this pointer runs anticlockwise, like the original
            if 'olympia' in self.q: q0 = -math.pi / 2 - .5 * (min(t, self.q['olympia']) - self.t0); goal = end - TAU * math.ceil((end - q0) / TAU + 1e-6) if q0 < end else end; q = lerp(q0, goal, ease(K(t, self.q['olympia'], 1.0)))
            pointer(c, x, y, r * .3, q, RED, 10)

        # --- saros
        def b_saros(self, c): bg_night(c, False)

        def d_saros(self, c, t):
            a = self.on("again", t, 1.8, 0); y = 420; body = self.spec.get("body"); B = (lambda: moon(c, 330, y, 105)) if body == "moon" else (lambda: darksun(c, 330, y, 120, 1.0)); B()
            n = int(60 * a)
            for i in range(n): x = 500 + i * 15.6; c.drawCircle(x, y, 6.5 if i % 2 else 5, fp(MOON if i % 2 else '#7C86A8'))
            k = K(t, self.q.get("again", self.t0) + 1.7, .4)
            if k > 0: c.save(); c.translate(1590, y); c.scale(back(k, 1.3), back(k, 1.3)); moon(c, 0, 0, 105) if body == "moon" else darksun(c, 0, 0, 120, 1.0); c.restore()
            note(c, self.spec.get("text", "223 CYCLES OF THE MOON"), 960, y - 110, 92, BONE, a, stroke=14, max_w=840); yr = self.on("years", t, .4, 0); note(c, self.spec.get("sub", "A LITTLE OVER 18 YEARS"), 960, y + 210, 92, SUN, yr, stroke=14, max_w=1000)

        # --- wheel
        def d_wheel(self, c, t):
            x, y, r = self.spec.get("x", 960), 500, 400; k = self.on("count", t, 1.8, 0); rot = 0 if k < 1 else (t - self.q.get("count", 0) - 1.8) * .12; c.save(); c.translate(x, y); c.rotate(math.degrees(rot) - 60)
            gone = 5.0; p = gear_path(r, 223, 13, 0, gone); p.lineTo(300 * math.cos(gone - .1), 300 * math.sin(gone - .1)); p.arcTo(skia.Rect(-300, -300, 300, 300), math.degrees(gone - .1), -math.degrees(gone - .14), False); p.close(); shape(c, p, VERD, 4)
            rng = random.Random(4); c.save(); c.clipPath(p, True); [c.drawCircle(345 * math.cos(q) + rng.uniform(-40, 40), 345 * math.sin(q) + rng.uniform(-40, 40), rng.uniform(8, 26), fp(rng.choice((BRONZE, VERD_L, VERD_D)), 130)) for q in [rng.uniform(0, gone) for _ in range(60)]]; c.restore(); c.drawPath(p, ink(3.5))
            if k > 0:
                q = gear_path(r, 223, 13, gone, gone + (TAU - gone) * k); c.drawPath(q, ink(5, SUN)); q2 = gear_path(r, 223, 13, 0, max(.03, gone * k)); c.drawPath(q2, ink(4, SUN))
            c.restore()
            if k > 0: note(c, str(int(round(223 * k))), x, y + 46, 230, BONE, stroke=16, max_w=520); note(c, "TEETH", x, y + 136, 84, SUN, stroke=12)

        # --- glyph
        def d_glyph(self, c, t):
            m, s, h = self.on("moon", t, .4, 0), self.on("sun", t, .4, 0), self.on("hour", t, .4, 0); y0, y1 = 250, 640
            for i in range(-1, 6): x = 90 + i * 348; rect(c, x, y0, x + 348, y1, BRIGHT if i in (1, 3) else BRONZE, LW, r=0)
            for i, k, g, nm in ((1, m, 'S', "MOON"), (3, s, 'H', "SUN")):
                if k > 0:
                    x = 90 + i * 348 + 174; c.save(); c.translate(x, y0 + 170); c.scale(back(k, 1.3), back(k, 1.3)); greek(c, g, 0, 0, 170, INK, 24); c.restore(); note(c, f"{nm} MAY GO DARK", x, y1 + 96, 64, SUN if g == 'H' else MOON, k, stroke=11, max_w=600)
                    if h > 0: line(c, x - 70, y0 + 290, x + 70, y0 + 290, 6, DEEP, 255 * h); note(c, "HOUR", x, y0 + 358, 60, DEEP, h)

        # --- sky
        def b_sky(self, c): bg_night(c)

        def d_sky(self, c, t):
            k = ease(K(t, self.q.get("dark", self.t0 + .4), 2.4)); x = self.spec.get("x", 960); darksun(c, x, 380, 150, k) if self.spec.get("body", "sun") == "sun" else moon(c, x, 380, 150, k)
            u = self.on("cloud", t, 1.8, 0)
            if u > 0:
                for i in range(3):
                    q = lerp(W + 500, x - 170 + i * 180, u); p = skia.Path()
                    for dx, dy, r in ((-120, 14, 70), (-40, -34, 100), (60, -20, 86), (136, 16, 60)): p.addCircle(q + dx, 400 + (i % 2) * 40 + dy, r)
                    p.addRect(skia.Rect(q - 130, 410 + (i % 2) * 40, q + 140, 486 + (i % 2) * 40)); c.drawPath(p, fp('#5C678F', 245))

        # --- timeline
        def d_timeline(self, c, t):
            a, b = self.spec.get("start", -260), self.spec.get("end", 0); x0, x1, y = 180, 1740, 560; X = lambda v: lerp(x0, x1, (v - a) / (b - a)); u = ease_out(K(t, self.t0 + .1, .8)); line(c, x0, y, lerp(x0, x1, u), y, 14, BRIGHT)
            for v in range(a - a % 50 if a % 50 == 0 else a + (-a) % 50, b + 1, 50): line(c, X(v), y - 14, X(v), y + 14, 7, BONE, 255 * u); note(c, f"{-v} BC" if v < 0 else "AD 1", X(v), y + 74, 42, VERD_L, u, max_w=170)
            for i, d in enumerate(self.marks):
                k = K(t, d["t"], .4)
                if k <= 0: continue
                up = d.get("up", i % 2 == 0); x = X(d["year"]); q = 1 if up else -1; hh = d.get("h", 190)
                if d.get("w"): p = fp(d.get("color", SUN), 90 * k); c.drawRoundRect(skia.Rect(X(d["year"] - d["w"]), y - 40, X(d["year"] + d["w"]), y + 40), 20, 20, p)
                line(c, x, y, x, y - q * hh * ease_out(k), 8, d.get("color", SUN)); circ(c, x, y, 20 * back(k, 1.4), d.get("color", SUN), LW); note(c, d["text"], x, y - hh - 34 if up else y + hh + 84, d.get("size", 80), d.get("color", SUN), k, stroke=13, max_w=min(900, 2 * min(x - 60, 1860 - x)))

        # --- jam
        def d_jam(self, c, t):
            j = self.q.get("jam", 1e9); th = [40, 26, 34]; r = [n * 7.6 for n in th]; x = 960 - sum(r) + 20; om = .8; pre = min(t, j) - self.t0
            for i, n in enumerate(th):
                cx = x + r[i]; x += 2 * r[i] - 20
                if i: om = -om * th[i - 1] / n
                wob = .02 * math.sin(t * 34) * math.exp(-max(0, t - j) * .5) if t > j else 0; off = 14 * ease_out(K(t, j, .2)) if i == 1 else 0
                gear(c, cx + off, 480 + off * 1.2, r[i], n, om * pre + wob + (math.pi + TAU / n * .5 if i else 0), [BRONZE, '#B06B3A', BRIGHT][i], depth=27)
            if t > j:
                k = K(t, j, .25); X_ = 960 - sum(r) + 20 + 2 * r[0] - 12
                for i in range(7): a = i * TAU / 7 + .3; line(c, X_ + 46 * math.cos(a), 480 + 46 * math.sin(a), X_ + (46 + 62 * k) * math.cos(a), 480 + (46 + 62 * k) * math.sin(a), 11, RED)

        # --- plate
        def d_plate(self, c, t):
            x = self.spec.get("x", 960); g = self.on("glow", t, .9, 0); c.save(); c.translate(x, 500); c.rotate(-3); p = _p([(-330, -340), (300, -350), (340, -120), (318, 180), (250, 330), (-120, 346), (-300, 300), (-346, 40)]); shape(c, p, VERD, LW * 1.4)
            c.save(); c.clipPath(p, True); rng = random.Random(12); [c.drawCircle(rng.uniform(-340, 340), rng.uniform(-340, 340), rng.uniform(10, 46), fp(rng.choice((VERD_L, VERD_D, BRONZE)), 90)) for _ in range(50)]; letters(c, -285, -285, 330, 9, 38, DEEP, 21, 230, 5.5, 1.75)
            if g > 0: c.save(); c.clipRect(skia.Rect(-400, -360, 400, -360 + 720 * g)); letters(c, -285, -285, 330, 9, 38, '#FFF3CF', 21, 255, 7, 1.75); c.restore()
            c.restore(); c.drawPath(p, ink(LW * 1.4)); c.restore()

        # --- sphere
        def d_sphere(self, c, t):
            x, y, r = self.spec.get("x", 960), 440, 300; k = self.on("planets", t, .7); poly(c, [(x - 40, y + r - 10), (x + 40, y + r - 10), (x + 70, y + r + 130), (x - 70, y + r + 130)], DARK, LW); rect(c, x - 190, y + r + 120, x + 190, y + r + 170, BRONZE, LW, r=10)
            c.drawCircle(x, y, r, fp('#0B2A33', 190)); c.drawCircle(x, y, r, ink(24)); c.drawCircle(x, y, r, ink(13, BRONZE))
            for tilt in (.32, .66): c.save(); c.translate(x, y); c.rotate(-18); o = skia.Rect(-r, -r * tilt, r, r * tilt); c.drawOval(o, ink(15)); c.drawOval(o, ink(8, BRIGHT)); c.restore()
            circ(c, x, y, 34, '#3F86B8', LW)
            for i, (v, rr, sp, q) in enumerate(((SUN, .60, .5, 34), (MOON, .3, 1.7, 23), ('#B8C0CC', .42, 1.2, 14), ('#EBD9A0', .5, .8, 16), ('#D8673E', .70, .36, 16), ('#D9A066', .80, .2, 20), ('#B9A97A', .89, .13, 18))):
                a = t * sp + i * 2.1; kk = 1 if i < 2 else k
                if kk > 0: circ(c, x + r * rr * math.cos(a), y + r * rr * .8 * math.sin(a), q * kk, v, LW * .8)

        # --- melt
        def b_melt(self, c): _full(c, sp(radial(900, 640, 1200, [hx('#8A4520'), hx('#3A1F1B'), hx('#160F14')], [0, .5, 1])))

        def d_melt(self, c, t):
            u = self.on("pour", t, 1.0, 0); c.save(); c.translate(780, 400); c.rotate(38 * u); poly(c, [(-170, -130), (170, -130), (130, 130), (-130, 130)], '#4A4347', LW * 1.4); c.drawOval(skia.Rect(-160, -160, 160, -100), fp('#FFB347')); c.drawOval(skia.Rect(-160, -160, 160, -100), ink(LW))
            if u < .3: c.save(); c.translate(0, -205 + 60 * K(t, self.t0, 1.5)); c.scale(.62, .62); c.clipRect(skia.Rect(-200, -200, 200, 120)); _ic_statue(c, t, {}); c.restore()
            c.restore()
            if u > .5: c.drawPath(_p([(985, 395), (1060, 420, 1080, 520, 1080, 740)], False), ink(40)); c.drawPath(_p([(985, 395), (1060, 420, 1080, 520, 1080, 740)], False), ink(28, '#FFB347'))
            rect(c, 930, 740, 1230, 850, '#6B5A4C', LW * 1.4, r=8); c.drawRect(skia.Rect(950, 744, 1210, 744 + 40 * u), fp('#FFB347')); line(c, 420, 852, 1500, 852, LW * 1.4)
            for i in range(9): q = (t * 90 + i * 71) % 420; c.drawCircle(780 + 60 * math.sin(i * 2.3 + t), 300 - q, 6, fp('#FFB347', 200 - q * .45))

        # --- starwheel
        def b_starwheel(self, c): bg_night(c, False)

        def d_starwheel(self, c, t):
            x, y, r = self.spec.get("x", 960), self.spec.get("y", 480), self.spec.get("r", 360); g = self.on("gear", t, 1.6, 0); a = .12 * (t - self.t0); n = 48
            if g > 0: gear(c, x, y, r, n, a, BRONZE, depth=26, a=max(.02, g))
            for i in range(n):
                q = a + (i + .5) * TAU / n; far = 1 + .5 * math.sin(i * 12.9898) * (1 - g); c.drawCircle(x + r * far * math.cos(q), y + r * far * math.sin(q), 6.5, fp('#FFFFFF', 245))

    return Gears
