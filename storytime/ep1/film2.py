# Episode 1 after the opening (t >= 60 s). Reads full/tl.json (line starts, captions, lips).
from film import *
import film as F1
import json, math
TL = json.load(open('full/tl.json'))
S = {int(k): v for k, v in TL['S'].items()}; Dd = {int(k): v for k, v in TL['D'].items()}
CT = {int(k): v for k, v in TL['CT'].items()}; LIPS2 = {int(k): v for k, v in TL['LIPS'].items()}
CAPS2 = TL['CAPS']; END = TL['END']; CARDN = {int(k): v for k, v in TL['CARDS'].items()}
fs = lambda x: int(round(x * FPS))
E = lambda i: S[i] + Dd[i]           # end of line i (s)

# ---------- new mouths / eyes ----------
MOUTH.update({
 'R_explain': ((762,283,34,14,0),(762,285,.32)), 'R_point': ((755,288,26,12,0),(755,289,.30)),
 'R_five': ((766,283,32,13,0),(766,285,.31)), 'R_laptop': ((772,287,34,14,-4),(772,288,.31)),
 'M_puzzled': ((549,283,30,15,0),(549,285,.35)), 'M_hips': ((549,286,32,16,0),(549,288,.35)),
 'M_chai': ((412,300,32,16,0),(412,302,.35)), 'M_sad': ((648,320,30,16,0),(648,322,.34)),
 'P_think': ((559,265,34,16,0),(559,267,.34)), 'P_namaste': ((585,270,32,15,0),(585,272,.34)),
 'P_smug': ((560,266,36,15,0),(560,268,.34)), 'P_notice': ((570,270,40,18,0),(570,272,.35)),
 'P_sleepless': ((645,300,40,15,0),(645,301,.35)),
})
EYES.update({'R_explain': [(730,221,22,17),(789,221,22,17)], 'R_point': [(725,218,24,21),(787,218,24,21)],
             'R_five': [(726,221,22,16),(791,221,22,16)], 'R_laptop': [(722,222,21,16),(789,220,21,16)],
             'M_hips': [(496,211,24,12),(585,208,24,12)]})
def vis2(i, f):
    if i is None or i not in LIPS2: return 'rest'
    g = f - fs(S[i]); g -= g % 2; v = LIPS2[i]
    return v[g] if 0 <= g < len(v) else 'rest'
def autoblink(name, f, seed=0):
    if name not in EYES: return None
    per = 74 + (hash(name) % 17); k = (f + seed * 13) % per
    if k < 6:
        half = k in (0, 1, 4, 5)
        return lambda im: t.blink(im, EYES[name], width=4, skin=skin_of(name) if name in MOUTH else SKIN, half=half)
    return None
def C(name, f, st, line=None, dx=0, dy=0, s=1.0, at=(640,720), change=None, amp=.006, blink=True):
    m = vis2(line, f) if (line is not None and name in MOUTH) else 'rest'
    return F1.char(name, f, st, mouth=m, at=at, dx=dx, dy=dy, s=s, change=change, blink=autoblink(name, f) if blink else None, amp=amp)

# ---------- backgrounds (patched: no fake text) ----------
@lru_cache(maxsize=None)
def BG2(name):
    b = t.load(f'art/ag_bg_{name}.png').copy()
    if name == 'living2':     # clock face with fake numerals -> plain face + hands
        b = t.patch(b, 640, 240, 44, 44, '#E1E0E9'); b = t.stroke(b, [(640,240),(640,212)], 5, '#50547C'); b = t.stroke(b, [(640,240),(662,250)], 5, '#50547C')
    if name == 'bank2':       # token sign text
        b = t.patch(b, 1128, 208, 26, 26, '#E1E0E9')
    return b
def bg(name, cx, cy, z, n=0, drift=(0,0)):
    return cam(BG2(name), cx + drift[0]*n, cy + drift[1]*n, z)

# ---------- captions ----------
def caption2(im, f):
    tt = f / FPS
    for k, (a, b, txt) in enumerate(CAPS2):
        nxt = CAPS2[k+1][0] if k + 1 < len(CAPS2) else 1e9
        if a - 0.04 <= tt < min(b + 0.25, nxt - 0.02):
            return place(im, caption_img(txt), W/2, 652)
    return im

# ---------- small graphics ----------
def P_(n): return Image.new('RGBA', n, (0,0,0,0))
@lru_cache(maxsize=None)
def coin(r=26):
    img = P_((2*r+12, 2*r+12)); d = ImageDraw.Draw(img)
    d.ellipse([4,4,2*r+6,2*r+6], fill=(226,177,60,255), outline=(0,0,0,255), width=4); d.ellipse([r-6,r-6,r+16,r+16], outline=(170,120,20,255), width=3)
    return to_arr(img)
@lru_cache(maxsize=None)
def note_img():
    img = P_((96, 52)); d = ImageDraw.Draw(img)
    d.rectangle([3,3,92,48], fill=(170,205,150,255), outline=(0,0,0,255), width=4); d.ellipse([36,12,60,40], outline=(70,110,60,255), width=3)
    return to_arr(img)
@lru_cache(maxsize=None)
def bangles_small():
    bang, _ = F1.props(); return bang
@lru_cache(maxsize=None)
def chappal():
    im = D('M_chappal'); c = im[60:280, 790:935].copy(); return c
@lru_cache(maxsize=None)
def envelope2(): return envelope()
def qmarks(im, n, pts, col=(200,30,40)):
    for k, (x, y) in enumerate(pts):
        j = n - k * 4
        if j >= 0:
            q = text_img('?', 'anton', 64, col); im = place(im, q, x, y - 6*math.sin(j*.25), pop_scale(j), 10*math.sin(j*.2+k))
    return im
def sparkles(im, n, pts):
    for k, (x, y) in enumerate(pts):
        j = (n + k*7) % 24; s = math.sin(j/24*math.pi)
        if s > 0.05:
            st = card((("✦",'montb',30,(226,177,60)),), bg=(255,255,255), outline=0, pad=0) if False else text_img('+', 'anton', 44, (226,177,60))
            im = place(im, st, x, y, 0.4 + s, j*7)
    return im
def flash(im, n, n0, col=1.0, dur=3):
    k = n - n0
    if 0 <= k < dur:
        o = im.copy(); a = 0.8 * (1 - k/dur); o[..., :3] = o[..., :3]*(1-a) + col*a; return o
    return im
def tintall(im, rgb, k):
    o = im.copy(); c = np.array(rgb, np.float32)/255; o[..., :3] = o[..., :3]*(1-k) + c*k*o[..., 3:]; return o

