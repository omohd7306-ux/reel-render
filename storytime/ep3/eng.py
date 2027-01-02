import sys, os
sys.path.insert(0,os.environ.get('STLIB','/workspace/skills-lib/sanskarprajapati_claude-2D-animation/skills/2d-animation/scripts'))
import numpy as np, cv2
import toon as t
t.W, t.H = 1280, 720
W, H, FPS = 1280, 720, 24
t.PAL += ["#C8875A"]
SKIN = "#C8875A"
from functools import lru_cache
import fx, act, sfx

@lru_cache(maxsize=None)
def D(name):
    """keyed character drawing / prop"""
    if name != 'P_grab2': im = t.load(f'art/ag_{name}.png', key="#00FF00")
    if name == 'P_grab2':
        im = t.load('art/ag_P_grab.png', key="#00FF00")
        sk = '#C8875A'
        im = t.patch(im, 508, 342, 40, 50, sk)
        im = t.patch(im, 548, 418, 26, 28, sk)
        im = t.stroke(im, [(492,380),(515,420),(545,455),(580,475)], 6)
        for (x,y,r) in [(574,228,58),(708,228,56)]:
            pts=[(x+r*np.cos(a), y+r*np.sin(a)) for a in np.linspace(0,2*np.pi,40)]
            im = t.stroke(im, pts, 6)
        im = t.stroke(im, [(632,222),(641,214),(650,222)], 6)
        im = t.stroke(im, [(516,220),(470,206)], 6); im = t.stroke(im, [(764,220),(800,206)], 6)
        return im
    if name == 'M_wag':   # remove the semi-transparent ghost finger smear
        im = im.copy(); box = im[215:305, 780:860]; m = box[...,3] < .97
        box[m] = 0; im[215:305, 780:860] = box
    return im
def BG(name):
    return t.load(f'art/ag_bg_{name}.png')
def over(b,f,op=1.0): return t.over(b,f,op)
def aff(im, dx=0, dy=0, rot=0, sx=1, sy=None, at=(W/2,H)):
    return t.affine(im, dx, dy, rot, sx, sy, at=at)
def cam(im, cx, cy, z=1.0, rot=0):
    return t.camera(im, cx, cy, z, rot)
def ease(x): return float(t.ease(x))
def track(f, keys):
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if a <= f < b:
            return np.array(va, float) + (np.array(vb, float) - np.array(va,float)) * t.ease((f - a) / (b - a))
    return np.array(keys[0][1] if f < keys[0][0] else keys[-1][1], float)

# mouth places: (patch x, y, rx, ry, rot), (mouth x, y, size)
MOUTH = {
 'P_shock': ((586,340,58,42,-12),(586,342,.62)),
 'P_grab2': ((645,384,44,42,0),(645,386,.55)),
 'P_box':   ((582,292,30,14,0),(582,290,.36)),
 'P_paper': ((578,302,28,13,0),(578,300,.36)),
 'M_wag':   ((548,292,32,20,0),(548,294,.36)),
 'R_deadpan':((765,287,26,10,0),(765,288,.32)),
 'R_smirk': ((768,278,40,20,-8),(766,280,.34)),
 'R_read':  ((765,286,24,10,0),(765,287,.30)),
 'P_phone': ((694,306,52,18,0),(698,308,.34)),
 'R_up':    ((760,290,24,10,0),(760,291,.30)),
}
@lru_cache(maxsize=200)
def talk(name, m):
    im = D(name)
    if m == 'rest' or name not in MOUTH: return im
    (px,py,rx,ry,rot),(mx,my,s) = MOUTH[name]
    sk = skin_of(name)
    if name in ('R_smirk','P_box','P_paper') and m=='flat': m='smile'
    im = t.patch(im, px, py, rx, ry, sk, rot)
    return t.put_mouth(im, m, mx, my, s, skin=sk)
@lru_cache(maxsize=None)
def skin_of(name):
    im = D(name); (px,py,rx,ry,rot),_ = MOUTH[name]
    reg = im[int(py-ry*2.2):int(py+ry*2.2), int(px-rx*1.8):int(px+rx*1.8)]
    c = reg[...,:3][reg[...,3]>.95]; c = c[c.max(1)>.35]
    q = np.round(c*32).astype(int); k = q[:,0]*4096+q[:,1]*64+q[:,2]
    v,n = np.unique(k, return_counts=True); best = v[np.argmax(n)]
    sel = c[k==best].mean(0)
    return '#%02X%02X%02X' % tuple(int(round(x*255)) for x in sel)
