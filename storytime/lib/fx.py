"""fx.py: drawn effects for flat cartoon clips: sweat, tears, impact marks, dust, chips, rain, speed lines, shake.
Every function takes a picture (1920x1080 premultiplied RGBA, see toon.py) and gives back a new one.
Time is `i`, the number of the DRAWING since the effect began: i = (f - START) // 2. Outside its life an effect draws nothing.

    im = fx.marks(im, 960, 300, 150, i)          # short lines round a hit
    im = fx.sweat(im, 700, 200, i, size=12)      # drops thrown off a head
    im = fx.jolt(im, i)                          # the whole picture takes the hit
"""
import cv2
import numpy as np
import toon as t

INK = "#000000"
SS = 4                                  # shapes are drawn this much bigger, then scaled down


# ---------- basic shapes ----------
def curve(points, n=16):
    """Smooth line through the points."""
    p = np.array(points, float)
    q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for k in range(1, len(p)):
        a, b, c, d = q[k - 1:k + 3]
        for u in np.linspace(0, 1, n, endpoint=k == len(p) - 1):
            out.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(out)


def shape(im, points, col, ink=0, ink_col=INK):
    """Closed flat shape. ink = outline width in pixels."""
    p = np.array(points, float)
    x0, y0 = np.floor(p.min(0) - ink - 4).astype(int)
    x1, y1 = np.ceil(p.max(0) + ink + 4).astype(int)
    left, top, right, bottom = max(x0, 0), max(y0, 0), min(x1, t.W), min(y1, t.H)
    if left >= right or top >= bottom:
        return im
    fill = np.zeros(((y1 - y0) * SS, (x1 - x0) * SS), np.uint8)
    line = fill.copy()
    q = np.round((p - [x0, y0]) * SS * 16).astype(np.int32)
    cv2.fillPoly(fill, [q], 255, cv2.LINE_AA, 4)
    if ink:
        cv2.polylines(line, [q], True, 255, max(1, round(ink * SS)), cv2.LINE_AA, 4)
    small = lambda m: cv2.resize(m, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)[..., None].astype(np.float32) / 255
    fill, line = small(fill), small(line)
    rgb = t.hexc(col) / 255 * fill * (1 - line) + t.hexc(ink_col) / 255 * line
    layer = np.dstack([rgb, np.maximum(fill * (1 - line) + line, 0)])[top - y0:bottom - y0, left - x0:right - x0]
    out = im.copy()
    out[top:bottom, left:right] = t.over(out[top:bottom, left:right], layer)
    return out


def brush(im, points, width, col=INK, ends=.35):
    """One brush stroke: thick in the middle, thin round ends."""
    line = curve(points)
    d = np.gradient(line, axis=0)
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6)
    normal = np.stack([-d[:, 1], d[:, 0]], 1)
    r = ((ends + (1 - ends) * np.sin(np.pi * np.linspace(0, 1, len(line))) ** .6) * width / 2)[:, None]
    tip = lambda k, s: line[k] + s * d[k] * r[k]
    return shape(im, np.vstack([line + normal * r, tip(-1, 1), (line - normal * r)[::-1], tip(0, -1)]), col)


def disc(im, x, y, rx, ry=None, col="#FFFFFF", ink=0, turn=0, ink_col=INK):
    """Oval with an outline."""
    a, r = np.linspace(0, 2 * np.pi, 56, endpoint=False), np.deg2rad(turn)
    px, py = rx * np.cos(a), (ry or rx) * np.sin(a)
    return shape(im, np.stack([x + px * np.cos(r) - py * np.sin(r), y + px * np.sin(r) + py * np.cos(r)], 1), col, ink, ink_col)


def drop(im, x, y, size, angle=-90, col="#FFFFFF", ink=4):
    """A water drop. angle = where its point looks, in degrees (-90 = up)."""
    a = np.deg2rad(angle + 180)
    d = np.array([[-2.5, 0], [-.6, -.8], [.5, -1], [1.3, 0], [.5, 1], [-.6, .8], [-2.5, 0]]) * size
    turn = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
    return shape(im, curve(d @ turn + [x, y], 8), col, ink)


def shadow(im, x, y, rx, ry=None, col="#C4C4D8"):
    """Flat shadow on the floor. Everything that stands needs one. Draw it before the figure."""
    return disc(im, x, y, rx, ry or rx * .09, col)


