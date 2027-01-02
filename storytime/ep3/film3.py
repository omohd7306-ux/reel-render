# Hisaab Kitaab Ep2 "Raju ka UPI fraud" - storytime lavender style. frame(f) -> premult RGBA 1280x720
import os, sys, json, math
from gfx import *            # eng: t, W, H, FPS, place, card, text_img, caption_img, pop_scale, font, to_arr
from mouths import MOUTHS
from functools import lru_cache
TL = json.load(open('tl.json'))
S = {int(k): v for k, v in TL['S'].items()}; Dd = {int(k): v for k, v in TL['D'].items()}
CT = {int(k): v for k, v in TL['CT'].items()}; CARDN = {int(k): v for k, v in TL['CARDS'].items()}
AMP = {int(k): v for k, v in TL['AMP'].items()}; CAPS = TL['CAPS']; END = TL['END']; TT = TL['TT']
FACES = json.load(open('faces.json'))
fs = lambda x: int(round(x * FPS))
E = lambda i: S[i] + Dd[i]
LAV = '#E6E4EF'; LAV2 = '#B8B5CF'; LAV3 = '#7D79A3'; INK = (30, 28, 44)
GREEN = (46, 160, 90); RED = (214, 48, 56); GOLD = (226, 177, 60)

# ---------------- art ----------------
FULL = lambda n: n.startswith('cu_') or n.startswith('F_') or n == 'S_desk' or n.startswith('ins_')
@lru_cache(maxsize=None)
def IM(n):
    im = t.load(f'art/ag2_{n}.png', key=None if FULL(n) else '#00FF00')
    if n == 'F_panic':   # oranges from the reference -> floor colour
        im = im.copy()
        for (x, y) in [(227, 653), (1172, 653)]: im = t.patch(im, x * 1280 / 1376, y * 720 / 768, 26, 26, '#E3E1EC')
    if n == 'S_grin':    # shirt came out grey: make it the green check like the model
        im = im.copy(); rgb = im[..., :3]; a = im[..., 3]
        mx = rgb.max(-1); mn = rgb.min(-1); yy = np.arange(H)[:, None] * np.ones((1, W))
        m = (yy > 430) & (a > .9) & (mx - mn < .08) & (mx > .3) & (mx < .95)
        v = rgb.mean(-1)
        g = np.stack([v * .55, v * .95, v * .55], -1)
        im[..., :3] = np.where(m[..., None], g * a[..., None], rgb)
    return im
@lru_cache(maxsize=None)
def BGI(n): return t.load(f'art/ag2_bg_{n}.png')
@lru_cache(maxsize=None)
def skin(n):
    x, y, w, h, _ = MOUTHS[n]; im = IM(n)
    y0, y1 = int(max(0, y - h * 1.4 - 8)), int(min(H, y + h * 1.4 + 8)); x0, x1 = int(max(0, x - w * 1.2)), int(min(W, x + w * 1.2))
    r = im[y0:y1, x0:x1]; c = r[..., :3][(r[..., 3] > .97) & (r[..., :3].min(-1) > .55)]
    if len(c) < 20: return '#F4DCC8'
    m = np.median(c, 0); return '#%02X%02X%02X' % tuple(int(v * 255) for v in m)
