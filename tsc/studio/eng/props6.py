# 2D props, batch 3: mail boat, waves with a face, letters, bottle buoy, spoon, stone, icons ...  uses Cv, col, puffin etc from stkit3 namespace
import math,numpy as np,skia
from props5 import *
from props5 import Cv,eye,mouth,LIP
def _c(h):h=h.lstrip('#');return skia.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),255)
def letter(k,u,v,s=1,a=0,seal=1):
    c=k.c;c.save();c.translate(u,v);c.rotate(a);c.scale(s,s);k.path([(-.28,.18),(.28,.18),(.28,-.18),(-.28,-.18)],'#fffaf0',.034,True,False);k.line([(-.26,.16),(0,-.03),(.26,.16)],.026);seal and k.oval(0,-.03,.055,.055,'#d8343a',.018);c.restore()
def mboat(c,s=1,open_=0,item=None,blad=0,a=0,sail=0,words=0,wc='#c98f52'):
    """little wooden St Kilda mail boat, side view, waterline at y=0"""
    c.save();c.rotate(a);c.scale(s,s);k=Cv(c)
    if blad:
        k.line([(-.55,.20),(-.78,.34),(-.92,.42)],.045);k.line([(-.55,.20),(-.78,.34),(-.92,.42)],.020,'#e8dcc0');k.oval(-1.10,.46,.27,.25,'#e8c7a8',.045);k.path([(-.90,.40),(-.82,.46),(-.82,.34)],'#c9a07c',.026,True,False);k.oval(-1.18,.55,.07,.05,'#fff4e6',0)
    if sail:k.line([(.05,.2),(.05,1.05)],.07);k.line([(.05,.2),(.05,1.05)],.034,'#8a5a34');k.path([(.10,1.02),(.62,.52),(.10,.40)],'#fffaf0',.036,True,False)
    if item and open_:c.save();c.translate(-.05,.30);item(k);c.restore()
    k.path([(-.72,.22),(.62,.22),(.92,.38),(.70,-.02),(.50,-.16),(-.50,-.16),(-.70,-.02)],wc,.048,True,False);k.line([(-.66,.04),(.76,.06)],.020,'#8f5f30')
    k.path([(-.36,.22),(.30,.22),(.30,.30),(-.36,.30)],'#a9743a',.034,True,False)
    if open_:c.save();c.translate(-.36,.30);c.rotate(110*open_);k.path([(0,0),(.66,0),(.66,.07),(0,.07)],'#a9743a',.034,True,False);c.restore()
    k.path([(-.66,.20),(-.60,.20),(-.58,.02),(-.64,.0)],'#ffffff',0,True,False) if False else None
    c.restore()
def hatch(c,s=1,q=1):
    """top view of the lid with the two carved words; q = how much is carved"""
    c.save();c.scale(s,s);k=Cv(c);k.path([(-.95,.50),(.95,.50),(.95,-.50),(-.95,-.50)],'#c98f52',.05,True,False)
    [k.line([(-.90,y),(-.3,y+.02),(.4,y-.015),(.90,y+.01)],.014,'#a9743a') for y in(.36,.05,-.33)];[k.oval(x,y,.035,.035,'#6b7682',.016) for x in(-.86,.86) for y in(-.41,.41)]
    f=skia.Font(skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()),.31);p=skia.Paint(Color=_c('#4a2a14'),AntiAlias=True);c.scale(1,-1)
    T=('PLEASE','OPEN');n=int(round(q*10));a=T[0][:n];b=T[1][:max(0,n-6)];w=[f.measureText(x) for x in T];c.drawString(a,-w[0]/2,-.07,f,p);c.drawString(b,-w[1]/2,.35,f,p);c.restore()
def buoy(c,s=1,a=0,bottle=1):
    c.save();c.rotate(a);c.scale(s,s);k=Cv(c);k.oval(0,.10,.52,.22,'#fffaf0',.050)
    for x0,x1 in((-.50,-.34),(-.10,.10),(.34,.50)):k.path([(x0,.0),(x1,-.0),(x1*.92,.20),(x0*.92,.20)],'#e0403a',.020)
    k.oval(0,.16,.27,.085,'#3f8fb5',.036)
    if bottle:c.save();c.translate(.0,.24);c.rotate(-24);bott(k);c.restore()
    c.restore()
