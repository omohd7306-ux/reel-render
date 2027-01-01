"""act.py: acting. It moves a drawing the way an animator would, and changes the feeling of a face.
Read references/acting.md first: it says which drawings and which of these moves make each emotion.

    SHEET = act.Sheet([(0, "hold"), (30, "dip"), (33, "half"), (36, "up")])     # first frame, drawing
    name, i = SHEET.at(f)                       # i = drawings since this pose landed (a new one every 2 frames)
    r = act.rig(t.load(ART[name]))              # finds head, hair and chest from the eyes
    im = act.move(im, act.land(r, i), act.hand((360, 300), i, dy=-26))
"""
from dataclasses import dataclass
import cv2
import numpy as np
import fx
import toon as t


# ---------- timing ----------
class Sheet:
    """Exposure sheet: which drawing is on the screen from which frame on."""
    def __init__(self, rows):
        starts = [r[0] for r in rows]
        if not rows or starts != sorted(set(starts)):
            raise ValueError("the sheet needs rows (first frame, drawing), each later than the one before")
        self.rows = tuple(rows)

    def at(self, f):
        """(drawing, number of the drawing since it came)"""
        start, name = next((r for r in reversed(self.rows) if r[0] <= f), self.rows[0])[:2]
        return name, max(f - start, 0) // 2

    def start(self, name, nth=0):
        """First frame of a drawing, for sounds and effects on the same frame."""
        return [r[0] for r in self.rows if r[1] == name][nth]


def late(i, n=8):
    """Like toon.settle, but one drawing behind and first pulled back: hair, hems, bags, ears."""
    return -.9 if i == 0 else t.settle(i - 1) if 0 < i < n else 0.0


def blinks(*starts):
    """{frame: 1 half closed or 2 closed}. Blink on a turn of the head, a swallow, a thought, not at random."""
    return {s + k: v for s in starts for k, v in enumerate((1, 1, 2, 2, 1, 1))}


# ---------- where things are ----------
@dataclass(frozen=True)
class Rig:
    """Points of a drawing in pixels. gap = distance between the eyes: the unit of every move here."""
    head: tuple
    hair: tuple
    chest: tuple
    gap: float
    eyes: tuple = ()


def rig(im, eyes=None, chest=None, hair=None):
    """Find the points from the eyes. Give eyes=[(x, y, rx, ry), ...] when they are not plain black ovals."""
    found = sorted(eyes if eyes is not None else t.find_eyes(im), key=lambda e: -e[2] * e[3])[:2]
    if len(found) < 2:
        raise ValueError("two eyes not found: give eyes=[(x, y, rx, ry), (x, y, rx, ry)]")
    a, b = sorted(found)
    gap = float(np.hypot(b[0] - a[0], b[1] - a[1]))
    x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    return Rig((x, y - .1 * gap), hair or (x, y - 1.5 * gap), chest or (x, y + 2.9 * gap), gap, (a, b))


# ---------- moves: each gives a list of pins for move() ----------
def move(im, *moves):
    """Put several moves on one drawing. The picture goes on past its edge, so no empty strip can slide in."""
    pins = [p for m in moves for p in m if abs(p[3]) + abs(p[4]) > .05]
    if not pins:
        return im
    pad = 60
    big = cv2.copyMakeBorder(im, pad, pad, pad, pad, cv2.BORDER_REPLICATE)
    return t.bend(big, [(x + pad, y + pad, r, dx, dy) for x, y, r, dx, dy in pins])[pad:-pad, pad:-pad]


def _head(r, dx, dy):
    return (*r.head, (2.3 * r.gap, 2.1 * r.gap), dx * r.gap, dy * r.gap)


def _hair(r, dx, dy):
    return (*r.hair, (1.6 * r.gap, .9 * r.gap), dx * r.gap, dy * r.gap)


def _chest(r, dx, dy):
    return (*r.chest, (2.6 * r.gap, 2.2 * r.gap), dx * r.gap, dy * r.gap)