# ---------- hits and noise ----------
def marks(im, x, y, r, i, angles=(-150, -120, -90, -60, -30), width=11, col=INK, life=3):
    """Short strokes that fly outwards round a point: a hit, a beep, a surprise. Three drawings, then gone."""
    if not 0 <= i < life:
        return im
    near, far = r * (1 + .13 * i), r * (1.32 + .2 * i)
    for a in np.deg2rad(np.array(angles, float)):
        way = np.array([np.cos(a), np.sin(a)])
        im = brush(im, [way * k + [x, y] for k in (near, (near + far) / 2, far)], width * (1 - .22 * i), col)
    return im


def jolt(im, i, size=14, turn=False):
    """The whole picture shakes from a hit: down, up, down, less each time. Four drawings."""
    if not 0 <= i < 4:
        return im
    k = size * (1, -.55, .28, -.1)[i]
    return t.camera(im, t.W / 2 - k * .5, t.H / 2 - k, 1 + 2.4 * size / t.H, rot=k * .04 if turn else 0)


def shiver(i, size=3):
    """(dx, dy) for a thing under strain or fear, a new one each drawing. Add it to the position."""
    return size * (1, -1)[i % 2], size * (.4, -.5, .1)[i % 3]


# ---------- water ----------
SWEAT = ((-1.0, -5.5, 0, 1.0), (-.25, -7.4, 1, .75), (.75, -6.3, 0, 1.15))      # sideways, first height, late by, size


def sweat(im, x, y, i, size=12, drift=0, ink=None):
    """Drops thrown off a head by effort or panic. (x, y) = top of the head. Start it again on every step or tug."""
    for side, high, late, big in SWEAT:
        u = i - late
        if not 0 <= u <= 3:
            continue
        s = size * big
        vx, vy = side * 1.5 + drift, -2.3 + 1.95 * u
        px = x + size * (side * 5.5 + vx * u)
        py = y + size * (high * .6 - 2.3 * u + .97 * u * u)
        im = drop(im, px, py, s, np.rad2deg(np.arctan2(-vy, -vx)), ink=ink or max(2.5, s * .3))
    return im


def sweat_bead(im, x, y, i, size=16, fall=90):
    """One slow drop that forms on the temple and runs down: worry, a lie, dread. About 12 drawings."""
    if not 0 <= i < 14:
        return im
    grow = min(1, .45 + .2 * i)
    down = 0 if i < 4 else fall * t.ease((i - 4) / 9)
    return drop(im, x, y + down, size * grow, -90, "#FFFFFF", max(3, size * .26))


def tears(im, eyes, i, size=15, fall=170, col="#DDEAF7"):
    """A drop from each eye, again and again, the two eyes not at the same time. eyes as in toon.find_eyes."""
    for n, (x, y, rx, ry, *_) in enumerate(eyes):
        u = (i + 4 * n) % 9
        if i >= 4 * n and u < 8:
            im = drop(im, x + (n - .5) * 6, y + ry + size + fall * (u / 7) ** 1.6, size * min(1, .5 + .25 * u), -90, col, max(3, size * .24))
    return im


def rain(im, f, n=70, col="#FFFFFF", length=70, slope=.22, seed=3):
    """Thin rain on twos. f = film frame."""
    if f < 0:
        return im
    k = f // 2
    rng = np.random.default_rng(seed + k)
    for x, y, s in zip(rng.uniform(-60, t.W + 60, n), rng.uniform(-60, t.H, n), rng.uniform(.5, 1.2, n)):
        im = brush(im, [(x, y), (x - slope * length * s / 2, y + length * s / 2), (x - slope * length * s, y + length * s)], 3 + 2 * s, col, .2)
    return im


# ---------- dust, bits, speed ----------
def puff(im, x, y, i, size=60, side=0, col="#A9A9C6", ink=0):
    """Dust cloud: grows, drifts, breaks up. Five drawings. side = -1 or 1 blows it one way (feet that start or stop)."""
    if not 0 <= i < 5:
        return im
    r = size * (.45, .78, .9, .68, .36)[i]
    for n, (sx, big) in enumerate(((-1.0, .85), (0, 1.1), (1.0, .9))):
        cx = x + sx * size * (.7 + .28 * i) + side * size * .5 * i
        cy = y - size * (.1 + .12 * i) * (1.4 if sx == 0 else 1)
        a = np.linspace(0, 2 * np.pi, 64, endpoint=False)
        wave = r * big * (1 + .13 * np.sin(5 * a + i + 2 * n))
        im = shape(im, np.stack([cx + 1.3 * wave * np.cos(a), cy + .8 * wave * np.sin(a)], 1), col, ink)
    return im