def bott(k,s=1,note=1):
    c=k.c;c.save();c.scale(s,s);p=skia.Paint(Color=skia.Color(150,214,190,190),AntiAlias=True);c.drawRoundRect(skia.Rect.MakeLTRB(-.12,-.10,.12,.34),.05,.05,p);k.path([(-.12,-.10),(.12,-.10),(.12,.30),(.05,.42),(.05,.56),(-.05,.56),(-.05,.42),(-.12,.30)],None,.036,True,False)
    note and (k.path([(-.06,-.04),(.06,-.04),(.06,.24),(-.06,.24)],'#fffaf0',.022,True,False),[k.line([(-.03,.18-.06*j),(.03,.18-.06*j)],.012) for j in range(4)]);k.path([(-.045,.54),(.045,.54),(.045,.64),(-.045,.64)],'#a9743a',.024,True,False);c.restore()
def pcap(k,x,y,s=1):
    """postman cap"""
    c=k.c;c.save();c.translate(x,y);c.scale(s,s);k.path([(-.34,.02),(-.40,.26),(-.20,.36),(.20,.36),(.40,.26),(.34,.02)],'#2f5fa8',.042);k.path([(-.35,.0),(.35,.0),(.34,.10),(-.34,.10)],'#1f3f78',.034,True,False);k.path([(-.32,.0),(.32,.0),(.24,-.10),(-.24,-.10)],'#20242c',.036);k.path([(-.09,.13),(.09,.13),(.09,.25),(-.09,.25)],'#ffd23f',.024,True,False);c.restore()
def wavec(c,t,s=1,expr='happy',talk=0,cap=1,item=None,look=0,salute=0):
    """the ocean as a postman: a wave with a face"""
    c.save();c.scale(s,s);k=Cv(c);w=.04*math.sin(t*3);A='#3f9fd0'
    k.path([(-1.25,-.35),(-.95,.10),(-.72,.70+w),(-.40,1.12+w),(.08,1.22+w),(.46,1.02+w),(.66,.62),(.98,.12),(1.30,-.35)],A,.055);k.path([(-.95,-.2),(-.72,.35),(-.50,.82+w),(-.30,.95+w),(-.52,.4),(-.66,-.2)],'#7cc8e8',0)
    [k.path([(x-.16,y),(x-.08,y+.07),(x,y),(x+.08,y+.07),(x+.16,y)],None,.028,False,True,_c('#e6f6fd')) for x,y in((-.62,.02),(.60,.0),(.05,-.12))]
    for sd in(-1,1):
        a=salute if sd>0 else 0;q=.06*math.sin(t*4+sd)
        L=[(sd*.70,.42),(sd*(.98-.1*a),.44+.25*a+q),(sd*(1.12-.62*a),.58+.55*a+q)];k.line(L,.24);k.line(L,.165,A);k.oval(*L[2],.13,.12,A,.036)
        if item and sd<0:c.save();c.translate(*L[2]);item(k);c.restore()
    o,rd=LIP(t) if talk else (0,0);[eye(k,sd*.19+.03*look,.72+w,.115*(1.2 if expr=='shock' else 1),look*.7,0,.45 if expr=='smug' else 0,(t%3)<.1,expr=='joy',.030) for sd in(-1,1)];mouth(k,.02*look,.45+w,.15,.20,o if talk else .35 if expr=='joy' else 0,rd,.030,.8);[k.oval(sd*.38,.52+w,.075,.045,'#ff9fb5',0) for sd in(-1,1)]
    [k.oval(x,y+w,.09,.075,'#ffffff',.026) for x,y in((-.42,1.12),(-.26,1.22),(.46,1.03),(.34,1.14))];cap and pcap(k,.02,1.10+w,1.12);c.restore()
def cross(c,s=1):k=Cv(c);k.line([(-.3*s,-.3*s),(.3*s,.3*s)],.17*s);k.line([(-.3*s,.3*s),(.3*s,-.3*s)],.17*s);k.line([(-.3*s,-.3*s),(.3*s,.3*s)],.10*s,'#e0303a');k.line([(-.3*s,.3*s),(.3*s,-.3*s)],.10*s,'#e0303a')
def tick(c,s=1,cc='#4fae40'):k=Cv(c);k.oval(0,0,.30*s,.30*s,cc,.05*s);k.line([(-.14*s,0),(-.04*s,-.12*s),(.16*s,.14*s)],.085*s,'#ffffff')
def bubble(K,x,y,z,fn,s=1,side=-1,tail=1):
    def dr(c):
        k=Cv(c);c.scale(s,s);k.oval(0,0,.62,.42,'#ffffff',.040)
        if tail:k.path([(side*.30,-.32),(side*.56,-.62),(side*.10,-.40)],'#ffffff',.034,True);k.oval(0,0,.58,.38,'#ffffff',0)
        fn(c)
    K.X(x,y,z,dr,tol=2.)