# ---------- chapter card ----------
def chapter(f0, f):
    n = f - f0; num, title = CARDN[[k for k, v in CT.items() if fs(v) == f0][0]]
    im = over(rays('#E6DDF5', '#D6CBEE'), t.flat('#00000000')) if False else rays('#E6DDF5', '#D6CBEE').copy()
    im = cam(im, 640, 360, 1.0 + 0.002*n, rot=n*0.15)
    top = text_img('HISAAB KITAAB', 'montb', 26, (80,70,110)); im = place(im, top, 640, 110, min(1, pop_scale(n)), 0)
    circ = card(((str(num), 'anton', 110, (226,177,60)),), bg=(80,34,51), outline=7, pad=18)
    im = place(im, circ, 640, 290, pop_scale(n - 3), -4 + 4*ease(n/20))
    rib = card(((title.upper(), 'anton', 66, (255,255,255)),), bg=(140,36,51), outline=7, pad=16)
    x = 640 + 900 * (1 - ease((n - 8) / 9)) if n < 17 else 640
    if n >= 8: im = place(im, rib, x, 470, 1.0, -2)
    sub = text_img(f'CHAPTER {num}', 'montb', 24, (80,70,110)); im = place(im, sub, 640, 560, pop_scale(n - 14), 0)
    L_ = fs(TL['CARD_LEN'])
    if n > L_ - 7: im = cam(im, 640, 360, 1 + 0.5*((n - (L_-7))/7)**2)
    return im

# ---------- LTV graph ----------
BASE = 600; SC = 4.0; XG = (300, 470); XL = (610, 780)
def money(v): 
    v = int(round(v / 1000.0)) * 1000; s = f'{v:,}'
    if v >= 100000: s = f'{v//100000},{(v%100000)//1000:02d},000'
    return '₹' + s
def ltv_img(value, loan, limit_frac=None, overflow=False, gap_label=None, fixed=None):
    img = Image.new('RGBA', (W, H), (225,224,233,255)); d = ImageDraw.Draw(img)
    for y in range(160, 620, 60): d.line([(200, y), (900, y)], fill=(196,196,216,255), width=2)
    d.line([(200, BASE), (900, BASE)], fill=(80,84,124,255), width=6)
    gy = BASE - value*SC/1000; d.rectangle([XG[0], gy, XG[1], BASE], fill=(226,177,60,255), outline=(0,0,0,255), width=6)
    ly = BASE - loan*SC/1000; d.rectangle([XL[0], ly, XL[1], BASE], fill=(140,36,51,255), outline=(0,0,0,255), width=6)
    fl = lambda s: font('mont', s); fb = lambda s: font('montb', s)
    def ctext(x, y, s, fnt, col):
        b = d.textbbox((0,0), s, font=fnt); d.text((x-(b[2]-b[0])/2-b[0], y-b[1]), s, font=fnt, fill=col)
    ctext(sum(XG)/2, BASE+14, 'KANGAN (SONA)', fb(22), (40,40,60,255)); ctext(sum(XL)/2, BASE+14, 'LOAN', fb(22), (40,40,60,255))
    ctext(sum(XG)/2, gy-52, money(value), font('anton', 40), (150,105,15,255)); (ctext(sum(XL)/2, ly-52, money(loan), font('anton', 40), (140,36,51,255)) if loan >= 1000 else None)
    if limit_frac is not None:
        lim = value*limit_frac; yy = BASE - lim*SC/1000
        if overflow and loan > lim:
            d.rectangle([XL[0]+3, ly+3, XL[1]-3, yy], fill=(215,40,45,255))
            for k in range(int(XL[0])-200, int(XL[1]), 22): d.line([(k, yy), (k+ (yy-ly), ly)], fill=(255,120,120,255), width=4)
            d.rectangle([XL[0], ly, XL[1], BASE], outline=(0,0,0,255), width=6)
        for x in range(230, 880, 34): d.line([(x, yy), (x+20, yy)], fill=(215,30,40,255), width=6)
        tag = f'LIMIT {int(limit_frac*100)}% = {money(lim)}'
        t1, t2 = f'LIMIT {int(limit_frac*100)}%', money(lim)
        d.rounded_rectangle([40, yy-40, 222, yy+40], 10, fill=(215,30,40,255)); d.text((56, yy-34), t1, font=fb(24), fill=(255,255,255,255)); d.text((56, yy-4), t2, font=fb(26), fill=(255,255,255,255))
        if gap_label and loan > lim:
            xm = XL[1] + 14; d.line([(xm, ly), (xm+16, ly), (xm+16, yy), (xm, yy)], fill=(0,0,0,255), width=5)
            d.text((xm+28, (ly+yy)/2-24), gap_label, font=font('anton', 40), fill=(215,30,40,255))
    d.rounded_rectangle([1090, 24, 1250, 66], 10, fill=(80,70,110,255)); ctext(1170, 30, 'EXAMPLE', fb(24), (255,255,255,255))
    return to_arr(img)
def ltv_raju(im, f, st, line):
    c = C('R_point', f, st, line=line, s=.62, at=(1280, 720), dx=-20)
    return over(im, c)
