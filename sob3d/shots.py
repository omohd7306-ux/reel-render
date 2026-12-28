# Shot functions: f(sc, lt, d, **kw). Every shot builds a real 3D scene and moves a camera.
from kit import *

def cam(sc, e0, e1, g0, g1, lt, d, fov=None, roll0=0.0, roll1=0.0, ez=eio):
    p = ez(lt / max(d, 0.1)); sc.eye = tuple(lerpv(e0, e1, p)); sc.tgt = tuple(lerpv(g0, g1, p)); sc.roll = lerp(roll0, roll1, p)
    if fov: sc.fov = fov
def orbit(sc, c, r, h, a0, a1, lt, d, fov=None, ty=None):
    p = eio(lt / max(d, 0.1)); a = lerp(a0, a1, p)
    sc.eye = (c[0] + r * math.sin(a), c[1] + h, c[2] + r * math.cos(a)); sc.tgt = (c[0], c[1] if ty is None else ty, c[2])
    if fov: sc.fov = fov
def pop(lt, t0=0.15, dur=0.35): return eback((lt - t0) / dur) if lt > t0 else 0.0
def T2(sc, s, lt, t0=0.2, y=0.0, size=0.14, col=WHITE, side=(0.4, 0.08, 0.08), x=0.0, yaw=None, emis=0.6, dist=6.0):
    p = pop(lt, t0)
    if p <= 0.01: return
    yw = (0.25 * (1 - clamp((lt - t0) / 1.2)) - 0.05) if yaw is None else yaw
    title(sc, s, x=x, y=y, size=size, dist=dist, yaw=yw, col=col, side=side, emis=emis, pop=p)
REDS = (0.35, 0.02, 0.02)
def void(sc, col=(0.03, 0.03, 0.05), d=0.05):
    sc.fog = col; sc.fogd = d; sc.sky = (0.2, 0.2, 0.25); sc.gnd = (0.04, 0.04, 0.05); sc.sun = (0.5, 0.5, 0.55); sc.sun_dir = norm((-0.4, -0.8, -0.5))
    sc.add(plane(), M(T(0, -1.0, 0), S(80, 1, 80)), col=(0.12, 0.12, 0.13), tex=T_concrete(), texMode=1)

# ================= Part 1 =================
def s_date(sc, lt, d, **k):
    night_env(sc); tihar(sc, lt + 3)
    cam(sc, (30, 28, 70), (16, 9, 40), (0, 12, 0), (0, 5, 0), lt, d, 40)
    T2(sc, '16 MARCH', lt, 0.2, 0.3, 0.2); T2(sc, '1986', lt, 0.55, -0.12, 0.24, col=RED, side=REDS)
def s_wall(sc, lt, d, **k):
    night_env(sc); tihar(sc, lt + 6)
    cam(sc, (-38, 1.6, 9), (-12, 2.2, 8), (-30, 6, 0), (-2, 6, 0), lt, d, 50)
    T2(sc, 'HIGH SECURITY', lt, 0.4, -0.45, 0.1)
def s_tihar_title(sc, lt, d, **k):
    night_env(sc); tihar(sc, lt + 8)
    cam(sc, (0, 3, 34), (0, 4, 24), (0, 6, 0), (0, 6.5, 0), lt, d, 40)
    T2(sc, 'TIHAR', lt, 0.0, 0.32, 0.26, col=RED, side=REDS)
def s_party(sc, lt, d, **k):
    party(sc, lt, eat=1.0); orbit(sc, (0, 0.9, 0), 4.6, 1.7, -0.9, -0.3, lt, d, 44)
def s_sweets(sc, lt, d, **k):
    party(sc, lt, eat=0.6, light=0.55); cam(sc, (-1.0, 1.45, 0.45), (0.9, 1.35, 0.4), (-0.6, 0.78, 0.0), (0.8, 0.78, 0.0), lt, d, 40)
def counter_text(sc, s, lt, y=0.15, size=0.3, col=WHITE, side=(0.4, 0.08, 0.08)):
    title(sc, s, x=0, y=y, size=size, dist=6, yaw=0.18 * math.sin(lt * 0.8), col=col, side=side, emis=0.7)
def s_timer(sc, lt, d, **k):
    void(sc, (0.05, 0.02, 0.02), 0.06); sc.eye = (0, 0.5, 6); sc.tgt = (0, 0.5, 0); sc.fov = 40
    p = clamp(lt / max(d - 0.3, 0.5)); m = int(20 * p); s = int((20 * p - m) * 60)
    hourglass(sc, M(T(-3.6, -1.0, -3), S(1.0)), p, lt)
    counter_text(sc, f'{m:02d}:{s:02d}', lt, 0.12, 0.34, col=RED, side=REDS)
    T2(sc, 'MINUTE BAAD...', lt, 0.3, -0.42, 0.09)
def s_guards(sc, lt, d, **k):
    sl = clamp(lt / max(d * 0.8, 0.5)); party(sc, lt, sleep=sl, faller=clamp((lt - 0.4) / 0.6))
    cam(sc, (2.8, 3.2, 3.2), (2.0, 2.5, 2.2), (0, 0.7, 0), (0, 0.6, 0), lt, d, 44)
    T2(sc, 'BEHOSH', lt, 0.5, 0.42, 0.18, col=RED, side=REDS)
def doorway_sil(sc, lt, kind='suit', hat=False, red=False):
    void(sc, (0.02, 0.02, 0.03), 0.06)
    sc.add(boxb(), M(T(-2.2, -1, -2), S(3, 5, 0.3)), col=(0.2, 0.2, 0.22)); sc.add(boxb(), M(T(2.2, -1, -2), S(3, 5, 0.3)), col=(0.2, 0.2, 0.22))
    sc.add(boxb(), M(T(0, 2.4, -2), S(1.5, 1.6, 0.3)), col=(0.2, 0.2, 0.22))
    sc.add(quad(), M(T(0, 0.7, -2.3), S(1.5, 3.4, 1)), col=(1.0, 0.25, 0.2) if red else (1.0, 0.85, 0.6), mode=1, emis=3)
    sc.add(beam(), M(T(0, 2.3, -2.3), RX(-1.45), S(0.9, 7, 1.7)), col=(1.0, 0.8, 0.6) if not red else (1, 0.3, 0.2), mode=2, alpha=0.35)
    figure(sc, M(T(0, -1, -1.6)), kind, hat=hat, col=(0.01, 0.01, 0.012))
def s_conman(sc, lt, d, **k):
    doorway_sil(sc, lt); cam(sc, (0.3, 0.2, 5.5), (0.0, 0.0, 3.6), (0, 0.3, -2), (0, 0.4, -2), lt, d, 42)
    T2(sc, 'KHATARNAK', lt, 0.6, 0.38, 0.17, col=RED, side=REDS); T2(sc, 'CONMAN', lt, 1.0, -0.4, 0.12)
def s_empty(sc, lt, d, **k):
    cell(sc, lt, door=clamp(lt / 0.8) * 0.8); cam(sc, (0.6, 1.6, 6.5), (0.3, 1.5, 4.2), (-0.4, 1.2, 0), (-0.6, 1.1, 0), lt, d, 44)
    T2(sc, 'GAYAB', lt, 0.25, 0.3, 0.2, col=RED, side=REDS)
def s_name(sc, lt, d, **k):
    void(sc, (0.02, 0.025, 0.03), 0.05); orbit(sc, (0, 0.4, 0), 7, 0.6, -0.35, 0.3, lt, d, 40)
    sc.light((3, 3, 4), (6, 5, 4), 14)
    w = text3d(sc, 'CHARLES SOBHRAJ', M(T(0, 0.6, 0)), 1.0 * min(1, pop(lt, 0.2)), 0.3, col=WHITE, side=(0.25, 0.25, 0.28), emis=0.4, layers=12) if lt > 0.2 else 0
    T2(sc, 'NAAM', lt, 0.0, 0.5, 0.07, emis=0.4)
def s_serpent(sc, lt, d, **k):
    void(sc, (0.02, 0.04, 0.03), 0.04); sc.sun = (0.6, 0.7, 0.6)
    snake(sc, T(0, -1.0, 0), lt * 1.2, coil=0.0)
    cam(sc, (-2, 1.5, 7), (2, 0.8, 5.5), (0, -0.5, 0), (0, -0.4, 0), lt, d, 42)
    T2(sc, '"THE SERPENT"', lt, 0.3, 0.35, 0.16, col=(0.5, 1.0, 0.55), side=(0.05, 0.25, 0.08))
def s_birth(sc, lt, d, **k):
    globe(sc, ('Vietnam',)); p = eio(lt / d)
    globe_cam(sc, lerp(25, 12, p), lerp(70, 106, p), lerp(20, 12, p)); marker(sc, 'SAIGON', lt, a=clamp(lt / 0.5))
    T2(sc, '6 APRIL 1944', lt, 0.4, 0.42, 0.12)
def s_map_saigon(sc, lt, d, **k):
    globe(sc, ('Vietnam',)); globe_cam(sc, 8, 108, lerp(9.5, 8.2, lt / d), 10.8, 106.7, tilt=lerp(2, 6, lt / d)); marker(sc, 'SAIGON', lt)
    T2(sc, 'VIETNAM', lt, 0.2, -0.42, 0.1, col=RED, side=REDS)
