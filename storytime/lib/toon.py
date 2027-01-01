"""toon.py: small 2D animation engine for generated drawings. See references/engine.md.
Run it from your project folder: every picture path is relative to that folder (or to the TOON_ROOT variable).
Images are float32 premultiplied RGBA, 0..1, in a 1920x1080 frame unless scaled."""
import hashlib, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from threading import get_ident
from functools import lru_cache
from pathlib import Path
import cv2, numpy as np
R = Path(os.environ.get("TOON_ROOT", ".")).resolve()
ASSETS = Path(__file__).resolve().parent.parent / "assets"
W, H, FPS = 1920, 1080, 24
THREADS = min(4, os.cpu_count() or 1)
hexc = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
# Flat colours that drawings snap to. Add your own: t.PAL += ["#12AB34"]
PAL = ["#FFFFFF", "#000000", "#D8402C", "#241C22", "#4A4A55", "#E1E0E9", "#C4C4D8", "#8484B0", "#686898", "#50547C", "#3C3C5C",
       "#F2CF7C", "#C93A2B", "#932A22", "#5F7BAE"]

# ---------- loading ----------
def _snap(rgb, extra=()):
    """Remove the faint paper texture: big flat areas get exactly one colour. Edges stay as drawn."""
    f = cv2.bilateralFilter(rgb.astype(np.float32), 5, 14, 3)
    q = (f // 6).astype(np.int32); key = q[..., 0] * 4096 + q[..., 1] * 64 + q[..., 2]
    ks, n = np.unique(key, return_counts=True); order = np.argsort(-n); cent = []
    for i in order:
        if n[i] < key.size * 0.0006 or len(cent) > 26: break
        c = np.array([ks[i] // 4096, ks[i] // 64 % 64, ks[i] % 64], np.float32) * 6 + 3
        if all(np.linalg.norm(c - d) > 20 for d in cent): cent.append(c)
    cent = [np.median(f[np.linalg.norm(f - c, axis=-1) < 12], axis=0) if (np.linalg.norm(f - c, axis=-1) < 12).any() else c for c in cent]
    pal = [hexc(h) for h in list(PAL) + list(extra)]; out = f.copy(); best = np.full(f.shape[:2], 1e9, np.float32)
    for c in cent:
        near = min(pal, key=lambda p: np.linalg.norm(p - c)); tgt = near if np.linalg.norm(near - c) < 17 else c
        d = np.linalg.norm(f - c, axis=-1); w = np.clip((24 - d) / 10, 0, 1)[..., None]; m = d < best
        out = np.where(m[..., None], f * (1 - w) + tgt * w, out); best = np.minimum(best, d)
    return np.clip(out, 0, 255)

def _unkey(im, key):
    """Cut out a flat green, blue or red background. Image tools never give the exact colour, so it is measured in the upper corners.
    Its light on the edges of the drawing is taken away."""
    ch = int(np.argmax(key)); rest = [n for n in range(3) if n != ch]
    k = np.median(np.vstack([im[:40, :40, :3].reshape(-1, 3), im[:40, -40:, :3].reshape(-1, 3)]), axis=0); full = k[ch] - k[rest].max()
    if full < 60: raise ValueError(f"the upper corners of the drawing are not the key colour but {k.round()}: is the background really flat?")
    a = np.clip((1 - ((im[..., ch] - im[..., rest].max(-1)) - .12 * full) / (.72 * full) - .06) / .94, 0, 1)[..., None]
    col = np.where(a > 0, (im[..., :3] - k * (1 - a)) / np.maximum(a, .05), 0).clip(0, 255); edge = cv2.dilate((a[..., 0] < 1).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    col[..., ch] = np.where(edge, np.minimum(col[..., ch], col[..., rest].max(-1)), col[..., ch]); return a.astype(np.float32), np.dstack([col, im[..., 3:]]).astype(np.float32)

# Faint shade on flat areas becomes hard blotches. FLATTEN["#2F8F83"] = .62: broad areas from 62 % brightness up become that one colour.
FLATTEN = {}
def _flatten(rgb):
    out = rgb.copy(); brush = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))
    for col, low in FLATTEN.items():
        c = hexc(col); k = np.clip((rgb @ c) / (c @ c), 0, 1.15); m = ((k > low) & (np.linalg.norm(rgb - k[..., None] * c, axis=-1) < 26)).astype(np.uint8)
        out[cv2.morphologyEx(m, cv2.MORPH_OPEN, brush) > 0] = c
    return out

@lru_cache(maxsize=80)
def load(path, extra=(), key=None):
    """Drawing -> 1920x1080 premultiplied RGBA. Cached on disk. key='#00FF00' cuts a flat background out."""
    p = R / path; c = R / "tmp/cache" / (hashlib.sha1(repr((2, str(p), extra, key, PAL, sorted(FLATTEN.items()))).encode()).hexdigest()[:16] + ".npy"); c.parent.mkdir(exist_ok=True, parents=True)
    if c.exists() and c.stat().st_mtime > p.stat().st_mtime: return np.load(c).astype(np.float32) / 255
    raw = cv2.imread(str(p), cv2.IMREAD_UNCHANGED)
    if raw is None: raise FileNotFoundError(f"cannot read the drawing {p}")
    if raw.dtype != np.uint8: raw = (raw / 257).astype(np.uint8)
    im = cv2.cvtColor(raw, cv2.COLOR_GRAY2RGBA if raw.ndim == 2 else cv2.COLOR_BGRA2RGBA if raw.shape[2] == 4 else cv2.COLOR_BGR2RGBA).astype(np.float32)
    a = im[..., 3:] / 255
    if key: a, im = _unkey(im, hexc(key))
    rgb = _flatten(_snap(im[..., :3] * a + 255 * (1 - a), extra)); rgb = np.clip(rgb - 255 * (1 - a), 0, 255)
    o = np.dstack([rgb, a * 255]); s = max(W / o.shape[1], H / o.shape[0])
    o = cv2.resize(o, (round(o.shape[1] * s), round(o.shape[0] * s)), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    y, x = (o.shape[0] - H) // 2, (o.shape[1] - W) // 2; o = np.clip(o[y:y + H, x:x + W], 0, 255)
    tmp = c.with_name(f"{c.stem}_{os.getpid()}_{get_ident()}.npy"); np.save(tmp, np.round(o).astype(np.uint8)); os.replace(tmp, c)      # whole file at once: several threads load
    return np.round(o).astype(np.float32) / 255

@lru_cache(maxsize=8)
def load_wide(path):
    """A set that is wider than the screen, for a camera that follows a walk. Its height becomes 1080."""
    im = cv2.imread(str(R / path))
    if im is None: raise FileNotFoundError(f"cannot read the drawing {R / path}")
    s = H / im.shape[0]; im = cv2.resize(im, (round(im.shape[1] * s), H), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    if im.shape[1] < W: raise ValueError(f"{path} is narrower than the screen, use load()")
    return np.dstack([im[..., ::-1] / 255, np.ones(im.shape[:2])]).astype(np.float32)
def wide(path):
    """No image tool for wide sets? Takes one 16:9 set seen straight from the side and joins it with its mirror image: three screens wide."""
    im = load(path); return np.concatenate([im, im[:, ::-1], im], 1)
def pan(wide, x):
    """The part of a wide set that the camera sees, x = its left edge."""
    x = int(round(np.clip(x, 0, wide.shape[1] - W))); return wide[:, x:x + W]

def flat(col): c = hexc(col) / 255; o = np.ones((H, W, 4), np.float32); o[..., :3] = c; return o
def over(b, f, op=1.0): return f * op + b * (1 - f[..., 3:] * op)
def tint(im, col, k=1.0):
    """Multiply by a colour (night, gloom)."""
    o = im.copy(); o[..., :3] *= 1 - k + k * hexc(col) / 255; return o

# ---------- moving a drawing ----------
def affine(im, dx=0, dy=0, rot=0, sx=1, sy=None, at=(W / 2, H)):
    """Move, turn (degrees, + = clockwise) and scale round the point `at`."""
    sy = sx if sy is None else sy
    if (dx, dy, rot, sx, sy) == (0, 0, 0, 1, 1): return im
    t = np.deg2rad(rot); c, s = np.cos(t), np.sin(t); A = np.array([[c * sx, -s * sy], [s * sx, c * sy]]); p = np.array(at, float)
    M = np.hstack([A, (p + [dx, dy] - A @ p)[:, None]])
    return cv2.warpAffine(im, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_CUBIC if max(sx, sy) >= 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT).clip(0, 1)

def bend(im, pins):
    """Bend a drawing like redrawn cloth or hair. pins = [(x, y, radius, dx, dy), ...]: the picture near (x, y) moves by (dx, dy),
    fading out to nothing at `radius`. radius may be (rx, ry). Keep moves small (< 40 px, and < radius / 3)."""
    pins = [p for p in pins if p[3] or p[4]]
    if not pins: return im
    h, w = im.shape[:2]; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); mx, my = X.copy(), Y.copy()
    for x, y, r, dx, dy in pins:
        rx, ry = r if isinstance(r, tuple) else (r, r); d = np.clip(1 - ((X - x) / rx) ** 2 - ((Y - y) / ry) ** 2, 0, 1) ** 2; mx -= dx * d; my -= dy * d
    return cv2.remap(im, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT).clip(0, 1)

def settle(i, amp=1.0, f=0.42, damp=0.72):
    """Damped swing for the i-th DRAWING after a landing: 1, -.., +.., 0. Use on twos."""
    return amp * damp ** i * np.cos(i * np.pi * f * 2) if 0 <= i < 9 else 0.0
def ease(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
def eout(t, p=3): return 1 - (1 - np.clip(t, 0, 1)) ** p

# ---------- face ----------
MOUTHS = ["flat", "smile", "uh", "eh", "ah", "laugh", "oo", "oh", "ee", "fv", "l", "worry"]
CHART = {"plain": ASSETS / "mouths_plain.png", "happy": ASSETS / "mouths_happy.jpg"}
@lru_cache(maxsize=None)
def mouth(name, chart="plain"):
    """Mouth drawing cut from the chart: opaque inside its outline, clear outside."""
    im = cv2.resize(cv2.imread(str(R / CHART[chart])), (2048, 1152), interpolation=cv2.INTER_AREA); h, w = im.shape[:2]; i = MOUTHS.index(name); cw, ch = w // 4, h // 3
    c = im[i // 4 * ch:(i // 4 + 1) * ch, i % 4 * cw:(i % 4 + 1) * cw].astype(np.float32).min(-1); c = np.clip((c - 40) / 170, 0, 1)
    if name in ("ee", "fv"): c = np.maximum(c, cv2.GaussianBlur(cv2.morphologyEx(c, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (8, 8))), (0, 0), .8))  # no cracks in the teeth
    if name in ("ee", "fv"):  # and no specks left from them
        n, lab, st, _ = cv2.connectedComponentsWithStats((c < .7).astype(np.uint8)); big = cv2.dilate((lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8), np.ones((3, 3), np.uint8))
        c = np.where(big > 0, c, 1).astype(np.float32)
    ink = (c < .5).astype(np.uint8); cs, _ = cv2.findContours(ink, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    m = np.zeros_like(ink); cv2.drawContours(m, [k for k in cs if cv2.contourArea(k) > 60 or len(k) > 40], -1, 1, -1)
    a = np.maximum(m.astype(np.float32), 1 - c) * (cv2.dilate(m, np.ones((5, 5), np.uint8)) > 0)
    ys, xs = np.where(a > .5); y0, y1, x0, x1 = ys.min() - 4, ys.max() + 5, xs.min() - 4, xs.max() + 5
    return np.dstack([c * a] * 3 + [a]).astype(np.float32)[y0:y1, x0:x1]

def put_mouth(im, name, x, y, size=1.0, rot=0, flip=False, skin="#FFFFFF", sy=1.0, chart="plain"):
    """Mouth with its middle at (x, y). size 1 = as in the chart at 1920 wide (a 'flat' mouth is about 225 px)."""
    m = mouth(name, chart); s = size * W / 2048
    if flip: m = m[:, ::-1]
    m = m.copy(); m[..., :3] *= hexc(skin) / 255; h, w = m.shape[:2]; t = np.deg2rad(rot); c, sn = np.cos(t) * s, np.sin(t) * s
    M = np.array([[c, -sn * sy, 0], [sn, c * sy, 0]], np.float32); M[:, 2] = np.array([x, y]) - M[:, :2] @ np.array([w / 2, h / 2])
    ss = 2; L = cv2.warpAffine(m, M * ss + np.array([[0, 0, .5], [0, 0, .5]]), (W * ss, H * ss), flags=cv2.INTER_LINEAR)
    return over(im, cv2.resize(L, (W, H), interpolation=cv2.INTER_AREA))

def patch(im, x, y, rx, ry, col="#FFFFFF", rot=0):
    """Wipe an oval to skin colour (takes away a drawn mouth or eye). Only inside the face, away from other lines."""
    m = np.zeros((H, W), np.uint8); cv2.ellipse(m, (int(x), int(y)), (int(rx), int(ry)), rot, 0, 360, 255, -1, cv2.LINE_AA); a = m[..., None].astype(np.float32) / 255
    return over(im, np.dstack([np.ones((H, W, 3), np.float32) * hexc(col) / 255 * a, a]))

def stroke(im, pts, width, col="#000000"):
    """Smooth brush line with round ends through the points."""
    p = np.array(pts, float); n = len(p); q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); L = []
    for i in range(1, n):
        a, b, c, d = q[i - 1:i + 3]
        for t in np.linspace(0, 1, 24, endpoint=i == n - 1): L.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    m = np.zeros((H * 2, W * 2), np.uint8); cv2.polylines(m, [np.round(np.array(L) * 2 * 16).astype(np.int32)], False, 255, max(1, round(width * 2)), cv2.LINE_AA, 4)
    a = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA)[..., None].astype(np.float32) / 255
    return over(im, np.dstack([a * hexc(col) / 255, a]))

def blink(im, eyes, width=9, skin="#FFFFFF", half=False):
    """eyes = [(x, y, rx, ry, tilt), ...] of the drawn eyes. Closes them (half=True: squashed eye, the in-between)."""
    for x, y, rx, ry, *t in eyes:
        t = t[0] if t else 0; im = patch(im, x, y, rx + 7, ry + 7, skin, t)
        if half: im = patch(im, x, y + ry * .35, rx, ry * .5, "#000000", t)
        else: w = rx * 1.9; im = stroke(im, [(x - w, y + ry * .35), (x, y + ry * .62), (x + w, y + ry * .35)], width)
    return im

def find_eyes(im):
    """Solid black ovals in a drawing: [(x, y, rx, ry, 0)]. Check the result by eye."""
    k = ((im[..., :3].max(-1) < .12) & (im[..., 3] > .9)).astype(np.uint8); n, _, st, ce = cv2.connectedComponentsWithStats(cv2.morphologyEx(k, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)))
    return [(ce[i][0], ce[i][1], st[i][2] / 2, st[i][3] / 2, 0) for i in range(1, n) if 1.4 < st[i][3] / max(st[i][2], 1) < 5 and st[i][4] > .68 * st[i][2] * st[i][3]]

def find_mouth(im, eyes=None):
    """The drawn mouth: (x, y, w, h, mask). Ink in the face below the eyes that touches no other line. Check by eye."""
    e = sorted(sorted(eyes or find_eyes(im), key=lambda q: -q[2] * q[3])[:2])          # the two biggest ovals
    if len(e) < 2: return None
    (x0, y0, _, ry, *_), (x1, y1, *_) = e; gap = x1 - x0; cx, ey = (x0 + x1) / 2, (y0 + y1) / 2
    ink = ((im[..., :3].max(-1) < .45) & (im[..., 3] > .9)).astype(np.uint8); n, lab, st, ce = cv2.connectedComponentsWithStats(ink)
    ids = [i for i in range(1, n) if st[i][4] > 60 and abs(ce[i][0] - cx) < gap * .7 and max(ey + ry * 1.05, ey + gap * .3) < ce[i][1] < ey + gap * 1.5 and st[i][2] < gap * 1.5 and st[i][3] < gap * 1.2 and st[i][2] > .8 * st[i][3]]
    if not ids: return None
    ids = [max(ids, key=lambda i: st[i][2])]                  # the widest: a nose, a chin line or a wrinkle is smaller
    x, y, w, h = st[ids[0]][:4]; ids += [i for i in range(1, n) if i != ids[0] and x <= ce[i][0] <= x + w and y - 4 <= ce[i][1] <= y + h + 4]      # with its teeth and tongue
    m = np.isin(lab, ids).astype(np.uint8); x, y, w, h = cv2.boundingRect(m); cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(m, cs, -1, 1, -1)
    return x + w / 2, y + h / 2, w, h, cv2.dilate(m, np.ones((9, 9), np.uint8))

@lru_cache(maxsize=60)
def bare(path, skin="#FFFFFF", key=None, eyes=None):
    """Drawing without its mouth, plus the mouth place: (image, (x, y, w, h)). For lip sync."""
    im = load(path, key=key); f = find_mouth(im, eyes)
    if f is None: raise ValueError(f"no mouth found in {path}, use patch() by hand")
    a = cv2.GaussianBlur(f[4].astype(np.float32), (0, 0), 1)[..., None]
    return over(im, np.dstack([np.ones((H, W, 3), np.float32) * hexc(skin) / 255 * a, a])), f[:4]

def talk(path, name, size=.5, rot=0, dx=0, dy=0, skin="#FFFFFF", key=None, eyes=None, **k):
    """The drawing with lip-sync mouth `name`. 'rest' keeps the mouth that was drawn.
    eyes=((x, y, rx, ry), (x, y, rx, ry)) when they are not plain open ovals (half shut, wide)."""
    if name == "rest": return load(path, key=key)
    eyes = tuple(map(tuple, eyes)) if eyes is not None else None
    im, (x, y, w, h) = bare(path, skin, key, eyes); return put_mouth(im, name, x + dx, y + dy, size, rot, skin=skin, **k)

# ---------- camera, output ----------
def camera(im, cx=W / 2, cy=H / 2, z=1.0, rot=0):
    """Look at (cx, cy) with zoom z >= 1."""
    M = cv2.getRotationMatrix2D((cx, cy), rot, z); M[:, 2] += [W / 2 - cx, H / 2 - cy]
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).clip(0, 1)

def visemes(json_file, frames, start=0):
    """Mouth name for every frame, from scripts/lips.py output. Mouth changes on twos."""
    v = json.load(open(json_file)); o = ["rest"] * frames
    for f in range(frames):
        g = f - start; g -= g % 2
        if 0 <= g < len(v): o[f] = v[g]
    return o

def render(shot, frames, out, audio=None, only=None):
    """shot(f) -> RGBA frame. Writes H.264, or with only=[..] single PNGs next to `out`."""
    out = Path(out); out.parent.mkdir(parents=True, exist_ok=True); to8 = lambda f: np.round(over(flat("#FFFFFF"), f)[..., :3] * 255).astype(np.uint8)
    if only is not None:
        for f in only: cv2.imwrite(str(out.with_name(f"{out.stem}_{f:04d}.png")), to8(shot(f))[..., ::-1])
        return
    part = out.with_name(f"{out.stem}.part{out.suffix}")                # an old good clip is replaced only by a whole new one
    c = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + (["-i", str(audio)] if audio else [])
    c += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
    c += (["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{frames / FPS:.4f}"] if audio else []) + ["-movflags", "+faststart", str(part)]
    p = subprocess.Popen(c, stdin=subprocess.PIPE)
    try:
        with ThreadPoolExecutor(THREADS) as pool:                # several frames at once, one second of film in memory at most
            for a in range(0, frames, 24):
                for pic in pool.map(lambda f: to8(shot(f)), range(a, min(a + 24, frames))): p.stdin.write(pic.tobytes())
        p.stdin.close()
    except BrokenPipeError: p.wait(); part.unlink(missing_ok=True); sys.exit("ffmpeg stopped, see its message above")
    except BaseException: p.kill(); p.wait(); part.unlink(missing_ok=True); raise
    if p.wait(): part.unlink(missing_ok=True); sys.exit("ffmpeg failed")
    os.replace(part, out)