def bulb(c,s=1):k=Cv(c);k.oval(0,.05*s,.20*s,.20*s,'#ffe28a',.04*s);k.path([(-.09*s,-.13*s),(.09*s,-.13*s),(.07*s,-.27*s),(-.07*s,-.27*s)],'#c4ccd4',.03*s,True,False);[k.line([(.28*s*math.cos(a),.05*s+.28*s*math.sin(a)),(.38*s*math.cos(a),.05*s+.38*s*math.sin(a))],.04*s,'#ffd23f') for a in np.linspace(0,math.pi,6)]
def qmark(c,s=1,cc='#ffd23f'):k=Cv(c);P=[(-.09*s,.10*s),(-.04*s,.18*s),(.06*s,.18*s),(.09*s,.08*s),(.01*s,.0),(.0,-.07*s)];k.line(P,.075*s);k.line(P,.036*s,cc);k.oval(0,-.17*s,.03*s,.03*s,cc,.02*s)
def sship(c,s=1,a=0,kind='sail',t=0,smk=1):
    """ship, waterline at y=0: kind sail (wooden three master) or steam or gun (modern)"""
    c.save();c.rotate(a);c.scale(s,s);k=Cv(c)
    if kind=='sail':
        for x,h in((-.95,2.3),(0,2.7),(.95,2.2)):
            k.line([(x,.3),(x,h)],.09);k.line([(x,.3),(x,h)],.045,'#7a4f2e')
            for z0,z1,w in((.62,1.22,.44),(1.32,h-.35,.34)):b=.10+.03*math.sin(t*2+x);k.path([(x-w,z1),(x+w,z1),(x+w+b,(z0+z1)/2),(x+w,z0),(x-w,z0),(x-w+b,(z0+z1)/2)],'#fffaf0',.040)
            k.path([(x,h),(x+.32,h-.05+.03*math.sin(t*8)),(x,h-.16)],'#d8343a',.024,True,False)
        k.path([(-1.75,.62),(-1.35,.42),(1.35,.42),(1.95,.70),(1.55,.0),(1.30,-.35),(-1.30,-.35),(-1.62,.0)],'#8a5a34',.055);k.line([(-1.55,.22),(1.62,.26)],.06,'#e0b84a');[k.oval(x,.05,.075,.075,'#3a2618',.020) for x in np.linspace(-1.1,1.1,6)]
    elif kind=='steam':
        k.path([(-1.6,.55),(1.5,.55),(1.85,.75),(1.55,-.35),(-1.40,-.35)],'#2b3036',.055,True,False);k.line([(-1.5,.12),(1.62,.16)],.10,'#c8433a');k.path([(-.95,.55),(.75,.55),(.65,1.0),(-.85,1.0)],'#f3ead6',.045,True,False);[k.oval(x,.78,.08,.08,'#8fc3d6',.024) for x in(-.55,-.15,.25)];k.path([(-.28,1.0),(.12,1.0),(.08,1.72),(-.22,1.72)],'#e0a83a',.045,True,False);k.line([(-.26,1.52),(.10,1.52)],.10,'#2b3036')
        if smk:[k.oval(-.08-.42*q,1.95+.9*q,.13+.26*q,.12+.22*q,'#e6e2da',.030*(1-q)+.004) for q in [((t*.35+j/6)%1) for j in range(6)]]
    else:
        k.path([(-1.9,.50),(1.7,.50),(2.25,.72),(1.75,-.35),(-1.75,-.35)],'#8a97a6',.055,True,False);k.path([(-.8,.50),(.55,.50),(.35,1.15),(-.6,1.15)],'#a3afbc',.045,True,False);k.path([(-.4,1.15),(.15,1.15),(.08,1.55),(-.32,1.55)],'#8a97a6',.04,True,False);k.line([(-.12,1.55),(-.12,2.1)],.05);k.path([(.75,.50),(1.2,.50),(1.12,.78),(.82,.78)],'#6f7c8b',.04,True,False);k.line([(1.05,.70),(1.62,.86)],.10);k.line([(1.05,.70),(1.62,.86)],.05,'#6f7c8b');[k.oval(x,.86,.06,.06,'#cfe9f7',.02) for x in(-.45,-.12,.2)]
    c.restore()