def chips(im, x, y, i, n=8, size=13, power=1.0, col="#C4C4D8", ink=2.4, seed=5, life=14):
    """Broken bits that fly up, turn and fall faster and faster."""
    if not 0 <= i < life:
        return im
    rng = np.random.default_rng(seed)
    u = 2 * i
    for _ in range(n):
        vx, vy, s, spin = rng.uniform(-9, 9) * power, rng.uniform(-9, 0) * power, size * rng.uniform(.6, 1.3), rng.uniform(-20, 20)
        px, py = x + vx * u, y + vy * u + .95 * u * u
        if py > t.H + 40:
            continue
        a = np.deg2rad(np.array([0, 62, 115, 190, 250, 310]) + spin * u)
        q = s * np.array([1, .72, .95, .7, 1.05, .8])
        im = shape(im, np.stack([px + q * np.cos(a), py + .85 * q * np.sin(a)], 1), col, ink)
    return im


def speed_lines(im, x, y, w, h, i, direction=1, n=5, col=INK, width=6, seed=2, life=3):
    """Lines behind a fast thing. (x, y, w, h) = the box behind it. direction 1 = it goes to the right. Three drawings, then gone. Draw them BEHIND the figure."""
    if not 0 <= i < life:
        return im
    rng = np.random.default_rng(seed + i)
    for k in range(n):
        yy = y + h * (k + rng.uniform(.2, .8)) / n
        long = w * rng.uniform(.45, 1)
        x0 = x + w if direction > 0 else x
        im = brush(im, [(x0, yy), (x0 - direction * long / 2, yy), (x0 - direction * long, yy)], width, col, .15)
    return im


def trail(im, points, width=14, col="#8484B0"):
    """Tail behind a thrown thing: give its last 3 or 4 places, oldest first."""
    return brush(im, points, width, col, .15) if len(points) > 2 else im


def steam(im, x, y, i, size=26, side=1, col="#FFFFFF"):
    """Angry puffs out of an ear or a nose: two small clouds that shoot sideways. Six drawings."""
    for n, late in enumerate((0, 2)):
        u = i - late
        if 0 <= u < 4:
            r = size * (.55, 1, .85, .5)[u]
            im = disc(im, x + side * size * (1 + 1.7 * u), y - size * .5 * u + 8 * n, r * 1.25, r, col, 4.5)
    return im


def gust(im, i, y=360, direction=-1, col="#8484B0", n=5, seed=7):
    """Wind: long curved strokes that cross the picture. Eight drawings. Keep them off the face."""
    if not 0 <= i < 8:
        return im
    rng = np.random.default_rng(seed)
    for _ in range(n):
        start, yy, long = rng.uniform(-.1, .5), y + rng.uniform(-260, 260), rng.uniform(260, 420)
        x = (start + .16 * i) * t.W
        x = x if direction > 0 else t.W - x
        im = brush(im, [(x - direction * long * u, yy + 14 * np.sin(5 * u + i)) for u in (0, .33, .66, 1)], 7, col, .15)
    return im


# ---------- flying things ----------
def throw(p0, v, i, gravity=5.6):
    """Place after i drawings of a thing thrown from p0 with speed v = (x, y) per drawing. Up is negative."""
    return p0[0] + v[0] * i, p0[1] + v[1] * i + gravity * i * i


def prop(im, thing, middle, at, size=1.0, turn=0, stretch=1.0):
    """Put a cut-out thing on the picture. middle = its middle in its own drawing.
    stretch > 1: long in its up-down direction (fast fall), < 1: flat (the landing). Its volume stays the same."""
    sx = size / stretch ** .5
    a, b = np.deg2rad(turn), np.array([[sx, 0], [0, size * stretch]])
    m = b @ np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    full = np.hstack([m, (np.array(at, float) - m @ np.array(middle, float))[:, None]])
    soft = cv2.GaussianBlur(thing, (0, 0), .35 / size) if size < .7 else thing
    return t.over(im, cv2.warpAffine(soft, full, (t.W, t.H), flags=cv2.INTER_LINEAR).clip(0, 1))