_flagt = {}
def flag_tex(kind):
    if kind in _flagt: return _flagt[kind]
    im = Image.new('RGB', (600, 400), (0, 0, 0)); dd = ImageDraw.Draw(im)
    if kind == 'in':
        dd.rectangle([0, 0, 600, 133], fill=(255, 153, 51)); dd.rectangle([0, 133, 600, 267], fill=(255, 255, 255)); dd.rectangle([0, 267, 600, 400], fill=(19, 136, 8))
        dd.ellipse([250, 150, 350, 250], outline=(0, 0, 128), width=6)
        for k in range(24):
            a = k / 24 * 6.283; dd.line([(300, 200), (300 + 48 * math.cos(a), 200 + 48 * math.sin(a))], fill=(0, 0, 128), width=2)
    else:
        dd.rectangle([0, 0, 600, 400], fill=(218, 37, 29))
        pts = [(300 + (95 if i % 2 == 0 else 38) * math.cos(-math.pi / 2 + i * math.pi / 5), 200 + (95 if i % 2 == 0 else 38) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]
        dd.polygon(pts, fill=(255, 255, 0))
    _flagt[kind] = tex_from_img(im, ('flag', kind)); return _flagt[kind]
def flag(sc, B, kind, t):
    nx, ny = 24, 12; xs = np.linspace(0, 1, nx + 1); ys = np.linspace(0, 1, ny + 1); X, Y = np.meshgrid(xs, ys, indexing='ij')
    Z = 0.12 * X * np.sin(X * 7 - t * 5) + 0.03 * np.sin(Y * 3 + t * 2)
    P = np.stack([X * 1.5, Y, Z], -1); dzx = np.gradient(Z, axis=0) * nx / 1.5
    Nn = np.stack([-dzx, 0 * Z, np.ones_like(Z)], -1); Nn /= np.linalg.norm(Nn, axis=-1, keepdims=True)
    dat = tris_from_grid(P, Nn, np.stack([X, Y], -1)).astype(np.float32)
    m = dyn_mesh(('flag', kind), dat); sc.add(m, B, col=(1, 1, 1), tex=flag_tex(kind), texMode=1, spec=0.2)
    sc.add(cyl(8), M(B, T(0, -2.2, 0), S(0.03, 3.25, 0.03)), col=(0.7, 0.7, 0.72), spec=1.2)
def s_flags(sc, lt, d, **k):
    void(sc, (0.04, 0.04, 0.05), 0.04); sc.sun = (1.0, 0.95, 0.9)
    flag(sc, M(T(-2.3, 0.4, 0)), 'in', lt); flag(sc, M(T(0.8, 0.4, 0)), 'vn', lt + 1)
    cam(sc, (-0.5, 0.9, 6.0), (0.2, 0.7, 5.2), (-0.1, 0.7, 0), (0.0, 0.7, 0), lt, d, 42)
    if lt > 0.3: label(sc, 'PAPA', (-1.55, 1.75, 0.1), 0.35, alpha=clamp((lt - 0.3) / 0.3))
    if lt > 1.0: label(sc, 'MAA', (1.55, 1.75, 0.1), 0.35, alpha=clamp((lt - 1.0) / 0.3))
def s_gems(sc, lt, d, **k):
    void(sc, (0.01, 0.01, 0.02), 0.05); sc.add(cyl(48), M(T(0, -1.0, 0), S(3, 0.4, 3)), col=(0.25, 0.03, 0.06), spec=0.1)
    sc.light((0, 3, 2), (8, 8, 9), 9); sc.light((-2, 1, -1), (2, 0.5, 3), 6)
    cols = [(0.9, 0.1, 0.15), (0.1, 0.4, 1.0), (0.1, 0.9, 0.4), (1.0, 0.85, 0.2), (0.8, 0.8, 1.0)]
    for i, c in enumerate(cols):
        a = i / 5 * 6.283 + lt * 0.4; gem(sc, M(T(1.2 * math.cos(a), -0.15, 1.2 * math.sin(a)), RY(lt * 1.5 + i), S(0.9)), c)
    orbit(sc, (0, -0.3, 0), 4.2, 1.4, 0.2, 0.7, lt, d, 40)
    T2(sc, 'GEM DEALER', lt, 0.2, 0.4, 0.14); T2(sc, '1970s', lt, 0.5, -0.42, 0.1, col=SOD)
def street(sc, lt, day=False, palms=False):
    if day: day_env(sc)
    else: night_env(sc, (0.05, 0.04, 0.06), 0.02)
    sc.add(plane(), M(S(200, 1, 200)), col=(0.35, 0.33, 0.3), tex=T_asphalt(), texMode=1)
    rng = random.Random(9)
    for i in range(10):
        for side in (-1, 1):
            h = rng.uniform(4, 9); sc.add(boxb(), M(T(side * 9, 0, -i * 7 + 10), S(5, h, 6)), col=(rng.uniform(0.4, 0.7), rng.uniform(0.35, 0.55), rng.uniform(0.3, 0.45)), tex=T_concrete(), texMode=1)
            if not day: sc.add(quad(), M(T(side * 6.48, 2.2, -i * 7 + 10), RY(-side * math.pi / 2), S(4, 1.2, 1)), col=(0.05, 0.05, 0.05), tex=T_windows(i + side, 0.5), texMode=3, emisCol=(1.5, 1.2, 0.8))
    if palms:
        for z in (6, -6, -18):
            for side in (-1, 1): palm(sc, (side * 5.5, 0, z))
    if not day:
        sc.light((-4, 4, 2), (6, 3, 1), 12); sc.light((4, 4, -8), (5, 2.5, 1), 12)
def palm(sc, p, h=6.0):
    x, y, z = p; pts = np.array([[x + 0.6 * math.sin(s * 1.2), y + s * h, z] for s in np.linspace(0, 1, 10)])
    m = cached(('palm', round(x, 1), round(z, 1)), lambda: tube_d(pts, 0.18, 8))
    sc.add(m, np.eye(4), col=(0.35, 0.25, 0.15))
    top = pts[-1]
    for k in range(7):
        a = k / 7 * 6.283
        sc.add(cone(4), M(T(*top), RY(a), RZ(1.9), T(0, 0, 0), S(0.35, 2.4, 0.08)), col=(0.12, 0.35, 0.12))
def backpacker(sc, B, walk, col):
    figure(sc, B, 'civil', walk=walk, col=col)
    sc.add(boxb(), M(B, T(0, 1.05, -0.22), S(0.36, 0.55, 0.22)), col=(0.6, 0.35, 0.15))
def s_backpackers(sc, lt, d, **k):
    street(sc, lt, day=False)
    for i, (x, c) in enumerate(((-1.2, (0.2, 0.45, 0.7)), (0.0, (0.7, 0.6, 0.4)), (1.2, (0.5, 0.2, 0.3)))):
        backpacker(sc, M(T(x, 0, -2 + lt * 0.9 + i * 0.4)), lt * 1.1 + i * 0.3, c)
    figure(sc, M(T(2.6, 0, 1.0 + lt * 0.3), RY(-1.8)), 'suit', walk=lt * 0.6)
    cam(sc, (4, 1.6, 7), (2, 1.4, 6), (0, 1.2, 0), (0.5, 1.2, 0), lt, d, 44)
    T2(sc, 'VIDESHI BACKPACKERS', lt, 0.3, 0.42, 0.1); T2(sc, 'DOSTI?', lt, 1.2, -0.42, 0.11, col=SOD)
def glass_cup(sc, B, fill=0.6, col=(0.7, 0.35, 0.1)):
    g = cached('cup', lambda: lathe_d([(0.0, 0), (0.18, 0.0), (0.2, 0.05), (0.24, 0.6), (0.245, 0.62)], 24))
    sc.add(cyl(24), M(B, T(0, 0.03, 0), S(0.2, fill * 0.55, 0.2)), col=col, emis=0.15, spec=1.0)
    sc.add(g, B, col=(0.6, 0.85, 1.0), mode=2, alpha=0.8, texMode=9)
def s_drink(sc, lt, d, **k):
    desk(sc, light=0.6); glass_cup(sc, M(T(0, 0, 0), S(1.4)))
    rng = random.Random(3)
    for i in range(40):
        ph = (lt * 0.8 + rng.random()) % 1.0
        sc.add(sphere(6, 4), M(T(rng.uniform(-0.12, 0.12), 1.4 - ph * 0.8, rng.uniform(-0.12, 0.12)), S(0.012)), col=(0.4, 1.0, 0.4), mode=1, emis=2)
    cam(sc, (0.8, 1.1, 2.0), (0.5, 0.9, 1.5), (0, 0.5, 0), (0, 0.5, 0), lt, d, 40)
    T2(sc, 'NASHA', lt, 0.2, 0.4, 0.17, col=(0.5, 1.0, 0.5), side=(0.05, 0.25, 0.05)); T2(sc, '+ LOOT', lt, 0.8, -0.42, 0.1, col=RED, side=REDS)
def s_passports(sc, lt, d, **k):
    desk(sc, light=0.8)
    for i in range(7):
        tt = lt - i * 0.18
        if tt < 0: continue
        y = max(0.05 * i, 2.5 - tt * tt * 9.8 * 0.5 * 1.3); rot = (i * 0.7) % 1.2 - 0.6
        passport(sc, M(T(-0.4 + 0.15 * i, y, 0.1 * math.sin(i)), RY(rot), RX(0.0 if y <= 0.05 * i + 0.01 else 0.3 * math.sin(tt * 6)), S(0.8)), col=[(0.35, 0.06, 0.08), (0.1, 0.15, 0.35), (0.1, 0.3, 0.15)][i % 3])
    cam(sc, (0.5, 2.6, 2.4), (0.2, 2.2, 1.8), (0.1, 0, 0), (0.1, 0, 0), lt, d, 42)
    T2(sc, 'PASSPORT', lt, 0.6, 0.42, 0.12); T2(sc, 'LE LETA', lt, 1.0, -0.42, 0.1, col=RED, side=REDS)
DOTS = [(13.75, 100.5), (28.6, 77.2), (27.7, 85.3), (3.14, 101.7), (22.3, 114.17), (24.86, 67.0), (34.5, 69.2), (19.07, 72.88), (6.93, 79.86), (1.35, 103.8)]
def s_map_dots(sc, lt, d, **k):
    globe(sc, ('Thailand', 'India', 'Nepal')); globe_cam(sc, lerp(14, 20, lt / d), lerp(92, 88, lt / d), lerp(15, 13, lt / d), 18, 88)
    n = 0
    for i, (la, lo) in enumerate(DOTS):
        a = clamp((lt - 0.15 - i * 0.16) / 0.2)
        if a > 0:
            n += 1; p = ll2v(la, lo, GR * 1.003)
            sc.add(sphere(10, 6), M(T(*p), S(0.07 * a)), col=RED, mode=1, emis=3)
            sc.add(beam(), M(T(*(p * (1 + 0.12 * a))), RX(0), S(0.0001)), col=RED, mode=2, alpha=0)
    T2(sc, f'{n} DESH', lt, 0.1, -0.42, 0.12, yaw=0.0)
def s_counter(sc, lt, d, **k):
    void(sc, (0.06, 0.01, 0.01), 0.07); sc.eye = (0, 0.3, 6); sc.tgt = (0, 0.3, 0); sc.fov = 40
    p = ease(clamp(lt / max(0.8, d * 0.6))); n = int(round(15 * p))
    for i in range(n):
        sc.add(boxb(), M(T(-2.6 + i * 0.37, -2.6, -4.0), S(0.12, 0.7 + 0.05 * (i % 5), 0.12)), col=(0.9, 0.9, 0.9) if i % 5 != 4 else RED, emis=0.3)
    counter_text(sc, f'{n:02d}', lt, 0.22, 0.36)
    T2(sc, 'QATL KE AAROP', lt, 0.2, -0.28, 0.12, col=RED, side=REDS); T2(sc, 'KAM SE KAM', lt, 0.3, -0.52, 0.06, emis=0.3)
def s_beach(sc, lt, d, **k):
    night_env(sc, (0.02, 0.03, 0.05), 0.02); sc.time = lt + 10
    sc.add(plane(1), M(T(0, -0.05, -30), S(200, 1, 60)), col=(0.75, 0.68, 0.55))
    sc.add(plane(160), M(T(0, -0.3, -80), S(200, 1, 100)), col=(0.03, 0.08, 0.12), mode=7, spec=1.2)
    for x, z in ((-6, -8), (7, -10), (-12, -14)): palm(sc, (x, 0, z))
    for k_ in range(10): sc.add(boxb(), M(T(-4 + k_ * 0.9, 0.9, -4 + 0.3 * math.sin(k_)), S(0.9, 0.06, 0.02)), col=YEL if k_ % 2 else (0.05, 0.05, 0.05), emis=0.3)
    fl = (lt * 2) % 1.0 < 0.5
    sc.light((-3, 2, 0), (4, 0.3, 0.3) if fl else (0.3, 0.5, 4), 14)
    sc.add(sphere(8, 6), M(T(-3, 1.2, 0), S(0.15)), col=(1, 0.1, 0.1) if fl else (0.1, 0.3, 1), mode=1, emis=6)
    sc.light((0, 30, -60), (3, 3.5, 5), 90)
    cam(sc, (3, 1.8, 6), (-1, 1.4, 4), (0, 0.5, -10), (0, 0.6, -10), lt, d, 46)
    T2(sc, 'THAILAND', lt, 0.3, 0.42, 0.12); T2(sc, 'LAASH', lt, 1.2, -0.4, 0.14, col=RED, side=REDS)
def newspaper(sc, B, head, sub=None, header=None, seed=1):
    doc(sc, B, doc_tex(head, sub=sub, kind='news', header=header, seed=seed), 1.1, 1.45)
def s_headline(sc, lt, d, **k):
    desk(sc, light=0.9); p = eout(lt / 0.7)
    newspaper(sc, M(T(0, 0.02 + (1 - p) * 1.5, 0), RY((1 - p) * 6), S(lerp(0.3, 1.0, p))), 'THE BIKINI KILLER', header=None)
    cam(sc, (0, 2.4, 1.2), (0.1, 1.9, 0.9), (0, 0, -0.1), (0, 0, -0.1), lt, d, 42)
    T2(sc, 'BIKINI KILLER', lt, 0.9, 0.4, 0.13, col=RED, side=REDS)
def s_poison(sc, lt, d, **k):
    globe(sc, ('France', 'India')); p = eio(lt / d)
    globe_cam(sc, lerp(42, 30, p), lerp(20, 60, p), lerp(17, 15, p), 38, 40)
    marker(sc, 'PARIS', lt); marker(sc, 'DELHI', lt, a=clamp((lt - 1.2) / 0.4)); arc(sc, 'PARIS', 'DELHI', clamp((lt - 0.2) / 1.4), col=(1, 0.6, 0.2))
    T2(sc, '1976', lt, 0.1, 0.42, 0.12); T2(sc, 'FRENCH TOURISTS', lt, 0.6, -0.42, 0.09); T2(sc, 'ZEHER', lt, 2.2, 0.0, 0.16, col=(0.5, 1, 0.4), side=(0.05, 0.25, 0.05), x=0.55)
def s_cuffs(sc, lt, d, **k):
    desk(sc, light=0.7); cuffs(sc, M(T(0, 0.2, 0), RY(lt * 0.3), S(1.6)), close=clamp((lt - 0.1) / 0.25))
    cam(sc, (0.8, 1.2, 1.8), (0.4, 0.9, 1.4), (0, 0.2, 0), (0, 0.2, 0), lt, d, 40)
    T2(sc, 'PAKDA GAYA', lt, 0.35, 0.42, 0.13, col=RED, side=REDS)
def bars_front(sc, k, gap=0.0):
    r, u, f = cam_basis(sc); c = np.asarray(sc.eye) + f * 1.6
    R = np.eye(4); R[:3, 0] = r; R[:3, 1] = u; R[:3, 2] = -f
    for i in range(-6, 7):
        off = (gap * (1 if i > 0 else -1)) if i else 0
        sc.add(cyl(10), M(T(*c), R, T(i * 0.28 + off, -2, 0), S(0.035, 4, 0.035)), col=(0.2, 0.2, 0.22), spec=1.4, cast=False)
def s_bars(sc, lt, d, **k):
    night_env(sc); tihar(sc, lt + 20)
    cam(sc, (0, 60, 70), (0, 30, 40), (0, 0, -20), (0, 3, -10), lt, d, 40)
    sl = 1 - eout((lt - 0.7) / 0.25)
    bars_front(sc, lt, gap=sl * 3)
    T2(sc, 'TIHAR', lt, 0.95, 0.0, 0.2, col=RED, side=REDS, dist=4)
def s_hourglass(sc, lt, d, **k):
    void(sc, (0.04, 0.03, 0.02), 0.04); sc.sun = (0.9, 0.8, 0.6); sc.light((2, 3, 3), (6, 5, 3), 10)
    hourglass(sc, M(T(0, -1.0, 0), RY(lt * 0.2), S(1.2)), clamp(0.55 + lt / d * 0.45), lt)
    orbit(sc, (0, 0.2, 0), 5, 0.6, -0.3, 0.3, lt, d, 42)
    T2(sc, 'WAQT', lt, 0.3, 0.42, 0.13, x=-0.4); T2(sc, 'KHATAM', lt, 0.8, 0.42, 0.13, col=RED, side=REDS, x=0.35)
def s_door(sc, lt, d, tm=None, **k):
    red = tm is not None and lt >= tm
    doorway_sil(sc, lt, red=red)
    cam(sc, (0, 0.6, 6.0), (0, 0.6, 4.0), (0, 0.6, -2), (0, 0.6, -2), lt, d, 42)
    if not red: T2(sc, 'AAZAADI', lt, 0.3, 0.38, 0.15)
    else: T2(sc, 'MAUT', lt - tm, 0.0, 0.38, 0.22, col=RED, side=REDS)
def s_route(sc, lt, d, **k):
    globe(sc, ('India', 'Thailand')); p = eio(lt / d); globe_cam(sc, lerp(24, 16, p), lerp(84, 92, p), lerp(14, 11.5, p), 20, 90)
    marker(sc, 'DELHI', lt); marker(sc, 'BANGKOK', lt, a=clamp((lt - 1.3) / 0.4)); arc(sc, 'DELHI', 'BANGKOK', clamp((lt - 0.3) / 1.2))
    T2(sc, '1985', lt, 0.1, 0.42, 0.12); T2(sc, 'EXTRADITION', lt, 0.9, -0.42, 0.1, col=RED, side=REDS)
def s_extradition_doc(sc, lt, d, **k):
    desk(sc, light=0.9); st = 'MANZOOR' if lt > 0.9 else None
    doc(sc, M(T(0, 0.01, 0), RY(0.05)), doc_tex('EXTRADITION\nREQUEST', sub='THAILAND', stamp=st, seed=4))
    cam(sc, (0.3, 1.9, 1.2), (0.1, 1.5, 0.8), (0, 0, 0), (0, 0, 0), lt, d, 42)
def stamper(sc, B, y):
    sc.add(cyl(20), M(B, T(0, y, 0), S(0.22, 0.12, 0.22)), col=(0.15, 0.05, 0.05), spec=0.6)
    sc.add(cyl(12), M(B, T(0, y + 0.12, 0), S(0.06, 0.35, 0.06)), col=(0.3, 0.18, 0.08))
    sc.add(sphere(12, 8), M(B, T(0, y + 0.5, 0), S(0.13)), col=(0.3, 0.18, 0.08), spec=0.8)
def s_stamp(sc, lt, d, **k):
    desk(sc, light=0.9); ts = d * 0.62
    doc(sc, M(T(0, 0.01, 0)), doc_tex('CASE FILE', sub='QATL', stamp='MAUT KI SAZA' if lt > ts else None, seed=6))
    y = 0.02 + (max(0, ts - lt) * 2.0) ** 2 if lt < ts else 0.02 + clamp((lt - ts - 0.15) / 0.4) * 0.9
    stamper(sc, T(0.05, 0, 0.2), y)
    cam(sc, (0.4, 2.0, 1.4), (0.2, 1.7, 1.0), (0, 0, 0.1), (0, 0, 0.1), lt, d, 42)
    if lt > ts: sc.flash = 0.4 * (1 - clamp((lt - ts) / 0.25)); sc.flash_col = (0.6, 0.05, 0.05)
def s_blueprint(sc, lt, d, **k):
    desk(sc, light=0.4, cool=True)
    sc.add(quad(), M(T(0, 0.012, 0), RX(-math.pi / 2), S(3.2, 2.0, 1)), col=(0.1, 0.3, 0.6), emis=0.3)
    sub = Scene()
    B = M(T(0, 0.02, 0), S(0.03))
    for it in _holo_items(lt): sc.add(it[0], M(B, it[1]), col=(0.3, 0.85, 1.0), mode=1, emis=0.6, alpha=0.9)
    orbit(sc, (0, 0.2, 0), 2.6, 1.6, 0.4, 1.1, lt, d, 42)
    T2(sc, 'PLAN', lt, 0.4, 0.42, 0.15, col=(0.4, 0.9, 1.0), side=(0.05, 0.15, 0.3))
def _holo_items(t):
    out = []
    for x0, x1 in ((-45, -5), (5, 45)): out.append((boxb(), M(T((x0 + x1) / 2, 0, 0), S(x1 - x0, 6.5, 1.0))))
    out += [(boxb(), M(T(-45, 0, -35), S(1, 6.5, 70))), (boxb(), M(T(45, 0, -35), S(1, 6.5, 70))), (boxb(), M(T(0, 0, -70), S(91, 6.5, 1)))]
    for i in range(6): out.append((boxb(), M(T(-28 + (i % 3) * 28, 0, -22 - (i // 3) * 26), S(20, 7, 9))))
    return out
def s_pagal(sc, lt, d, **k):
    void(sc, (0.05, 0.02, 0.06), 0.05); sc.light((0, 2, 3), (5, 3, 6), 10)
    rng = random.Random(7)
    for i in range(24):
        a = i / 24 * 6.283 + lt * 1.5; r = 2.2 + 0.4 * math.sin(i)
        sc.add(sphere(10, 7), M(T(r * math.cos(a), 0.3 * math.sin(i * 2 + lt), r * math.sin(a) - 1), S(0.12)), col=(0.95, 0.55, 0.12), spec=0.5)
    sc.eye = (0, 0.3, 6); sc.tgt = (0, 0.2, 0); sc.fov = 42; sc.roll = 0.15 * math.sin(lt * 1.5)
    T2(sc, 'PAGALPAN', lt, 0.2, 0.05, 0.22, col=(1, 0.5, 0.9), side=(0.3, 0.05, 0.25)); T2(sc, 'JAISA PLAN', lt, 0.7, -0.4, 0.08)
def s_carroad(sc, lt, d, **k):
    night_env(sc); tihar(sc, lt + 30, gate=0.0)
    z = lerp(70, 22, eio(lt / d)); car(sc, M(T(1.5, 0, z), RY(math.pi)), wheel=lt * 8)
    cam(sc, (7, 1.6, z + 10), (6, 2.0, z + 7), (1.5, 1.0, z - 4), (1.5, 1.5, z - 8), lt, d, 44)
    T2(sc, 'SUNDAY', lt, 0.2, 0.42, 0.1); T2(sc, 'DO AADMI', lt, 0.9, -0.42, 0.11, col=SOD)
def s_gate_arrive(sc, lt, d, **k):
    night_env(sc); tihar(sc, lt + 34, gate=0.0)
    z = lerp(18, 8, eout(lt / max(d * 0.7, 0.5))); car(sc, M(T(1.2, 0, z), RY(math.pi)), wheel=lt * 4)
    figure(sc, M(T(-3.5, 0, 2.0), RY(0.5)), 'guard')
    cam(sc, (-6, 2.2, 20), (-5, 2.6, 16), (0, 3, 2), (0, 3.2, 2), lt, d, 44)
    T2(sc, 'MAIN GATE', lt, 0.3, 0.42, 0.1)
def s_speech(sc, lt, d, **k):
    night_env(sc); tihar(sc, lt + 37, gate=0.0, beams=False)
    car(sc, M(T(1.2, 0, 8), RY(math.pi)), lights=0.6, beams=False)
    figure(sc, M(T(-1.0, 0, 3.4), RY(math.pi * 0.9)), 'civil', col=(0.55, 0.5, 0.45))
    figure(sc, M(T(0.0, 0, 3.6), RY(math.pi)), 'civil', col=(0.3, 0.32, 0.4), arm=0.3)
    tray(sc, M(T(-0.4, 1.05, 3.1), S(0.6)))
    figure(sc, M(T(-1.0, 0, 1.6)), 'guard')
    sc.light((-0.5, 3, 4), (6, 4, 2), 8)
    cam(sc, (3.5, 1.7, 7), (2.6, 1.6, 6), (-0.5, 1.2, 2.5), (-0.6, 1.3, 2.5), lt, d, 42)
    T2(sc, 'QAIDI KA BIRTHDAY', lt, 0.3, 0.42, 0.1, col=YEL, side=(0.4, 0.3, 0.05))
def s_tray(sc, lt, d, **k):
    desk(sc, light=1.0); tray(sc, M(T(0, 0.0, 0), RY(lt * 0.25), S(1.4)))
    cam(sc, (0, 1.2, 1.6), (0.3, 0.9, 1.2), (0, 0.1, 0), (0, 0.1, 0), lt, d, 42)
    T2(sc, 'MITHAI + FRUIT', lt, 0.3, 0.42, 0.12, col=SOD)
def s_guard(sc, lt, d, **k):
    night_env(sc); tihar(sc, lt + 40, gate=0.0, beams=False)
    figure(sc, M(T(0, 0, 3), RY(math.pi * 0.95)), 'guard', arm=0.5 + 0.5 * math.sin(lt * 6) * 0.5)
    sc.light((1, 3, 6), (6, 5, 3), 8)
    cam(sc, (-0.4, 1.4, 6.5), (-0.2, 1.5, 5.6), (0, 1.4, 3), (0, 1.5, 3), lt, d, 38)
def s_gate_open(sc, lt, d, **k):
    night_env(sc); g = eio(clamp((lt - 0.1) / 1.4)); tihar(sc, lt + 44, gate=g)
    z = lerp(9, -6, clamp((lt - 0.9) / 1.6)); car(sc, M(T(0, 0, z), RY(math.pi)), wheel=lt * 4)
    cam(sc, (0, 2.0, 17), (0, 2.4, 14), (0, 3, 0), (0, 3, -4), lt, d, 44)

# ================= Rest =================
def r_day_tihar(sc, lt, d, txt=None, cam_=0, **k):
    day_env(sc); tihar(sc, lt, day=True, beams=False, lamps=False)
    if cam_ == 0: cam(sc, (40, 30, 80), (20, 12, 45), (0, 5, -10), (0, 5, 0), lt, d, 40)
    else: cam(sc, (-30, 3, 30), (-14, 2.5, 22), (0, 5, 0), (0, 5, 0), lt, d, 40)
    if txt: T2(sc, txt, lt, 0.3, 0.42, 0.13)
def r_gate_drive(sc, lt, d, **k):
    day_env(sc); tihar(sc, lt, gate=1.0, day=True, beams=False, lamps=False)
    z = lerp(22, -8, eio(lt / d)); car(sc, M(T(0, 0, z), RY(math.pi)), lights=0.0, wheel=lt * 5)
    cam(sc, (8, 2.0, 18), (5, 2.2, 8), (0, 1.2, z + 2), (0, 1.5, -8), lt, d, 44)
def r_two_men(sc, lt, d, **k):
    day_env(sc); tihar(sc, lt, gate=1.0, day=True, beams=False, lamps=False)
    car(sc, M(T(2.2, 0, -6), RY(math.pi)), lights=0.0)
    figure(sc, M(T(-0.4, 0, -3.5)), 'civil', col=(0.55, 0.5, 0.45), walk=lt * 0.8); figure(sc, M(T(0.5, 0, -3.3)), 'civil', col=(0.3, 0.32, 0.4), walk=lt * 0.8 + 0.5)
    tray(sc, M(T(0.05, 1.05, -2.9), S(0.6)))
    cam(sc, (1.0, 1.4, 1.5), (0.4, 1.3, 0.2), (0, 1.1, -3.4), (0, 1.1, -3.4), lt, d, 40)
def r_sweets_macro(sc, lt, d, pills=False, txt=None, **k):
    desk(sc, light=1.1)
    laddoos(sc, T(-0.35, 0, 0), 3); grapes(sc, T(0.15, 0, -0.15), 5); cream_bowl(sc, T(0.55, 0, 0.2)); barfi(sc, T(-0.1, 0, 0.35))
    if pills:
        rng = random.Random(2)
        for i in range(14):
            sc.add(cyl(14), M(T(-0.9 + rng.uniform(-0.2, 0.2), 0, 0.4 + rng.uniform(-0.2, 0.2)), S(0.05, 0.02, 0.05)), col=(0.95, 0.95, 0.95), spec=0.6)
        for i in range(60):
            ph = (lt * 0.5 + i / 60) % 1
            sc.add(sphere(6, 4), M(T(lerp(-0.9, 0.15, ph), 0.05 + 0.4 * math.sin(ph * math.pi), lerp(0.4, -0.15, ph) + 0.05 * math.sin(i)), S(0.008)), col=(1, 1, 1), mode=1, emis=1.5)
    cam(sc, (-0.6, 0.6, 1.4), (0.7, 0.5, 1.2), (-0.1, 0.05, 0), (0.2, 0.05, 0), lt, d, 38)
    if txt: T2(sc, txt, lt, 0.4, 0.42, 0.11)
def r_office(sc, lt, d, **k):
    party(sc, lt, guards=2, charles=False, eat=0.0)
    figure(sc, M(T(-2.0, 0, 1.6), RY(2.6)), 'suit', sit=0.0)
    figure(sc, M(T(lerp(3.5, 1.4, eout(lt / 2)), 0, 2.0), RY(-1.6)), 'guard', walk=lt * 0.8 if lt < 2 else 0)
    tray(sc, M(T(lerp(3.5, 1.4, eout(lt / 2)) - 0.45, 1.05, 2.0), S(0.5)))
    cam(sc, (0, 2.0, 5.5), (-0.6, 1.8, 4.6), (0, 0.9, 0.8), (-0.3, 0.9, 0.8), lt, d, 46)
def r_distribute(sc, lt, d, **k):
    party(sc, lt, guards=6, charles=False, eat=1.0)
    a = lt * 0.6; x, z = 2.3 * math.cos(a + 2), 1.8 * math.sin(a + 2)
    figure(sc, M(T(x, 0, z), RY(-a - 2 + math.pi)), 'suit', walk=lt * 1.0, arm=0.4)
    orbit(sc, (0, 0.9, 0), 4.6, 2.0, 0.6, 1.4, lt, d, 44)
    T2(sc, '1 AFSAR', lt, 0.8, 0.42, 0.08, x=-0.55); T2(sc, '5 GUARDS', lt, 1.6, 0.42, 0.08, x=0.0); T2(sc, '2 QAIDI', lt, 2.4, 0.42, 0.08, x=0.55)
def r_sleep(sc, lt, d, **k):
    sl = clamp(lt / max(d * 0.9, 0.5)); party(sc, lt, sleep=sl, eat=0.5, light=lerp(1.0, 0.6, sl))
    cam(sc, (-3.0, 1.2, 2.6), (-2.2, 1.6, 2.0), (0, 0.8, 0), (0, 0.6, 0), lt, d, 44)
    sc.sat = lerp(1.0, 0.6, sl)
def rifle(sc, B): sc.add(boxb(), M(B, S(0.06, 1.1, 0.08)), col=(0.15, 0.1, 0.06)); sc.add(cyl(6), M(B, T(0, 1.05, 0), S(0.015, 0.25, 0.015)), col=(0.2, 0.2, 0.2))
def r_gate_guards(sc, lt, d, **k):
    day_env(sc); tihar(sc, lt, gate=1.0, day=True, beams=False, lamps=False)
    for i, x in enumerate((-3.4, -2.6, 2.8)):
        B = M(T(x, 0, -2.2), RY(0.3 * i))
        figure(sc, B, 'guard', sit=1.0, slump=0.7 * clamp(lt / 1.5 + 0.3)); chair(sc, M(B, T(0, 0, -0.05)))
        rifle(sc, M(B, T(0.25, 0.2, 0.35), RZ(0.3)))
    cam(sc, (0, 1.3, 4), (1.2, 1.5, 3.2), (-1, 0.8, -2.2), (-0.5, 0.8, -2.2), lt, d, 44)
def r_tape(sc, lt, d, **k):
    party(sc, lt, sleep=1.0, guards=3, charles=False)
    figure(sc, M(T(-0.4, 0, 2.2), RY(math.pi)), 'shadow', arm=0.3)
    sc.add(torus(1, 0.35), M(T(-0.3, 1.0, 1.6), RY(lt), RX(1.2), S(0.08)), col=(0.95, 0.95, 0.95))
    cam(sc, (1.8, 1.4, 3.0), (1.2, 1.3, 2.4), (0, 0.9, 0.9), (0, 0.9, 0.9), lt, d, 42)
    T2(sc, 'MEDICAL TAPE', lt, 0.4, 0.42, 0.1)
def r_walkout(sc, lt, d, **k):
    day_env(sc, fog=(0.7, 0.62, 0.5), d=0.02); tihar(sc, lt, gate=1.0, day=True, beams=False, lamps=False)
    for i in range(7):
        z = -6 + lt * 1.4 - (i // 3) * 1.2; x = -1.6 + (i % 3) * 1.5 + 0.3 * (i // 3)
        figure(sc, M(T(x, 0, z)), 'shadow' if i else 'suit', walk=lt * 1.2 + i * 0.2, col=(0.04, 0.04, 0.05) if i else None)
    cam(sc, (0, 1.2, 9), (0, 1.3, 7), (0, 1.0, -4), (0, 1.0, -2), lt, d, 44)
    T2(sc, '1 + 6 QAIDI', lt, 0.5, 0.42, 0.1)
def r_timer20(sc, lt, d, **k):
    void(sc, (0.05, 0.02, 0.02), 0.06); sc.eye = (0, 0.5, 6); sc.tgt = (0, 0.5, 0); sc.fov = 40
    p = clamp(lt / max(d - 0.4, 0.5)); m = int(20 * p); s = int((20 * p - m) * 60) if m < 20 else 0
    counter_text(sc, f'{m:02d}:{s:02d}', lt, 0.1, 0.38, col=RED, side=REDS)
    T2(sc, 'SIRF 20 MINUTE', lt, 0.4, -0.45, 0.09)
def r_car_away(sc, lt, d, **k):
    day_env(sc, fog=(0.72, 0.64, 0.52), d=0.025); tihar(sc, lt, gate=1.0, day=True, beams=False, lamps=False)
    z = lerp(4, 70, eio(lt / d)); car(sc, M(T(-1.2, 0, z)), lights=0.0, wheel=lt * 8)
    cam(sc, (-4, 2.5, -2), (-3, 3.5, 2), (-1.2, 1, z), (-1.2, 1, z), lt, d, 42)
    T2(sc, 'DOPAHAR 2 BAJE', lt, 0.3, 0.42, 0.1)
def clock(sc, B, t):
    sc.add(cyl(40), M(B, RX(math.pi / 2), S(0.9, 0.12, 0.9)), col=(0.9, 0.88, 0.8), spec=0.5)
    sc.add(torus(1, 0.06), M(B, T(0, 0, 0.06), RX(math.pi / 2), S(0.92)), col=(0.2, 0.2, 0.2), spec=1.2)
    for k_ in range(12): sc.add(boxb(), M(B, RZ(k_ / 12 * 6.283), T(0, 0.72, 0.13), S(0.04, 0.12, 0.02)), col=(0.1, 0.1, 0.1))
    sc.add(boxb(), M(B, T(0, 0, 0.15), RZ(-t * 6.283), S(0.04, 0.68, 0.02)), col=(0.05, 0.05, 0.05))
    sc.add(boxb(), M(B, T(0, 0, 0.17), RZ(-t * 6.283 / 12), S(0.06, 0.45, 0.02)), col=(0.05, 0.05, 0.05))
def r_hours(sc, lt, d, **k):
    party(sc, lt, sleep=lerp(1.0, 0.6, clamp(lt / d)), charles=False, light=0.5)
    clock(sc, T(0, 2.4, -3.85), 2 + lt * 0.9)
    cam(sc, (0.5, 1.8, 4.0), (0.1, 2.1, 3.0), (0, 1.6, -2), (0, 2.1, -3), lt, d, 44)
    T2(sc, '3-4 GHANTE', lt, 0.4, -0.42, 0.11)
def r_empty_road(sc, lt, d, **k):
    day_env(sc, fog=(0.75, 0.66, 0.52), d=0.03); tihar(sc, lt, gate=1.0, day=True, beams=False, lamps=False)
    cam(sc, (0, 1.2, 30), (0, 1.0, 40), (0, 1.0, 80), (0, 1.0, 90), lt, d, 44)
    T2(sc, 'KOI NISHAAN NAHI', lt, 0.3, 0.42, 0.11)
def r_question(sc, lt, d, **k):
    night_env(sc); tihar(sc, lt + 50)
    orbit(sc, (0, 0, -30), 75, 45, 0.3, 0.8, lt, d, 40, ty=0)
    T2(sc, '?', lt, 0.4, 0.05, 0.4, col=RED, side=REDS)
def r_cell(sc, lt, d, txt=None, tv=False, gems=False, guest=False, **k):
    props = []
    cell(sc, lt, door=0.0, tv=tv, empty=False)
    if gems:
        for i, c in enumerate([(0.9, 0.1, 0.15), (0.1, 0.4, 1.0), (0.1, 0.9, 0.4)]): gem(sc, M(T(-1.3 + i * 0.25, 0.65, -0.2), RY(lt + i), S(0.25)), c, 0.8)
        figure(sc, M(T(0.6, 0, 2.6), RY(math.pi)), 'guard', arm=0.35)
        for i in range(3): sc.add(boxb(), M(T(0.7, 1.3 + i * 0.05, 2.0), S(0.25, 0.05, 0.12)), col=(0.3, 0.55, 0.3))
    if guest:
        figure(sc, M(T(0.4, 0, 0.6), RY(-0.6)), 'civil', col=(0.4, 0.35, 0.3), sit=0.0)
        sc.add(boxb(), M(T(0.9, 1.4, 1.0), S(0.3, 0.2, 0.3)), col=(0.08, 0.08, 0.08), spec=1)
        for a in (0, 2.1, 4.2): sc.add(cyl(6), M(T(0.9, 0, 1.0), RY(a), RZ(0.2), S(0.02, 1.4, 0.02)), col=(0.2, 0.2, 0.2))
        if (lt * 1.3) % 1 < 0.08: sc.flash = 0.25
        sc.add(cyl(12), M(T(-0.5, 0.58, -0.3), S(0.15, 0.02, 0.15)), col=(0.9, 0.9, 0.86)); sc.add(sphere(10, 7), M(T(-0.5, 0.65, -0.3), S(0.07)), col=(0.85, 0.5, 0.2))
    figure(sc, M(T(-1.2, 0.0, 0.2), RY(0.4)), 'suit', sit=1.0)
    cam(sc, (1.2, 1.8, 6.5), (0.6, 1.6, 4.8), (-0.3, 1.0, 0), (-0.3, 1.0, 0), lt, d, 46)
    if txt: T2(sc, txt, lt, 0.3, 0.42, 0.12)
def gift(sc, B, col):
    sc.add(boxb(), M(B, S(0.5, 0.35, 0.4)), col=col, spec=0.6)
    sc.add(boxb(), M(B, S(0.52, 0.37, 0.06)), col=(0.95, 0.85, 0.3), emis=0.2); sc.add(boxb(), M(B, S(0.06, 0.37, 0.42)), col=(0.95, 0.85, 0.3), emis=0.2)
def r_gifts(sc, lt, d, **k):
    desk(sc, light=1.0)
    for i, (x, z, c) in enumerate(((-0.8, 0, (0.8, 0.1, 0.15)), (0.0, -0.3, (0.1, 0.3, 0.8)), (0.7, 0.1, (0.1, 0.6, 0.3)), (-0.2, 0.4, (0.8, 0.5, 0.1)))):
        gift(sc, M(T(x, max(0, 1.5 - (lt - i * 0.3) * 3), z), RY(i)), c)
    laddoos(sc, T(1.4, 0, -0.4), 3)
    cam(sc, (0.3, 1.6, 2.6), (0.0, 1.4, 2.0), (0, 0.2, 0), (0, 0.2, 0), lt, d, 42)
    T2(sc, 'KHAANA + TOHFE', lt, 0.3, 0.42, 0.11, col=SOD)
def r_snake_text(sc, lt, d, txt='CHAAL', coil=0.6, **k):
    void(sc, (0.02, 0.04, 0.03), 0.04); sc.sun = (0.6, 0.7, 0.6)
    snake(sc, T(0, -1.0, 0), lt, coil=coil)
    orbit(sc, (0, -0.4, 0), 5.5, 1.5, -0.4, 0.3, lt, d, 42)
    T2(sc, txt, lt, 0.3, 0.4, 0.16, col=(0.5, 1.0, 0.55), side=(0.05, 0.25, 0.08))
def r_globe(sc, lt, d, a='DELHI', b='BANGKOK', hi=('India', 'Thailand'), lat=(22, 18), lon=(84, 90), dist=(15, 12), txt=None, txt2=None, col=RED, extra=(), plane=False, **k):
    globe(sc, hi); p = eio(lt / d)
    globe_cam(sc, lerp(*lat, p), lerp(*lon, p), lerp(*dist, p), lerp(*lat, p) + 2, lerp(*lon, p))
    legs = [(a, b)] + list(extra)
    for i, (x, y) in enumerate(legs):
        t0 = 0.2 + i * 1.3
        if i == 0: marker(sc, x, lt)
        head = arc(sc, x, y, clamp((lt - t0) / 1.2), col=col)
        marker(sc, y, lt, a=clamp((lt - t0 - 1.1) / 0.4))
        if plane and head is not None and lt - t0 < 1.2 and lt > t0:
            pts = arc_pts(x, y); q = int(clamp((lt - t0) / 1.2) * (len(pts) - 2)); dvec = norm(pts[q + 1] - pts[q]); up = norm(pts[q])
            R = np.eye(4); R[:3, 2] = dvec; R[:3, 1] = up; R[:3, 0] = np.cross(up, dvec)
            plane_model(sc, M(T(*head), R, S(0.12)))
    if txt: T2(sc, txt, lt, 0.2, 0.42, 0.12)
    if txt2: T2(sc, txt2, lt, 0.8, -0.42, 0.11, col=RED, side=REDS)
def r_hourglass(sc, lt, d, txt='20 SAAL', p0=0.2, p1=0.6, **k):
    void(sc, (0.04, 0.03, 0.02), 0.04); sc.sun = (0.9, 0.8, 0.6); sc.light((2, 3, 3), (6, 5, 3), 10)
    hourglass(sc, M(T(0, -1.0, 0), RY(lt * 0.2), S(1.2)), lerp(p0, p1, clamp(lt / d)), lt)
    orbit(sc, (0, 0.2, 0), 5, 0.4, 0.3, -0.3, lt, d, 42)
    T2(sc, txt, lt, 0.3, 0.42, 0.14, col=SOD)
def r_words(sc, lt, d, words=('BHAAGO', 'PAKDE JAAO', 'SAZA BADHE'), cols=None, bg=(0.04, 0.03, 0.05), jail=True, **k):
    if jail:
        night_env(sc, (0.03, 0.03, 0.05), 0.02); tihar(sc, lt + 70, beams=True, inner=False, lamps=False)
        cam(sc, (-20, 14, 60), (-8, 10, 48), (0, 6, 0), (0, 6, 0), lt, d, 40)
    else:
        void(sc, bg, 0.05); sc.eye = (0.5 * math.sin(lt * 0.4), 0.3, 6); sc.tgt = (0, 0.3, 0); sc.fov = 40
        bars_front(sc, 0, 0)
    n = len(words); step = max(0.6, (d - 0.6) / n)
    for i, w in enumerate(words):
        c = (cols or [WHITE] * n)[i]
        T2(sc, w, lt, 0.2 + i * step, 0.45 - i * 0.42, 0.12, col=c, side=REDS if c == RED else (0.4, 0.08, 0.08))
def r_alert(sc, lt, d, **k):
    globe(sc, ('India',)); globe_cam(sc, 20, 79, lerp(16, 12, eio(lt / d)), 22, 79)
    marker(sc, 'DELHI', lt)
    sc.flash = 0.15 * (0.5 + 0.5 * math.sin(lt * 8)); sc.flash_col = (0.6, 0.0, 0.0)
    T2(sc, 'ALERT', lt, 0.2, 0.4, 0.16, col=RED, side=REDS)
def r_checkpoint(sc, lt, d, **k):
    night_env(sc, (0.03, 0.03, 0.05), 0.03)
    sc.add(plane(), M(S(200, 1, 200)), col=(0.3, 0.3, 0.32), tex=T_asphalt(), texMode=1)
    for x in (-2.5, 0, 2.5):
        for k_ in range(5): sc.add(boxb(), M(T(x - 1 + k_ * 0.45, 0.8, 0), S(0.45, 0.25, 0.1)), col=(0.95, 0.95, 0.9) if k_ % 2 else (0.85, 0.1, 0.1), emis=0.1)
        for xx in (x - 1, x + 1): sc.add(boxb(), M(T(xx, 0, 0), S(0.08, 0.8, 0.5)), col=(0.3, 0.3, 0.3))
    for i, x in enumerate((-3.5, 3.6)): figure(sc, M(T(x, 0, 1.0), RY(0.3 * (1 - 2 * i))), 'police')
    fl = (lt * 2.5) % 1 < 0.5
    sc.light((-5, 1.5, -2), (9, 0.4, 0.4) if fl else (0.4, 0.6, 9), 16); sc.light((0, 4, 6), (3, 3, 2.5), 12)
    car(sc, M(T(1.0, 0, 12 - lt * 1.5), RY(math.pi)), lights=1.0)
    cam(sc, (6, 1.5, 6), (4, 1.4, 5), (0, 1.0, 0), (0, 1.0, 0), lt, d, 44)
    T2(sc, 'NAKABANDI', lt, 0.3, 0.42, 0.11)
def r_lineup(sc, lt, d, **k):
    void(sc, (0.05, 0.04, 0.03), 0.04); sc.light((0, 3, 4), (6, 5, 4), 12)
    for i in range(7): figure(sc, M(T(-3 + i, -1.0, 0)), 'guard' if i else 'officer', slump=0.2)
    cam(sc, (-5, 0.6, 5), (3, 0.5, 4.5), (-2, 0.0, 0), (2, 0.0, 0), lt, d, 44)
    T2(sc, '7 ADHIKARI', lt, 0.3, 0.42, 0.11); T2(sc, 'SUSPEND', lt, 1.0, -0.42, 0.13, col=RED, side=REDS)
def r_news(sc, lt, d, head='TOTAL COLLAPSE', header=None, big=None, **k):
    desk(sc, light=0.9); p = eout(lt / 0.7)
    newspaper(sc, M(T(0, 0.02 + (1 - p) * 1.5, 0), RY((1 - p) * 6), S(lerp(0.3, 1.0, p))), head, header=header, seed=len(head))
    cam(sc, (0.1, 2.3, 1.3), (0.0, 1.8, 0.9), (0, 0, -0.1), (0, 0, -0.1), lt, d, 42)
    if big: T2(sc, big, lt, 0.9, 0.42, 0.11, col=RED, side=REDS)
    if (lt * 0.9) % 1 < 0.05 and lt > 1: sc.flash = 0.3
def r_person(sc, lt, d, kind='police', txt=None, txt2=None, hat=False, **k):
    doorway_sil(sc, lt, kind=kind, hat=hat)
    cam(sc, (0.6, 0.6, 6.0), (0.2, 0.5, 4.2), (0, 0.5, -2), (0, 0.6, -2), lt, d, 42)
    if txt: T2(sc, txt, lt, 0.3, 0.4, 0.09)
    if txt2: T2(sc, txt2, lt, 0.7, -0.42, 0.12, col=SOD)
def r_cuffs_year(sc, lt, d, txt='1971', **k):
    desk(sc, light=0.7); cuffs(sc, M(T(0, 0.2, 0), RY(lt * 0.4), S(1.6)), close=1.0)
    cam(sc, (-0.8, 1.2, 1.8), (-0.4, 0.9, 1.4), (0, 0.2, 0), (0, 0.2, 0), lt, d, 40)
    T2(sc, txt, lt, 0.3, 0.42, 0.15, col=SOD)
def r_bike(sc, lt, d, txt=None, goa=False, **k):
    if goa:
        street(sc, lt, day=True, palms=True)
        figure(sc, M(T(1.5, 0, 1.5), RY(-0.8)), 'civil', col=(0.3, 0.3, 0.45), scale=0.8)
        figure(sc, M(T(-1.2, 0, 1.8), RY(0.9)), 'police', col=(0.85, 0.85, 0.82), arm=0.3)
    else:
        night_env(sc, (0.04, 0.03, 0.03), 0.03); sc.add(plane(), M(S(100, 1, 100)), col=(0.3, 0.28, 0.27), tex=T_asphalt(), texMode=1)
        sc.light((0, 4, 1), (9, 8, 6), 8, (0, -1, 0), 0.85); sc.add(beam(), M(T(0, 4, 0), S(1.6, 4.2, 1.6)), col=(1, 0.9, 0.7), mode=2, alpha=0.35)
    bike(sc, M(T(0, 0, 0), RY(0.8)))
    orbit(sc, (0, 0.6, 0), 3.4, 0.9, 1.2, 2.0, lt, d, 42)
    if txt: T2(sc, txt, lt, 0.3, 0.42, 0.12)
def r_phone(sc, lt, d, **k):
    desk(sc, light=0.9); phone(sc, M(T(0, 0, 0), S(1.6)), ring=lt if (lt % 1.2) < 0.6 else 0)
    cam(sc, (0.4, 1.3, 1.6), (0.2, 1.1, 1.2), (0, 0.2, 0), (0, 0.2, 0), lt, d, 40)
    T2(sc, 'INTERNATIONAL CALL', lt, 0.3, 0.42, 0.1)
def restaurant(sc, lt, figs=(), zende=None, rope=0.0, flashy=False):
    night_env(sc, (0.04, 0.035, 0.05), 0.025)
    sc.add(plane(), M(S(200, 1, 200)), col=(0.2, 0.22, 0.18), tex=T_asphalt(), texMode=1)
    sc.add(boxb(), M(T(0, 0, -1), S(14, 0.3, 10)), col=(0.45, 0.3, 0.18), tex=wood_tex(), texMode=1)
    for x in (-6.5, -2, 2, 6.5): sc.add(cyl(10), M(T(x, 0.3, 3.8), S(0.18, 3.2, 0.18)), col=(0.85, 0.82, 0.75))
    sc.add(boxb(), M(T(0, 3.5, -1), S(14.5, 0.35, 10.5)), col=(0.55, 0.2, 0.12))
    sc.add(boxb(), M(T(0, 0.3, -6), S(14, 3.2, 0.3)), col=(0.85, 0.8, 0.68), tex=T_concrete(), texMode=1)
    tt, asp = text_tex("O'COQUEIRO", 'Anton-Regular.ttf', 160)
    sc.add(quad(), M(T(0, 4.25, 3.95), S(0.9 * asp, 0.9, 1)), col=(1.0, 0.85, 0.5), tex=tt, texMode=2, mode=1, emis=1.8, cast=False)
    for k_ in range(15):
        x = -6.6 + k_ * 0.94; sc.add(sphere(8, 6), M(T(x, 3.2 - 0.15 * math.sin(k_ / 14 * math.pi), 3.7), S(0.07)), col=(1, 0.75, 0.4), mode=1, emis=4)
    sc.light((-3, 2.8, 2), (7, 4.5, 2.2), 9); sc.light((3, 2.8, 0), (7, 4.5, 2.2), 9); sc.light((0, 2.8, -3), (4, 3, 1.5), 8)
    for (x, z) in ((-3.5, 1.5), (0.5, 1.8), (3.5, -0.5), (-1.5, -2.5)):
        table(sc, T(x, 0.3, z), 1.1, 0.9, cloth=(0.85, 0.82, 0.78))
        sc.add(cyl(12), M(T(x + 0.2, 1.06, z), S(0.04, 0.25, 0.04)), col=(0.2, 0.45, 0.2), spec=1.4)
    palm(sc, (-9, 0, 6)); palm(sc, (9.5, 0, 5)); palm(sc, (12, 0, -4))
    for f in figs: f(sc)
def seated(x, z, ry=0.0, hat=True, kind='civil', col=(0.2, 0.2, 0.22), bound=0.0, slump=0.0):
    def f(sc):
        B = M(T(x, 0.3, z), RY(ry)); chair(sc, M(B, T(0, 0, -0.05))); figure(sc, B, kind, sit=1.0, hat=hat, col=col, bound=bound, slump=slump)
    return f
def r_resto(sc, lt, d, txt=None, mode='wide', zx=None, ty=0.42, **k):
    figs = [seated(0.5, 2.5, math.pi, True, col=(0.25, 0.22, 0.2)), seated(1.3, 1.8, -math.pi / 2, True, col=(0.4, 0.38, 0.34)), seated(-3.5, 0.8, 0, False, col=(0.5, 0.3, 0.2))]
    if mode == 'arrive':
        figs = figs[2:]
        for i in range(2):
            z = lerp(8, 3.0, eout(lt / max(d * 0.8, 0.5))); figs.append((lambda i_, z_: (lambda sc: figure(sc, M(T(0.4 + i_ * 0.8, 0.3, z_), RY(math.pi)), 'civil', hat=True, walk=lt * 1.2 + i_ * 0.5, col=(0.25 + 0.15 * i_, 0.22 + 0.15 * i_, 0.2 + 0.14 * i_))))(i, z))
    if zx is not None:
        p = clamp(lt / max(d * 0.85, 0.5)); x = lerp(-3.0, 0.2, p) if zx == 'walk' else 0.2
        figs.append(lambda sc: figure(sc, M(T(x, 0.3, 3.4 if zx != 'walk' else lerp(0.8, 3.3, p)), RY(math.pi * 0.85)), 'civil', col=(0.75, 0.73, 0.68), walk=lt if zx == 'walk' else 0, arm=0.0 if zx == 'walk' else 0.55))
    restaurant(sc, lt, figs)
    if mode in ('wide', 'arrive'): cam(sc, (9, 3, 16), (6, 2.4, 11), (0, 1.3, 1), (0.5, 1.3, 1.5), lt, d, 42)
    elif mode == 'close': cam(sc, (2.4, 1.6, 5.6), (1.6, 1.55, 4.8), (0.7, 1.4, 2.3), (0.7, 1.4, 2.3), lt, d, 40)
    else: cam(sc, (-2.5, 1.8, 6.5), (-1.0, 1.7, 5.5), (0.6, 1.3, 2.2), (0.6, 1.3, 2.3), lt, d, 42)
    if txt: T2(sc, txt, lt, 0.3, ty, 0.11)
def r_birthday_callback(sc, lt, d, **k):
    void(sc, (0.04, 0.02, 0.03), 0.05); sc.light((0, 2, 3), (6, 4, 4), 10)
    for i, (x, c) in enumerate(((-2.4, (0.9, 0.1, 0.15)), (-1.6, (0.95, 0.8, 0.1)), (1.7, (0.15, 0.45, 0.95)), (2.5, (0.9, 0.1, 0.15)))):
        balloon(sc, (x, -0.2 + lt * 0.25 + 0.3 * math.sin(i), -1), c, lt, i)
    sc.eye = (0, 0.4, 6); sc.tgt = (0, 0.4, 0); sc.fov = 40
    T2(sc, '6 APRIL', lt, 0.2, 0.25, 0.2, col=SOD); T2(sc, 'ASLI BIRTHDAY', lt, 0.8, -0.35, 0.1)
def r_glasses(sc, lt, d, **k):
    doorway_sil(sc, lt, hat=True)
    a = 1 - clamp((lt - 1.0) / 1.2)
    for x in (-0.13, 0.13): sc.add(torus(1, 0.1), M(T(x, 0.76, -1.38), S(0.09)), col=(0.85, 0.85, 0.9), spec=1.5, alpha=a)
    cam(sc, (0.4, 0.8, 2.2), (0.15, 0.75, 1.6), (0, 0.72, -1.6), (0, 0.72, -1.6), lt, d, 40)
def r_clapper(sc, lt, d, **k):
    restaurant(sc, lt, [seated(0.5, 2.5, math.pi, True, bound=1.0, col=(0.25, 0.22, 0.2))])
    a = 0.6 * (1 - eout(clamp((lt - 0.8) / 0.2))) if lt < 1.0 else 0.0
    B = M(T(0.9, 1.2, 5.0), RY(-0.15))
    sc.add(boxb(), M(B, S(0.9, 0.6, 0.05)), col=(0.08, 0.08, 0.08))
    for i in range(5): sc.add(boxb(), M(B, T(-0.36 + i * 0.18, 0.6, 0), RZ(0.0), S(0.09, 0.12, 0.06)), col=WHITE if i % 2 else (0.08, 0.08, 0.08))
    sc.add(boxb(), M(B, T(-0.45, 0.72, 0), RZ(a), T(0.45, 0, 0), S(0.9, 0.12, 0.06)), col=(0.08, 0.08, 0.08))
    cam(sc, (1.0, 2.0, 7.0), (0.4, 1.9, 6.2), (0, 1.4, 3), (0, 1.5, 3), lt, d, 42)
    T2(sc, 'FILM KI SHOOTING?', lt, 0.4, -0.42, 0.1, col=YEL, side=(0.4, 0.3, 0.05))
def r_snake_cage(sc, lt, d, **k):
    void(sc, (0.02, 0.04, 0.03), 0.04); sc.sun = (0.6, 0.7, 0.6)
    snake(sc, T(0, -1.0, 0), lt, coil=0.8, length=5)
    for i in range(18):
        a = i / 18 * 6.283; drop = max(0, 3 - lt * 6)
        sc.add(cyl(8), M(T(1.6 * math.cos(a), -1.0 + drop, 1.6 * math.sin(a)), S(0.04, 3.0, 0.04)), col=(0.3, 0.3, 0.32), spec=1.2)
    sc.add(torus(1, 0.03), M(T(0, 2.0 + max(0, 3 - lt * 6), 0), S(1.6)), col=(0.3, 0.3, 0.32))
    orbit(sc, (0, 0.2, 0), 6, 1.6, -0.3, 0.3, lt, d, 42)
    T2(sc, '3 HAFTE BAAD', lt, 0.4, 0.42, 0.11)
def r_big(sc, lt, d, txt='TWIST', col=RED, bg=(0.05, 0.02, 0.02), sub=None, tihar_bg=False, **k):
    if tihar_bg:
        night_env(sc); tihar(sc, lt + 60); cam(sc, (0, 4, 40), (0, 4.5, 32), (0, 6, 0), (0, 6, 0), lt, d, 40)
    else:
        void(sc, bg, 0.05); sc.eye = (1.5 * math.sin(lt * 0.5), 0.4, 6); sc.tgt = (0, 0.3, 0); sc.fov = 40
    T2(sc, txt, lt, 0.15, 0.12, 0.24, col=col, side=REDS if col == RED else (0.35, 0.25, 0.08))
    if sub: T2(sc, sub, lt, 0.7, -0.4, 0.09)
def r_release_1997(sc, lt, d, **k):
    day_env(sc); g = eio(clamp(lt / 1.4)); tihar(sc, lt, gate=g, day=True, beams=False, lamps=False)
    figure(sc, M(T(0, 0, lerp(-4, 4, clamp((lt - 0.8) / (d - 0.8)))), RY(0)), 'suit', walk=lt * 0.9)
    cam(sc, (3, 1.6, 14), (2, 1.5, 10), (0, 1.5, 0), (0, 1.4, 2), lt, d, 42)
    T2(sc, '17 FEB 1997', lt, 0.2, 0.42, 0.12); T2(sc, '52 SAAL', lt, 0.9, -0.42, 0.1, col=SOD)
def r_docs_fade(sc, lt, d, **k):
    desk(sc, light=0.8)
    for i, w in enumerate(('WARRANT', 'SABOOT', 'GAWAAH')):
        a = 1 - clamp((lt - 1.0 - i * 0.5) / 0.8)
        tx = doc_tex(w, seed=10 + i)
        if a > 0.02:
            B = M(T(-0.9 + i * 0.9, 0.01 + (1 - a) * 0.8, 0.1 * i), RY(-0.2 + 0.2 * i), RX((1 - a) * 0.6))
            sc.add(quad(), M(B, T(0, 0.006, 0), RX(-math.pi / 2), S(0.75, 1.0, 1)), col=(1, 1, 1), tex=tx, texMode=1, alpha=a)
    cam(sc, (0, 2.6, 1.6), (0, 2.2, 1.3), (0, 0, 0), (0, 0, 0), lt, d, 44)
def eiffel(sc, B):
    for lvl, (w0, w1, y0, y1) in enumerate(((3.0, 1.6, 0, 3.0), (1.6, 0.8, 3.0, 6.5), (0.8, 0.2, 6.5, 11.0))):
        for sx in (-1, 1):
            for sz in (-1, 1):
                p0 = np.array([sx * w0 / 2, y0, sz * w0 / 2]); p1 = np.array([sx * w1 / 2, y1, sz * w1 / 2])
                dv = p1 - p0; L = np.linalg.norm(dv); yax = dv / L; ref = np.array([1, 0, 0.0]) if abs(yax[0]) < 0.9 else np.array([0, 0, 1.0])
                xa = norm(np.cross(yax, ref)); za = np.cross(xa, yax); R = np.eye(4); R[:3, 0] = xa; R[:3, 1] = yax; R[:3, 2] = za
                sc.add(boxb(), M(B, T(*p0), R, S(0.18 - lvl * 0.04, L, 0.18 - lvl * 0.04)), col=(0.45, 0.35, 0.25), emis=0.3)
        sc.add(boxb(), M(B, T(0, y1 - 0.1, 0), S(w1 + 0.3, 0.2, w1 + 0.3)), col=(0.6, 0.45, 0.3), emis=0.5)
    sc.add(cyl(8), M(B, T(0, 11, 0), S(0.06, 1.5, 0.06)), col=(1, 0.8, 0.5), mode=1, emis=2)
def r_paris(sc, lt, d, **k):
    night_env(sc, (0.04, 0.04, 0.07), 0.02); sc.add(plane(), M(S(200, 1, 200)), col=(0.2, 0.2, 0.22))
    eiffel(sc, T(0, 0, -14)); sc.light((0, 6, -11), (8, 6, 3), 14)
    for i in range(4): sc.add(boxb(), M(T(-0.4 + i * 0.25, 0.0 + i * 0.12, 1.0), RY(i * 0.3), S(0.5, 0.12, 0.25)), col=(0.3, 0.55, 0.3), emis=0.1)
    figure(sc, M(T(1.0, 0, 0.6), RY(-0.5)), 'suit')
    if (lt * 2.3) % 1 < 0.06: sc.flash = 0.35
    cam(sc, (3, 1.4, 5.5), (2, 1.8, 4.5), (0, 3, -10), (0, 4, -12), lt, d, 46)
    T2(sc, 'PARIS', lt, 0.3, 0.42, 0.13); T2(sc, 'MOTE PAISE', lt, 1.0, -0.42, 0.1, col=SOD)
def casino(sc, lt, police=False):
    sc.fog = (0.04, 0.02, 0.02); sc.fogd = 0.05; sc.sky = (0.25, 0.15, 0.1); sc.gnd = (0.06, 0.03, 0.02); sc.sun = (0, 0, 0)
    sc.add(plane(), M(S(40, 1, 40)), col=(0.3, 0.05, 0.06), tex=T_concrete(), texMode=1)
    sc.add(boxb(), M(T(0, 0, 0), S(3.2, 0.8, 1.8)), col=(0.25, 0.12, 0.05)); sc.add(boxb(), M(T(0, 0.8, 0), S(3.0, 0.04, 1.6)), col=(0.05, 0.35, 0.15))
    sc.add(cyl(36), M(T(-0.8, 0.84, 0), RY(lt * 2), S(0.45, 0.08, 0.45)), col=(0.5, 0.1, 0.1), spec=1.0); sc.add(cone(36), M(T(-0.8, 0.92, 0), RY(lt * 2), S(0.25, 0.1, 0.25)), col=(0.7, 0.55, 0.2), spec=1.5)
    rng = random.Random(1)
    for i in range(10):
        c = rng.choice([(0.8, 0.1, 0.1), (0.1, 0.2, 0.8), (0.9, 0.9, 0.9), (0.1, 0.1, 0.1)]); n = rng.randint(2, 8)
        x, z = rng.uniform(0, 1.3), rng.uniform(-0.6, 0.6)
        fall = police and lt > 0.8
        sc.add(cyl(14), M(T(x, 0.82 + (0 if not fall else 0), z), S(0.07, 0.025 * n, 0.07)), col=c, spec=0.8)
    for i in range(5): sc.add(boxb(), M(T(0.2 + i * 0.15, 0.825, 0.3), RY(0.2 * i), S(0.12, 0.005, 0.17)), col=(0.95, 0.95, 0.95))
    for x in (-1.0, 1.0):
        sc.add(cone(16, open_=True), M(T(x, 2.6, 0), S(0.4, 0.3, 0.4)), col=(0.6, 0.45, 0.1), spec=1.0)
        sc.add(beam(), M(T(x, 2.6, 0), S(0.9, 2.4, 0.9)), col=(1, 0.8, 0.5), mode=2, alpha=0.3); sc.light((x, 2.4, 0), (6, 4.5, 2.5), 5)
    figure(sc, M(T(0.4, 0, -1.2)), 'suit', sit=0.0, arm=0.2)
    figure(sc, M(T(-1.8, 0, -1.6), RY(0.6)), 'civil', col=(0.3, 0.25, 0.2))
    if police:
        fl = (lt * 2.5) % 1 < 0.5
        sc.light((3, 2, 3), (9, 0.3, 0.3) if fl else (0.3, 0.5, 9), 12)
        for i, x in enumerate((2.2, 2.9)): figure(sc, M(T(x, 0, 1.4 - 0.5 * i), RY(-2.2)), 'police', walk=lt * 0.8)
def r_casino(sc, lt, d, police=False, txt=None, **k):
    casino(sc, lt, police)
    if police: cam(sc, (3.5, 2.0, 4.5), (2.4, 1.8, 3.6), (0, 0.9, -0.3), (0, 0.9, -0.5), lt, d, 44)
    else: orbit(sc, (0, 0.8, 0), 4.2, 1.6, -0.8, -0.2, lt, d, 44)
    if txt: T2(sc, txt, lt, 0.3, 0.42, 0.1)
def r_gavel(sc, lt, d, txt='UMRQAID', sub=None, **k):
    desk(sc, light=0.9); hit = 1 - abs(math.sin(min(lt, 1.2) * 2.6)) if lt < 1.2 else 1.0
    gavel(sc, M(T(0, 0, 0), S(1.3)), hit=hit)
    cam(sc, (1.2, 1.2, 2.2), (0.8, 1.0, 1.8), (0, 0.3, 0), (0, 0.3, 0), lt, d, 40)
    if lt > 0.6 and lt < 0.75: sc.flash = 0.3
    T2(sc, txt, lt, 0.6, 0.42, 0.15, col=RED, side=REDS)
    if sub: T2(sc, sub, lt, 1.0, -0.42, 0.1)
def r_ecg(sc, lt, d, **k):
    void(sc, (0.01, 0.03, 0.03), 0.05)
    sc.add(boxb(), M(T(0, -0.8, -0.5), S(4.6, 2.6, 0.4)), col=(0.08, 0.09, 0.1), spec=1.0)
    xs = np.linspace(-2, 2, 160); ph = (xs * 1.5 - lt * 3) % 3.0
    ys = np.where((ph > 1.0) & (ph < 1.1), (ph - 1.0) * 10, 0) + np.where((ph >= 1.1) & (ph < 1.25), (1.25 - ph) * 6.6 - 0.15, 0)
    pts = np.stack([xs, 0.4 + ys * 0.8, np.full_like(xs, -0.25)], 1)
    sc.add(dyn_mesh('ecg', tube_d(pts, 0.025, 6)), np.eye(4), col=(0.2, 1.0, 0.4), mode=1, emis=3)
    sc.eye = (0.4 * math.sin(lt * 0.4), 0.5, 4.2); sc.tgt = (0, 0.4, 0); sc.fov = 42
    T2(sc, 'DIL KI SURGERY', lt, 0.4, -0.45, 0.09)
def r_court(sc, lt, d, txt='21 DEC 2022', **k):
    day_env(sc, fog=(0.6, 0.6, 0.62), d=0.01)
    sc.add(plane(), M(S(200, 1, 200)), col=(0.5, 0.48, 0.45), tex=T_concrete(), texMode=1)
    for i in range(3): sc.add(boxb(), M(T(0, i * 0.3, 4 - i * 0.6), S(16 - i, 0.3, 3)), col=(0.85, 0.83, 0.78))
    for x in range(-6, 7, 2): sc.add(cyl(16), M(T(x, 0.9, 0), S(0.4, 6, 0.4)), col=(0.9, 0.88, 0.84))
    sc.add(boxb(), M(T(0, 6.9, 0), S(15, 0.8, 2.5)), col=(0.85, 0.83, 0.78));     sc.add(boxb(), M(T(0, 0.9, -1.4), S(15, 6, 0.4)), col=(0.6, 0.55, 0.5))
    cam(sc, (-6, 1.0, 18), (-3, 2.0, 14), (0, 4, 0), (0, 4, 0), lt, d, 44)
    T2(sc, txt, lt, 0.3, 0.42, 0.12); T2(sc, 'RIHAAI KA HUKM', lt, 1.0, -0.42, 0.1, col=SOD)
def r_bar95(sc, lt, d, **k):
    void(sc, (0.03, 0.03, 0.04), 0.04); sc.light((0, 3, 3), (6, 6, 6), 10)
    p = eio(clamp(lt / max(d * 0.7, 0.5))) * 0.95
    sc.add(boxb(), M(T(-2.0 + 4.0 * p / 2, -0.4, 0), S(4.0 * p, 0.5, 0.5)), col=SOD, emis=0.5, spec=0.8)
    sc.add(boxb(), M(T(0, -0.42, 0), S(4.1, 0.54, 0.54)), col=(0.6, 0.7, 0.8), mode=2, alpha=0.4, texMode=9)
    sc.eye = (0.8 * math.sin(lt * 0.3), 0.6, 6); sc.tgt = (0, 0.1, 0); sc.fov = 40
    counter_text(sc, f'{int(round(p * 100))}%', lt, 0.25, 0.3)
def r_x_nepal(sc, lt, d, **k):
    globe(sc, ('Nepal',)); globe_cam(sc, 25, 85, lerp(11, 9.5, eio(lt / d)), 28, 85)
    marker(sc, 'KATHMANDU', lt)
    p = ll2v(27.7, 85.3, GR * 1.25); a = eout(clamp((lt - 0.4) / 0.4))
    r, u, f = None, None, None
    for ang in (0.785, -0.785):
        sc.add(boxb(), M(T(*p), RZ(ang), S(0.1 * a, 1.4 * a, 0.1 * a)), col=RED, mode=1, emis=3)
    T2(sc, '10 SAAL ROK', lt, 0.6, -0.42, 0.12, col=RED, side=REDS)
def r_all_arcs(sc, lt, d, **k):
    globe(sc, ('Vietnam', 'France', 'India', 'Thailand', 'Nepal')); p = eio(lt / d)
    globe_cam(sc, lerp(25, 30, p), lerp(95, 60, p), lerp(13, 22, p), 25, lerp(95, 60, p))
    legs = [('SAIGON', 'PARIS'), ('PARIS', 'DELHI'), ('DELHI', 'BANGKOK'), ('BANGKOK', 'KATHMANDU')]
    marker(sc, 'SAIGON', lt)
    for i, (a, b) in enumerate(legs):
        t0 = 0.2 + i * (d - 1.5) / 4
        arc(sc, a, b, clamp((lt - t0) / 1.0), col=(1, 0.5, 0.2)); marker(sc, b, lt, a=clamp((lt - t0 - 0.9) / 0.3))
def r_final_tray(sc, lt, d, end=False, **k):
    void(sc, (0.03, 0.025, 0.02), 0.06); sc.light((0, 2.5, 1.5), (6, 4.5, 3), 6); sc.light((-2, 1, -2), (1, 1.5, 3), 6)
    table(sc, T(0, -1.0, 0), 1.6, 1.0, cloth=(0.6, 0.1, 0.1))
    tray(sc, M(T(0, -0.24, 0), RY(lt * 0.15), S(1.3)))
    cam(sc, (0, 0.9, 3.2), (0, 0.6, 2.4), (0, -0.2, 0), (0, -0.25, 0), lt, d, 42)
def r_end(sc, lt, d, **k):
    r_final_tray(sc, lt + 4, d)
    sc.eye = (0, 1.6, 4.2 + 0.2 * clamp(lt / d)); sc.tgt = (0, 1.25, 0)
    T2(sc, 'TIHAR KI MITHAI', lt, 0.3, 0.5, 0.17, col=SOD, side=(0.35, 0.15, 0.02))
    T2(sc, 'CHARLES SOBHRAJ KA JAILBREAK', lt, 0.9, 0.22, 0.07)
    T2(sc, 'THE END', lt, 1.7, 0.02, 0.08, col=RED, side=REDS)