def spoon(c,s=1,a=0,expr=None,talk=0,t=0,legs=0,walk=0,num=0,fancy=0,arms=0,look=0):
    """teaspoon standing up; bowl on top. origin at the foot"""
    c.save();c.rotate(a);c.scale(s,s);k=Cv(c);A='#c9d2db' if not fancy else '#ffd76a';h0=.18 if legs else 0
    if legs:
        for sd in(-1,1):q=.10*math.sin(walk*1+(0 if sd<0 else math.pi)) if walk else 0;k.line([(sd*.045,h0+.05),(sd*.06+q,.02)],.055);k.path([(sd*.06+q-.05,.0),(sd*.06+q+.07,.0),(sd*.06+q+.05,.06),(sd*.06+q-.05,.05)],'#e0403a',.020)
    if arms:
        for sd in(-1,1):q=arms*(.16+.05*math.sin(t*10+sd));L=[(sd*.045,h0+.30),(sd*.18,h0+.30+q),(sd*.24,h0+.38+2.2*q)];k.line(L,.050);k.oval(*L[2],.035,.035,'#ffffff',.018)
    k.path([(-.055,h0),(.055,h0),(.04,h0+.55),(-.04,h0+.55)],A,.036);k.oval(0,h0+.80,.225,.30,A,.040);k.oval(.0,h0+.80,.165,.235,'#e6ecf2' if not fancy else '#ffe9a8',.0);k.path([(-.12,h0+.86),(-.07,h0+.98),(.0,h0+1.02)],None,.030,False,True,_c('#ffffff'))
    if fancy:k.oval(0,h0+.05,.075,.075,'#e0607a',.024)
    if expr:
        o,rd=LIP(t) if talk else (0,0);[eye(k,sd*.085+.02*look,h0+.86,.062*(1.25 if expr=='shock' else 1),look*.7,0,.45 if expr=='smug' else 0,(t%3)<.1,expr=='joy',.020) for sd in(-1,1)];mouth(k,.015*look,h0+.71,.075,.11,o if talk else .4 if expr in('joy','shock') else 0,rd,.020,.8 if expr!='sad' else -.6)
    if num:k.path([(-.075,h0+.22),(.075,h0+.22),(.075,h0+.40),(-.075,h0+.40)],'#ffe28a',.022,True,False);[k.line([(-.03+.03*j,h0+.27),(-.03+.03*j,h0+.35)],.016) for j in range(1+num%3)]
    c.restore()
def stone(c,s=1,a=0,seed=0,face=0,t=0):
    r=np.random.RandomState(seed);c.save();c.rotate(a);c.scale(s,s);k=Cv(c);n=9;P=[((.20+.07*r.rand())*math.cos(q)*1.15,.17+(.17+.05*r.rand())*math.sin(q)) for q in np.linspace(0,6.283,n+1)[:-1]];cc=['#c9b48f','#b8a07c','#a89a88','#d3bf9c'][seed%4];k.path(P,cc,.036);k.path([(-.12,.24),(-.02,.30),(.10,.26)],None,.026,False,True,_c('#efe0c2'));k.oval(.07,.10,.03,.022,'#8f7a5c',0);k.oval(-.09,.13,.022,.018,'#8f7a5c',0)
    if face:[eye(k,sd*.075,.20,.045,0,0,0,(t%3)<.1,0,.016) for sd in(-1,1)];k.path([(-.05,.10),(0,.075),(.05,.10)],None,.022,False)
    c.restore()
def spark4(c,s=1,cc='#fff6b0'):k=Cv(c);k.path([(0,.20*s),(.045*s,.045*s),(.20*s,0),(.045*s,-.045*s),(0,-.20*s),(-.045*s,-.045*s),(-.20*s,0),(-.045*s,.045*s)],cc,.022*s,True,False)
def afloat(K,x,y,fn,z=0,amp=.05,sp=1.6,ph=0,w=1.1,roll=4,tol=2.,foam=1,dip=.0):
    """anything that floats: bobs, rolls, is cut at the water line and gets a ring of foam"""
    t=K.t;b=amp*math.sin(t*sp*2+ph);r=roll*math.sin(t*sp*1.7+ph+1)
    def dr(c):
        c.save();c.clipRect(skia.Rect.MakeLTRB(-9,.0,9,20));c.translate(0,b-dip);c.rotate(r);fn(c);c.restore()
        if foam:
            k=Cv(c)
            for j in range(9):q=j/8;xx=-w+2*w*q;k.oval(xx,.015*math.sin(t*4+j),.15*w,.045,'#f3fbff',0)
    K.X(x,y,z,dr,tol=tol,sh=0)
