# Assets and sets for the Sobhraj 3D film (all procedural low-poly geometry; figures are faceless).
import math, json, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from eng import *

# ---------------- colours ----------------
KHAKI = (0.42, 0.36, 0.22); KHAKI2 = (0.33, 0.28, 0.17); SUIT = (0.05, 0.05, 0.06); SKIN = (0.42, 0.30, 0.22)
RED = (0.95, 0.12, 0.12); WHITE = (0.95, 0.93, 0.88); YEL = (1.0, 0.82, 0.2); SOD = (1.0, 0.55, 0.15); TEAL = (0.2, 0.75, 0.75)

# ---------------- dynamic meshes ----------------
_dyn = {}
def dyn_mesh(key, data):
    data = np.ascontiguousarray(data, np.float32)
    m = _dyn.get(key)
    if m is None or m.vbo.size < data.nbytes:
        m = Mesh(data); _dyn[key] = m
    else:
        m.vbo.write(data.tobytes()); m.n = len(data)
    return m

# ---------------- textures (procedural) ----------------
def noise_img(w, h, base, amp, seed=1, blur=1.2, scale=1):
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, (h // scale, w // scale)).astype(np.float32)
    im = Image.fromarray(np.uint8(np.clip(128 + n * 40, 0, 255))).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(im, np.float32)[..., None] / 255 - 0.5
    rgb = np.clip(np.array(base, np.float32)[None, None] * 255 * (1 + a * amp * 2), 0, 255)
    return Image.fromarray(rgb.astype(np.uint8))
def T_asphalt(): return tex_from_img(noise_img(512, 512, (0.55, 0.55, 0.58), 0.5, 3, 0.8, 2), 'asphalt', repeat=True)
def T_concrete(): return tex_from_img(noise_img(512, 512, (0.8, 0.78, 0.74), 0.35, 5, 2.0, 4), 'concrete', repeat=True)
def T_wood():
    def mk():
        w, h = 512, 512; y = np.arange(h)[:, None]; x = np.arange(w)[None]
        g = 0.5 + 0.25 * np.sin(y * 0.09 + 6 * np.sin(x * 0.01)) + 0.1 * np.sin(y * 0.5)
        rgb = np.stack([g * 0.55 + 0.25, g * 0.33 + 0.13, g * 0.18 + 0.06], -1) * 255
        return Image.fromarray(np.uint8(np.clip(rgb, 0, 255)))
    return tex_from_img(mk(), 'wood', repeat=True) if 'wood' not in globals().get('_T', {}) else None
def T_tiles():
    if ('tiles') in _texc: return _texc['tiles']
    im = Image.new('RGB', (512, 512), (200, 198, 188)); d = ImageDraw.Draw(im)
    for i in range(8):
        for j in range(8):
            c = (205, 200, 190) if (i + j) % 2 else (120, 42, 38)
            d.rectangle([i * 64 + 1, j * 64 + 1, i * 64 + 62, j * 64 + 62], fill=c)
    _texc['tiles'] = tex_from_img(im, 'tiles', repeat=True); return _texc['tiles']
_texc = {}
def T_windows(seed=0, lit=0.55):
    key = ('win', seed, lit)
    if key in _texc: return _texc[key]
    rng = random.Random(seed); im = Image.new('RGB', (512, 128), (0, 0, 0)); d = ImageDraw.Draw(im)
    for r in range(2):
        for c in range(16):
            if rng.random() < lit:
                v = rng.uniform(0.5, 1.0); d.rectangle([c * 32 + 8, r * 64 + 18, c * 32 + 22, r * 64 + 46], fill=(int(255 * v), int(170 * v), int(80 * v)))
            else: d.rectangle([c * 32 + 8, r * 64 + 18, c * 32 + 22, r * 64 + 46], fill=(14, 16, 22))
    _texc[key] = tex_from_img(im, key); return _texc[key]
def doc_tex(title, sub=None, stamp=None, kind='doc', seed=0, header=None):
    key = ('doc', title, sub, stamp, kind, seed, header)
    if key in _texc: return _texc[key]
    W_, H_ = 768, 1024
    paper = (232, 224, 204) if kind != 'blue' else (22, 60, 120)
    im = Image.new('RGB', (W_, H_), paper); d = ImageDraw.Draw(im); ink = (40, 36, 32) if kind != 'blue' else (200, 230, 255)
    rng = random.Random(seed); y = 60
    if header:
        f = font('Anton-Regular.ttf', 92); d.text((W_ / 2, y + 50), header, font=f, fill=ink, anchor='mm'); y += 120
        d.rectangle([40, y, W_ - 40, y + 6], fill=ink); y += 30
    f = font('Anton-Regular.ttf', 74 if len(title) < 14 else 56)
    for ln in title.split('\n'):
        d.text((W_ / 2, y + 45), ln, font=f, fill=ink if kind != 'news' else (20, 20, 20), anchor='mm'); y += 92
    if sub:
        f2 = font('Montserrat-Bold.ttf', 30); d.text((W_ / 2, y + 20), sub, font=f2, fill=ink, anchor='mm'); y += 70
    if kind == 'news':
        d.rectangle([40, y, 360, y + 260], fill=(120, 118, 112)); yy = y
        for k in range(14):
            d.rectangle([390, yy, W_ - 40 - rng.randint(0, 80), yy + 10], fill=(130, 126, 118)); yy += 19
        y += 290
    while y < H_ - 80:
        d.rectangle([60, y, W_ - 60 - rng.randint(0, 220), y + 10], fill=tuple(int(c * 0.55 + p * 0.45) for c, p in zip(ink, paper))); y += 28
    if stamp:
        lay = Image.new('RGBA', (W_, H_), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); fs = font('Anton-Regular.ttf', 110)
        tw = ld.textlength(stamp, font=fs); cx, cy = W_ / 2, H_ * 0.66
        ld.rectangle([cx - tw / 2 - 30, cy - 80, cx + tw / 2 + 30, cy + 80], outline=(200, 20, 20, 230), width=12)
        ld.text((cx, cy), stamp, font=fs, fill=(200, 20, 20, 230), anchor='mm')
        lay = lay.rotate(-12, center=(cx, cy)); im.paste(lay, (0, 0), lay)
    _texc[key] = tex_from_img(im, key); return _texc[key]

# ---------------- text ----------------
def text3d(sc, s, B, h=1.0, depth=0.22, col=WHITE, side=(0.35, 0.08, 0.08), emis=0.35, layers=10, fname='Anton-Regular.ttf', alpha=1.0, mode=0):
    t, asp = text_tex(s, fname, 160)
    w = h * asp
    for k in range(layers, -1, -1):
        z = -depth * k / max(layers, 1)
        if k == 0: c, e = col, emis
        else:
            f = 0.75 - 0.45 * k / layers; c = tuple(x * f for x in side); e = 0.0
        sc.add(quad(), M(B, T(0, 0, z), S(w, h, 1)), col=c, tex=t, texMode=2, emis=e, spec=0.4 if k == 0 else 0.05, alpha=alpha, mode=mode, cast=False)
    return w
def cam_basis(sc):
    _, r, u, f = look_at(sc.eye, sc.tgt, roll=sc.roll); return r, u, f
def cam_space(sc, x, y, dist, yaw=0.0, pitch=0.0, roll=0.0):
    r, u, f = cam_basis(sc)
    p = np.asarray(sc.eye, float) + f * dist + r * x + u * y
    R = np.eye(4); R[:3, 0] = r; R[:3, 1] = u; R[:3, 2] = -f
    return M(T(*p), R, RY(yaw), RX(pitch), RZ(roll))
def vis_w(sc, dist):
    return 2 * dist * math.tan(math.radians(sc.fov) / 2) * (SW / SH)
def title(sc, s, x=0.0, y=0.0, size=0.12, dist=6.0, yaw=0.0, pitch=0.0, col=WHITE, side=(0.4, 0.08, 0.08), emis=0.6, depth=None, maxw=0.82, pop=1.0, layers=10, roll=0.0):
    """Camera-locked extruded 3D title. size/x/y are fractions of the visible frame height/width."""
    vh = 2 * dist * math.tan(math.radians(sc.fov) / 2); vw = vis_w(sc, dist)
    h = size * vh * pop
    _, asp = text_tex(s, 'Anton-Regular.ttf', 160)
    if h * asp > maxw * vw: h = maxw * vw / asp
    B = cam_space(sc, x * vw / 2, y * vh / 2, dist, yaw, pitch, roll)
    sc.overlay = getattr(sc, 'overlay', [])
    n0 = len(sc.items) + len(sc.add_items)
    sc.ov_mode = True
    text3d(sc, s, B, h, depth if depth is not None else h * 0.22, col, side, emis, layers)
    sc.ov_mode = False
    return h
def label(sc, s, pos, h=0.5, col=WHITE, emis=1.2, alpha=1.0, yoff=0.0):
    r, u, f = cam_basis(sc)
    R = np.eye(4); R[:3, 0] = r; R[:3, 1] = u; R[:3, 2] = -f
    t, asp = text_tex(s, 'Anton-Regular.ttf', 160)
    p = np.asarray(pos, float) + u * yoff
    sc.add(quad(), M(T(*p), R, S(h * asp, h, 1)), col=col, tex=t, texMode=2, mode=1, emis=emis, alpha=alpha, cast=False)

# ---------------- figures (faceless low-poly) ----------------
def figure(sc, B, kind='guard', sit=0.0, slump=0.0, fall=0.0, walk=0.0, arm=0.0, eat=0.0, hat=False, col=None, lean=0.0, bound=0.0, scale=1.0):
    body = col or {'guard': KHAKI, 'officer': KHAKI2, 'suit': SUIT, 'civil': (0.25, 0.27, 0.3), 'shadow': (0.02, 0.02, 0.025),
                   'police': (0.30, 0.33, 0.42), 'white': (0.75, 0.73, 0.68)}[kind]
    pants = tuple(c * 0.8 for c in body) if kind not in ('guard', 'officer') else (0.3, 0.26, 0.17)
    head = SKIN if kind != 'shadow' else (0.02, 0.02, 0.025)
    if kind == 'suit': head = (0.06, 0.05, 0.05)
    Bf = M(B, S(scale), RZ(-fall * 1.45), T(0, 0, 0))
    hip_y = lerp(0.92, 0.5, sit)
    sw = math.sin(walk * 6.283) * 0.45 * (1 - sit)
    cl = cyl(8, flat=True)
    for sx, ph in ((-0.11, sw), (0.11, -sw)):
        # thigh
        th = lerp(ph, -1.5, sit)
        Bl = M(Bf, T(sx, hip_y, 0), RX(th))
        sc.add(cl, M(Bl, T(0, -0.45 * (1 - sit) * 0 - 0.45, 0), S(0.085, 0.45, 0.085)), col=pants)
        knee = M(Bl, T(0, -0.45, 0), RX(-th + lerp(max(0, -ph) * 0.4, 0.0, sit)))
        sc.add(cl, M(knee, T(0, -0.45, 0), S(0.075, 0.45, 0.075)), col=pants)
        sc.add(boxb(), M(knee, T(0, -0.47, 0.05), S(0.11, 0.07, 0.24)), col=(0.05, 0.04, 0.04))
    tor = M(Bf, T(0, hip_y, 0), RX(slump * 0.75 + lean), RZ(slump * 0.15))
    sc.add(cyl(6, flat=True), M(tor, RY(0.52), S(0.23, 0.62, 0.15)), col=body, spec=0.1)
    # belt
    if kind in ('guard', 'officer', 'police'): sc.add(cyl(6, flat=True), M(tor, RY(0.52), T(0, 0.02, 0), S(0.235, 0.06, 0.155)), col=(0.12, 0.08, 0.05))
    nk = M(tor, T(0, 0.64, 0), RX(slump * 0.9))
    sc.add(sphere(10, 7, flat=True), M(nk, T(0, 0.14, 0.01), S(0.11, 0.13, 0.115)), col=head, spec=0.2)
    if kind in ('guard', 'officer', 'police'):
        sc.add(cyl(10, flat=True), M(nk, T(0, 0.22, 0.0), S(0.125, 0.07, 0.125)), col=tuple(c * 0.8 for c in body))
        sc.add(cyl(10, flat=True), M(nk, T(0, 0.22, 0.06), S(0.13, 0.012, 0.11)), col=(0.08, 0.06, 0.04))
    if hat:
        sc.add(cyl(12, flat=True), M(nk, T(0, 0.22, 0), S(0.21, 0.015, 0.21)), col=(0.06, 0.06, 0.06))
        sc.add(cyl(10, flat=True), M(nk, T(0, 0.22, 0), S(0.12, 0.12, 0.12)), col=(0.06, 0.06, 0.06))
    for side in (-1, 1):
        a = -sw * side * 0.8 if not arm or side < 0 else -arm * 2.6
        if eat and side > 0: a = -lerp(0.4, 2.0, eat)
        if bound: a = 0.35
        sh = M(tor, T(side * 0.25, 0.56, 0), RX(a + slump * 0.5), RZ(side * (0.12 + 0.25 * slump) - side * bound * 0.25))
        sc.add(cl, M(sh, T(0, -0.3, 0), S(0.06, 0.3, 0.06)), col=body)
        el = M(sh, T(0, -0.3, 0), RX(-0.4 - (1.2 if eat and side > 0 else 0) * eat - bound * 0.9))
        sc.add(cl, M(el, T(0, -0.28, 0), S(0.052, 0.28, 0.052)), col=body)
        sc.add(sphere(8, 6, flat=True), M(el, T(0, -0.3, 0), S(0.05)), col=head)

# ---------------- props ----------------
def chair(sc, B, col=(0.25, 0.17, 0.1)):
    sc.add(boxb(), M(B, T(0, 0.42, 0), S(0.46, 0.05, 0.46)), col=col)
    sc.add(boxb(), M(B, T(0, 0.45, -0.21), S(0.46, 0.5, 0.05)), col=col)
    for x in (-0.2, 0.2):
        for z in (-0.2, 0.2): sc.add(boxb(), M(B, T(x, 0, z), S(0.04, 0.42, 0.04)), col=col)
def table(sc, B, w=2.4, d=1.1, h=0.76, col=(0.3, 0.18, 0.1), cloth=None, tex=None):
    sc.add(boxb(), M(B, T(0, h - 0.05, 0), S(w, 0.05, d)), col=cloth or col, tex=tex, texMode=1 if tex else 0, spec=0.25)
    for x in (-w / 2 + 0.08, w / 2 - 0.08):
        for z in (-d / 2 + 0.08, d / 2 - 0.08): sc.add(boxb(), M(B, T(x, 0, z), S(0.06, h - 0.05, 0.06)), col=col)
def plate(sc, B, r=0.17): sc.add(cyl(20), M(B, S(r, 0.015, r)), col=(0.9, 0.9, 0.86), spec=0.5)
def laddoos(sc, B, n=3, r=0.045):
    plate(sc, B, 0.18); k = 0
    for lev in range(n):
        m = n - lev
        for i in range(m):
            for j in range(m):
                x = (i - (m - 1) / 2) * r * 2.05; z = (j - (m - 1) / 2) * r * 2.05
                sc.add(sphere(10, 7), M(B, T(x, 0.02 + r + lev * r * 1.5, z), S(r)), col=(0.95, 0.55, 0.12), spec=0.35, emis=0.05)
def barfi(sc, B):
    plate(sc, B, 0.18)
    for i in range(3):
        for j in range(3):
            sc.add(boxb(), M(B, T((i - 1) * 0.085, 0.015, (j - 1) * 0.085), RY(0.1 * i), S(0.075, 0.04, 0.075)), col=(0.92, 0.88, 0.75) if (i + j) % 2 else (0.75, 0.88, 0.62), spec=0.3)
        sc.add(boxb(), M(B, T((i - 1) * 0.085, 0.055, 0), S(0.07, 0.003, 0.25)), col=(0.85, 0.85, 0.9), spec=1.0, emis=0.2)
def grapes(sc, B, seed=1, col=(0.45, 0.62, 0.2)):
    plate(sc, B, 0.17); rng = random.Random(seed)
    for k in range(26):
        lev = k // 9; a = rng.random() * 6.28; rr = rng.uniform(0, 0.09 - lev * 0.02)
        sc.add(sphere(10, 7), M(B, T(rr * math.cos(a), 0.04 + lev * 0.045, rr * math.sin(a)), S(0.03, 0.034, 0.03)), col=col, spec=0.8)
def cream_bowl(sc, B):
    m = cached('bowl', lambda: lathe_d([(0.06, 0), (0.12, 0.02), (0.16, 0.08), (0.17, 0.1)], 24))
    sc.add(m, B, col=(0.8, 0.85, 0.9), spec=0.8)
    sc.add(cyl(24), M(B, T(0, 0.085, 0), S(0.15, 0.01, 0.15)), col=(0.98, 0.95, 0.85), spec=0.4)
    rng = random.Random(4)
    for k in range(9):
        a = rng.random() * 6.28; r = rng.uniform(0, 0.11)
        sc.add(sphere(8, 6), M(B, T(r * math.cos(a), 0.1, r * math.sin(a)), S(0.018)), col=rng.choice([(0.9, 0.1, 0.15), (0.95, 0.6, 0.1), (0.3, 0.7, 0.2)]), spec=0.5)
def balloon(sc, p, col, t=0.0, ph=0.0):
    x, y, z = p; y += 0.05 * math.sin(t * 1.3 + ph)
    sc.add(sphere(16, 12), M(T(x, y, z), RZ(0.1 * math.sin(t + ph)), S(0.17, 0.21, 0.17)), col=col, spec=0.9, emis=0.05)
    sc.add(cyl(4), M(T(x, y - 0.75, z), S(0.004, 0.55, 0.004)), col=(0.9, 0.9, 0.9))
def tray(sc, B):
    sc.add(cyl(32), M(B, S(0.5, 0.025, 0.35)), col=(0.75, 0.68, 0.45), spec=1.0)
    laddoos(sc, M(B, T(-0.2, 0.025, 0.05)), 3); grapes(sc, M(B, T(0.2, 0.025, 0.08)), 3); barfi(sc, M(B, T(0.0, 0.025, -0.17)))
def car(sc, B, col=(0.85, 0.85, 0.82), lights=1.0, wheel=0.0, beams=True):
    sc.add(boxb(), M(B, T(0, 0.32, 0), S(1.62, 0.55, 4.1)), col=col, spec=0.7)
    sc.add(boxb(), M(B, T(0, 0.86, -0.2), S(1.42, 0.5, 2.1)), col=col, spec=0.7)
    sc.add(boxb(), M(B, T(0, 0.9, -0.2), S(1.44, 0.4, 1.9)), col=(0.05, 0.07, 0.1), spec=1.2)   # glass band
    for x in (-0.8, 0.8):
        for z in (-1.3, 1.3):
            sc.add(cyl(12), M(B, T(x, 0.33, z), RZ(math.pi / 2), RY(wheel), T(0, -0.11, 0), S(0.33, 0.22, 0.33)), col=(0.03, 0.03, 0.03))
    for x in (-0.55, 0.55):
        sc.add(sphere(10, 7), M(B, T(x, 0.6, 2.05), S(0.13, 0.1, 0.05)), col=(1, 0.95, 0.8), mode=1, emis=3 * lights)
        sc.add(sphere(8, 6), M(B, T(x, 0.6, -2.05), S(0.13, 0.07, 0.04)), col=(1, 0.1, 0.05), mode=1, emis=2 * lights)
        if beams and lights > 0.05:
            sc.add(beam(), M(B, T(x, 0.6, 2.1), RX(-math.pi / 2 - 0.08), S(1.6, 9, 1.6)), col=(1, 0.9, 0.7), mode=2, alpha=0.35 * lights)
    if lights > 0.05:
        p = (B @ np.array([0, 0.8, 3.0, 1]))[:3]; d = (B[:3, :3] @ np.array([0, -0.15, 1.0]))
        sc.light(tuple(p), (9 * lights, 8 * lights, 6 * lights), 22, tuple(d), 0.82)
def bike(sc, B, col=(0.6, 0.05, 0.05)):
    for z in (-0.65, 0.65): sc.add(torus(1, 0.18), M(B, T(0, 0.33, z), RZ(math.pi / 2), S(0.3)), col=(0.03, 0.03, 0.03))
    sc.add(boxb(), M(B, T(0, 0.45, 0), RX(0.1), S(0.25, 0.3, 1.0)), col=col, spec=0.9)
    sc.add(boxb(), M(B, T(0, 0.78, -0.2), S(0.28, 0.1, 0.6)), col=(0.05, 0.05, 0.05))
    sc.add(cyl(6), M(B, T(0, 0.95, 0.55), RZ(math.pi / 2), T(0, -0.3, 0), S(0.02, 0.6, 0.02)), col=(0.7, 0.7, 0.7), spec=1)
    sc.add(boxb(), M(B, T(0, 0.45, -0.95), S(0.3, 0.16, 0.02)), col=(0.95, 0.85, 0.2), emis=0.3)   # blank plate
def phone(sc, B, ring=0.0):
    sc.add(boxb(), M(B, S(0.36, 0.12, 0.3)), col=(0.05, 0.05, 0.05), spec=1.2)
    sc.add(cyl(24), M(B, T(0, 0.12, 0.05), RX(-0.35), S(0.11, 0.02, 0.11)), col=(0.85, 0.85, 0.8), spec=0.8)
    hb = M(B, T(0, 0.2 + 0.03 * math.sin(ring * 60), -0.06))
    sc.add(cyl(10), M(hb, RZ(math.pi / 2), T(0, -0.2, 0), S(0.035, 0.4, 0.035)), col=(0.05, 0.05, 0.05), spec=1.2)
    for x in (-0.19, 0.19): sc.add(sphere(10, 7), M(hb, T(x, -0.02, 0), S(0.07, 0.05, 0.07)), col=(0.05, 0.05, 0.05), spec=1.2)
def gem(sc, B, col, emis=0.4):
    sc.add(cone(8), M(B, S(0.3, 0.12, 0.3)), col=col, spec=2.0, emis=emis)
    sc.add(cone(8), M(B, RX(math.pi), S(0.3, 0.35, 0.3)), col=col, spec=2.0, emis=emis * 0.8)
def cuffs(sc, B, close=1.0):
    for x in (-0.28, 0.28):
        sc.add(torus(1, 0.12), M(B, T(x, 0, 0), RX(math.pi / 2), RZ(x * (1 - close) * 3), S(0.2)), col=(0.75, 0.76, 0.8), spec=2.0)
    for k in range(3): sc.add(torus(1, 0.25), M(B, T(-0.1 + k * 0.1, 0, 0), RY(k * 1.57), RX(math.pi / 2 * (k % 2)), S(0.045)), col=(0.7, 0.7, 0.74), spec=2)
def passport(sc, B, col=(0.35, 0.06, 0.08)):
    t = doc_tex('PASSPORT', kind='pp', seed=2)
    sc.add(boxb(), M(B, S(0.9, 0.05, 1.25)), col=col, spec=0.3)
    tt, asp = text_tex('PASSPORT', 'Anton-Regular.ttf', 160)
    sc.add(quad(), M(B, T(0, 0.052, 0.25), RX(-math.pi / 2), S(0.6, 0.6 / asp, 1)), col=(0.95, 0.75, 0.3), tex=tt, texMode=2, emis=0.3, spec=1.5)
    sc.add(torus(1, 0.15), M(B, T(0, 0.055, -0.15), S(0.15, 0.03, 0.15)), col=(0.95, 0.75, 0.3), spec=1.5)
def doc(sc, B, tex, w=0.75, h=1.0):
    sc.add(boxb(), M(B, S(w, 0.006, h)), col=(0.9, 0.88, 0.82))
    sc.add(quad(), M(B, T(0, 0.0065, 0), RX(-math.pi / 2), S(w, h, 1)), col=(1, 1, 1), tex=tex, texMode=1, spec=0.1)
def gavel(sc, B, hit=0.0):
    sc.add(cyl(24), M(B, S(0.3, 0.06, 0.3)), col=(0.35, 0.17, 0.07), spec=0.8)
    hb = M(B, T(0.35, 0.12, 0), RZ(lerp(0.9, 0.0, hit)), T(-0.35, 0, 0))
    sc.add(cyl(16), M(hb, T(0, 0.12, -0.25), RX(math.pi / 2), S(0.1, 0.5, 0.1)), col=(0.3, 0.14, 0.06), spec=0.9)
    sc.add(cyl(8), M(hb, T(0, 0.12, 0), RZ(-math.pi / 2), S(0.03, 0.75, 0.03)), col=(0.3, 0.14, 0.06), spec=0.9)
def plane_model(sc, B, col=(0.9, 0.9, 0.92)):
    sc.add(cyl(16), M(B, RX(math.pi / 2), T(0, -1.5, 0), S(0.22, 3.0, 0.22)), col=col, spec=1.0)
    sc.add(sphere(12, 8), M(B, T(0, 0, 1.5), S(0.22, 0.22, 0.4)), col=col, spec=1.0)
    sc.add(boxb(), M(B, T(0, -0.05, 0.1), S(3.2, 0.06, 0.6)), col=col, spec=1.0)
    sc.add(boxb(), M(B, T(0, 0, -1.35), S(1.2, 0.05, 0.35)), col=col)
    sc.add(boxb(), M(B, T(0, 0, -1.35), S(0.05, 0.6, 0.4)), col=(0.6, 0.1, 0.2))
def hourglass(sc, B, p=0.5, t=0.0):
    glass = cached('hg', lambda: lathe_d([(0.02, 0), (0.42, 0.02), (0.45, 0.25), (0.3, 0.6), (0.05, 0.95), (0.05, 1.05), (0.3, 1.4), (0.45, 1.75), (0.42, 1.98), (0.02, 2.0)], 32))
    for y in (-0.06, 2.0): sc.add(cyl(32), M(B, T(0, y, 0), S(0.6, 0.06, 0.6)), col=(0.3, 0.17, 0.08), spec=0.8)
    for a in (0, 2.09, 4.19): sc.add(cyl(8), M(B, T(0.52 * math.cos(a), 0, 0.52 * math.sin(a)), S(0.04, 2.0, 0.04)), col=(0.3, 0.17, 0.08))
    top = 1 - p
    if top > 0.02: sc.add(cone(24), M(B, T(0, 1.05 + 0.02, 0), RX(math.pi), T(0, -0.0, 0), S(0.32 * top ** 0.5, -0.5 * top, 0.32 * top ** 0.5)), col=(0.95, 0.75, 0.4), emis=0.15)
    if p > 0.02: sc.add(cone(24), M(B, T(0, 0.02, 0), S(0.42, 0.55 * p ** 0.7, 0.42)), col=(0.95, 0.75, 0.4), emis=0.15)
    if 0.02 < p < 0.98: sc.add(cyl(6), M(B, T(0, 0.05, 0), S(0.012, 1.0, 0.012)), col=(1, 0.8, 0.45), emis=0.6)
    sc.add(glass, B, col=(0.5, 0.8, 1.0), mode=2, alpha=0.55, texMode=9)
def snake(sc, B, t, n=90, length=7.0, r=0.16, col=(0.07, 0.22, 0.1), coil=0.0):
    s = np.linspace(0, 1, n)
    x = (s - 0.5) * length * (1 - coil * 0.7)
    z = 0.6 * np.sin(s * 9 - t * 3) * (1 - coil) + coil * 1.2 * np.cos(s * 14)
    xx = x * (1 - coil) + coil * 1.2 * np.sin(s * 14)
    y = r + coil * s * 0.9
    pts = np.stack([xx, y, z], 1)
    d = tube_d(pts, 1.0, 10)
    # taper radius along body: scale ring offsets
    along = d[:, 7]; rad = r * (0.35 + 0.65 * np.maximum(np.sin(np.clip(along, 0.02, 0.98) * np.pi), 0) ** 0.5)
    base = np.interp(along, s, np.arange(n)); idx = np.clip(np.round(base).astype(int), 0, n - 1)
    d[:, :3] = pts[idx] + d[:, 3:6] * rad[:, None]
    m = dyn_mesh(('snake', id(sc) % 7), d)
    sc.add(m, B, col=col, spec=1.4, rim=(0.1, 0.4, 0.2))
    head = pts[-1]
    sc.add(sphere(12, 8), M(B, T(*head), S(r * 1.4, r * 1.0, r * 1.7)), col=col, spec=1.4)

# ---------------- sets ----------------
def night_env(sc, fog=(0.035, 0.045, 0.075), d=0.012, sky=(0.06, 0.08, 0.14)):
    sc.fog = fog; sc.fogd = d; sc.sky = sky; sc.gnd = (0.012, 0.012, 0.016); sc.sun = (0.10, 0.12, 0.2); sc.sun_dir = norm((0.3, -1, 0.5))
    sc.add(sphere(24, 12), M(T(*sc.eye), S(380)), col=(1, 1, 1), mode=5, cast=False)
def day_env(sc, fog=(0.55, 0.5, 0.45), d=0.008):
    sc.fog = fog; sc.fogd = d; sc.sky = (0.55, 0.62, 0.75); sc.gnd = (0.2, 0.17, 0.12); sc.sun = (1.5, 1.35, 1.1); sc.sun_dir = norm((-0.5, -0.8, -0.4))
    sc.add(sphere(24, 12), M(T(*sc.eye), S(380)), col=(1, 1, 1), mode=5, cast=False)

def tihar(sc, t, gate=0.0, beams=True, day=False, sign=True, inner=True, lamps=True, ground=True):
    if ground: sc.add(plane(), M(S(600, 1, 600)), col=(0.32, 0.31, 0.32) if not day else (0.55, 0.5, 0.42), tex=T_asphalt(), texMode=1)
    # road
    sc.add(plane(), M(T(0, 0.01, 60), S(9, 1, 120)), col=(0.18, 0.18, 0.2))
    for k in range(12): sc.add(plane(), M(T(0, 0.02, 6 + k * 10), S(0.25, 1, 3)), col=(0.9, 0.85, 0.6), emis=0.1)
    wc = (0.62, 0.58, 0.52) if not day else (0.78, 0.72, 0.62); ct = T_concrete()
    H_ = 6.5
    # front wall with gate gap (x in -5..5)
    for x0, x1 in ((-45, -5), (5, 45)):
        sc.add(boxb(), M(T((x0 + x1) / 2, 0, 0), S(x1 - x0, H_, 1.0)), col=wc, tex=ct, texMode=1)
    sc.add(boxb(), M(T(-45, 0, -35), S(1.0, H_, 70)), col=wc, tex=ct, texMode=1)
    sc.add(boxb(), M(T(45, 0, -35), S(1.0, H_, 70)), col=wc, tex=ct, texMode=1)
    sc.add(boxb(), M(T(0, 0, -70), S(91, H_, 1.0)), col=wc, tex=ct, texMode=1)
    # barbed wire rails
    for y in (H_ + 0.25, H_ + 0.55):
        sc.add(boxb(), M(T(-25, y, 0), S(40, 0.03, 0.03)), col=(0.5, 0.5, 0.5)); sc.add(boxb(), M(T(25, y, 0), S(40, 0.03, 0.03)), col=(0.5, 0.5, 0.5))
    for x in range(-44, 45, 4):
        if abs(x) > 5: sc.add(boxb(), M(T(x, H_, 0), S(0.06, 0.7, 0.06)), col=(0.3, 0.3, 0.3))
    # gatehouse
    for x in (-6.2, 6.2): sc.add(boxb(), M(T(x, 0, 0.2), S(2.4, 9.5, 2.6)), col=(0.55, 0.5, 0.44) if not day else (0.72, 0.64, 0.52), tex=ct, texMode=1)
    sc.add(boxb(), M(T(0, 7.2, 0.2), S(14.8, 2.6, 2.6)), col=(0.55, 0.5, 0.44) if not day else (0.72, 0.64, 0.52), tex=ct, texMode=1)
    if sign:
        tt, asp = text_tex('TIHAR JAIL', 'Anton-Regular.ttf', 160)
        sc.add(quad(), M(T(0, 8.5, 1.53), S(1.6 * asp, 1.6, 1)), col=(1.0, 0.85, 0.55), tex=tt, texMode=2, mode=1, emis=1.6 if not day else 0.2, cast=False)
    gm = (0.16, 0.17, 0.19)
    for side in (-1, 1):
        ang = side * gate * 1.75
        Bg = M(T(side * 5.0, 0, 0.3), RY(-ang), T(-side * 2.5, 0, 0))
        sc.add(boxb(), M(Bg, S(5.0, 5.8, 0.25)), col=gm, spec=0.6)
        for k in range(6): sc.add(boxb(), M(Bg, T(-2.1 + k * 0.84, 0.2, 0.14), S(0.08, 5.4, 0.06)), col=(0.28, 0.28, 0.3), spec=0.8)
    # towers
    towers = [(-45, 0), (45, 0), (-45, -70), (45, -70), (-18, 0.0), (18, 0.0)]
    for i, (x, z) in enumerate(towers):
        sc.add(cyl(8, flat=True), M(T(x, 0, z), S(1.1, 10.5, 1.1)), col=(0.5, 0.46, 0.4), tex=ct, texMode=1)
        sc.add(boxb(), M(T(x, 10.5, z), S(3.4, 2.4, 3.4)), col=(0.45, 0.42, 0.38))
        sc.add(boxb(), M(T(x, 11.2, z), S(3.45, 0.7, 3.45)), col=(1.0, 0.7, 0.35), mode=1, emis=0.8 if not day else 0.0)
        sc.add(cone(4), M(T(x, 12.9, z), RY(0.785), S(2.8, 1.4, 2.8)), col=(0.22, 0.2, 0.2))
    if beams and not day:
        for i, (x, z) in enumerate(towers[:6]):
            a = t * 0.45 + i * 1.7
            dx, dz = math.sin(a) * 0.75, math.cos(a) * 0.75 + (0.6 if z == 0 else -0.6)
            d = norm((dx, -1.0, dz)); p0 = np.array([x, 11.5, z])
            # beam from p0 along d
            yax = -d; ref = np.array([0, 0, 1.0]) if abs(yax[2]) < 0.9 else np.array([1, 0, 0.0])
            xa = norm(np.cross(ref, yax)); za = np.cross(xa, yax)
            R = np.eye(4); R[:3, 0] = xa; R[:3, 1] = yax; R[:3, 2] = za
            sc.add(beam(), M(T(*p0), R, S(2.6, 15, 2.6)), col=(1.0, 0.93, 0.78), mode=2, alpha=0.32)
            if i < 4: sc.light(tuple(p0), (60, 55, 45), 30, tuple(d), 0.955)
    if inner:
        for i in range(6):
            x = -28 + (i % 3) * 28; z = -22 - (i // 3) * 26
            sc.add(boxb(), M(T(x, 0, z), S(20, 7, 9)), col=(0.5, 0.47, 0.42), tex=ct, texMode=1)
            if not day: sc.add(quad(), M(T(x, 3.4, z + 4.52), S(19.5, 5.2, 1)), col=(0.05, 0.05, 0.05), tex=T_windows(i, 0.45), texMode=3, emisCol=(1.6, 1.4, 1.2))
    if lamps and not day:
        for k, z in enumerate((6, 18)):
            for x in (-5.5, 5.5):
                sc.add(cyl(6), M(T(x, 0, z), S(0.08, 6, 0.08)), col=(0.2, 0.2, 0.2))
                sc.add(sphere(8, 6), M(T(x, 6, z), S(0.22)), col=SOD, mode=1, emis=4)
            sc.light((0, 6, z), (10, 5, 1.6), 16)

def room(sc, w=10, d=8, h=3.4, wall=(0.42, 0.5, 0.44), floor_tex=True):
    sc.add(plane(), M(S(w, 1, d)), col=(0.75, 0.72, 0.68), tex=T_tiles() if floor_tex else T_concrete(), texMode=1, spec=0.35)
    ct = T_concrete()
    sc.add(boxb(), M(T(0, 0, -d / 2), S(w, h, 0.2)), col=wall, tex=ct, texMode=1)
    sc.add(boxb(), M(T(-w / 2, 0, 0), S(0.2, h, d)), col=wall, tex=ct, texMode=1)
    sc.add(boxb(), M(T(w / 2, 0, 0), S(0.2, h, d)), col=wall, tex=ct, texMode=1)
    sc.add(boxb(), M(T(0, h, 0), S(w, 0.1, d)), col=(0.5, 0.5, 0.48))
    sc.add(boxb(), M(T(0, 0, -d / 2 + 0.11), S(w, 1.1, 0.02)), col=tuple(c * 0.7 for c in wall))

def party(sc, t, sleep=0.0, charles=True, guards=5, eat=0.0, light=1.0, faller=0.0):
    sc.fog = (0.05, 0.04, 0.03); sc.fogd = 0.03; sc.sky = (0.25, 0.22, 0.18); sc.gnd = (0.08, 0.06, 0.05); sc.sun = (0, 0, 0)
    room(sc)
    # tube light + warm bulbs
    sc.add(boxb(), M(T(0, 3.3, 0), S(1.3, 0.05, 0.08)), col=(0.9, 1.0, 1.0), mode=1, emis=4 * light)
    sc.light((0, 3.0, 0.3), (6 * light, 6.2 * light, 6 * light), 9)
    sc.light((-3, 2.6, -2.5), (5, 3.0, 1.2), 7); sc.light((3.2, 2.4, 1.5), (4, 2.4, 1.0), 6)
    # banner
    sc.add(boxb(), M(T(0, 2.35, -3.86), S(4.4, 0.62, 0.02)), col=(0.75, 0.08, 0.1))
    tt, asp = text_tex('HAPPY BIRTHDAY', 'Anton-Regular.ttf', 160)
    sc.add(quad(), M(T(0, 2.66, -3.84), S(0.5 * asp, 0.5, 1)), col=YEL, tex=tt, texMode=2, emis=0.6, cast=False)
    for k in range(14):  # bunting
        x = -4.2 + k * 0.65; y = 2.95 - 0.12 * math.sin(k / 13 * math.pi)
        sc.add(cone(3), M(T(x, y, -3.8), RX(math.pi), S(0.16, 0.25, 0.02)), col=[(0.9, 0.2, 0.2), (0.95, 0.8, 0.2), (0.2, 0.6, 0.9), (0.3, 0.8, 0.3)][k % 4], emis=0.1)
    for k, (x, c) in enumerate(((-3.8, (0.9, 0.1, 0.15)), (-3.4, (0.95, 0.8, 0.1)), (3.5, (0.15, 0.45, 0.95)), (3.9, (0.9, 0.1, 0.15)))):
        balloon(sc, (x, 2.5, -3.5), c, t, k)
    # table + food
    table(sc, T(0, 0, 0), 2.8, 1.2, cloth=(0.9, 0.88, 0.82))
    laddoos(sc, T(-0.8, 0.76, 0.1), 3); grapes(sc, T(-0.2, 0.76, -0.2), 1); cream_bowl(sc, T(0.45, 0.76, 0.15)); barfi(sc, T(1.0, 0.76, -0.15))
    grapes(sc, T(0.95, 0.76, 0.35), 2, (0.38, 0.1, 0.3))
    # guards seated
    seats = [(-1.0, 0.95, math.pi), (0.0, 0.95, math.pi), (1.0, 0.95, math.pi), (-1.75, 0.0, math.pi / 2), (1.75, 0.0, -math.pi / 2), (0.6, -0.95, 0)]
    for i in range(min(guards, len(seats))):
        x, z, ry = seats[i]
        sl = clamp(sleep * 1.6 - i * 0.12)
        B = M(T(x, 0, z), RY(ry + 0))
        chair(sc, M(B, T(0, 0, -0.05)))
        kind = 'officer' if i == 1 else 'guard'
        if i == 4 and faller > 0:
            figure(sc, M(B, T(0, 0, 0)), kind, sit=1 - faller * 0.6, slump=sl, fall=faller)
        else:
            figure(sc, B, kind, sit=1.0, slump=sl, eat=eat * (0.5 + 0.5 * math.sin(t * 4 + i)) if sl < 0.2 else 0)
    if charles:
        figure(sc, M(T(-2.9, 0, -1.6), RY(0.7)), 'suit', arm=0.0)

def cell(sc, t, door=0.0, bars=True, tv=False, empty=True, moon=True, props=None, day=False):
    sc.fog = (0.02, 0.025, 0.04); sc.fogd = 0.05; sc.sky = (0.07, 0.08, 0.11); sc.gnd = (0.03, 0.03, 0.035); sc.sun = (0, 0, 0)
    w, d, h = 4.0, 4.0, 3.6
    sc.add(plane(), M(S(14, 1, 14)), col=(0.4, 0.38, 0.36), tex=T_concrete(), texMode=1)
    ct = T_concrete(); wall = (0.45, 0.44, 0.4)
    sc.add(boxb(), M(T(0, 0, -d / 2), S(w, h, 0.3)), col=wall, tex=ct, texMode=1)
    sc.add(boxb(), M(T(-w / 2, 0, 0), S(0.3, h, d)), col=wall, tex=ct, texMode=1)
    sc.add(boxb(), M(T(w / 2, 0, 0), S(0.3, h, d)), col=wall, tex=ct, texMode=1)
    sc.add(boxb(), M(T(0, h, 0), S(w + 0.3, 0.2, d)), col=(0.3, 0.3, 0.3))
    # window w/ bars and moon beam
    sc.add(boxb(), M(T(0.6, 2.5, -d / 2 + 0.16), S(0.8, 0.5, 0.02)), col=(0.5, 0.6, 0.9), mode=1, emis=1.5)
    for k in range(4): sc.add(boxb(), M(T(0.32 + k * 0.19, 2.5, -d / 2 + 0.18), S(0.03, 0.5, 0.03)), col=(0.1, 0.1, 0.1))
    if moon:
        R = M(T(0.6, 2.5, -d / 2 + 0.2), RX(-1.0))
        sc.add(beam(), M(R, S(0.5, 3.4, 0.35)), col=(0.5, 0.6, 1.0), mode=2, alpha=0.5)
        sc.light((0.6, 2.4, -1.4), (1.2, 1.4, 2.2), 5)
    # bed
    sc.add(boxb(), M(T(-1.2, 0, -0.6), S(1.0, 0.45, 2.0)), col=(0.3, 0.3, 0.32))
    sc.add(boxb(), M(T(-1.2, 0.45, -0.6), S(0.95, 0.12, 1.95)), col=(0.35, 0.3, 0.22) if empty else (0.5, 0.4, 0.3))
    # corridor light
    sc.light((0, 3.0, 3.5), (5, 4.2, 3), 9)
    sc.add(boxb(), M(T(0, 3.4, 3.0), S(1.0, 0.04, 0.08)), col=(1, 0.95, 0.85), mode=1, emis=3)
    if bars:
        n = 9
        for k in range(n):
            x = -w / 2 + 0.25 + k * (w - 0.5) / (n - 1)
            if x > 0.2:   # door part swings
                continue
            sc.add(cyl(10), M(T(x, 0, d / 2), S(0.035, h, 0.035)), col=(0.25, 0.25, 0.27), spec=1.2)
        Bd = M(T(0.25, 0, d / 2), RY(-door * 1.6))
        for k in range(5): sc.add(cyl(10), M(Bd, T(0.05 + k * 0.42, 0, 0), S(0.035, h - 0.1, 0.035)), col=(0.25, 0.25, 0.27), spec=1.2)
        for y in (0.3, 1.6, 3.2): sc.add(boxb(), M(Bd, T(0.9, y, 0), S(1.8, 0.06, 0.05)), col=(0.25, 0.25, 0.27), spec=1.2)
        sc.add(boxb(), M(T(-1.0, 3.2, d / 2), S(2.0, 0.06, 0.05)), col=(0.25, 0.25, 0.27))
    if tv:
        sc.add(boxb(), M(T(1.3, 0.9, -1.4), S(0.7, 0.55, 0.5)), col=(0.08, 0.08, 0.08))
        fl = 0.7 + 0.3 * math.sin(t * 17) * math.sin(t * 5.3)
        sc.add(quad(), M(T(1.3, 1.17, -1.14), S(0.56, 0.42, 1)), col=(0.5, 0.75, 1.0), mode=1, emis=2.5 * fl)
        sc.light((1.3, 1.2, -0.6), (1.2 * fl, 1.8 * fl, 2.6 * fl), 4)
        sc.add(boxb(), M(T(1.3, 0, -1.4), S(0.8, 0.9, 0.55)), col=(0.25, 0.17, 0.1))
    for p in (props or []): p(sc)

def desk(sc, lamp=True, wood=(0.3, 0.17, 0.09), light=1.0, cool=False):
    sc.fog = (0.02, 0.018, 0.015); sc.fogd = 0.05; sc.sky = (0.2, 0.17, 0.13) if not cool else (0.08, 0.12, 0.2); sc.gnd = (0.05, 0.04, 0.03); sc.sun = (0, 0, 0)
    sc.add(boxb(), M(T(0, -0.1, 0), S(6, 0.1, 3.5)), col=wood, tex=wood_tex(), texMode=1, spec=0.5)
    sc.add(plane(), M(T(0, -1.2, 0), S(30, 1, 30)), col=(0.05, 0.04, 0.04))
    if lamp:
        sc.light((-1.2, 1.6, -0.3), (7 * light, 5.5 * light, 3.5 * light), 5)
        sc.add(cone(20, open_=True), M(T(-1.6, 1.35, -0.8), RZ(0.5), S(0.3, 0.35, 0.3)), col=(0.1, 0.3, 0.15), spec=1.0)
        sc.add(sphere(8, 6), M(T(-1.55, 1.38, -0.78), S(0.08)), col=(1, 0.9, 0.6), mode=1, emis=4)
_woodt = [None]
def wood_tex():
    if _woodt[0] is None:
        w, h = 512, 512; y = np.arange(h)[:, None]; x = np.arange(w)[None]
        g = 0.5 + 0.25 * np.sin(x * 0.05 + 5 * np.sin(y * 0.008)) + 0.08 * np.sin(x * 0.6)
        rgb = np.stack([g * 0.6 + 0.35, g * 0.38 + 0.18, g * 0.2 + 0.08], -1) * 255
        _woodt[0] = tex_from_img(Image.fromarray(np.uint8(np.clip(rgb, 0, 255))), 'woodtex', repeat=True)
    return _woodt[0]

# ---------------- globe ----------------
import os
GEO = json.load(open(os.environ.get('GEO_PATH', '/workspace/work/sobhraj_v1/ne110.geojson')))
CITY = {'SAIGON': (10.76, 106.66), 'PARIS': (48.86, 2.35), 'DELHI': (28.6, 77.2), 'TIHAR': (28.63, 77.10), 'BANGKOK': (13.75, 100.5),
        'KATHMANDU': (27.7, 85.3), 'GOA': (15.53, 73.82), 'PORVORIM': (15.53, 73.82), 'PANAJI': (15.49, 73.83), 'BOMBAY': (19.07, 72.88), 'PANVEL': (18.99, 73.11),
        'AMERICA': (39.0, -98.0), 'DOHA': (25.29, 51.53), 'THAILAND': (15.0, 101.0)}
_globe_tex = {}
def globe_tex(hi=()):
    key = tuple(sorted(hi))
    if key in _globe_tex: return _globe_tex[key]
    W_, H_ = 2048, 1024
    im = Image.new('RGB', (W_, H_), (6, 16, 32)); d = ImageDraw.Draw(im)
    for lon in range(-180, 181, 15): x = (lon + 180) / 360 * W_; d.line([(x, 0), (x, H_)], fill=(12, 30, 52), width=1)
    for lat in range(-90, 91, 15): y = (90 - lat) / 180 * H_; d.line([(0, y), (W_, y)], fill=(12, 30, 52), width=1)
    hiu = [h.lower() for h in hi]
    for f in GEO['features']:
        name = (f['properties'].get('NAME') or f['properties'].get('name') or f['properties'].get('ADMIN') or '').lower()
        g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        on = name in hiu
        for poly in polys:
            ring = [((lo + 180) / 360 * W_, (90 - la) / 180 * H_) for lo, la in poly[0]]
            if len(ring) > 2:
                d.polygon(ring, fill=(150, 26, 30) if on else (22, 70, 72), outline=(255, 90, 80) if on else (70, 180, 175))
    _globe_tex[key] = tex_from_img(im, ('globe', key)); return _globe_tex[key]
GR = 5.0
def ll2v(lat, lon, r=GR):
    la, lo = math.radians(lat), math.radians(lon)
    return np.array([r * math.cos(la) * math.sin(lo), r * math.sin(la), r * math.cos(la) * math.cos(lo)])
def globe(sc, hi=(), atmo=True, stars=True):
    sc.fog = (0.0, 0.0, 0.0); sc.fogd = 0.0; sc.sky = (0.25, 0.3, 0.4); sc.gnd = (0.05, 0.06, 0.08); sc.sun = (1.3, 1.25, 1.15); sc.sun_dir = norm((-0.6, -0.3, -0.75))
    sc.clear = (0.004, 0.006, 0.012)
    sc.add(sphere(96, 48), M(S(GR)), col=(1, 1, 1), tex=globe_tex(hi), texMode=1, spec=0.25, rim=(0.05, 0.25, 0.4))
    if atmo: sc.add(sphere(64, 32), M(S(GR * 1.06)), col=(0.25, 0.6, 1.0), mode=2, alpha=1.3, texMode=9)
    if stars:
        rng = np.random.default_rng(3)
        if 'stars' not in _texc:
            P = rng.normal(size=(1500, 3)); P = P / np.linalg.norm(P, axis=1, keepdims=True) * 150
            d = []
            for p in P:
                s = rng.uniform(0.12, 0.35)
                for q in ((-s, -s), (s, -s), (s, s), (-s, -s), (s, s), (-s, s)):
                    # small quads facing origin
                    n = -p / 150; a = norm(np.cross(n, (0, 1, 0.01))); b = np.cross(n, a)
                    v = p + a * q[0] + b * q[1]; d.append(list(v) + list(n) + [0, 0])
            _texc['stars'] = Mesh(np.array(d, np.float32))
        sc.add(_texc['stars'], M(T(*sc.eye)), col=(0.8, 0.85, 1.0), mode=1, emis=0.5, cast=False)
def marker(sc, name, t, a=1.0, col=RED, label_h=0.35, show_label=True, pulse=True):
    lat, lon = CITY[name]; p = ll2v(lat, lon, GR * 1.003); n = norm(p)
    sc.add(sphere(12, 8), M(T(*p), S(0.06 * a)), col=col, mode=1, emis=3)
    if pulse:
        k = (t * 0.8) % 1.0
        yax = n; ref = np.array([0, 0, 1.0]) if abs(yax[2]) < 0.9 else np.array([1, 0, 0.0]); xa = norm(np.cross(yax, ref)); za = np.cross(xa, yax)
        R = np.eye(4); R[:3, 0] = xa; R[:3, 1] = yax; R[:3, 2] = za
        sc.add(torus(1, 0.04), M(T(*p), R, S(0.08 + 0.35 * k)), col=col, mode=1, emis=2 * (1 - k) * a, blend='add')
        sc.add(beam(), M(T(*(p + n * 0.9 * a)), R, S(0.05, 0.9 * a, 0.05)), col=col, mode=2, alpha=1.5 * a)
    if show_label and a > 0.05:
        dcam = np.linalg.norm(np.asarray(sc.eye) - p); lh = min(label_h, 0.045 * dcam)
        label(sc, name, p + n * (0.95 * a * min(1, dcam / 8) + 0.12), lh, col=WHITE, alpha=a)
def arc_pts(a, b, n=80, hmax=0.9):
    va, vb = norm(ll2v(*CITY[a])), norm(ll2v(*CITY[b])); om = math.acos(clamp(np.dot(va, vb), -1, 1)) + 1e-6
    out = []
    for s in np.linspace(0, 1, n):
        v = (math.sin((1 - s) * om) * va + math.sin(s * om) * vb) / math.sin(om)
        out.append(v * (GR * 1.005 + hmax * om / 1.5 * math.sin(math.pi * s)))
    return np.array(out)
def arc(sc, a, b, p, col=RED, r=0.025, hmax=0.9):
    if p <= 0.001: return None
    pts = arc_pts(a, b, 90, hmax)
    m = cached(('arc', a, b, hmax), lambda: tube_d(pts, r, 8))
    vpr = len(m.vbo.read()) // 32 // 89 if False else (9 * 6)   # verts per segment (seg=8 -> 8*6 = 48)
    nseg = 89; vps = 8 * 6
    cnt = int(nseg * clamp(p)) * vps
    if cnt > 0: sc.add(m, np.eye(4), col=col, mode=1, emis=2.5, count=cnt)
    head = pts[min(len(pts) - 1, int(clamp(p) * (len(pts) - 1)))]
    if p < 0.999: sc.add(sphere(10, 7), M(T(*head), S(0.09)), col=(1, 0.9, 0.7), mode=1, emis=5)
    return head
def globe_cam(sc, lat, lon, dist, tlat=None, tlon=None, tilt=0.0):
    sc.eye = tuple(ll2v(lat - tilt, lon, dist)); tl = tlat if tlat is not None else lat; to = tlon if tlon is not None else lon
    sc.tgt = tuple(ll2v(tl, to, GR * 0.85 if dist < 12 else 0.0))