def shotLTV(f0, f, phase):
    n = f - f0; tt = f / FPS
    if phase == 5:
        lo = 85000 * ease((tt - S[5] - 1.2) / 1.0); im = ltv_img(100000, lo); im = ltv_raju(im, f, f0, 5)
        im = place(im, bangles_small(), sum(XG)/2, BASE - 100000*SC/1000 - 110, 0.22)
    elif phase == 6:
        im = ltv_img(100000, 85000, 0.85 if tt > S[6] + 0.3 else None); im = ltv_raju(im, f, -99, None)
        k = fs(E(6) - 1.2)
        if f >= k: im = place(im, card((("LTV = 85%", 'anton', 54, (255,255,255)),), bg=(80,70,110)), 1000, 200, pop_scale(f-k), 3)
    elif phase == 7:
        im = ltv_img(100000, 85000, 0.85); im = ltv_raju(im, f, -99, None)
        im = tintall(im, (30,30,50), .35)
        k = fs(S[7] + .2)
        cd = card((("RBI KA NIYAM", 'montb', 28, (255,255,255)), ("₹2.5 lakh tak ke gold loan", 'mont', 34, (255,236,180)), ("LTV max 85%", 'anton', 80, (255,255,255))), bg=(40,70,140))
        im = place(im, cd, 640, 330, pop_scale(f-k), -2)
    elif phase == 10:
        k = fs(S[10] + 1.2); v = 100000 - 20000*ease((tt - S[10] - 1.4)/0.9)
        im = ltv_img(v, 85000, None); im = ltv_raju(im, f, f0, 10)
        im = place(im, bangles_small(), sum(XG)/2, BASE - v*SC/1000 - 110, 0.22, -8*ease((tt - S[10] - 1.4)/0.9))
        if n < 16: im = place(im, card((("TWIST!", 'anton', 80, (255,255,255)),), bg=(200,30,40)), 900, 180, pop_scale(n), -6)
    elif phase == 11:
        lf = 0.85; im = ltv_img(80000, 85000, lf, overflow=tt > S[11] + Dd[11]*0.55); im = ltv_raju(im, f, -99, None)
        im = place(im, bangles_small(), sum(XG)/2, BASE - 80000*SC/1000 - 110, 0.22, -8)
    elif phase == 13:
        im = ltv_img(80000, 85000, 0.85, overflow=True, gap_label='₹17,000'); im = ltv_raju(im, f, f0, 13)
        im = place(im, bangles_small(), sum(XG)/2, BASE - 80000*SC/1000 - 110, 0.22, -8)
        k = fs(E(13) - 1.1)
        if f >= k:
            if ((f - k)//4) % 2 == 0: im = tintall(im, (255,60,60), .12)
            im = place(im, stamp_img('MARGIN CALL'), 560, 170, float(np.interp(f-k, [0,2,4,6], [1.8,.92,1.04,1])), -6)
            im = shake(im, f, k, 10)
    return im

# ---------- whiteboard (study) ----------
BOARD = np.float32([[24,66],[292,192],[292,494],[24,592]])
@lru_cache(maxsize=16)
def board_layer(items):
    img = Image.new('RGBA', (700, 560), (0,0,0,0)); d = ImageDraw.Draw(img)
    y = 30
    for it in items:
        kind, txt = it
        if kind == 'big':
            d.text((30, y), txt, font=font('anton', 150), fill=(40,60,150,255)); y += 180
        elif kind == 'line':
            d.text((30, y), txt, font=font('montb', 62), fill=(30,30,40,255)); y += 88
        elif kind == 'red':
            d.text((30, y), txt, font=font('anton', 80), fill=(200,30,40,255)); y += 100
        elif kind == 'gap': y += int(txt)
    a = to_arr(img)
    M = cv2.getPerspectiveTransform(np.float32([[0,0],[700,0],[700,560],[0,560]]), BOARD + np.float32([[14,14],[-10,10],[-10,-14],[14,-14]]))
    return cv2.warpPerspective(a, M, (W, H), flags=cv2.INTER_AREA)
def study(f0, f, pose, line, items, dx=150, camz=(1.0, 1.06), extra=None):
    n = f - f0
    im = BG2('study').copy()
    if items: im = t.over(im, board_layer(tuple(items)))
    im = over(im, C(pose, f, f0, line=line, dx=dx, at=(640, 720)))
    if extra: im = extra(im, n)
    z = camz[0] + (camz[1]-camz[0]) * ease(n / 60)
    return cam(im, 640 - 60*(z-1)*4, 380, z)
CHECK = [('line','1  Notice padho'),('line','2  Lender se baat'),('line','3  Thoda bharo'),('line','4  Samay maango'),('line','5  Ghabraao mat')]

# ---------- generic talk ----------
def talk1(f0, f, bgname, pose, line, camp=(640,360,1.0), drift=(0,0), dx=0, dy=0, s=1.0, push=0.04, extra=None, change=None, amp=.006):
    n = f - f0
    im = bg(bgname, camp[0], camp[1], 1.0, n, drift)
    c = C(pose, f, f0, line=line, dx=dx, dy=dy, s=s, change=change, amp=amp)
    im = over(im, c)
    im = cam(im, camp[0], camp[1], camp[2] + push*ease(n/48))
    return extra(im, n) if extra else im
def talk2(f0, f, bgname, a, b, camp=(640,360,1.0), push=0.03, extra=None):
    """a,b: (pose, line, dx, s)"""
    n = f - f0; im = bg(bgname, 640, 360, 1.0)
    for (pose, line, dx, s) in (a, b): im = over(im, C(pose, f, f0, line=line, dx=dx, s=s))
    if extra: im = extra(im, n)
    return cam(im, camp[0], camp[1], camp[2] + push*ease(n/48))

# ---------- special shots ----------
def sh_coinq(f0, f):
    n = f - f0; im = rays('#E8E2F4', '#DCD3EE').copy(); im = cam(im, 640, 360, 1.0, rot=n*.3)
    sx = abs(math.cos(n*.18)) * 1.0 + .08
    c = coin(70); h, w = c.shape[:2]; cc = cv2.resize(c, (max(4, int(w*sx)), h)); im = place(im, cc, 640, 350 - 10*math.sin(n*.15), 1.7)
    im = qmarks(im, n, [(420,230),(860,210),(380,480),(900,470),(640,120)])
    if f >= fs(S[16] + Dd[16]*0.55):
        k = f - fs(S[16] + Dd[16]*0.55)
        im = place(im, card((("SIRF HAMARI KAHANI NAHI", 'anton', 46, (255,255,255)),), bg=(140,36,51)), 640, 600, pop_scale(k), -2)
    return im
def price_bars(f0, f):
    n = f - f0; tt = f / FPS
    img = Image.new('RGBA', (W, H), (225,224,233,255)); d = ImageDraw.Draw(img)
    d.line([(160, 600), (1120, 600)], fill=(80,84,124,255), width=6)
    p1 = ease((tt - S[17] - 0.3) / 1.2); h1 = 181*2.3*p1
    d.rectangle([300, 600-h1, 500, 600], fill=(226,177,60,255), outline=(0,0,0,255), width=6)
    p2 = ease((tt - S[18] - 0.5) / 1.0); h2 = 181*2.3 - (181-129)*2.3*p2
    show2 = tt >= S[18]
    if show2: d.rectangle([760, 600-h2, 960, 600], fill=(226,177,60,255) if p2 < 1 else (214,150,60,255), outline=(0,0,0,255), width=6)
    fb = font('montb', 26); fa = font('anton', 46)
    def ct(x, y, s, fnt, col):
        b = d.textbbox((0,0), s, font=fnt); d.text((x-(b[2]-b[0])/2-b[0], y-b[1]), s, font=fnt, fill=col)
    ct(400, 615, 'JAN 2026', fb, (40,40,60,255))
    if p1 > .3: ct(400, 600-h1-64, '₹1.81 lakh', fa, (150,105,15,255))
    if show2:
        ct(860, 615, '24 DEC 2026', fb, (40,40,60,255)); ct(860, 600-h2-64, '₹1.29 lakh' if p2 > .6 else '...', fa, (200,30,40,255))
    ct(640, 60, '24K SONA · per 10 gram', font('montb', 30), (60,60,90,255))
    ct(1060, 690, 'Source: CNBC TV18', font('montb', 18), (90,90,110,255))
    im = to_arr(img)
    if p2 >= 1:
        k = f - fs(S[18] + 1.5)
        im = place(im, card((("−₹52,000", 'anton', 60, (255,255,255)),), bg=(200,30,40)), 640, 250, pop_scale(k), -4)
        im = t.stroke(im, [(560, 330), (700, 400)], 10, '#C81E28')
    return cam(im, 640, 360, 1.0 + 0.04*ease(n/90))
def newspaper(f0, f):
    n = f - f0
    img = Image.new('RGBA', (760, 480), (0,0,0,0)); d = ImageDraw.Draw(img)
    d.rectangle([6,6,754,474], fill=(246,242,230,255), outline=(0,0,0,255), width=6)
    d.text((30, 20), 'ARTHIK SAMACHAR', font=font('anton', 54), fill=(30,30,40,255)); d.line([(30, 90), (730, 90)], fill=(0,0,0,255), width=4)
    d.text((30, 110), 'SONA: 2013 KE BAAD', font=font('anton', 60), fill=(200,30,40,255))
    d.text((30, 185), 'SABSE BADI SAALANA', font=font('anton', 60), fill=(30,30,40,255))
    d.text((30, 260), 'GIRAWAT KI OR', font=font('anton', 60), fill=(30,30,40,255))
    for k in range(4): d.line([(30, 350+k*24), (460 - (k==3)*150, 350+k*24)], fill=(170,170,180,255), width=8)
    d.rectangle([490, 340, 730, 440], fill=(226,177,60,255), outline=(0,0,0,255), width=4)
    d.text((30, 440), 'Source: CNBC, 30 Dec 2026', font=font('montb', 20), fill=(90,90,110,255))
    pap = to_arr(img)
    im = rays('#E8E2F4', '#DCD3EE').copy()
    p = ease(n / 16); im = place(im, pap, 640, 360, 0.1 + 0.95*p, 720*(1-p))
    return cam(im, 640, 360, 1 + 0.03*ease((n-16)/60))
def coin_tower(f0, f):
    n = f - f0; tt = f / FPS
    im = bg('bank2', 640, 360, 1.0); im = tintall(im, (225,224,233), .45)
    hgt = int(14 * ease((tt - S[24] - 0.4) / 2.5))
    for col, x0 in enumerate([470, 640, 810]):
        for k in range(hgt - col*2):
            im = place(im, coin(40), x0, 600 - k*26, 1.0)
    k = fs(S[24] + Dd[24]*0.55)
    if f >= k:
        cd = card((("INDIA KE GOLD LOAN", 'montb', 28, (30,30,40)), ("₹21 lakh crore+", 'anton', 76, (170,120,20)), ("Sept 2026 ke end tak", 'montb', 22, (60,60,80))), bg=(255,246,214))
        im = place(im, cd, 640, 170, pop_scale(f-k), -2)
    return cam(im, 640, 360, 1 + .05*ease(n/100))
def zeros(im, n):
    for k in range(12):
        x = (n*22 + k*140) % 1500 - 100; y = 120 + 40*math.sin(k*1.7 + n*.1) + (k % 3)*30
        im = place(im, text_img('0', 'anton', 64, (170,120,20)), x, y, 1.0, 10*math.sin(n*.2+k))
    return im
def bank_env(f0, f):
    n = f - f0; tt = f / FPS
    im = bg('bank2', 640 + n*.3, 360, 1.1)
    im = over(im, C('O_officer', f, f0, dx=120))
    for k in range(6):
        s0 = 4 + k*10; p = (n - s0) / 16
        if 0 <= p < 1.6:
            x = -80 + 900*p; y = 180 + 60*math.sin(k) - 140*math.sin(min(p,1)*math.pi)
            im = place(im, envelope2(), x, y, 0.8, 300*p)
    k1 = fs(S[26] + 0.6)
    if f >= k1: im = place(im, card((("MARGIN CALL ↑", 'anton', 46, (255,255,255)),), bg=(200,30,40)), 330, 160, pop_scale(f-k1), -4)
    k2 = fs(S[26] + Dd[26]*0.6)
    if f >= k2: im = place(im, card((("NEELAAMI NOTICE ↑", 'anton', 46, (255,255,255)),), bg=(120,30,60)), 380, 290, pop_scale(f-k2), 3)
    return im
def disclaimer(f0, f):
    n = f - f0; im = tintall(BG2('study'), (40,40,60), .55)
    cd = card((("DHYAAN RAHE", "montb", 30, (40,70,140)), ("SIRF JAANKARI", 'anton', 70, (30,30,40)), ("salaah nahi · har case alag", 'montb', 30, (60,60,80))), bg=(255,255,255))
    im = place(im, cd, 640, 320, pop_scale(n), 0)
    return cam(im, 640, 360, 1 + .03*ease(n/70))
def fm_quote(f0, f):
    n = f - f0; im = rays('#E8E2F4', '#DCD3EE').copy()
    cd = card((("“", 'anton', 90, (140,36,51)), ("Neelaami se pehle", 'anton', 60, (30,30,40)), ("'REASONABLE TIME' do", 'anton', 66, (200,30,40)),
               ("FM Nirmala Sitharaman ki gold loan companies se apeel", 'montb', 24, (60,60,80)), ("30 Dec 2026 · Source: CNBC", 'montb', 20, (110,110,130))), bg=(255,255,255))
    im = place(im, cd, 640, 330, pop_scale(n), -1)
    return cam(im, 640, 360, 1 + .04*ease(n/80))
@lru_cache(maxsize=2)
def locker_base(red):
    im = spotlight(bg('bank2', 820, 330, 1.6)); lk = D('prop_locker')
    im = over(im, aff(lk, 0, 30, 0, .9, .9, at=(640, 360)))
    if red: im = tintall(im, (160,20,30), .25)
    return im
def auction(f0, f):
    n = f - f0; im = locker_base(True).copy()
    k = fs(S[41] + Dd[41]*0.55)
    if f >= k:
        im = place(im, stamp_img('NEELAAMI'), 640, 330, float(np.interp(f-k, [0,2,4,6], [1.9,.92,1.04,1])), -8)
        im = shake(im, f, k, 12)
    return cam(im, 640, 360, 1 + .05*ease(n/70))
def locker_safe(f0, f):
    n = f - f0; im = locker_base(False).copy(); im = sparkles(im, n, [(470,300),(560,430),(760,280),(820,420),(640,220)])
    k = fs(S[54] + 0.4)
    im = place(im, card((("LOCKER MEIN SAFE", 'anton', 50, (255,255,255)),), bg=(40,130,80)), 640, 110, pop_scale(f-k), -3)
    k2 = fs(S[54] + Dd[54]*0.55)
    if f >= k2: im = place(im, card((("poora loan chukao → ghar wapas", 'montb', 30, (30,30,40)),), bg=(255,246,214)), 640, 560, pop_scale(f-k2), 2)
    return cam(im, 640, 360, 1 + .04*ease(n/80))

def plank_fall(f0, f):   # callback gag: Papa falls like a plank
    n = f - f0; F0 = 5; FN = 13
    im = bg('living2', 640, 380, 1.0)
    c = D('P_plank'); c = aff(c, 360, -10, 0, .72, .72, at=(640, 690))
    if n < F0: ang = 0
    elif n < F0 + FN: ang = -90*((n-F0)/FN)**2
    else: k = n-F0-FN; ang = -90 + 8*np.exp(-k/3)*abs(np.sin(k*.9))
    c = aff(c, 0, 0, ang, 1, 1, at=(1012, 675)); im = over(im, c)
    if n >= F0+FN:
        k = n-F0-FN; im = fx.puff(im, 520, 700, k//2, 36, side=-1); im = fx.puff(im, 1060, 700, k//2, 36, side=1)
        if k > 5:
            for j in range(3):
                a = k*.25 + j*2.09; im = fx.disc(im, 600+60*np.cos(a), 630+15*np.sin(a), 8, 8, '#F2CF7C', 3)
    return shake(im, f, f0+F0+FN, 16)
def fallen_raju(f0, f):
    n = f - f0; im = bg('living2', 640, 380, 1.0)
    c = D('P_plank'); c = aff(c, 360, -10, 0, .72, .72, at=(640, 690)); c = aff(c, 0, 0, -90, 1, 1, at=(1012, 675))
    c = aff(c, -520, 0, 0, 1, 1); im = over(im, c)
    for j in range(3):
        a = n*.25 + j*2.09; im = fx.disc(im, 80+60*np.cos(a), 630+15*np.sin(a), 8, 8, '#F2CF7C', 3)
    im = over(im, C('R_point', f, f0, line=15, dx=120))
    return cam(im, 640, 380, 1.0 + .03*ease(n/40))

def cricket(f0, f):   # MEME 2: awkward silence
    n = f - f0; im = bg('living2', 330, 330, 1.0)
    c = C('M_hips', f, -99, amp=0, blink=False)
    if n in (20, 21, 22, 23, 24, 25, 44, 45, 46, 47, 48, 49):
        k = (n - 20) % 24; half = k in (0, 1, 4, 5)
        c = t.blink(c, EYES['M_hips'], width=4, skin=skin_of('M_hips'), half=half)
    im = over(im, c)
    im = cam(im, 540, 300, 1.55 + 0.002*n)
    dots = '.' * min(3, 1 + n // 14)
    im = place(im, card(((dots, 'anton', 60, (30,30,40)),), bg=(255,255,255)), 1040, 200, pop_scale(n - 6), 0)
    if n > 26: im = place(im, text_img('*khaamoshi*', 'pfi', 44, (80,70,110)), 1030, 320, pop_scale(n - 26), -3)
    return im
def shades(f0, f):    # MEME 3: deal-with-it sunglasses on Mummy
    n = f - f0; im = bg('bank2', 500, 360, 1.0)
    im = over(im, C('M_happy', f, -99, dx=40, amp=.004))
    px = 8; pat = ["XXXXXXXXXXXXXXXXXXXXXXXX", "XWWXXXXXXXXXXXWWXXXXXXXX", "XXWXXXXXXXXX..XXWXXXXXXX", ".XXXXXXX......XXXXXXXX..", "..XXXXX........XXXXXX..."]
    img = Image.new('RGBA', (len(pat[0])*px, len(pat)*px), (0,0,0,0)); d = ImageDraw.Draw(img)
    for r, row in enumerate(pat):
        for cI, ch_ in enumerate(row):
            if ch_ != '.': d.rectangle([cI*px, r*px, cI*px+px-1, r*px+px-1], fill=(255,255,255,255) if ch_ == 'W' else (10,10,12,255))
    sg = to_arr(img)
    y = float(np.interp(n, [0, 22, 26], [-60, 212, 212])) + (3*math.sin(n) if n < 26 else 0)
    im = place(im, sg, 582, y, 1.0, 0)
    im = cam(im, 560, 330, 1.2 + 0.003*n)
    if n >= 26:
        im = place(im, card((("KANGAN: SAFE", 'anton', 64, (255,255,255)),), bg=(20,20,28)), 980, 500, pop_scale(n-26), -4)
    return im

def smash(f0, f):
    n = f - f0; im = bg('shop2', 640, 260, 1.5)
    if n < 10:
        c = C('P_hammer', f, -99, amp=0); c = aff(c, 0, 0, -3*ease(n/10), 1, 1, at=(470, 700)); im = over(im, c)
        im = fx.speed_lines(im, 380, 150, 160, 120, n, 1) if n > 6 else im
    else:
        k = n - 10
        im = over(im, aff(D('P_hammer'), 0, 6, 2, 1, 1, at=(470, 700)))
        im = flash(im, k, 0, 1.0, 3)
        for j in range(14):
            a = j * 0.45 + 0.3; v = 9 + (j % 4) * 3
            x = 760 + math.cos(a + math.pi) * v * k * 1.4; y = 520 - math.sin(a) * v * k * 1.6 + 0.9*k*k
            im = place(im, coin(22) if j % 3 else note_img(), x, y, .9, k*20*(1 if j%2 else -1))
        im = place(im, card((("KRAAK!", 'anton', 86, (200,30,40)),), bg=(255,236,120)), 820, 230, pop_scale(k), -8)
        im = shake(im, f, f0+10, 16)
    return im
def savings(f0, f):
    n = f - f0; im = bg('shop2', 700, 470, 1.9)
    for j in range(22):
        x = 540 + (j*61) % 340; y = min(560 + (j % 5)*8, -100 + (n*26 + j*37) % 900 if n < 40 else 560 + (j % 5)*8)
        yy = -80 + (n - j*1.2) * 30
        yy = min(yy, 585 - (j % 6)*10)
        im = place(im, coin(24) if j % 4 else note_img(), x, yy, 1.0, (j*37) % 60 - 30)
    k = fs(S[49] + Dd[49]*0.5)
    if f >= k: im = place(im, card((("SAAL BHAR KI BACHAT", 'anton', 54, (30,30,40)),), bg=(255,246,214)), 640, 160, pop_scale(f-k), -3)
    return im
def agle_din(f0, f):
    n = f - f0; im = bg('bank2', 640, 360, 1.0)
    wipe = int(W * ease(n / 8)); o = t.flat('#50547C')
    if n < 20:
        im2 = im.copy(); im2[:, wipe:] = o[:, wipe:] if n < 8 else im2[:, wipe:]
        im = im2
    im = place(im, card((("AGLE DIN...", 'anton', 70, (255,255,255)),), bg=(80,70,110)), 640, 330, pop_scale(n - 4), -3)
    return im
def bank_pay(f0, f):
    n = f - f0; im = bg('bank2', 640, 360, 1.0)
    im = over(im, C('O_officer', f, -99, dx=170, s=1.0))
    im = over(im, C('P_namaste', f, f0, line=51, dx=-120))
    k = fs(S[51] + Dd[51]*0.45)
    if f >= k:
        x = float(np.interp(f-k, [0, 10], [520, 760])); im = place(im, note_img(), x, 470, 1.4, 8)
        im = place(im, note_img(), x+14, 460, 1.4, -4)
    return cam(im, 640, 380, 1.05 + .04*ease(n/60))
def bank_ok(f0, f):
    n = f - f0; tt = f / FPS; im = bg('bank2', 640, 360, 1.0)
    swap = fs(S[52] + Dd[52]*0.55)
    pose = 'O_count' if f < swap else 'O_thumbs'
    im = over(im, C(pose, f, f0 if f < swap else swap, dx=170))
    im = over(im, C('P_relief', f, f0, dx=-130))
    k1 = fs(S[52] + 0.9)
    if f >= k1: im = place(im, card((("LTV 85% OK", 'anton', 50, (255,255,255)),), bg=(40,130,80)), 330, 140, pop_scale(f-k1), -4)
    if f >= swap: im = place(im, stamp_img('NEELAAMI TALI'), 640, 110, float(np.interp(f-swap, [0,2,4,6], [1.8,.92,1.04,1])), -6)
    return cam(im, 640, 370, 1.02 + .03*ease(n/60))

def ledger(f0, f, upto):
    n = f - f0
    img = Image.new('RGBA', (W, H), (176,40,48,255)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([110, 50, 1170, 670], 18, fill=(250,240,214,255), outline=(0,0,0,255), width=6)
    for y in range(170, 640, 56): d.line([(150, y), (1130, y)], fill=(220,150,150,255), width=2)
    d.line([(230, 80), (230, 640)], fill=(200,60,60,255), width=3)
    d.text((300, 80), "AAJ KA HISAAB KITAAB", font=font('anton', 60), fill=(140,36,51,255))
    rows = [("1", "LTV par nazar: sona gira = margin call"), ("2", "Notice padho, lender se baat, samay maango"), ("3", "Ghabraao mat: thoda chukao, neelaami ruke")]
    base = lambda j: fs(S[60 + j] + 0.2)
    im = to_arr(img)
    for j, (a, b) in enumerate(rows):
        if f >= base(j):
            k = f - base(j)
            im = place(im, text_img(a, 'anton', 56, (200,30,40)), 185, 222 + j*130, pop_scale(k))
            ti = text_img(b, 'montb', 38, (30,30,40)); h_, w_ = ti.shape[:2]; rev = min(1, k/14)
            ti = ti.copy(); ti[:, int(w_*rev):] = 0
            im = place(im, ti, 260 + w_/2, 222 + j*130, 1.0)
    return cam(im, 640, 360, 1 + .02*ease(n/100))
def cta(f0, f):
    n = f - f0
    def ex(im, n):
        k = fs(S[63] + Dd[63]*0.5) - f0
        if n >= k:
            im = place(im, card((("COMMENT KARO:", 'montb', 26, (60,60,80)), ("KANGAN", 'anton', 80, (170,120,20))), bg=(255,255,255)), 420, 260, pop_scale(n-k), -3)
        return im
    return study(f0, f, 'R_five', 63, None, dx=120, extra=ex)
def chappal_threat(f0, f):
    n = f - f0
    def ex(im, n):
        k = fs(S[64] + Dd[64]*0.45) - f0
        if n >= k:
            p = ease((n - k) / 10); x = 1400 - 560*p; y = 260 - 60*math.sin(p*math.pi)
            im = place(im, chappal(), x, y, 1.0, 720*(1-p) - 10)
        k2 = fs(S[64] + 0.3) - f0
        if n >= k2: im = place(im, card((("SUBSCRIBE", 'anton', 58, (255,255,255)),), bg=(200,30,40)), 930, 480, pop_scale(n-k2), 4)
        return im
    return talk1(f0, f, 'living2', 'M_hips', 64, camp=(560,360,1.05), extra=ex)
def teaser(f0, f):
    n = f - f0; im = t.flat('#1B1B2A').copy()
    tt_ = card((("AGLA EPISODE", 'montb', 30, (255,255,255)), ("RAJU KA", 'anton', 80, (255,255,255)), ("UPI FRAUD", 'anton', 110, (240,60,70))), bg=(30,30,46), outline=5)
    off = 8 if (n // 3) % 5 == 0 else 0
    if off:
        r = place(im, tt_, 640 - off, 340, pop_scale(n)); b = place(im, tt_, 640 + off, 340, pop_scale(n))
        im = r.copy(); im[..., 0] = r[..., 0]; im[..., 2] = b[..., 2]
    else: im = place(im, tt_, 640, 340, pop_scale(n))
    return im
def phonefear(f0, f):
    n = f - f0; im = bg('study', 900, 380, 1.3)
    c = C('R_phonefear', f, f0, dx=0); c = aff(c, *fx.shiver(n//2, 2.5))
    im = over(im, c)
    if (n // 4) % 2 == 0: im = tintall(im, (255,40,40), .10)
    k = fs(E(66) - 0.3)
    if f >= k: im = place(im, card((("TO BE CONTINUED...", 'anton', 48, (255,255,255)),), bg=(20,20,28)), 400, 600, pop_scale(f-k), -2)
    return cam(im, 760, 360, 1.0 + .05*ease(n/30))
def endcard(f0, f):
    n = f - f0; im = bg('living2', 640, 360, 1.0)
    im = over(im, aff(C('F_family', f, f0, amp=.004), 0, 20, 0, .92, .92, at=(640, 720)))
    im = place(im, card((("HISAAB KITAAB", 'anton', 60, (255,255,255)),), bg=(140,36,51)), 640, 86, pop_scale(n - 4), -2)
    k = fs(S[67] + 0.1)
    im = place(im, card((("Sirf jaankari ke liye, financial advice nahi", 'montb', 28, (30,30,40)),), bg=(255,255,255)), 640, 560, pop_scale(f - k), 0)
    return im
def gullak_push(f0, f):
    n = f - f0; z = 1.0 + 1.2*ease(n/60)
    im = bg('shop2', 640, 360, 1.0)
    im = qmarks(im, n - 20, [(820, 380), (1040, 360), (930, 300)])
    k = fs(S[43] + Dd[43]*0.5)
    if f >= k: im = place(im, card((("₹17,000 KAHAAN SE?", 'anton', 46, (255,255,255)),), bg=(140,36,51)), 930, 250, pop_scale(f-k), 3)
    return cam(im, 640 + 290*ease(n/60), 360 + 80*ease(n/60), z)
def ooh_deflate(f0, f):
    n = f - f0; im = bg('shop2', 560, 360, 1.15)
    c = D('P_smug'); sy = float(np.interp(n, [0, 6, 12], [1, .9, .93])); c = aff(c, 0, 0, 0, 1 + (1 - sy)*.6, sy, at=(560, 720)); im = over(im, c)
    im = place(im, card((("OUCH!", 'anton', 70, (255,255,255)),), bg=(200,30,40)), 900, 200, pop_scale(n - 2), -6)
    return im

def series_title(f0, f):
    n = f - f0; im = rays('#F3E3B5', '#EBD397').copy(); im = cam(im, 640, 360, 1.0, rot=n*.2)
    bang = bangles_small(); im = place(im, bang, 640, 250, .45*pop_scale(n), 8*math.sin(n*.1))
    im = place(im, card((("HISAAB KITAAB", 'anton', 96, (255,255,255)),), bg=(140,36,51), outline=7), 640, 440, pop_scale(n - 5), -2)
    im = place(im, text_img('Agarwal Parivaar · Episode 1', 'montb', 30, (80,50,40)), 640, 560, pop_scale(n - 12), 0)
    if n > 76: im = cam(im, 640, 360, 1 + 0.6*((n-76)/8)**2)
    return im

# ---------- shot list ----------
def L_(i, off=0.0): return S[i] + off
SH = []
def add(tsec, fn): SH.append((fs(tsec), fn))
add(60.0, series_title)
for k in CT: add(CT[k], chapter)
# CH1
add(L_(0,-.2), lambda f0, f: talk2(f0, f, 'living2', ('P_notice', None, -70, .95), ('R_explain', 0, 60, 1.0), camp=(640,370,1.12)))
add(L_(1,-.15), lambda f0, f: talk1(f0, f, 'living2', 'P_think', 1, camp=(560,300,1.45), dx=0, extra=lambda im, n: qmarks(im, n - 18, [(760, 160), (820, 240)])))
add(L_(2,-.15), lambda f0, f: study(f0, f, 'R_point', 2, [('big','LTV')] + ([('line','= Loan ÷ Value')] if f >= fs(S[2] + Dd[2]*0.5) else []), dx=140))
add(L_(3,-.1), lambda f0, f: talk1(f0, f, 'living2', 'M_puzzled', 3, camp=(500,330,1.3), extra=lambda im, n: place(im, card((("NAYA TV?!", 'anton', 54, (30,30,40)),), bg=(255,246,214)), 930, 200, pop_scale(n - fs(Dd[3]*0.5)), 5) if n >= fs(Dd[3]*0.5) else im))
add(L_(4,-.1), lambda f0, f: study(f0, f, 'R_explain', 4, [('red','EXAMPLE'), ('gap','10'), ('line','Kangan ='), ('big','₹1,00,000')] if f >= fs(S[4] + 1.2) else [('red','EXAMPLE')], dx=150))
add(L_(5,-.1), lambda f0, f: shotLTV(f0, f, 5))
add(L_(6,-.1), lambda f0, f: shotLTV(f0, f, 6))
add(L_(7,-.1), lambda f0, f: shotLTV(f0, f, 7))
add(L_(8,-.1), lambda f0, f: talk1(f0, f, 'living2', 'P_think', 8, camp=(560,320,1.35), extra=lambda im, n: place(im, card((("₹15,000 DISCOUNT??", 'anton', 46, (200,30,40)),), bg=(255,255,255)), 900, 190, pop_scale(n - fs(Dd[8]*0.5)), 4) if n >= fs(Dd[8]*0.5) else im))
add(L_(9,-.1), lambda f0, f: talk1(f0, f, 'living2', 'M_hips', 9, camp=(520,330,1.3)))
add(L_(10,-.1), lambda f0, f: shotLTV(f0, f, 10))
add(L_(11,-.1), lambda f0, f: shotLTV(f0, f, 11))
add(L_(12,-.1), lambda f0, f: talk1(f0, f, 'living2', 'M_puzzled', 12, camp=(520,320,1.45)))
add(L_(13,-.1), lambda f0, f: shotLTV(f0, f, 13))
def _p14(f0, f):
    n = f - f0; im = bg('living2', 600, 330, 1.0); c = C('P_grabfix', f, f0, amp=0); c = aff(c, *fx.shiver(n//2, 2.2)); im = over(im, c)
    im = fx.sweat(im, 640, 110, n//2, 12); im = place(im, card((("₹17,000?!", 'anton', 70, (200,30,40)),), bg=(255,255,255)), 1040, 170, pop_scale(n-2), 6)
    return cam(im, 640, 340, 1.0 + .08*ease(n/6) + .06*ease((n-10)/5))
add(L_(14,-.1), _p14)
add(E(14)+0.15, plank_fall)
add(L_(15,-.1), fallen_raju)
add(L_(16,-.1), sh_coinq)
# CH2
add(L_(17,-.1), price_bars)
add(L_(19,-.1), lambda f0, f: talk1(f0, f, 'shop2', 'P_notice', 19, camp=(560,330,1.25), extra=lambda im, n: place(im, card((("SAAL BHAR KA KIRAAYA!", 'anton', 44, (30,30,40)),), bg=(255,246,214)), 950, 190, pop_scale(n - fs(Dd[19]*0.5)), 4) if n >= fs(Dd[19]*0.5) else im))
add(L_(20,-.1), newspaper)
def _rep(im, n):
    k = fs(Dd[21]*0.35)
    if n >= k: im = place(im, card((("SONA · 2026 REPORT CARD", 'montb', 24, (30,30,40)), ("GRADE: D-", 'anton', 80, (200,30,40))), bg=(255,255,255)), 380, 250, pop_scale(n-k), -5)
    return im
add(L_(21,-.1), lambda f0, f: study(f0, f, 'R_laptop', 21, None, dx=60, extra=_rep))
add(L_(22,-.1), lambda f0, f: talk1(f0, f, 'shop2', 'P_smug', 22, camp=(560,330,1.2)))
add(L_(23,-.1), lambda f0, f: talk1(f0, f, 'shop2', 'M_hips', 23, camp=(520,330,1.25)))
add(E(23)+0.1, ooh_deflate)
add(L_(24,-.1), coin_tower)
add(L_(25,-.1), lambda f0, f: talk1(f0, f, 'living2', 'M_puzzled', 25, camp=(520,330,1.2), extra=lambda im, n: zeros(im, n - fs(Dd[25]*0.35)) if n >= fs(Dd[25]*0.35) else im))
add(L_(26,-.1), bank_env)
add(L_(27,-.1), lambda f0, f: study(f0, f, 'R_explain', 27, [('line','Raaste hain:'), ('big','1 2 3 4 5')], dx=150))
add(L_(28,-.1), lambda f0, f: talk1(f0, f, 'living2', 'P_namaste', 28, camp=(580,320,1.35), extra=lambda im, n: sparkles(im, n, [(420,200),(760,180),(700,330)])))
# CH3
add(L_(29,-.1), disclaimer)
add(L_(30,-.1), lambda f0, f: study(f0, f, 'R_point', 30, CHECK[:1], dx=140))
add(L_(31,-.1), lambda f0, f: talk1(f0, f, 'bednight', 'P_sleepless', 31, camp=(640,340,1.05), push=.08))
add(L_(32,-.1), lambda f0, f: study(f0, f, 'R_explain', 32, CHECK[:2], dx=150))
add(L_(33,-.1), lambda f0, f: talk1(f0, f, 'living2', 'M_hips', 33, camp=(520,330,1.25)))
def _yoga(f0, f):
    n = f - f0; im = bg('terrace', 640, 360, 1.0); c = D('P_yoga'); c = aff(c, 0, 0, 4*math.sin(n*.35) + 2*math.sin(n*.9), 1, 1, at=(640, 690)); im = over(im, c)
    return cam(im, 640, 360, 1.0 + .06*ease(n/50))
add(L_(34,-.1), _yoga)
add(E(34)+0.15, cricket)
add(L_(35,-.1), lambda f0, f: study(f0, f, 'R_point', 35, CHECK[:3] + ([('red','EXAMPLE: ₹17,000')] if f >= fs(S[35] + Dd[35]*0.5) else []), dx=140))
add(L_(36,-.1), lambda f0, f: study(f0, f, 'R_explain', 36, CHECK[:4], dx=150))
add(L_(37,-.1), fm_quote)
add(L_(38,-.1), lambda f0, f: talk1(f0, f, 'living2', 'P_smug', 38, camp=(560,320,1.3), extra=lambda im, n: sparkles(im, n, [(420,160),(760,140)])))
add(L_(39,-.1), lambda f0, f: talk1(f0, f, 'living2', 'M_puzzled', 39, camp=(520,330,1.3)))
add(L_(40,-.1), lambda f0, f: study(f0, f, 'R_five', 40, CHECK[:5], dx=120))
add(L_(41,-.1), auction)
def _sad(f0, f):
    n = f - f0; im = bg('living2', 700, 340, 1.0); im = over(im, C('M_sad', f, f0, line=42))
    im = fx.tears(im, [(690, 240, 14, 10)], n, 12, 120) if n > 10 else im
    return cam(im, 680, 330, 1.3 + .06*ease(n/50))
add(L_(42,-.1), _sad)
add(L_(43,-.1), gullak_push)
# CH4
add(L_(44,-.1), lambda f0, f: talk1(f0, f, 'living2', 'P_think', 44, camp=(560,320,1.3)))
def _ramesh(f0, f):
    n = f - f0; im = bg('living2', 500, 300, 1.0); im = over(im, C('M_hips', f, f0, line=45, amp=0))
    im = fx.marks(im, 700, 120, 80, n//2)
    return cam(im, 540, 250, 1.4 + .35*ease(n/5))
add(L_(45,-.1), _ramesh)
def _gullak(f0, f):
    n = f - f0; im = bg('shop2', 560, 330, 1.0); c = C('P_gullak', f, f0); c = aff(c, 0, -6*abs(math.sin(n*.3)), 0, 1, 1, at=(560, 720)); im = over(im, c)
    return cam(im, 560, 360, 1.15 + .04*ease(n/40))
add(L_(46,-.1), _gullak)
add(L_(47,-.1), lambda f0, f: talk1(f0, f, 'shop2', 'R_point', 47, camp=(760,340,1.2), dx=40))
def _ham(f0, f):
    n = f - f0; im = bg('shop2', 640, 260, 1.5); c = C('P_hammer', f, f0); im = over(im, c)
    im = place(im, card((("EMERGENCY", 'montb', 26, (255,255,255)),), bg=(200,30,40), outline=3, pad=8), 770, 560, 1.0, -8)
    return cam(im, 600, 380, 1.05 + .05*ease(n/40))
add(L_(48,-.1), _ham)
add(E(48)+0.05, smash)
add(L_(49,-.1), savings)
add(L_(50,-.35), agle_din)
add(L_(51,-.1), bank_pay)
add(L_(52,-.1), bank_ok)
add(L_(53,-.1), lambda f0, f: talk1(f0, f, 'bank2', 'M_happy', None, camp=(520,340,1.2), dx=40, extra=lambda im, n: sparkles(im, n, [(360,180),(700,160),(760,380)])))
add(E(53)+0.2, shades)
add(L_(54,-.1), locker_safe)
add(L_(55,-.1), lambda f0, f: talk1(f0, f, 'living2', 'M_chai', 55, camp=(460,330,1.25)))
def _saza(f0, f):
    n = f - f0; im = bg('living2', 580, 330, 1.0); im = over(im, C('P_namaste', f, f0, line=56))
    im = fx.tears(im, [(545, 225, 14, 10), (620, 225, 14, 10)], n, 12, 120)
    return cam(im, 580, 320, 1.35 + .08*ease(n/40))
add(L_(56,-.1), _saza)
add(L_(57,-.1), lambda f0, f: talk1(f0, f, 'living2', 'R_point', 57, camp=(760,330,1.25)))
add(L_(58,-.1), lambda f0, f: talk1(f0, f, 'living2', 'P_givepen', None, camp=(600,340,1.2), extra=lambda im, n: place(im, card((("PEN WAPAS!", 'anton', 54, (40,130,80)),), bg=(230,255,230)), 980, 200, pop_scale(n - fs(Dd[58]*0.6)), 5) if n >= fs(Dd[58]*0.6) else im))
add(L_(59,-.15), lambda f0, f: ledger(f0, f, 3))
add(L_(63,-.1), cta)
add(L_(64,-.1), chappal_threat)
add(L_(65,-.2), teaser)
add(L_(66,-.1), phonefear)
add(L_(67,-.3), endcard)
SH.sort(key=lambda x: x[0])
FEND = fs(END)
def film2(f):
    cands = [c for c in SH if c[0] <= f]
    if not cands: st, fn = SH[0]
    else: st, fn = cands[-1]
    im = fn(st, f)
    # chapter cards and end card carry no captions
    return caption2(im, f)
