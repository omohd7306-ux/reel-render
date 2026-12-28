# Full 3D render: shot list timed to timeline.json, captions in the bottom letterbox, piped to ffmpeg.
# usage: python render3d.py seg F0 F1 out.mp4 | still t1 t2 ... | sheet
import json, math, sys, os, subprocess, time
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from shots import *
FPS = int(os.environ.get('FPS', '30'))
TL = json.load(open('timeline.json'))
SENT = {(s['sid'], s['si']): s for s in TL['sents']}
TOTAL = TL['total']

P1 = [('h1', 0, 0, s_date), ('h1', 1, 0, s_wall), ('h1', 1, 5, s_tihar_title), ('h1', 2, 0, s_party), ('h1', 3, 0, s_sweets),
      ('h2', 0, 0, s_timer), ('h2', 1, 0, s_guards), ('h2', 2, 0, s_conman), ('h2', 3, 0, s_empty),
      ('h3', 0, 0, s_name), ('h3', 1, 0, s_serpent),
      ('k1', 0, 0, s_birth), ('k1', 0, 7, s_map_saigon), ('k1', 1, 0, s_flags),
      ('k2', 0, 0, s_gems), ('k2', 0, 7, s_backpackers), ('k2', 1, 0, s_drink), ('k2', 1, 4, s_passports),
      ('k3', 0, 0, s_map_dots), ('k3', 0, 5, s_counter), ('k3', 1, 0, s_beach), ('k3', 1, 9, s_headline),
      ('k4', 0, 0, s_poison), ('k4', 0, 10, s_cuffs), ('k4', 1, 0, s_bars),
      ('t1', 0, 0, s_hourglass), ('t1', 1, 0, s_door),
      ('t2', 0, 0, s_route), ('t2', 0, 7, s_extradition_doc), ('t2', 1, 0, s_stamp),
      ('t3', 0, 0, s_blueprint), ('t3', 1, 0, s_pagal),
      ('j1', 0, 0, s_carroad), ('j1', 0, 6, s_gate_arrive), ('j1', 1, 0, s_speech), ('j1', 1, 6, s_tray),
      ('g1', 0, 0, s_guard), ('j2', 0, 0, s_gate_open), ('j2', 1, 0, r_clapper_intro := None)]