def hx(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
@lru_cache(maxsize=400)
def mouthed(n, lv):
    im = IM(n)
    if lv < 0 or n not in MOUTHS: return im
    x, y, w, h, kind = MOUTHS[n]; sk = skin(n); im = im.copy()
    if kind == 'c':
        if lv == 0: return im
        im = t.patch(im, x, y, w * .58, max(12, h * .9), sk)
        ow, oh = [(w * .30, w * .10), (w * .36, w * .19), (w * .42, w * .28)][lv - 1]
        a = np.zeros((H, W), np.uint8); cv2.ellipse(a, (int(x), int(y + oh * .3)), (int(ow), int(oh)), 0, 0, 360, 255, -1, cv2.LINE_AA)
        af = a.astype(np.float32)[..., None] / 255
        im = t.over(im, np.dstack([np.zeros((H, W, 3), np.float32) + np.array((.11, .08, .1), np.float32) * af, af]))
        if lv >= 2:
            tg = np.zeros((H, W), np.uint8); cv2.ellipse(tg, (int(x), int(y + oh * .3 + oh * .55)), (int(ow * .6), int(oh * .5)), 0, 0, 360, 255, -1, cv2.LINE_AA)
            tg = np.minimum(tg, cv2.erode(a, np.ones((5, 5), np.uint8))); tf = tg.astype(np.float32)[..., None] / 255
            im = t.over(im, np.dstack([np.zeros((H, W, 3), np.float32) + np.array((.91, .45, .48), np.float32) * tf, tf]))
        return im
    # drawn open mouth: squash it vertically
    sy = [0.42, 0.62, 0.82, 1.0][lv]
    x0, y0 = int(x - w / 2 - 5), int(y - h / 2 - 5); x1, y1 = int(x + w / 2 + 5), int(y + h / 2 + 5)
    reg = im[y0:y1, x0:x1].copy(); im = t.patch(im, x, y, w / 2 + 6, h / 2 + 5, sk)
    nh = max(4, int((y1 - y0) * sy)); small = cv2.resize(reg, (x1 - x0, nh), interpolation=cv2.INTER_AREA)
    yy = y0 + int((y1 - y0 - nh) * .35); im[yy:yy + nh, x0:x1] = small
    return im
def eyes_of(n):
    e = FACES.get(n, {}).get('eyes') or []
    if len(e) == 2 and abs(e[0][1] - e[1][1]) < 22 and min(e[0][3], e[1][3]) >= 9 and abs(e[0][0] - e[1][0]) > 50: return e
    return None
def level(line, f):
    if line is None or line not in AMP: return -1
    g = f - fs(S[line])
    if g < 0 or g >= len(AMP[line]): return -1
    g -= g % 2; a = AMP[line][g]
    return 0 if a < .12 else 1 if a < .38 else 2 if a < .68 else 3
def enter(i):
    if i < 0 or i > 10: return 1, 1
    sy = float(np.interp(i, [0, 2, 4, 6, 8, 10], [1.05, .965, 1.02, .992, 1.004, 1])); return 2 - sy, sy
def CH(n, f, f0, line=None, dx=0, dy=0, s=1.0, flip=False, amp=.006, blink=True, shiver=0):
    lv = level(line, f); im = mouthed(n, lv)
    e = eyes_of(n)
    if blink and e and n not in ('cu_R_horror', 'cu_P_shock'):
        per = 70 + (hash(n) % 19); k = (f + hash(n) % 31) % per
        if k < 5:
            sk = skin(n) if n in MOUTHS else '#F4DCC8'
            im = t.blink(im, [(q[0], q[1], q[2], q[3]) for q in e], width=5, skin=sk, half=k in (0, 4))
    if flip: im = im[:, ::-1]
    sx, sy = enter(f - f0); sy *= 1 + amp * np.sin(2 * np.pi * f / 46)
    if shiver: dx += shiver * math.sin(f * 2.1); dy += shiver * .6 * math.cos(f * 2.9)
    return t.affine(im, dx, dy, 0, sx * s, sy * s, at=(640, 720))
def face_xy(n):
    if n in MOUTHS: x, y = MOUTHS[n][:2]; return x, y - 60
    return 640, 280
def bg(n, cx=640, cy=360, z=1.0): return t.camera(BGI(n), cx, cy, z)
def cam(im, cx, cy, z=1.0, rot=0): return t.camera(im, cx, cy, z, rot)
def over(b, f, op=1.0): return t.over(b, f, op)
def shake(im, f, f0, size=10):
    n = f - f0
    if 0 <= n < 10:
        k = size * np.exp(-n / 3) * np.cos(n * 1.7); return cam(im, W / 2, H / 2 - k, 1 + abs(k) / H * 2.5)
    return im
def tint(im, rgb, k):
    o = im.copy(); c = np.array(rgb, np.float32) / 255; o[..., :3] = o[..., :3] * (1 - k) + c * k * o[..., 3:]; return o
def flash(im, k, dur=3):
    if 0 <= k < dur:
        o = im.copy(); a = .8 * (1 - k / dur); o[..., :3] = o[..., :3] * (1 - a) + a; return o
    return im
def stamp(text, col=RED, size=64):
    f_ = font('anton', size); im = Image.new('RGBA', (10, 10)); d = ImageDraw.Draw(im); b = d.textbbox((0, 0), text, font=f_)
    w, h = b[2] - b[0] + 56, b[3] - b[1] + 36; img = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([4, 4, w - 4, h - 4], radius=10, outline=col + (240,), width=8); d.text((28 - b[0], 18 - b[1]), text, font=f_, fill=col + (240,))
    return to_arr(img)
STAMP = lru_cache(maxsize=32)(stamp)
def stamp_in(im, f, k0, text, x, y, rot=-6, col=RED, size=64):
    if f < k0: return im
    return place(im, STAMP(text, col, size), x, y, float(np.interp(f - k0, [0, 2, 4, 6], [1.8, .92, 1.04, 1])), rot)
def pop(im, f, k0, spr, x, y, rot=0, s=1.0):
    if f < k0: return im
    return place(im, spr, x, y, s * pop_scale(f - k0), rot)
C_ = lru_cache(maxsize=256)(lambda lines, bg=(255, 255, 255): card(lines, bg=bg))
def tcard(txt, size=52, fg=INK, bgc=(255, 255, 255), kind='anton'): return C_(((txt, kind, size, fg),), bgc)
@lru_cache(maxsize=4)
def clouds_bg():
    img = Image.new('RGBA', (W, H), (240, 239, 246, 255)); d = ImageDraw.Draw(img)
    for (cx, cy, s) in [(200, 120, 1.0), (1050, 90, 1.2), (760, 600, .9), (140, 560, .8)]:
        for (ox, oy, r) in [(0, 0, 50), (55, -20, 62), (115, 0, 48), (60, 18, 50)]:
            d.ellipse([cx + ox * s - r * s, cy + oy * s - r * s, cx + ox * s + r * s, cy + oy * s + r * s], fill=(255, 255, 255, 255), outline=(184, 181, 207, 255), width=4)
    return to_arr(img)
def qmarks(im, n, pts, col=(125, 121, 163)):
    for k, (x, y) in enumerate(pts):
        j = n - k * 4
        if j >= 0: im = place(im, text_img('?', 'anton', 70, col), x, y - 6 * math.sin(j * .25), pop_scale(j), 10 * math.sin(j * .2 + k))
    return im
def sparkles(im, n, pts):
    for k, (x, y) in enumerate(pts):
        j = (n + k * 7) % 24; s = math.sin(j / 24 * math.pi)
        if s > .05: im = place(im, text_img('+', 'anton', 46, GOLD), x, y, .4 + s, j * 7)
    return im
@lru_cache(maxsize=None)
def note(w=120):
    img = Image.new('RGBA', (w, int(w * .5)), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([3, 3, w - 3, w * .5 - 3], 6, fill=(120, 190, 120, 255), outline=(0, 0, 0, 255), width=4)
    d.ellipse([w * .38, w * .1, w * .62, w * .4], outline=(40, 110, 60, 255), width=3); d.text((w * .45, w * .12), '₹', font=font('montb', int(w * .2)), fill=(40, 110, 60, 255))
    return to_arr(img)
@lru_cache(maxsize=None)
def coin(r=26):
    img = Image.new('RGBA', (2 * r + 12, 2 * r + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.ellipse([4, 4, 2 * r + 6, 2 * r + 6], fill=GOLD + (255,), outline=(0, 0, 0, 255), width=4); d.text((r - 6, r - 12), '₹', font=font('montb', int(r * .9)), fill=(150, 105, 15, 255))
    return to_arr(img)
@lru_cache(maxsize=None)
def calc_prop():
    img = Image.new('RGBA', (110, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([4, 4, 106, 146], 12, fill=(150, 150, 165, 255), outline=(0, 0, 0, 255), width=5); d.rectangle([16, 16, 94, 46], fill=(200, 225, 190, 255), outline=(0, 0, 0, 255), width=3)
    for r in range(3):
        for c in range(3): d.rounded_rectangle([16 + c * 28, 58 + r * 28, 36 + c * 28, 78 + r * 28], 4, fill=(235, 235, 240, 255), outline=(0, 0, 0, 255), width=2)
    return to_arr(img)
@lru_cache(maxsize=None)
def chappal_prop():
    img = Image.new('RGBA', (90, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.ellipse([6, 6, 84, 184], fill=(150, 95, 60, 255), outline=(0, 0, 0, 255), width=5); d.line([(20, 60), (45, 90), (70, 60)], fill=(60, 40, 30, 255), width=8)
    return to_arr(img)

# ---------------- phone UI ----------------
SCR = (526, 111, 248, 491)    # screen rect in ins_phone
def ui_base(title='Messages', col=(77, 70, 120)):
    img = Image.new('RGBA', (SCR[2], SCR[3]), (250, 250, 253, 255)); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, SCR[2], 52], fill=col + (255,)); d.text((14, 14), title, font=font('montb', 22), fill=(255, 255, 255, 255))
    return img, d
def wrap(d, txt, fnt, width):
    out = []; line = ''
    for w_ in txt.split(' '):
        tst = (line + ' ' + w_).strip()
        if d.textlength(tst, font=fnt) > width and line: out.append(line); line = w_
        else: line = tst
    out.append(line); return out
@lru_cache(maxsize=64)
def ui(kind, p=0):
    if kind == 'scam_msg':
        img, d = ui_base('+91 9XXXX XXXXX', (90, 90, 110))
        f_ = font('montb', 17); y = 70
        d.rounded_rectangle([10, 64, SCR[2] - 14, 300], 14, fill=(232, 232, 240, 255))
        for ln in wrap(d, 'Priya grahak, aapka BIJLI connection aaj raat 9:30 baje kat jaayega. Turant update karein:', f_, SCR[2] - 44):
            d.text((20, y + 6), ln, font=f_, fill=(30, 30, 40, 255)); y += 24
        d.rounded_rectangle([20, y + 14, SCR[2] - 24, y + 66], 10, fill=(255, 255, 255, 255), outline=(200, 40, 50, 255), width=3)
        d.text((32, y + 22), 'Bijli_Update.apk', font=font('montb', 18), fill=(200, 40, 50, 255)); d.text((32, y + 44), '4.2 MB  DOWNLOAD', font=font('montb', 13), fill=(90, 90, 100, 255))
    elif kind == 'perm':
        img, d = ui_base('Bijli Update', (90, 90, 110))
        d.rectangle([0, 52, SCR[2], SCR[3]], fill=(120, 120, 140, 255)); d.rounded_rectangle([14, 150, SCR[2] - 14, 380], 14, fill=(255, 255, 255, 255))
        f_ = font('montb', 18)
        for k, ln in enumerate(wrap(d, 'Allow Bijli Update to read your SMS messages?', f_, SCR[2] - 60)): d.text((30, 172 + k * 26), ln, font=f_, fill=(30, 30, 40, 255))
        d.rounded_rectangle([30, 300, 116, 350], 10, fill=(230, 230, 236, 255)); d.text((46, 313), 'DENY', font=font('montb', 18), fill=(90, 90, 100, 255))
        d.rounded_rectangle([130, 300, SCR[2] - 30, 350], 10, fill=(46, 160, 90, 255) if p else (70, 110, 200, 255)); d.text((146, 313), 'ALLOW', font=font('montb', 18), fill=(255, 255, 255, 255))
    elif kind == 'form':
        img, d = ui_base('Bijli Update', (90, 90, 110)); f_ = font('montb', 16)
        for k, (lab, val) in enumerate([('Card number', '**** **** **** 4821'), ('Expiry / CVV', '**/**  ***'), ('UPI ID', 'raju@upi'), ('Amount', '₹10 token')]):
            d.text((18, 70 + k * 80), lab, font=f_, fill=(90, 90, 100, 255)); d.rounded_rectangle([14, 92 + k * 80, SCR[2] - 14, 130 + k * 80], 8, fill=(236, 236, 242, 255)); d.text((24, 100 + k * 80), val, font=font('montb', 18), fill=(30, 30, 40, 255))
        d.rounded_rectangle([14, 420, SCR[2] - 14, 468], 10, fill=(70, 110, 200, 255)); d.text((80, 432), 'PAY ₹10', font=font('montb', 20), fill=(255, 255, 255, 255))
    elif kind == 'debit':   # p = stage 0..3
        img, d = ui_base('Bank account', (77, 70, 120))
        bal = [20000, 19500, 19000, 0][p]
        d.text((18, 70), 'Balance', font=font('montb', 16), fill=(90, 90, 100, 255)); d.text((18, 92), f'₹{bal:,}', font=font('anton', 44), fill=(200, 40, 50, 255) if p == 3 else (30, 30, 40, 255))
        rows = [('₹500 DEBIT', 'SMS: nahi aaya'), ('₹500 DEBIT', 'SMS: nahi aaya'), ('₹19,000 DEBIT', 'SMS aaya!')][:p]
        for k, (a, b) in enumerate(rows):
            y = 170 + k * 86; d.rounded_rectangle([12, y, SCR[2] - 12, y + 74], 10, fill=(255, 236, 236, 255), outline=(200, 40, 50, 255), width=2)
            d.text((24, y + 10), a, font=font('anton', 26), fill=(200, 40, 50, 255)); d.text((24, y + 44), b, font=font('montb', 15), fill=(90, 90, 100, 255))
    elif kind == 'nosms':
        img, d = ui_base('Messages', (77, 70, 120))
        d.text((40, 220), 'Koi naya', font=font('montb', 26), fill=(150, 150, 165, 255)); d.text((40, 254), 'SMS nahi', font=font('montb', 26), fill=(150, 150, 165, 255))
        d.ellipse([84, 320, 164, 400], outline=(150, 150, 165, 255), width=6); d.line([(84, 400), (164, 320)], fill=(200, 40, 50, 255), width=8)
    elif kind == 'sms19':
        img, d = ui_base('Messages', (77, 70, 120))
        d.rounded_rectangle([10, 70, SCR[2] - 10, 250], 14, fill=(255, 230, 230, 255), outline=(200, 40, 50, 255), width=4)
        d.text((22, 84), 'ALERT', font=font('montb', 18), fill=(200, 40, 50, 255)); d.text((22, 110), '₹19,000', font=font('anton', 50), fill=(200, 40, 50, 255)); d.text((22, 176), 'DEBITED from', font=font('montb', 18), fill=(30, 30, 40, 255)); d.text((22, 202), 'A/c XX4821', font=font('montb', 18), fill=(30, 30, 40, 255))
    elif kind == 'warn':
        img, d = ui_base('UPI', (77, 70, 120)); d.rectangle([0, 52, SCR[2], SCR[3]], fill=(255, 244, 214, 255))
        d.polygon([(124, 90), (184, 196), (64, 196)], fill=(235, 170, 40, 255), outline=(0, 0, 0, 255)); d.text((116, 120), '!', font=font('anton', 60), fill=(0, 0, 0, 255))
        f_ = font('montb', 19)
        for k, ln in enumerate(wrap(d, 'SAVDHAAN: ye payment SCAM ho sakta hai', f_, SCR[2] - 40)): d.text((20, 220 + k * 28), ln, font=f_, fill=(30, 30, 40, 255))
        d.rounded_rectangle([20, 380, SCR[2] - 20, 426], 10, fill=(200, 40, 50, 255)); d.text((56, 392), 'PAYMENT ROKO', font=font('montb', 18), fill=(255, 255, 255, 255))
        d.text((92, 444), 'ignore', font=font('montb', 15), fill=(120, 120, 130, 255))
    elif kind == 'gamead':
        img, d = ui_base('Ludo Masti', (40, 140, 90)); d.rectangle([0, 52, SCR[2], SCR[3]], fill=(220, 240, 226, 255))
        for k in range(4): d.ellipse([30 + k * 48, 180, 66 + k * 48, 216], fill=[(220, 60, 60, 255), (60, 120, 220, 255), (240, 200, 40, 255), (60, 170, 90, 255)][k], outline=(0, 0, 0, 255), width=3)
        d.text((40, 250), 'GAME AD', font=font('anton', 40), fill=(40, 90, 60, 255)); d.rounded_rectangle([130, 70, SCR[2] - 12, 108], 8, fill=(30, 30, 40, 255)); d.text((142, 78), 'SKIP AD >', font=font('montb', 16), fill=(255, 255, 255, 255))
    elif kind == 'credit':
        img, d = ui_base('Messages', (77, 70, 120))
        d.rounded_rectangle([10, 70, SCR[2] - 10, 250], 14, fill=(226, 246, 230, 255), outline=(46, 160, 90, 255), width=4)
        d.text((22, 84), 'BANK', font=font('montb', 18), fill=(46, 130, 80, 255)); d.text((22, 110), '₹17,000', font=font('anton', 50), fill=(46, 140, 80, 255)); d.text((22, 176), 'CREDITED', font=font('montb', 20), fill=(30, 30, 40, 255)); d.text((22, 202), 'fraud muaavza', font=font('montb', 16), fill=(60, 60, 70, 255))
    elif kind == 'dial':
        img, d = ui_base('Phone', (77, 70, 120)); d.text((30, 90), '1930', font=font('anton', 72), fill=(30, 30, 40, 255))
        for r in range(4):
            for c in range(3): d.ellipse([28 + c * 66, 200 + r * 62, 80 + c * 66, 252 + r * 62], fill=(236, 236, 242, 255))
        d.ellipse([96, 446, 152, 486], fill=(46, 160, 90, 255))
    elif kind == 'uninstall':
        img, d = ui_base('Settings', (77, 70, 120)); d.text((20, 80), 'Bijli_Update', font=font('montb', 22), fill=(30, 30, 40, 255))
        d.rounded_rectangle([20, 130, SCR[2] - 20, 180], 10, fill=(200, 40, 50, 255)); d.text((58, 142), 'UNINSTALL', font=font('montb', 20), fill=(255, 255, 255, 255))
        for k, lab in enumerate(['SMS: OFF', 'Contacts: OFF', 'Screen: OFF']): d.text((24, 220 + k * 40), lab, font=font('montb', 18), fill=(90, 90, 100, 255))
    return to_arr(img)
def phone(f0, f, kind, p=0, zoom=(1.0, 1.08), extra=None, shake_at=None):
    n = f - f0; im = IM('ins_phone').copy()
    u = ui(kind, p); x, y, w, h = SCR; im[y:y + h, x:x + w] = u * 1.0 + im[y:y + h, x:x + w] * (1 - u[..., 3:])
    if extra: im = extra(im, n)
    z = zoom[0] + (zoom[1] - zoom[0]) * t.ease(n / 40)
    im = cam(im, 645, 360, z)
    if shake_at is not None: im = shake(im, f, shake_at, 12)
    return im

# ---------------- generic fast-cut talk ----------------
SCENE = {}   # line -> dict(bg, pose, others)
def framing(kind, f, f0, bgn, pose, line, others=(), side=0, bgcam=None):
    """kind W / M / C / L(low angle hero). side: character x offset in mid shot"""
    n = f - f0
    if kind == 'W':
        im = bg(bgn, *(bgcam or (640, 360, 1.0)))
        slots = [-300, 300] if others else [0]
        if others:
            for k, (op, odx) in enumerate(others): im = over(im, CH(op, f, -99, None, dx=odx, dy=110, s=.78))
            im = over(im, CH(pose, f, f0, line, dx=-odx if side == 0 else side, dy=110, s=.78))
        else:
            im = over(im, CH(pose, f, f0, line, dx=side, dy=90, s=.82))
        return cam(im, 640, 360, 1.0 + .03 * t.ease(n / 40))
    if kind == 'M':
        im = bg(bgn, 640 + side * .3, 360, 1.15)
        im = over(im, CH(pose, f, f0, line, dx=side))
        return cam(im, 640 + side * .5, 360, 1.02 + .04 * t.ease(n / 40))
    if kind == 'C':
        im = bg(bgn, 640 + side * .3, 330, 1.3)
        im = over(im, CH(pose, f, f0, line, dx=side))
        fx_, fy_ = face_xy(pose); fx_ += side
        return cam(im, fx_, fy_ + 30, 1.55 + .05 * t.ease(n / 40))
    if kind == 'L':   # low angle hero
        im = BGI('lowangle').copy()
        c = CH(pose, f, f0, line, dx=side, dy=40, s=1.05); c = t.affine(c, 0, 0, 0, 1.0, 1.12, at=(640, 720))
        im = over(im, c); return cam(im, 640, 390, 1.07 + .05 * t.ease(n / 30))
def cuts_for(line, pattern):
    """split [S[line]-.1, E[line]] into len(pattern) cuts"""
    a = S[line] - .1; b = E(line) + .2; n = len(pattern)
    return [(a + (b - a) * k / n, p) for k, p in enumerate(pattern)]

SH = []
def add(tsec, fn): SH.append((fs(tsec), fn))
def talk(line, bgn, pose, pattern=None, others=(), side=0, extra=None, start=None):
    d = Dd[line]
    if pattern is None:
        base = ['M', 'C', 'W', 'C', 'M'] if line % 2 else ['C', 'M', 'C', 'W', 'M']
        k = max(1, min(5, int(round(d / 1.6)))); pattern = base[:k]
    cs = cuts_for(line, pattern)
    if start is not None: cs[0] = (start, cs[0][1])
    for (ts, kind) in cs:
        def fn(f0, f, kind=kind):
            im = framing(kind, f, f0, bgn, pose, line, others, side)
            return extra(im, f, f0, kind) if extra else im
        add(ts, fn)

# ---------------- special shots ----------------
def title_card(f0, f):
    n = f - f0; im = clouds_bg().copy()
    im = place(im, coin(60), 640, 200, pop_scale(n), 8 * math.sin(n * .1))
    im = place(im, card((("HISAAB KITAAB", 'anton', 92, (255, 255, 255)),), bg=(140, 36, 51)), 640, 360, pop_scale(n - 4), -2)
    im = place(im, card((("Ep 2 · RAJU KA UPI FRAUD", 'anton', 46, (30, 30, 44)),), bg=(255, 236, 160)), 640, 500, pop_scale(n - 10), 2)
    L_ = fs(TL['TITLE_LEN'])
    if n > L_ - 6: im = cam(im, 640, 360, 1 + .5 * ((n - (L_ - 6)) / 6) ** 2)
    return im
def chapter(f0, f):
    n = f - f0; num, title = CARDN[[k for k, v in CT.items() if fs(v) == f0][0]]
    im = clouds_bg().copy()
    im = place(im, text_img('HISAAB KITAAB', 'montb', 26, (110, 106, 150)), 640, 120, min(1, pop_scale(n)))
    im = place(im, card(((str(num), 'anton', 100, GOLD),), bg=(80, 34, 51)), 640, 280, pop_scale(n - 2), -4 + 4 * t.ease(n / 20))
    x = 640 + 900 * (1 - t.ease((n - 6) / 8)) if n < 14 else 640
    if n >= 6: im = place(im, card(((title.upper(), 'anton', 62, (255, 255, 255)),), bg=(140, 36, 51)), x, 455, 1.0, -2)
    im = place(im, text_img(f'CHAPTER {num}', 'montb', 24, (110, 106, 150)), 640, 550, pop_scale(n - 10))
    L_ = fs(TL['CARD_LEN'])
    if n > L_ - 6: im = cam(im, 640, 360, 1 + .5 * ((n - (L_ - 6)) / 6) ** 2)
    return im
def caption(im, f):
    tt = f / FPS
    for k, (a, b, txt) in enumerate(CAPS):
        nxt = CAPS[k + 1][0] if k + 1 < len(CAPS) else 1e9
        if a - .04 <= tt < min(b + .25, nxt - .02): return place(im, caption_img(txt), W / 2, 656)
    return im
NOCAP = []   # frame ranges without captions
def big_number(f0, f, lines, col=INK, bgc=(255, 255, 255), rot=-2, y=330, bgfn=None):
    n = f - f0; im = (bgfn() if bgfn else clouds_bg()).copy()
    im = place(im, card(lines, bg=bgc), 640, y, pop_scale(n), rot)
    return cam(im, 640, 360, 1 + .04 * t.ease(n / 60))

# ===== COLD OPEN =====
def s0(f0, f):   # hook: scam message -> balance drains
    n = f - f0; tt = f / FPS
    st = 0 if tt < S[0] + .9 else (3 if tt > S[0] + 1.6 else 2)
    kind = 'scam_msg' if tt < S[0] + .9 else 'debit'
    im = phone(f0, f, kind, st, zoom=(1.15, 1.3))
    if kind == 'debit': im = flash(im, f - fs(S[0] + .9))
    return stamp_in(im, f, fs(S[0] + 1.6), '₹20,000 GAYAB', 400, 470, -10)
add(S[0] - .15, s0)
add(S[1] - .05, lambda f0, f: shake(cam(over(BGI('wall'), CH('cu_R_horror', f, f0, 1, shiver=4)), 640, 380, 1.08), f, f0, 14))
add(S[2] - .1, lambda f0, f: phone(f0, f, 'nosms', zoom=(1.1, 1.2)))
def s3(f0, f):
    n = f - f0; im = clouds_bg().copy()
    sec = max(0, 5 - int((f - f0) / 14) % 6)
    im = place(im, card((("SIRF", 'montb', 30, (110, 106, 150)), ("5 DIN", 'anton', 120, RED)), bg=(255, 255, 255)), 640, 300, pop_scale(n), -3)
    for k in range(5):
        p = ((n - k * 6) % 40) / 40; im = place(im, note(110), 300 + k * 170 + 60 * p, 560 - 420 * p, .9, 30 * p * (1 if k % 2 else -1), op=max(0, 1 - p)) if n > k * 6 else im
    return cam(im, 640, 360, 1 + .05 * t.ease(n / 60))
add(S[3] - .1, s3)
talk(4, 'living', 'P_point', ['C', 'M'])
def s5(f0, f):
    n = f - f0; im = bg('living', 640, 360, 1.0); im = tint(im, (120, 110, 160), .18)
    im = over(im, CH('R_sheepish', f, f0, None, dx=260, dy=0, s=1.0))
    im = place(im, card((("PICHHLE EPISODE MEIN...", 'montb', 24, (110, 106, 150)), ("'Maine toh bas", 'pfi', 40, INK), ("ek link khola tha...'", 'pfi', 40, INK)), bg=(255, 255, 255)), 380, 250, pop_scale(n - 3), -3)
    return cam(im, 640, 360, 1.0 + .05 * t.ease(n / 80))
add(S[5] - .1, s5)
add(TT, title_card)
for k in CT: add(CT[k], chapter)
# ===== CH1 =====
def s6(f0, f):
    n = f - f0; im = bg('house', 640 + n * .4, 360, 1.05)
    return pop(im, f, f0 + 8, card((("2 JAN 2027", 'anton', 60, INK), ("naye saal ka doosra din", 'montb', 24, (110, 106, 150))), bg=(255, 255, 255)), 940, 170, 3)
add(S[6] - .1, s6)
add(S[6] + Dd[6] * .62, lambda f0, f: framing('W', f, f0, 'living', 'R_read', None, others=(('P_remote', -300),), side=300))
talk(7, 'living', 'P_point', ['W', 'C'], others=(('R_read', 300),), side=-300)
talk(8, 'living', 'R_read', ['M'])
talk(9, 'living', 'M_smirk', ['C', 'M'], extra=lambda im, f, f0, k: im)
def s10(f0, f):
    n = f - f0
    def ex(im, n):
        if (n // 3) % 2 == 0 and n < 18: im = place(im, text_img('BZZZ', 'anton', 46, (125, 121, 163)), 860, 180, 1.0, 8)
        return im
    return phone(f0, f, 'scam_msg', extra=ex, zoom=(1.0, 1.05))
add(S[10] - .1, lambda f0, f: framing('C', f, f0, 'living', 'R_read', None))
add(S[10] + Dd[10] * .45, s10)
add(S[11] - .1, lambda f0, f: framing('M', f, f0, 'living', 'R_read', 11))
add(S[11] + 1.6, lambda f0, f: phone(f0, f, 'scam_msg', zoom=(1.15, 1.35)))
add(S[11] + Dd[11] * .72, lambda f0, f: framing('C', f, f0, 'living', 'R_read', 11))
talk(12, 'kitchen', 'P_daal', ['M', 'C'])
talk(13, 'living', 'M_smirk', ['C'])
def s14(f0, f):
    im = phone(f0, f, 'scam_msg', zoom=(1.1, 1.2))
    return stamp_in(im, f, fs(S[14] + 1.0), 'GALTI #1', 640, 560, -8)
add(S[14] - .1, s14)
def s15(f0, f):
    tt = f / FPS; return phone(f0, f, 'perm', 1 if tt > S[15] + Dd[15] * .8 else 0, zoom=(1.1, 1.2))
add(S[15] - .1, lambda f0, f: framing('M', f, f0, 'living', 'R_read', 15))
add(S[15] + 1.3, s15)
talk(16, 'living', 'P_point', ['W', 'C'], others=(('R_read', 300),), side=-300)
def s17(f0, f):
    n = f - f0; im = phone(f0, f, 'perm', 1, zoom=(1.0, 1.0))
    im = tint(im, (40, 36, 60), .25)
    for k in range(4):
        p = ((n - k * 7) % 28) / 28
        if n >= k * 7: im = place(im, card((("OTP", 'anton', 30, (255, 255, 255)),), bg=(200, 40, 50)), 640 + 560 * p, 340 - 120 * math.sin(p * math.pi), .9)
    return stamp_in(im, f, fs(S[17] + .2), 'GALTI #2', 360, 150, -6)
add(S[17] - .1, s17)
# call scene: split screen
def split(f0, f, lpose, rpose, lline, rline, lbg='living'):
    n = f - f0
    Lf = over(bg(lbg, 640, 360, 1.1), CH(lpose, f, f0, lline)); Lf = cam(Lf, face_xy(lpose)[0], 360, 1.25)
    Rf = IM('S_desk') if rpose == 'S_desk' else over(BGI('scam'), CH(rpose, f, f0, rline))
    if rpose == 'S_desk': Rf = mouthed('S_desk', level(rline, f))
    Rf = cam(Rf, 640, 360, 1.15)
    im = np.zeros((H, W, 4), np.float32)
    im[:, :636] = cv2.resize(Lf, (W, H))[:, 322:958]; im[:, 644:] = cv2.resize(Rf, (W, H))[:, 322:958]
    im[:, 636:644, :3] = 0; im[:, 636:644, 3] = 1
    return im
def caller(f0, f, pose, line, z=1.2):
    n = f - f0
    if pose == 'S_desk': im = mouthed('S_desk', level(line, f))
    else: im = over(BGI('scam'), CH(pose, f, f0, line))
    return cam(im, 660, 330, z + .05 * t.ease(n / 40))
add(S[18] - .1, lambda f0, f: caller(f0, f, 'S_desk', 18, 1.0))
add(S[18] + Dd[18] * .5, lambda f0, f: split(f0, f, 'R_ear', 'S_desk', None, 18))
add(S[19] - .1, lambda f0, f: framing('C', f, f0, 'living', 'R_ear', 19))
add(S[20] - .1, lambda f0, f: caller(f0, f, 'S_desk', 20, 1.35))
add(S[20] + Dd[20] * .45, lambda f0, f: phone(f0, f, 'form', zoom=(1.1, 1.25)))
add(S[21] - .1, lambda f0, f: split(f0, f, 'R_ear', 'S_grin', 21, None))
add(S[22] - .1, lambda f0, f: caller(f0, f, 'S_grin', 22, 1.1))
add(S[22] + Dd[22] * .55, lambda f0, f: split(f0, f, 'R_ear', 'S_grin', None, 22))
def s23(f0, f):
    n = f - f0; im = over(BGI('scam'), CH('S_grin', f, f0, None)); im = tint(im, (40, 30, 70), .2)
    s_ = max(0, 120 - int(n / FPS * 30)); im = place(im, card(((f'{s_//60}:{s_%60:02d}', 'anton', 70, RED),), bg=(255, 255, 255)), 1020, 160, pop_scale(n), 4)
    return cam(im, 640, 340, 1.1 + .1 * t.ease(n / 60))
add(S[23] - .1, s23)
def s24(f0, f):
    tt = f / FPS; st = 0 if tt < S[24] + .5 else 1 if tt < S[24] + 1.9 else 2
    im = phone(f0, f, 'debit', st, zoom=(1.1, 1.22))
    k = fs(S[24] + Dd[24] * .62)
    return stamp_in(im, f, k, 'SMS: CHUP', 640, 600, -5, (125, 121, 163), 54)
add(S[24] - .1, s24)
talk(25, 'living', 'R_chai', ['M', 'C'])
add(S[26] - .1, lambda f0, f: cam(over(BGI('wall'), CH('cu_M_glare', f, f0, 26)), 640, 380, 1.05 + .06 * t.ease((f - f0) / 30)))
add(S[26] + Dd[26] * .55, lambda f0, f: framing('M', f, f0, 'living', 'M_squint', 26))
def s27(f0, f):
    n = f - f0; im = bg('living', 700, 470, 1.9); im = tint(im, (60, 50, 90), .15 * t.ease(n / 30))
    img = Image.new('RGBA', (130, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([6, 6, 124, 214], 18, fill=(40, 38, 52, 255), outline=(0, 0, 0, 255), width=6); d.rounded_rectangle([18, 20, 112, 200], 10, fill=(70, 66, 96, 255))
    im = place(im, to_arr(img), 700, 470, 1.0, 70)
    if (n // 6) % 2 == 0: im = place(im, text_img('...', 'anton', 60, (125, 121, 163)), 820, 380, 1.0)
    return cam(im, 700, 500, 1.0 + .2 * t.ease(n / 50))
add(S[27] - .1, s27)
add(S[28] - .1, lambda f0, f: phone(f0, f, 'sms19', zoom=(1.3, 1.45), shake_at=f0 + 2, extra=lambda im, n: tint(im, (255, 60, 60), .12) if (n // 4) % 2 == 0 else im))
talk(29, 'living', 'R_scream', ['C', 'M'])
def meme1(f0, f):   # dramatic triple zoom
    n = f - f0; seq = [('cu_P_shock', 0), ('cu_M_glare', 17), ('cu_R_horror', 34)]
    nm, s0_ = [q for q in seq if n >= q[1]][-1]; k = n - s0_
    im = over(BGI('wall'), IM(nm)); z = [1.0, 1.35, 1.8][min(2, k // 5)]
    fx_, fy_ = MOUTHS[nm][:2]
    im = cam(im, fx_, fy_ - 80, z); im = tint(im, (120, 60, 160), .08 * (k // 5))
    return shake(im, f, f0 + s0_, 6)
add(E(29) + .25, meme1)
add(S[30] - .1, lambda f0, f: caller(f0, f, 'S_grin', 30, 1.25))
def s31(f0, f):
    im = framing('L', f, f0, None, 'M_order', 31); return shake(im, f, f0 + 2, 10)
add(S[31] - .1, s31)
# ===== CH2 =====
def ledger_sum(f0, f):
    n = f - f0; tt = f / FPS
    img = Image.new('RGBA', (W, H), (240, 239, 246, 255)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([250, 80, 1030, 640], 18, fill=(255, 255, 255, 255), outline=(125, 121, 163, 255), width=6)
    rows = [('₹500', .2), ('₹500', .9), ('₹19,000', 1.6)]
    for k, (a, tk) in enumerate(rows):
        if tt > S[32] + tk: d.text((420, 120 + k * 100), ('+ ' if k else '   ') + a, font=font('anton', 70), fill=(30, 30, 44, 255))
    if tt > S[32] + 2.6:
        d.line([(400, 430), (900, 430)], fill=(30, 30, 44, 255), width=6); d.text((420, 450), '= ₹20,000', font=font('anton', 96), fill=(200, 40, 50, 255))
    im = to_arr(img)
    if tt > S[32] + 2.6: im = shake(im, f, fs(S[32] + 2.6), 8)
    return cam(im, 640, 360, 1 + .03 * t.ease(n / 80))
add(S[32] - .1, ledger_sum)
talk(33, 'living', 'P_armsup', ['C', 'M'])
def ex34(im, f, f0, k):
    if k == 'M' and f - f0 > 10:
        im = place(im, card((("₹51", 'anton', 40, INK),), bg=(255, 246, 214)), 330, 330, pop_scale(f - f0 - 10), -8)
        im = place(im, coin(24), 420 + 60 * t.ease((f - f0 - 20) / 12), 400, 1.0)
    return im
talk(34, 'living', 'M_smirk', ['C', 'M', 'W'], extra=ex34)
talk(35, 'living', 'R_sheepish', ['M'])
def rule_sms(f0, f):
    n = f - f0; tt = f / FPS; im = clouds_bg().copy()
    im = place(im, card((("RBI KA NAYA NIYAM · 1 JAN 2027", 'montb', 26, (110, 106, 150)), ("₹500 TAK KE TRANSACTION", 'anton', 52, INK), ("SMS ZAROORI NAHI", 'anton', 76, RED)), bg=(255, 255, 255)), 640, 310, pop_scale(n), -2)
    im = place(im, text_img('Source: The Hindu, Mint (1 Jan 2027)', 'montb', 18, (110, 106, 150)), 1080, 600, 1.0)
    return cam(im, 640, 360, 1 + .04 * t.ease(n / 80))
add(S[36] - .1, rule_sms)
def banks(f0, f):
    n = f - f0; tt = f / FPS; im = clouds_bg().copy()
    im = place(im, card((("HDFC BANK", 'anton', 46, INK), ("1 Jan se", 'montb', 28, (110, 106, 150))), bg=(255, 255, 255)), 380, 230, pop_scale(n), -3)
    im = pop(im, f, f0 + fs(1.4), card((("ICICI BANK", 'anton', 46, INK), ("7 Jan se", 'montb', 28, (110, 106, 150))), bg=(255, 255, 255)), 900, 230, 3)
    im = pop(im, f, f0 + fs(Dd[37] * .45), card((("EMAIL ALERT: JAARI", 'anton', 54, (255, 255, 255)),), bg=GREEN), 640, 440, -1)
    im = pop(im, f, f0 + fs(Dd[37] * .75), card((("bas email bank mein registered ho", 'montb', 28, INK),), bg=(255, 246, 214)), 640, 560, 1)
    im = place(im, text_img('₹500 tak ke SMS alert band · Source: Mint', 'montb', 18, (110, 106, 150)), 1020, 80, 1.0)
    return cam(im, 640, 360, 1 + .03 * t.ease(n / 80))
add(S[37] - .1, banks)
talk(38, 'living', 'R_sheepish', ['M'])
talk(39, 'living', 'M_smirk', ['M', 'C'])
talk(40, 'living', 'P_remote', ['W', 'C'], side=-200)
def s41(f0, f):   # 'Kal nahi. Aaj. Abhi.' staccato
    n = f - f0; tt = f / FPS; k = int((tt - S[41]) / (Dd[41] / 4))
    im = framing('L', f, f0, None, 'R_teach', 41); z = [1.0, 1.0, 1.2, 1.45, 1.7][max(0, min(4, k))]
    return cam(im, 640, 300, z)
add(S[41] - .1, s41)
def s42(f0, f):
    n = f - f0; im = clouds_bg().copy(); im = tint(im, (60, 50, 100), .35)
    im = place(im, card((("RAAZ", 'anton', 110, (255, 255, 255)),), bg=(80, 34, 51)), 640, 300, pop_scale(n - 4), -3)
    im = qmarks(im, n - 10, [(330, 200), (950, 220), (400, 520), (900, 500)], col=(255, 255, 255))
    im = pop(im, f, fs(S[42] + Dd[42] * .6), card((("1 JANUARY 2027 SE LAAGU", 'anton', 40, INK),), bg=(255, 236, 160)), 640, 470, 2)
    return cam(im, 640, 360, 1 + .06 * t.ease(n / 80))
add(S[42] - .1, s42)
talk(43, 'living', 'R_teach', ['M', 'C'])
talk(44, 'living', 'P_pray', ['C'], extra=lambda im, f, f0, k: sparkles(im, f - f0, [(420, 160), (860, 150), (800, 330)]))
# ===== CH3 =====
def stats(f0, f):
    n = f - f0; tt = f / FPS; im = clouds_bg().copy()
    p = t.ease((tt - S[45] - .3) / 2.6); v = int(1945000 * p)
    im = place(im, card((("UPI FRAUD · APR–NOV 2026", 'montb', 26, (110, 106, 150)), (f"{v//100000}.{(v%100000)//1000:02d} LAKH CASES" if p < 1 else "19.45 LAKH CASES", 'anton', 70, INK)), bg=(255, 255, 255)), 640, 230, pop_scale(n), -2)
    k = fs(S[45] + Dd[45] * .72)
    im = pop(im, f, k, card((("NUKSAAN", 'montb', 24, (255, 255, 255)), ("₹1,701 CRORE", 'anton', 80, (255, 255, 255))), bg=RED), 640, 470, 2)
    im = place(im, text_img('Source: Vitt Mantralaya, Lok Sabha (Indian Express, 21 Dec 2026)', 'montb', 17, (110, 106, 150)), 900, 40, 1.0)
    for j in range(8):
        y = (n * 6 + j * 90) % 760 - 40; im = place(im, note(70), 90 + (j % 2) * 1100, y, .8, (j * 40) % 360, op=.5)
    return cam(im, 640, 360, 1 + .03 * t.ease(n / 100))
add(S[45] - .1, stats)
talk(46, 'living', 'M_smirk', ['C', 'M'])
def s47(f0, f):
    n = f - f0; im = over(BGI('wall'), CH('cu_R_deadpan', f, f0, 47))
    return cam(im, 640, 380, 1.0 + .08 * t.ease(n / 30))
add(S[47] - .1, s47)
def s48(f0, f):
    n = f - f0; im = clouds_bg().copy()
    im = place(im, card((("NAYA NIYAM", 'anton', 70, INK), ("5 saal ke bachche ki tarah", 'pfi', 40, (125, 121, 163))), bg=(255, 255, 255)), 640, 300, pop_scale(n - 2), -2)
    im = place(im, text_img('Data: Vitt Mantralaya, Lok Sabha', 'montb', 20, (110, 106, 150)), 640, 520, pop_scale(n))
    return cam(im, 640, 360, 1 + .04 * t.ease(n / 60))
add(S[48] - .1, s48)
def rule85(f0, f):
    n = f - f0; tt = f / FPS; im = clouds_bg().copy()
    im = place(im, card((("NUKSAAN KA", 'montb', 28, (110, 106, 150)), ("85%", 'anton', 110, GREEN)), bg=(255, 255, 255)), 360, 280, pop_scale(n - fs(Dd[49] * .45)), -3) if tt > S[49] + Dd[49] * .45 else im
    im = pop(im, f, fs(S[49] + Dd[49] * .58), text_img('YA', 'anton', 70, (125, 121, 163)), 640, 290)
    im = pop(im, f, fs(S[49] + Dd[49] * .62), card((("MAX", 'montb', 28, (110, 106, 150)), ("₹25,000", 'anton', 96, GREEN)), bg=(255, 255, 255)), 930, 280, 3)
    im = pop(im, f, fs(S[49] + Dd[49] * .8), card((("JO BHI KAM HO", 'anton', 60, (255, 255, 255)),), bg=(80, 34, 51)), 640, 500, -1)
    if tt < S[49] + Dd[49] * .45:
        im = over(im, CH('R_teach', f, f0, 49, dx=0, dy=60, s=.9))
    return cam(im, 640, 360, 1 + .03 * t.ease(n / 80))
add(S[49] - .1, rule85)
talk(50, 'living', 'P_point', ['C', 'M'])
def bars(f0, f, loss, got, cap=False, out=False, line=51):
    n = f - f0; tt = f / FPS
    img = Image.new('RGBA', (W, H), (240, 239, 246, 255)); d = ImageDraw.Draw(img); B = 540; sc = 6.6 / 1000
    def ct(x, y, s_, fnt, col):
        b = d.textbbox((0, 0), s_, font=fnt); d.text((x - (b[2] - b[0]) / 2 - b[0], y - b[1]), s_, font=fnt, fill=col)
    d.line([(160, B), (1120, B)], fill=(125, 121, 163, 255), width=6)
    hl = loss * sc * t.ease((tt - S[line]) / .7); d.rectangle([260, B - hl, 460, B], fill=(214, 48, 56, 255), outline=(0, 0, 0, 255), width=6)
    ct(360, B + 14, 'NUKSAAN', font('montb', 24), (40, 40, 60, 255)); ct(360, B - hl - 60, f'₹{loss:,}', font('anton', 44), (200, 40, 50, 255))
    if cap:
        y25 = B - 25000 * sc
        for x in range(560, 1040, 34): d.line([(x, y25), (x + 20, y25)], fill=(200, 40, 50, 255), width=6)
        d.text((880, y25 - 44), 'LIMIT ₹25,000', font=font('montb', 24), fill=(200, 40, 50, 255))
    if out:
        y50 = B - 50000 * sc
        for x in range(200, 1040, 34): d.line([(x, y50), (x + 20, y50)], fill=(125, 121, 163, 255), width=6)
        d.text((760, y50 - 40), 'SCHEME LIMIT ₹50,000', font=font('montb', 24), fill=(110, 106, 150, 255))
    p2 = t.ease((tt - S[line] - Dd[line] * .45) / .8)
    if got and p2 > 0:
        raw = int(loss * .85); hg = (got if not cap else raw) * sc * p2
        if cap and tt > S[line] + Dd[line] * .7: hg = got * sc
        d.rectangle([720, B - hg, 920, B], fill=(46, 160, 90, 255), outline=(0, 0, 0, 255), width=6)
        ct(820, B + 14, 'WAPAS (85%)', font('montb', 24), (40, 40, 60, 255))
        lab = f'₹{got:,}' if (not cap or tt > S[line] + Dd[line] * .7) else f'₹{raw:,}'
        ct(820, B - hg - 60, lab, font('anton', 44), (40, 130, 80, 255))
    d.rounded_rectangle([1050, 24, 1250, 66], 10, fill=(110, 106, 150, 255)); ct(1150, 30, 'EXAMPLE', font('montb', 24), (255, 255, 255, 255))
    im = to_arr(img)
    if out and tt > S[line] + .8: im = stamp_in(im, f, fs(S[line] + .8), 'SCHEME LAAGU NAHI', 800, 300, -6)
    return cam(im, 640, 360, 1 + .03 * t.ease(n / 80))
add(S[51] - .1, lambda f0, f: bars(f0, f, 20000, 17000, line=51))
add(S[52] - .1, lambda f0, f: bars(f0, f, 40000, 25000, cap=True, line=52))
talk(53, 'living', 'P_point', ['C'])
add(S[54] - .1, lambda f0, f: bars(f0, f, 60000, 0, out=True, line=54))
def s55(f0, f):    # Papa confused -> meme 2: floating maths + calculator falls on head, deadpan
    n = f - f0; tt = f / FPS; im = bg('living', 640, 360, 1.15); im = over(im, CH('P_confused', f, f0, 55 if tt < E(55) else None, shiver=1.5))
    items = ['85%', '₹25,000', '₹50,000', '× 0.85', '= ?', '÷', '17,000', '34,000', '√', 'π?']
    for k, s_ in enumerate(items):
        j = n - k * 3
        if j > 0:
            a = k * .63 + n * .05; x = 640 + 380 * math.cos(a) + 30 * math.sin(n * .1 + k); y = 300 + 200 * math.sin(a * 1.3)
            im = place(im, text_img(s_, 'anton', 50, (125, 121, 163) if k % 2 else (80, 34, 51)), x, y, pop_scale(j), 15 * math.sin(n * .08 + k))
    kf = fs(E(55) + .3)
    if f >= kf:
        p = min(1, (f - kf) / 8); y = -100 + 300 * p * p
        im = place(im, calc_prop(), 690, y, 1.0, 20 * (1 - p))
        if p >= 1:
            im = shake(im, f, kf + 8, 10)
            k2 = f - kf - 8
            for j in range(3):
                a = k2 * .3 + j * 2.09; im = place(im, text_img('*', 'anton', 50, GOLD), 690 + 90 * math.cos(a), 150 + 20 * math.sin(a), 1.0)
    z = 1.0 if f < kf else 1.25
    return cam(im, 670, 320, z + .03 * t.ease(n / 40))
add(S[55] - .1, s55)
CHK = [("1", "Fraud 1 Jan 2027 ya baad"), ("2", "5 din: Bank + 1930 / cybercrime.gov.in"), ("3", "Zindagi mein sirf 1 baar")]
def checklist(f0, f, upto, hl=None):
    n = f - f0
    img = Image.new('RGBA', (W, H), (240, 239, 246, 255)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([130, 60, 1150, 660], 20, fill=(255, 255, 255, 255), outline=(125, 121, 163, 255), width=6)
    d.text((170, 80), 'SHARTEIN', font=font('anton', 64), fill=(80, 34, 51, 255))
    im = to_arr(img)
    for j in range(upto):
        y = 240 + j * 130; k = n if j == upto - 1 else 99
        im = place(im, text_img(CHK[j][0], 'anton', 64, RED), 210, y, pop_scale(k))
        ti = text_img(CHK[j][1], 'montb', 40, INK).copy(); w_ = ti.shape[1]; ti[:, int(w_ * min(1, k / 12)):] = 0
        im = place(im, ti, 270 + w_ / 2, y, 1.0)
    return cam(im, 640, 360, 1 + .02 * t.ease(n / 100))
add(S[56] - .1, lambda f0, f: checklist(f0, f, 0))
add(S[57] - .1, lambda f0, f: checklist(f0, f, 1))
add(S[58] - .1, lambda f0, f: checklist(f0, f, 2))
add(S[59] - .1, lambda f0, f: checklist(f0, f, 3))
talk(60, 'living', 'M_smirk', ['C', 'W'], others=(('P_remote', 300),), side=-300)
talk(61, 'living', 'P_point', ['C'])
add(E(61) + .15, lambda f0, f: cam(over(BGI('wall'), CH('cu_M_glare', f, f0, None)), 640, 400, 1.15 + .1 * t.ease((f - f0) / 20)))
talk(62, 'living', 'R_three', ['M', 'C', 'M'])
def s63(f0, f):
    im = phone(f0, f, 'warn', zoom=(1.1, 1.2)); return stamp_in(im, f, fs(S[63] + Dd[63] * .72), 'MUAAVZA NAHI', 640, 560, -6)
add(S[63] - .1, s63)
add(S[64] - .1, lambda f0, f: framing('L', f, f0, None, 'M_order', 64))
def s65(f0, f):
    n = f - f0; tt = f / FPS
    if tt < E(65) + .1: return framing('M', f, f0, 'living', 'R_sheepish', 65)
    im = over(BGI('wall'), CH('cu_M_glare', f, -99, None, blink=False)); im = tint(im, (40, 30, 60), .15)
    return cam(im, 640, 390, 1.35)
add(S[65] - .1, s65)
def s66(f0, f):
    tt = f / FPS
    if tt < S[66] + Dd[66] * .5: return phone(f0, f, 'gamead', zoom=(1.1, 1.2))
    return framing('M', f, f0, 'living', 'R_realize', 66)
add(S[66] - .1, s66)
talk(67, 'living', 'P_pray', ['M', 'C'])
def ex68(im, f, f0, k):
    return pop(im, f, fs(S[68] + Dd[68] * .35), card((("EMAIL + MOBILE", 'anton', 46, INK), ("bank mein update", 'montb', 26, (110, 106, 150))), bg=(255, 255, 255)), 1000, 200, 4) if k != 'C' else im
talk(68, 'kitchen', 'M_advise', ['M', 'C', 'M'], extra=ex68)
# ===== CH4 =====
def s69(f0, f):
    n = f - f0; im = bg('dining', 640, 360, 1.0)
    im = over(im, CH('M_squint', f, -99, None, dx=-380, dy=150, s=.72)); im = over(im, CH('P_call', f, -99, None, dx=380, dy=150, s=.72))
    im = over(im, CH('R_three', f, f0, None, dx=0, dy=140, s=.74))
    im = place(im, card((("5 DIN", 'anton', 80, RED),), bg=(255, 255, 255)), 1080, 120, pop_scale(n - 4), 5)
    im = place(im, card((("⏱" if False else "GHADI SHURU", 'anton', 40, INK),), bg=(255, 236, 160)), 220, 110, pop_scale(n - 10), -4)
    return cam(im, 640, 360, 1.0 + .04 * t.ease(n / 60))
add(S[69] - .1, s69)
def step(n_, txt):
    return card(((f"STEP {n_}", 'montb', 28, (110, 106, 150)), (txt, 'anton', 52, INK)), bg=(255, 255, 255))
STEP = lru_cache(maxsize=8)(step)
talk(70, 'dining', 'R_three', ['M', 'C'], extra=lambda im, f, f0, k: place(im, STEP(1, 'CARD + UPI BLOCK'), 330, 170, pop_scale(f - f0 - 4), -3) if k == 'M' else im)
add(S[71] - .1, lambda f0, f: phone(f0, f, 'dial', zoom=(1.1, 1.22), extra=lambda im, n: place(im, STEP(2, 'CALL 1930'), 980, 180, pop_scale(n - 3), 3)))
talk(72, 'dining', 'P_call', ['M', 'C', 'W'])
def laptop(f0, f):
    n = f - f0; tt = f / FPS; im = bg('dining', 560, 470, 1.9)
    img = Image.new('RGBA', (420, 250), (250, 250, 253, 255)); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 420, 40], fill=(77, 70, 120, 255)); d.text((12, 8), 'cybercrime.gov.in', font=font('montb', 20), fill=(255, 255, 255, 255))
    rows = ['Complaint: UPI fraud', 'Amount: ₹20,000', 'Txn IDs: 3', 'Screenshots: ✓' if False else 'Screenshots: 4']
    k = int((tt - S[73]) / .9)
    for j, r in enumerate(rows[:max(0, k)]): d.text((16, 56 + j * 44), r, font=font('montb', 22), fill=(30, 30, 40, 255))
    im = place(im, to_arr(img), 640, 330, 1.0, 0)
    im = place(im, STEP(3, 'ONLINE COMPLAINT'), 330, 110, pop_scale(n - 3), -3)
    return cam(im, 640, 360, 1.0 + .05 * t.ease(n / 60))
add(S[73] - .1, laptop)
talk(74, 'dining', 'M_squint', ['C'])
add(S[75] - .1, lambda f0, f: phone(f0, f, 'uninstall', zoom=(1.1, 1.2)))
talk(76, 'dining', 'P_receipt', ['M', 'C'])
def cal45(f0, f):
    n = f - f0; im = clouds_bg().copy()
    for k in range(6):
        p = ((n - k * 5) % 30) / 30
        if n >= k * 5: im = place(im, card(((f"DIN {1 + (n // 5 + k) * 7 % 45}", 'anton', 44, INK),), bg=(255, 255, 255)), 640 + 500 * p, 330 - 200 * p, 1.0 - .4 * p, 40 * p, op=1 - p)
    im = place(im, card((("BANK KI JAANCH", 'montb', 28, (110, 106, 150)), ("~45 DIN TAK", 'anton', 80, INK)), bg=(255, 236, 160)), 640, 330, pop_scale(n - 6), -3)
    return cam(im, 640, 360, 1 + .03 * t.ease(n / 60))
add(S[77] - .1, cal45)
def baad(f0, f):
    n = f - f0; im = clouds_bg().copy()
    return place(im, card((("KUCH HAFTE BAAD...", 'anton', 70, (255, 255, 255)),), bg=(110, 106, 150)), 640, 340, pop_scale(n - 2), -3)
add(S[78] - .35, baad)
add(S[79] - .1, lambda f0, f: framing('L', f, f0, None, 'R_joy', 79))
add(S[79] + Dd[79] * .5, lambda f0, f: phone(f0, f, 'credit', zoom=(1.15, 1.3), extra=lambda im, n: sparkles(im, n, [(420, 200), (860, 180), (880, 520), (400, 520)])))
def s80(f0, f):
    n = f - f0; im = BGI('living').copy(); im = cam(im, 640, 360, 1.0)
    im = over(im, CH('F_happy', f, f0, None)) if False else IM('F_happy')
    return sparkles(cam(im, 700, 330, 1.05 + .04 * t.ease(n / 40)), n, [(360, 150), (930, 140)])
add(S[80] - .1, lambda f0, f: framing('M', f, f0, 'living', 'M_clap', 80))
add(S[80] + Dd[80] * .55, s80)
talk(81, 'living', 'P_calc', ['M', 'C'])
def meme3(f0, f):   # tiny violin
    n = f - f0; im = bg('living', 640, 360, 1.3); im = over(im, CH('P_calc', f, f0, None))
    im = t.camera(im, 670, 300, 1.55)
    im = tint(im, (70, 90, 150), .15)
    vx = 880 + 8 * math.sin(n * .5)
    img = Image.new('RGBA', (120, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.ellipse([20, 90, 100, 190], fill=(170, 100, 50, 255), outline=(0, 0, 0, 255), width=4); d.ellipse([30, 40, 90, 110], fill=(170, 100, 50, 255), outline=(0, 0, 0, 255), width=4); d.rectangle([54, 0, 66, 60], fill=(60, 40, 30, 255))
    im = place(im, to_arr(img), vx, 420, .8, -20)
    im = t.stroke(im, [(780, 330 + 30 * math.sin(n * .6)), (980, 460 - 30 * math.sin(n * .6))], 5, '#3C2A1E')
    for k in range(3):
        p = ((n + k * 8) % 24) / 24; im = place(im, text_img('♪' if False else '~', 'anton', 50, (110, 106, 150)), 900 + 80 * p, 330 - 160 * p, 1.0, op=1 - p)
    im = place(im, card((("₹3,000 KA GHAM", 'anton', 40, (255, 255, 255)),), bg=(110, 106, 150)), 380, 120, pop_scale(n - 4), -3)
    return im
add(E(81) + .2, meme3)
add(E(81) + 1.4, lambda f0, f: cam(over(BGI('wall'), CH('cu_R_deadpan', f, f0, None)), 640, 390, 1.05))
talk(82, 'living', 'R_teach', ['M', 'C'])
talk(83, 'living', 'M_chappal', ['M', 'C', 'L'] if False else ['M', 'C'])
# ===== RECAP =====
ROWS = [("1", "Anjaan link / APK: kabhi nahi", "PIN sirf BHEJNE ke liye"), ("2", "Fraud? Bank + 1930 / cybercrime.gov.in", "5 din ke andar"), ("3", "Bank mein email register karo", "Scam warning kabhi ignore nahi")]
def ledger(f0, f):
    n = f - f0
    img = Image.new('RGBA', (W, H), (176, 40, 48, 255)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([90, 40, 1190, 680], 18, fill=(250, 240, 214, 255), outline=(0, 0, 0, 255), width=6)
    for y in range(170, 660, 56): d.line([(130, y), (1150, y)], fill=(220, 150, 150, 255), width=2)
    d.line([(210, 70), (210, 660)], fill=(200, 60, 60, 255), width=3); d.text((290, 64), "AAJ KA HISAAB KITAAB", font=font('anton', 60), fill=(140, 36, 51, 255))
    im = to_arr(img)
    for j, (a, b, c) in enumerate(ROWS):
        k0 = fs(S[85 + j] + .2)
        if f >= k0:
            k = f - k0; y = 215 + j * 150
            im = place(im, text_img(a, 'anton', 56, (200, 30, 40)), 165, y + 10, pop_scale(k))
            for r, (s_, fn_, sz) in enumerate([(b, 'montb', 34), (c, 'pfi', 32)]):
                ti = text_img(s_, fn_, sz, INK if r == 0 else (140, 36, 51)).copy(); w_ = ti.shape[1]; ti[:, int(w_ * min(1, (k - r * 8) / 14)) if k - r * 8 > 0 else 0:] = 0
                im = place(im, ti, 240 + w_ / 2, y + r * 50, 1.0)
    return cam(im, 640, 360, 1 + .02 * t.ease(n / 120))
add(S[84] - .15, ledger)
def cta(f0, f):
    n = f - f0; im = framing('M', f, f0, 'living', 'R_teach', 88, side=200)
    return pop(im, f, fs(S[88] + Dd[88] * .55), card((("COMMENT KARO:", 'montb', 26, (110, 106, 150)), ("1930", 'anton', 90, RED)), bg=(255, 255, 255)), 380, 280, -3)
add(S[88] - .1, cta)
def sub(f0, f):
    n = f - f0; im = framing('M', f, f0, 'living', 'M_chappal', 89, side=-180)
    im = pop(im, f, fs(S[89] + .3), card((("SUBSCRIBE", 'anton', 58, (255, 255, 255)),), bg=RED), 930, 470, 4)
    k = fs(S[89] + Dd[89] * .55)
    if f >= k:
        p = t.ease((f - k) / 10); x = 1400 - 420 * p
        img = Image.new('RGBA', (170, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(img); d.rectangle([4, 20, 166, 126], fill=(205, 165, 115, 255), outline=(0, 0, 0, 255), width=5); d.line([(4, 50), (166, 50)], fill=(0, 0, 0, 255), width=4)
        d.text((18, 66), 'CHAPPAL', font=font('montb', 20), fill=(80, 50, 30, 255)); d.text((18, 92), 'EXPRESS', font=font('montb', 16), fill=(80, 50, 30, 255))
        im = place(im, to_arr(img), x, 230 - 40 * math.sin(p * math.pi), 1.0, 10 * (1 - p))
    return im
add(S[89] - .1, sub)
def teaser(f0, f):
    n = f - f0; im = t.flat('#1B1B2A').copy()
    c = card((("AGLA EPISODE", 'montb', 30, (255, 255, 255)), ("PAPA KA", 'anton', 80, (255, 255, 255)), ("DIGITAL ARREST", 'anton', 96, (240, 60, 70))), bg=(30, 30, 46))
    off = 8 if (n // 3) % 5 == 0 else 0
    if off:
        r = place(im, c, 640 - off, 340, pop_scale(n)); b = place(im, c, 640 + off, 340, pop_scale(n)); im = r.copy(); im[..., 2] = b[..., 2]
    else: im = place(im, c, 640, 340, pop_scale(n))
    return im
add(S[90] - .3, teaser)
def vcall(f0, f):
    n = f - f0; im = bg('living', 640, 360, 1.2); im = over(im, CH('P_vcall', f, f0, 91, shiver=2))
    if (n // 4) % 2 == 0: im = tint(im, (255, 40, 40), .10)
    im = pop(im, f, fs(E(91) - .2), card((("TO BE CONTINUED...", 'anton', 46, (255, 255, 255)),), bg=(20, 20, 28)), 380, 600, -2)
    return cam(im, 640, 330, 1.2 + .1 * t.ease(n / 40))
add(S[91] - .1, vcall)
def endcard(f0, f):
    n = f - f0; im = IM('F_happy'); im = cam(im, 640, 380, 1.0)
    im = place(im, card((("HISAAB KITAAB", 'anton', 60, (255, 255, 255)),), bg=(140, 36, 51)), 640, 52, .72 * pop_scale(n - 4), -2)
    im = pop(im, f, fs(S[92] + .1), card((("Sirf jaankari ke liye, financial advice nahi", 'montb', 28, INK),), bg=(255, 255, 255)), 640, 640, 0)
    return im
add(S[92] - .3, endcard)
SH.sort(key=lambda x: x[0])
# guarantee a cut never lasts more than ~2.6 s? (checked in review, not enforced)
FEND = fs(END)
NOCAP_FR = [(fs(S[92] - .3), fs(END) + 99), (fs(TT), fs(TT + TL['TITLE_LEN']))] + [(fs(v), fs(v + TL['CARD_LEN'])) for v in CT.values()]
def frame(f):
    cands = [c for c in SH if c[0] <= f]
    st, fn = cands[-1] if cands else SH[0]
    im = fn(st, f)
    if any(a <= f < b for a, b in NOCAP_FR): return im
    return caption(im, f)