def land(r, i, much=1.0, dx=0.0, dy=1.0):
    """A pose lands: the head goes too far and swings back, the hair follows one drawing later.
    dx, dy = the direction the body came in (dy=1 down, dy=-1 up). Use it on EVERY new pose."""
    k, h = .09 * much * t.settle(i), .08 * much * late(i)
    return [_head(r, dx * k, dy * k), _hair(r, dx * h, dy * h), _chest(r, dx * k * .4, dy * k * .4)]


def nod(r, i, much=1.0):
    """A small nod on a stressed word: down 2 drawings, back 2."""
    k = .11 * much * (.6, 1, .5, -.12)[i] if 0 <= i < 4 else 0
    return [_head(r, 0, k), _hair(r, 0, k * .4)]


def shake_head(r, i, much=1.0):
    """No, no: side to side, eight drawings."""
    k = .13 * much * (.5, 1, 0, -1, -.5, .6, .3, 0)[i] if 0 <= i < 8 else 0
    return [_head(r, k, 0), _hair(r, k * .5, 0)]


def breathe(r, f, much=1.0, beat=44):
    """Alive in a long hold: chest and head rise a little. much=3 and beat=18 = out of breath."""
    k = -.02 * much * (.5 - .5 * np.cos(2 * np.pi * (f // 2 * 2) / beat))
    return [_chest(r, 0, k * 1.4), _head(r, 0, k)]


def tremble(r, f, much=1.0):
    """Fear, strain, rage: a tiny new place every drawing."""
    x, y = fx.shiver(f // 2, .018 * much)
    return [_head(r, x, y), _chest(r, -x * .6, y * .5)]


def sink(r, k, much=1.0):
    """k 0..1: head and shoulders go down: disappointment, a sigh."""
    return [_head(r, 0, .16 * much * k), _chest(r, 0, .10 * much * k)]


def shrug(r, k, much=1.0):
    """k 0..1: the shoulders creep up to the ears: shame, cold, dread."""
    side = 1.35 * r.gap
    return [(r.head[0] + s * side, r.head[1] + 1.9 * r.gap, (1.1 * r.gap, .9 * r.gap), 0, -.16 * r.gap * much * k) for s in (-1, 1)]


def hand(at, i, dx=0.0, dy=-24.0, radius=170):
    """A hand that has just arrived: it goes too far by (dx, dy) pixels and swings back."""
    k = t.settle(i)
    return [(*at, radius, dx * k, dy * k)]


def tug(f, starts, at, way=(0, 1), first=8, radius=(620, 330)):
    """Pulling something that does not give: each pull in `starts` is bigger than the last, with shivers between."""
    n = [s for s in starts if s <= f]
    if not n:
        return []
    g = first * (1 + 1.4 * (len(n) - 1)) * (.45, 1, .7, .35, .5, .5)[min(f - n[-1], 5)]
    wob = 3 * (1, -1)[f % 2] * (len(n) > 1)
    return [(*at, radius, way[0] * g + wob, way[1] * g)]


# ---------- the whole figure ----------
def squash(im, i, at, much=1.0, up=False):
    """Weight of the whole figure on a landing: flat, long, a little flat, still. at = the point on the floor.
    up=True starts long: a jump, a shock."""
    k = (.13, -.075, .035, -.015)[i] * much * (-1 if up else 1) if 0 <= i < 4 else 0
    return t.affine(im, sx=1 + k * .7, sy=1 - k, at=at)


def lean(im, i, at, degrees):
    """The body leans from its feet: too far, back, still. degrees < 0 = to the left."""
    if i < 0:
        return im
    return t.affine(im, rot=degrees * (1 + .35 * t.settle(i)), at=at)


def pendulum(places, length=240.0, drag=.82, pull=.16):
    """Angles for a bag, keys, a lamp: something that hangs from a moving point.
    places = [(x, y), ...] of that point, one per drawing. Gives one angle in degrees per drawing: it stays behind, then swings through."""
    p, angle, speed, out = np.array(places, float), 0.0, 0.0, []
    for k in range(len(p)):
        push = p[k, 0] - 2 * p[max(k - 1, 0), 0] + p[max(k - 2, 0), 0] if k else 0
        speed = drag * (speed - pull * angle) + np.rad2deg(np.arctan2(push, length)) * .8
        angle = float(np.clip(angle + speed, -50, 50))
        out.append(angle)
    return out


# ---------- faces ----------
def _oval(im, e, rx, ry, col):
    return t.patch(im, e[0], e[1], rx, ry, col, e[4] if len(e) > 4 else 0)


def find_brows(im, eyes):
    """Mask of the drawn eyebrows: ink above the eyes that touches no other line. None when there is none."""
    a, b = sorted(eyes)[:2]
    gap, ry = b[0] - a[0], (a[3] + b[3]) / 2
    ink = ((im[..., :3].max(-1) < .45) & (im[..., 3] > .9)).astype(np.uint8)
    n, lab, st, mid = cv2.connectedComponentsWithStats(ink)
    ok = [k for k in range(1, n) if 30 < st[k][4] and st[k][2] < gap and st[k][3] < gap * .5
          and any(abs(mid[k][0] - e[0]) < gap * .45 and e[1] - ry - gap * .75 < mid[k][1] < e[1] - ry * .9 for e in (a, b))]
    return cv2.dilate(np.isin(lab, ok).astype(np.uint8), np.ones((7, 7), np.uint8)) if ok else None


BROWS = {"angry": (.16, -.10), "worry": (-.15, .08), "up": (0, 0), "flat": (0, 0), "sad": (-.20, .11)}      # inner end, outer end: + is down
LIFT = {"angry": -.10, "worry": .06, "up": .20, "flat": -.06, "sad": .02}


def brows(im, eyes, kind, width=None, skin="#FFFFFF", much=1.0):
    """New eyebrows: angry, worry, sad, up, flat. The drawn ones go away if they touch no hair."""
    a, b = sorted(eyes)[:2]
    gap, ry = b[0] - a[0], (a[3] + b[3]) / 2
    old = find_brows(im, eyes)
    if old is not None:
        m = cv2.GaussianBlur(old.astype(np.float32), (0, 0), 1)[..., None]
        im = t.over(im, np.dstack([np.ones((t.H, t.W, 3), np.float32) * t.hexc(skin) / 255 * m, m]))
    inner, outer = BROWS[kind]
    half, w = .22 * gap, width or max(5, .055 * gap)
    base = im
    inky = lambda p: base[int(np.clip(p[1], 0, t.H - 1)), int(np.clip(p[0], 0, t.W - 1)), :3].max() < .45
    for e, s in ((a, 1), (b, -1)):                    # s = direction to the nose
        y = e[1] - ry - gap * (.16 + LIFT[kind] * much)
        line = lambda y: [(e[0] - s * half, y + outer * gap * much), (e[0], y - .03 * gap), (e[0] + s * half, y + inner * gap * much)]
        while y < e[1] - ry - w and any(inky(p) for p in fx.curve(line(y - w))):
            y += 2                                    # down until it is clear of the hair
        im = fx.brush(im, line(y), w)
    return im


def wide_eyes(im, eyes, look=(0, 0), size=1.0, i=9, skin="#FFFFFF", white="#FFFFFF", ink=None):
    """Shock: big white eyes with a tiny pupil. look = (-1..1, -1..1). i = drawings since the shock: they pop too big, then settle."""
    a, b = sorted(eyes)[:2]
    gap = b[0] - a[0]
    r = .34 * gap * size * (1 + .16 * t.settle(i))
    for e in (a, b):
        im = _oval(im, e, e[2] + 5, e[3] + 5, skin)
        im = fx.disc(im, e[0], e[1], r * .94, r, white, ink or max(4, .032 * gap))
        im = fx.disc(im, e[0] + look[0] * r * .55, e[1] + look[1] * r * .55, r * .15, r * .17, "#000000")
    return im


def look(im, eyes, dx, dy=0.0, skin="#FFFFFF"):
    """Plain oval eyes look to the side: dx, dy in -1..1. Do this 2 to 4 frames BEFORE the head turns."""
    gap = abs(eyes[1][0] - eyes[0][0])
    for e in eyes:
        im = _oval(im, e, e[2] + 4, e[3] + 4, skin)
    for e in eyes:
        im = _oval(im, (e[0] + dx * .11 * gap, e[1] + dy * .10 * gap, *e[2:]), e[2] * (1 - .08 * abs(dx)), e[3], "#000000")
    return im


def lids(im, eyes, k=.45, skin="#FFFFFF", width=None):
    """Half-shut eyes. k = how much of the eye is covered: .3 tired, .45 deadpan, .6 fed up."""
    for x, y, rx, ry, *_ in eyes:
        line = y - ry + 2 * ry * k
        w = width or max(5, rx * .42)
        im = t.patch(im, x, y - ry + ry * k - 3, rx * 1.5, ry * k + 3, skin)
        im = fx.brush(im, [(x - rx * 2, line), (x, line - 1), (x + rx * 2, line)], w, ends=.7)
    return im


def squeeze(im, eyes, skin="#FFFFFF", width=None, i=0):
    """Eyes pressed shut like > <: pain, effort, a sneeze."""
    a, b = sorted(eyes)[:2]
    gap = b[0] - a[0]
    s, w = .20 * gap * (1.08 if i % 2 else 1), width or max(5, .05 * gap)
    for e, d in ((a, 1), (b, -1)):
        im = _oval(im, e, e[2] + 5, e[3] + 5, skin)
        tip = (e[0] + d * s, e[1])
        for y in (-.75, .75):
            im = fx.brush(im, [(e[0] - d * s, e[1] + y * s), (e[0] + d * s * .1, e[1] + y * s * .42), tip], w, ends=.6)
    return im


FACES = {   # brows, eyes
    "happy": ("up", None), "angry": ("angry", ("lids", .22)), "sad": ("sad", ("lids", .25)), "worry": ("worry", None),
    "shock": ("up", ("wide",)), "deadpan": ("flat", ("lids", .45)), "pain": ("angry", ("squeeze",)), "smug": ("up", ("lids", .4))}
# the mouth that fits when nobody speaks: name, chart, size (for eyes 100 pixels apart), upside down
SILENT = {"happy": ("laugh", "happy", .38, 1), "angry": ("ee", "plain", .34, -1), "sad": ("worry", "plain", .36, 1), "worry": ("worry", "plain", .40, 1),
          "shock": ("oh", "plain", .49, 1), "deadpan": ("flat", "plain", .27, 1), "pain": ("ee", "plain", .42, -1), "smug": ("smile", "happy", .38, 1)}


def feel(im, eyes, name, i=9, look_to=(0, 0), skin="#FFFFFF"):
    """Brows and eyes of a feeling, on a drawing with plain oval eyes. While he speaks: feel(t.talk(path, mouth, .4), eyes, "sad").
    When he is silent, mood() puts the fitting mouth on too. For the big reaction of a clip, use a real drawing instead."""
    kind, eye = FACES[name]
    if eye is None or eye[0] == "lids":
        im = look(im, eyes, *look_to, skin=skin) if look_to != (0, 0) else im
    if eye and eye[0] == "lids":
        im = lids(im, eyes, eye[1], skin)
    elif eye and eye[0] == "wide":
        im = wide_eyes(im, eyes, look_to, i=i, skin=skin)
    elif eye:
        im = squeeze(im, eyes, skin, i=i)
    return brows(im, eyes, kind, skin=skin)


def mood(path, name, i=9, look_to=(0, 0), skin="#FFFFFF", key=None):
    """A silent face with a feeling: mouth, brows and eyes, from one plain drawing with a small closed mouth."""
    eyes = rig(t.load(path, key=key)).eyes
    mouth, chart, size, up = SILENT[name]
    im = t.talk(path, mouth, size * (eyes[1][0] - eyes[0][0]) / 100, skin=skin, key=key, chart=chart, sy=up)
    return feel(im, eyes, name, i, look_to, skin)