P1 = [(a, b, c, f, {}) for a, b, c, f in P1[:-1]] + [('j2', 1, 0, r_big, dict(txt='FILM SE KAM NAHI', col=SOD, bg=(0.04, 0.03, 0.02), _name='s_film'))]
G = dict
REST_SHOTS = [
 ('c1', 0, 0, r_day_tihar, G(txt='SUNDAY')), ('c1', 1, 0, r_gate_drive, G()), ('c1', 2, 0, r_two_men, G()), ('c1', 2, 'mithai', r_sweets_macro, G()),
 ('c1', 3, 0, r_office, G()), ('c1', 4, 0, r_distribute, G()), ('c1', 5, 0, r_sweets_macro, G(pills=True, txt='NEEND KI GOLIYAN')),
 ('c1', 6, 0, r_sleep, G()), ('c1', 7, 0, r_gate_guards, G()), ('c1', 8, 0, r_tape, G()), ('c1', 9, 0, r_walkout, G()),
 ('c1', 10, 0, r_timer20, G()), ('c1', 11, 0, r_car_away, G()), ('c1', 12, 0, r_hours, G()), ('c1', 13, 0, r_empty_road, G()),
 ('c1', 14, 0, r_question, G()), ('c1', 15, 0, r_cell, G(txt='10 SAAL')), ('c1', 16, 0, r_cell, G(gems=True, txt='RISHWAT')),
 ('c1', 17, 0, r_cell, G(tv=True, guest=True)), ('c1', 18, 0, r_gifts, G()), ('c1', 19, 0, r_snake_text, G(txt='CHAALAAK CHAAL')),
 ('c1', 20, 0, r_globe, G(txt='SAZA KHATAM?')), ('c1', 20, 'jahan', r_words, G(words=('THAILAND', 'MAUT KI SAZA?'), cols=[WHITE, RED], bg=(0.06, 0.01, 0.01))),
 ('c1', 21, 0, r_hourglass, G(txt='20 SAAL')), ('c1', 22, 0, r_words, G(words=('BHAAGO', 'PAKDE JAAO', 'SAZA BADHE'), cols=[WHITE, SOD, RED])),
 ('c2', 0, 0, r_alert, G()), ('c2', 1, 0, r_checkpoint, G()), ('c2', 2, 0, r_lineup, G()), ('c2', 3, 0, r_news, G(head='TOTAL\nCOLLAPSE', big='"TOTAL COLLAPSE"')),
 ('c2', 4, 0, r_person, G(kind='police', txt='BOMBAY POLICE', txt2='INSPECTOR MADHUKAR ZENDE')), ('c2', 5, 0, r_cuffs_year, G(txt='1971')),
 ('c2', 6, 0, r_bike, G(txt='PANVEL')), ('c2', 7, 0, r_globe, G(a='BOMBAY', b='GOA', hi=('India',), lat=(22, 16), lon=(74, 74), dist=(10, 8), txt='GOA')),
 ('c2', 8, 0, r_bike, G(goa=True)), ('c2', 9, 0, r_globe, G(a='GOA', b='AMERICA', hi=('India', 'United States of America'), lat=(30, 40), lon=(60, -10), dist=(16, 22), txt='AMERICA', col=TEAL)),
 ('c2', 10, 0, r_phone, G()), ('c2', 11, 0, r_globe, G(a='BOMBAY', b='PANAJI', hi=('India',), lat=(19, 16), lon=(74, 74), dist=(9, 7.5), txt='TELEGRAPH OFFICE')),
 ('c2', 11, 'Porvorim', r_resto, G(mode='wide', txt='PORVORIM, GOA', ty=-0.42)),
 ('c2', 12, 0, r_resto, G(mode='wide', txt='6 APRIL 1986 · 10:30 PM', ty=-0.42)), ('c2', 13, 0, r_birthday_callback, G()),
 ('c2', 14, 0, r_resto, G(mode='arrive')), ('c2', 15, 0, r_glasses, G()), ('c2', 16, 0, r_resto, G(mode='side', zx='walk')),
 ('z', 0, 0, r_resto, G(mode='close', zx='stand')),
 ('c3', 0, 0, r_resto, G(mode='close', zx='stand', txt='"WHO CHARLES?"')), ('z', 1, 0, r_person, G(kind='civil', txt2='1971')),
 ('c3', 1, 0, r_resto, G(mode='close', zx='stand', txt='RASSI')), ('c3', 2, 0, r_resto, G(mode='side', txt='DAVID HALL')),
 ('c3', 3, 0, r_clapper, G()), ('c3', 4, 0, r_snake_cage, G()), ('c3', 5, 0, r_big, G(txt='TWIST')),
 ('c3', 6, 0, r_big, G(txt='+10 SAAL', tihar_bg=True)), ('c3', 7, 0, r_hourglass, G(txt='TIME LIMIT KHATAM', p0=0.8, p1=1.0)),
 ('c3', 8, 0, r_release_1997, G()), ('c3', 9, 0, r_docs_fade, G()),
 ('c3', 10, 0, r_globe, G(a='DELHI', b='PARIS', hi=('India', 'France'), lat=(30, 40), lon=(70, 40), dist=(16, 19), txt='FRANCE', plane=True, col=TEAL)),
 ('c3', 11, 0, r_paris, G()), ('c3', 12, 0, r_snake_text, G(txt='BACH NIKLA?', coil=0.0)),
 ('c3', 13, 0, r_globe, G(a='PARIS', b='KATHMANDU', hi=('France', 'Nepal'), lat=(40, 30), lon=(40, 80), dist=(19, 15), txt='2003', plane=True)),
 ('c3', 14, 0, r_casino, G(txt='KATHMANDU · CASINO')), ('c3', 15, 0, r_news, G(head='KATHMANDU', header='HIMALAYAN TIMES')),
 ('c3', 16, 0, r_casino, G(police=True)), ('c3', 17, 0, r_gavel, G(txt='UMRQAID', sub='2004')),
 ('c3', 18, 0, r_gavel, G(txt='20 SAAL', sub='2014')), ('c3', 19, 0, r_words, G(words=('NEPAL MEIN UMRQAID', '= 20 SAAL'), cols=[WHITE, RED], jail=False)),
 ('c3', 20, 0, r_ecg, G()), ('c3', 21, 0, r_court, G()), ('c3', 22, 0, r_bar95, G()),
 ('c3', 23, 0, r_globe, G(a='KATHMANDU', b='DOHA', hi=('Nepal', 'France', 'Qatar'), lat=(28, 38), lon=(80, 35), dist=(15, 20), txt='23 DEC 2022', txt2='DEPORT', plane=True, col=TEAL, extra=(('DOHA', 'PARIS'),))),
 ('c3', 24, 0, r_x_nepal, G()), ('c3', 25, 0, r_big, G(txt='43 SAAL', col=SOD, sub='JAILON MEIN')),
 ('c3', 26, 0, r_all_arcs, G()), ('c3', 27, 0, r_person, G(kind='civil', txt='INSPECTOR ZENDE · 2022', txt2='"KHATARNAK"')),
 ('c3', 28, 0, r_final_tray, G()),
]
END_FN = r_end

