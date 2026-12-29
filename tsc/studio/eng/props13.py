# crop circle kit: saucer, alien, 2D wheat that bends, plank on a rope, wire loop cap, magnifier, odometer
from props12 import *
import props as _pp
import math,random
def saucer(c,s=1,t=0,beam=0,al=1.,drv=None,H=3.):
    k=Cv(c);c.save();c.scale(s,s)
    if beam>0:
        p=skia.Path();p.moveTo(-.35,-.12);p.lineTo(.35,-.12);p.lineTo(1.05,-H);p.lineTo(-1.05,-H);p.close()
        sh=skia.GradientShader.MakeLinear([(0,0),(0,-H)],[skia.Color(210,255,150,int(190*beam)),skia.Color(210,255,150,int(40*beam))]);c.drawPath(p,skia.Paint(AntiAlias=True,Shader=sh))
    k.oval(0,.20,.46,.42,'#bfeaf5',.045)
    if drv:c.save();c.translate(0,.16);drv(c);c.restore()
    k.oval(-.16,.38,.09,.13,'#ffffff',0)
    p=k.path([(-1.15,.02),(-.62,.20),(0,.25),(.62,.20),(1.15,.02),(.55,-.17),(0,-.22),(-.55,-.17)],'#b8c4d6',.05);k.shade(p,.10,0,45)
    k.line([(-1.02,.02),(-.5,-.05),(0,-.07),(.5,-.05),(1.02,.02)],.030)
    for i in range(6):
        q=-.80+.32*i;on=(int(t*6)+i)%3==0;k.oval(q,-.055-.05*math.cos(q*1.6)+.02,.070,.055,'#fff27a' if on else '#ff7a5a',.026)
    c.restore()
def alien(c,S=.6,t=0,seed=0,expr='happy',talk=0,arms=None,look=0,body=1):
    """origin at the neck; green, big head"""
    k=Cv(c);c.save();c.scale(S,S);G='#8fdc5a'
    if body:
        for sd in(-1,1):
            u,v=(arms or {}).get('l' if sd<0 else 'r',(.34,-.30));P=[(sd*.12,-.12),(sd*(u*.7+.05),v*.5-.12),(sd*u,v)];k.line(P,.12);k.line(P,.07,G);k.oval(sd*u,v,.055,.055,G,.03)
        k.path([(-.14,0),(.14,0),(.20,-.42),(-.20,-.42)],'#5a6fd0',.045)
    for sd in(-1,1):b=.03*math.sin(t*7+sd+seed);k.line([(sd*.14,.62),(sd*.22+b,.84)],.05);k.oval(sd*.22+b,.86,.055,.055,'#ffd23f',.03)
    p=k.path([(0,-.02),(.22,.10),(.36,.38),(.30,.62),(0,.72),(-.30,.62),(-.36,.38),(-.22,.10)],G,.05);k.shade(p,.10,0,35)
    bl=(t*1.1+seed*.37)%3.1<.12
    for sd in(-1,1):
        c.save();c.translate(sd*.155+.02*look,.38);c.rotate(-sd*22);k.oval(0,0,.115,.02 if bl else .155,'#1c2030',.02)
        if not bl:k.oval(-.03,.06,.034,.044,'#ffffff',0)
        c.restore()
    if talk:o,r=_pp.LIP(t);mouth(k,0,.14,.11,.10,o,r,.022,.4)
    elif expr=='shock':k.oval(0,.13,.045,.06,'#7a2430',.026)
    else:k.line([(-.09,.16),(0,.115),(.09,.16)],.030)
    c.restore()
def stalk(c,h=.85,bend=0,seed=0,t=0,n=7,s=1.):
    """a tuft of green-gold wheat, bend 0 upright .. 1 flat to the right"""
    r=random.Random(seed);k=Cv(c)
    for i in range(n):
        x=(i-(n-1)/2)*.055*s+r.uniform(-.02,.02);H=h*r.uniform(.85,1.1)*s;a=max(-.2,min(1.52,bend*1.5+.05*math.sin(t*2+i+seed)*(1-bend)+r.uniform(-.08,.08)*(1-.5*bend)));cc=r.choice(('#b4cf55','#d6d458','#9cc048')) if bend<.5 else r.choice(('#f0d060','#e2c050','#f6dc7c'))
        P=[(x+H*q*math.sin(a*min(1,q*2.2)),max(.012,H*q*math.cos(a*min(1,q*2.2)))) for q in(0,.25,.5,.75,.86)];k.line(P,.032*s);k.line(P,.016*s,cc)
        ex,ey=P[-1];c.save();c.translate(ex,ey);c.rotate(-math.degrees(a));k.path([(0,-.02*s),(.034*s,.05*s),(.02*s,.13*s),(0,.17*s),(-.02*s,.13*s),(-.034*s,.05*s)],cc,.014*s);c.restore()
def board(c,w=1.1,hl=None,hr=None):
    """plank on the ground, origin its middle; ropes to the hands"""
    k=Cv(c)
    for q,h in((-w*.46,hl),(w*.46,hr)):
        if h:k.line([(q,.03),h],.045);k.line([(q,.03),h],.024,'#e8d2a0')
    p=k.path([(-w/2,.055),(w/2,.055),(w/2,-.055),(-w/2,-.055)],'#b9824e',.036,True,False);k.line([(-w*.4,.012),(w*.3,.012)],.012,'#8a5a30');k.line([(-w*.2,-.022),(w*.42,-.022)],.012,'#8a5a30');[k.oval(q,.0,.022,.022,'#5a3a24',.01) for q in(-w*.46,w*.46)]
def plk(k,u,v,a=78,L=1.35):
    """plank carried upright in a hand"""
    c=k.c;c.save();c.translate(u,v);c.rotate(a);k.path([(-L/2,.07),(L/2,.07),(L/2,-.07),(-L/2,-.07)],'#b9824e',.036,True,False);k.line([(-L*.4,.015),(L*.3,.015)],.012,'#8a5a30');P=[(-L*.46,.05),(-L*.2,.30),(L*.2,.30),(L*.46,.05)];k.line(P,.040,INK,True);k.line(P,.020,'#e8d2a0',True);c.restore()
def wireloop(c,s=1):k=Cv(c);k.line([(0,.30*s),(.02*s,.16*s),(0,.09*s)],.040*s);k.line([(0,.30*s),(.02*s,.16*s),(0,.09*s)],.020*s,'#e8ecf2');k.oval(0,0,.09*s,.09*s,None,.050*s);k.oval(0,0,.09*s,.09*s,None,.026*s,col('#e8ecf2'))
def magn(k,u,v,s=1):k.line([(u,v-.10*s),(u,v+.08*s)],.075*s);k.line([(u,v-.10*s),(u,v+.08*s)],.040*s,'#7a4a2a');k.oval(u,v+.24*s,.155*s,.155*s,'#cfeef8',.060*s);k.oval(u-.05*s,v+.29*s,.035*s,.05*s,'#ffffff',0)
def odo(c,v,s=1,t=0):
    """odometer rolling fast: only digits turning"""
    k=Cv(c);c.save();c.scale(s,s);k.oval(0,.0,.92,.62,'#2b2f3a',.06);k.oval(0,0,.84,.54,'#f7f3e6',.02)
    for i in range(9):a=math.pi*(1.08-.145*i);k.line([(.66*math.cos(a),.44*math.sin(a)),(.78*math.cos(a),.51*math.sin(a))],.03)
    a=math.pi*(.95-.85*min(1,.5+.5*math.sin(t*5)));k.line([(0,-.05),(.56*math.cos(a),.38*math.sin(a))],.055,'#e8432f');k.oval(0,-.05,.06,.06,'#2b2f3a',.01)
    k.path([(-.46,-.14),(.46,-.14),(.46,-.38),(-.46,-.38)],'#1d2029',.03,True,False)
    for j in range(4):
        q=v*(.7*3**j);d=int(q)%10;f=q%1;c.save();c.clipRect(skia.Rect.MakeLTRB(-.43+.22*j,-.37,-.22+.22*j,-.15));_pp.ch.text(c,str(d),-.325+.22*j,-.26+.24*f,.22,'#ffffff');_pp.ch.text(c,str((d+1)%10),-.325+.22*j,-.50+.24*f,.22,'#ffffff');c.restore()
    c.restore()
def mugb(k,u,v,s=1):k.oval(u+.10*s,v+.02*s,.055*s,.075*s,None,.050*s);k.oval(u+.10*s,v+.02*s,.055*s,.075*s,None,.024*s,col('#dfe8ee'));k.path([(u-.09*s,v+.12*s),(u+.09*s,v+.12*s),(u+.08*s,v-.12*s),(u-.08*s,v-.12*s)],'#c8803a',.034*s,True,False);[k.oval(u+q*s,v+.13*s,.05*s,.04*s,'#fffaf0',.018*s) for q in(-.06,.0,.06)]
def ringic(c,r=.2,kind=0,s=1):
    k=Cv(c);cc='#f6dc7c';k.oval(0,0,r*1.55,r*1.30,'#7ab040',.035)
    if kind%3==0:k.oval(0,0,r*.5,r*.42,cc,0);k.oval(0,0,r,r*.84,None,r*.18,col(cc))
    elif kind%3==1:[k.oval(r*.8*math.cos(a),r*.66*math.sin(a),r*.24,r*.2,cc,0) for a in np.arange(5)*1.2566];k.oval(0,0,r*.4,r*.34,cc,0)
    else:k.oval(-r*.55,0,r*.42,r*.35,cc,0);k.oval(r*.6,0,r*.28,r*.24,cc,0);k.line([(-r*.5,0),(r*.6,0)],r*.14,cc)