def word_time(sid, si, wi):
    s = SENT[(sid, si)]
    if isinstance(wi, str):
        for k, w in enumerate(s['words']):
            if w['w'].lower().strip('.,"?!:').startswith(wi.lower()): wi = k; break
        else: wi = 0
    return s['words'][min(wi, len(s['words']) - 1)]['t0'], wi
SHOTS = []
for sid, si, wi, fn, kw in P1 + REST_SHOTS:
    t, wi2 = word_time(sid, si, wi)
    SHOTS.append([max(0.0, t - (0.12 if wi2 else 0.22)), fn, kw, sid])
SHOTS[0][0] = 0.0
last = TL['sents'][-1]
SHOTS.append([last['t_end'] + 0.25, END_FN, {}, 'end'])
SHOTS.sort(key=lambda x: x[0])
ST = [s[0] for s in SHOTS] + [TOTAL]
NAMES = [(s[2].get('_name') or s[1].__name__) for s in SHOTS]
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'json':
    json.dump([dict(name=NAMES[i], t0=ST[i], t1=ST[i + 1]) for i in range(len(SHOTS))], open('shots.json', 'w'), indent=0)
    print('shots', len(SHOTS), 'avg len', round(TOTAL / len(SHOTS), 2)); sys.exit(0)
DOOR_MAUT = None
for w in SENT[('t1', 1)]['words']:
    if w['w'].lower().startswith('maut'): DOOR_MAUT = w['t0']

# ---------------- captions ----------------
CRIME = ('qatl', 'maut', 'zeher', 'laash', 'khatarnak', 'bikini', 'killer', 'behosh', 'umrqaid', 'rishwat', 'jailbreak', 'jurm')
CAPF = font('Anton-Regular.ttf', 60 * OSC)
_cd = ImageDraw.Draw(Image.new('RGB', (10, 10)))
def caption(arr, t):
    s = None
    for x in TL['sents']:
        if x['t0'] - 0.1 <= t < x['t_end']: s = x; break
    if s is None: return
    words = s['words']; chunks = []; cur = []
    for w in words:
        test = ' '.join(x['w'] for x in cur + [w])
        if cur and (_cd.textlength(test, font=CAPF) > 1560 * OSC or len(cur) >= 8): chunks.append(cur); cur = [w]
        else: cur.append(w)
    if cur: chunks.append(cur)
    ch = chunks[0]
    for c in chunks:
        if t >= c[0]['t0'] - 0.05: ch = c
    base = (255, 214, 60) if s['sid'] == 'g1' else ((110, 215, 255) if s['sid'] == 'z' else (240, 236, 228))
    band = Image.fromarray(arr[OUT_H - BAR:]); dr = ImageDraw.Draw(band, 'RGBA')
    line = ' '.join(x['w'] for x in ch); tw = dr.textlength(line, font=CAPF)
    x = OUT_W / 2 - tw / 2; y = BAR / 2 + 2 * OSC; O = OSC
    a = clamp((t - s['t0'] + 0.1) / 0.15) * (1 - clamp((t - s['t_end'] + 0.15) / 0.15))
    for wi_, w in enumerate(ch):
        nxt_t = ch[wi_ + 1]['t0'] if wi_ + 1 < len(ch) else w['t1'] + 0.05
        clean = ''.join(c for c in w['w'].lower() if c.isalpha())
        col = (225, 35, 40) if any(clean.startswith(k) for k in CRIME) else base
        spoken = t >= w['t0']; current = w['t0'] <= t < nxt_t
        ww = dr.textlength(w['w'], font=CAPF)
        if current:
            dr.rounded_rectangle([x - 8 * O, y - 40 * O, x + ww + 8 * O, y + 38 * O], 10 * O, fill=(40, 40, 46, int(230 * a)))
            dr.rectangle([x - 2 * O, y + 34 * O, x + ww + 2 * O, y + 39 * O], fill=(255, 152, 42, int(255 * a)) if col != (225, 35, 40) else (225, 35, 40, int(255 * a)))
        c2 = col if spoken else tuple(int(c * 0.55 + 10) for c in col)
        dr.text((x, y), w['w'], font=CAPF, fill=c2 + (int(255 * a),), anchor='lm')
        x += ww + dr.textlength(' ', font=CAPF)
    arr[OUT_H - BAR:] = np.asarray(band)

def frame(t, fi=0):
    i = max(k for k in range(len(SHOTS)) if ST[k] <= t) if t >= 0 else 0
    t0, fn, kw, sid = SHOTS[i]; t1 = ST[i + 1]; lt = t - t0; d = t1 - t0
    sc = Scene(); sc.time = t; random.seed(i)
    kw = {k: v for k, v in kw.items() if not k.startswith('_')}
    if fn is s_door: fn(sc, lt, d, tm=(DOOR_MAUT - t0) if DOOR_MAUT else None)
    else: fn(sc, lt, d, **kw)
    fade = 1.0
    if lt < 0.12 and i > 0: fade *= 0.35 + 0.65 * (lt / 0.12)
    if t < 0.6: fade *= t / 0.6
    if t > TOTAL - 1.2: fade *= clamp((TOTAL - t) / 1.2)
    sc.fade = fade
    arr = render(sc, fi).copy()
    caption(arr, t)
    return arr

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'still':
        for ts in sys.argv[2:]:
            Image.fromarray(frame(float(ts))).save(f'qc/still_{float(ts):.2f}.jpg', quality=85)
    elif mode == 'sheet':
        idx = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(len(SHOTS))
        ims = []
        for i in idx:
            tt = ST[i] + min(1.6, (ST[i + 1] - ST[i]) * 0.6)
            ims.append(Image.fromarray(frame(tt)).resize((640, 360)))
        cols = 4; rows = (len(ims) + cols - 1) // cols
        Wd = Image.new('RGB', (640 * cols, 360 * rows))
        for k, im in enumerate(ims): Wd.paste(im, ((k % cols) * 640, (k // cols) * 360))
        Wd.save(sys.argv[3] if len(sys.argv) > 3 else 'qc/sheet_shots.jpg', quality=78); print('sheet', len(ims))
    else:
        f0, f1, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        crf = os.environ.get('CRF', '22')
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OUT_W}x{OUT_H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', os.environ.get('PRESET', 'veryfast'), '-crf', crf, '-threads', os.environ.get('X264_THREADS', '0')] + (['-maxrate', os.environ['MAXRATE'], '-bufsize', os.environ.get('BUFSIZE', '90M')] if os.environ.get('MAXRATE') else []) + ['-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        t0 = time.time()
        for fi in range(f0, f1):
            p.stdin.write(frame(fi / FPS, fi).tobytes())
            if (fi - f0) % 300 == 299: print(f'{out}: {fi - f0 + 1}/{f1 - f0} frames, {(fi - f0 + 1) / (time.time() - t0):.2f} fps', flush=True)
        p.stdin.close(); p.wait()
        print(f'DONE {out} {(f1 - f0) / (time.time() - t0):.2f} fps', flush=True)
