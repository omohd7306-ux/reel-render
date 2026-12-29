# race things: early motor car, stopwatch cup, number card, post bag, dice, potion, tape
import math,numpy as np,skia
from chars import Cv,INK,col
import props2 as _q
from rig import person
def motor(c,pr,x,y,h,t=0,roll=0,col1='#d8402f',ppl=(),z=0,shake=1):
    """open 1900s car, nose = heading. ppl: [(side,'f'|'b',look,kw)]"""
    j=.012*math.sin(t*37)*shake;s=_q.Solid(c,pr,_q.Fr(x,y,h,0,z,j));k=s.k;cr='#f3e6c4';br='#e8b83a';st='#7a4a2c'
    s.box(-.50,.50,-1.05,.95,.42,.56,'#5a3a28')
    s.box(-.52,.52,-1.12,-.98,.56,1.22,col1);s.box(-.52,.52,-.98,-.55,.56,.88,col1);s.box(-.46,.46,-.96,-.56,.88,.96,st)
    s.box(-.52,.52,-.30,-.18,.56,1.12,col1);s.box(-.52,.52,-.18,.18,.56,.84,col1);s.box(-.46,.46,-.17,.17,.84,.92,st)
    s.box(-.50,.50,.52,.60,.56,1.02,col1);s.box(-.34,.34,.60,1.18,.56,.96,col1);s.box(-.36,.36,1.18,1.28,.50,1.00,br)
    def grille():
        if s.P(0,1.3,.75)[2]<s.P(0,1.1,.75)[2]:
            k.path([s.P(a,1.285,b)[:2] for a,b in((-.28,.58),(.28,.58),(.28,.93),(-.28,.93))],'#8a6a2a',.020,True,False);[k.line([s.P(a,1.285,.60)[:2],s.P(a,1.285,.91)[:2]],.018,br) for a in np.linspace(-.20,.20,5)]
    s.q.append((s.P(0,1.30,.75)[2]-.12,grille))
    for sd in(-1,1):
        def lam(sd=sd):q=s.P(sd*.50,1.12,.98);k.line([s.P(sd*.34,1.12,.80)[:2],q[:2]],.05);k.oval(q[0],q[1],.125,.125,br,.032);k.oval(q[0],q[1],.080,.080,'#fff6c8',.016)
        s.q.append((s.P(sd*.52,1.20,.98)[2]-.05,lam))
        for f,r in((-.72,.40),(.92,.40)):
            def d(sd=sd,f=f,r=r):
                P=[s.P(sd*.66,f+r*math.cos(a),r+r*math.sin(a)) for a in np.linspace(0,6.283,24)];Q=[s.P(sd*.56,f+r*math.cos(a),r+r*math.sin(a)) for a in np.linspace(0,6.283,24)]
                k.line([q[:2] for q in Q],.13);k.line([q[:2] for q in P],.135);k.line([q[:2] for q in P],.075,'#f7f1e2');o=s.P(sd*.66,f,r)
                for a in np.linspace(0,6.283,11)[:-1]:e=s.P(sd*.66,f+r*.88*math.cos(a+roll/r),r+r*.88*math.sin(a+roll/r));k.line([o[:2],e[:2]],.050);k.line([o[:2],e[:2]],.024,br)
                k.oval(o[0],o[1],.075,.075,col1,.024)
            s.q.append((s.P(sd*.64,f,r)[2]-.05,d))
            def fend(sd=sd,f=f,r=r):
                A=np.linspace(.35,2.8,9);a_=[s.P(sd*.50,f+.50*math.cos(a),r+.52*math.sin(a))[:2] for a in A];b_=[s.P(sd*.74,f+.50*math.cos(a),r+.52*math.sin(a))[:2] for a in A];k.path(a_+b_[::-1],col1,.030)
            s.q.append((s.P(sd*.62,f,r+.5)[2]-.02,fend))
        s.box(min(sd*.52,sd*.74),max(sd*.52,sd*.74),-.30,.50,.36,.42,'#5a3a28')
    def wheel():
        a,b=s.P(-.22,.55,.96),s.P(-.22,.34,1.22);k.line([a[:2],b[:2]],.055);k.line([a[:2],b[:2]],.024,br);P=[s.P(-.22+.17*math.cos(q),.34+.05*math.sin(q),1.22+.15*math.sin(q))[:2] for q in np.linspace(0,6.283,18)];k.line(P,.055);k.line(P,.022,'#5a3a28')
    s.q.append((s.P(-.22,.42,1.1)[2],wheel))
    F=np.array([math.sin(h),math.cos(h)]);Lf=np.array([-math.cos(h),math.sin(h)])
    for sd,rw,lk,kw in ppl:
        f=.0 if rw=='f' else -.76;p=np.array([x,y])+F*f+Lf*sd
        kk=dict(kw);dg=kk.pop('deg',None);hh=h if dg is None else math.radians(dg)
        s.q.append((s.P(sd,f,1.2)[2],lambda p=p,lk=lk,kk=kk,hh=hh:person(c,pr,lk,float(p[0]),float(p[1]),hh,z=z+.46+j,t=t,sit=True,**kk)))
    s.draw()
def card(c,n=4,s=1):
    """round paddle with a numeral"""
    k=Cv(c);k.line([(0,-.62*s),(0,-.1*s)],.09*s);k.line([(0,-.62*s),(0,-.1*s)],.046*s,'#c98f52');k.oval(0,.18*s,.34*s,.34*s,'#ffffff',.050*s);k.oval(0,.18*s,.27*s,.27*s,'#ffd23f',.018*s)
    P={4:[[(.05,-.02),(.05,.38),(-.14,.10),(.14,.10)]]}[n]
    for L in P:L=[(a*s,b*s) for a,b in L];k.line(L,.095*s,INK,False)
def bagp(k,u,v,s=1):k.path([(u-.18*s,v+.13*s),(u+.18*s,v+.13*s),(u+.20*s,v-.16*s),(u-.20*s,v-.16*s)],'#a8653a',.034*s,True,False);k.path([(u-.18*s,v+.13*s),(u+.18*s,v+.13*s),(u+.15*s,v-.02*s),(u-.15*s,v-.02*s)],'#c07a48',.026*s,True,False);k.oval(u,v-.02*s,.03*s,.03*s,'#ffd23f',.014*s)
def die(c,s=.14,a=0,n=5):
    k=Cv(c);c.save();c.rotate(a);k.path([(-s,-s),(s,-s),(s,s),(-s,s)],'#ffffff',s*.26);D={1:[(0,0)],2:[(-.5,.5),(.5,-.5)],5:[(-.5,.5),(.5,-.5),(0,0),(.5,.5),(-.5,-.5)],3:[(-.5,.5),(.5,-.5),(0,0)]}[n]
    for a_,b_ in D:k.oval(a_*s,b_*s,s*.17,s*.17,'#e8432f',0)
    c.restore()
def potion(k,u,v,s=1,t=0):
    """glass with an odd green drink"""
    k.path([(u-.10*s,v+.16*s),(u+.10*s,v+.16*s),(u+.075*s,v-.13*s),(u-.075*s,v-.13*s)],'#e8f6fa',.032*s,True,False);k.path([(u-.092*s,v+.09*s),(u+.092*s,v+.09*s),(u+.072*s,v-.115*s),(u-.072*s,v-.115*s)],'#8fd83a',0,True,False)
    for j in range(4):q=(t*.8+j*.25)%1;k.oval(u+(-.06+.04*j)*s+.02*math.sin(t*5+j),v+(.12+.30*q)*s,.030*s*(1-q*.4),.030*s*(1-q*.4),'#b8f05a',.012*s)
def dustc(c,t,s=1,seed=0,n=6,al=1.,cc=(236,205,150)):
    """rolling dust cloud"""
    for j in range(n):
        q=(t*.9+j/n+seed*.37)%1;r=(.16+.30*q)*s;a=int(200*al*(1-q)*min(1,q*6));c.drawCircle((-.5+j/(n-1)+.10*math.sin(j*2.3+seed))*s,(.12+.42*q+.10*math.sin(j*1.7))*s,r,skia.Paint(AntiAlias=True,Color=skia.Color(*cc,a)))
def well(c,s=1,t=0):
    """little stone well with a bucket"""
    k=Cv(c);c.save();c.scale(s,s);[(k.line([(q,.3),(q,1.75)],.12,INK,False),k.line([(q,.3),(q,1.75)],.066,'#b57f4a',False)) for q in(-.52,.52)]
    k.line([(-.55,1.35),(.55,1.35)],.12);k.line([(-.55,1.35),(.55,1.35)],.066,'#d8a868');b=.98+.05*math.sin(t*2);k.line([(0,1.35),(0,b+.12)],.05);k.line([(0,1.35),(0,b+.12)],.022,'#f3e2bd');k.path([(-.13,b+.10),(.13,b+.10),(.10,b-.12),(-.10,b-.12)],'#9fb4c4',.034,True,False);k.oval(0,b+.10,.13,.035,'#7fd0ff',.02)
    p=k.path([(-.62,0),(.62,0),(.66,.62),(-.66,.62)],'#b9b6ab',.045,True,False);[k.oval(-.48+.32*i+(.16 if j%2 else 0),.12+.19*j,.13,.075,('#cbc7ba','#a8a598','#d8d4c8')[(i+j)%3],.022) for j in range(3) for i in range(4 if j%2==0 else 3)];k.path([(-.74,.58),(.74,.58),(.74,.70),(-.74,.70)],'#d8d4c8',.036,True,False)
    k.path([(-.86,1.66),(.86,1.66),(0,2.22)],'#d8503a',.045,True,False);k.line([(-.70,1.76),(.70,1.76)],.03,'#a83628');c.restore()
def trophy(c,s=1):
    k=Cv(c);c.save();c.scale(s,s);[k.oval(q,.18,.13,.13,None,.075) or k.oval(q,.18,.13,.13,None,.036,col('#ffd23f')) for q in(-.24,.24)];k.path([(-.25,.36),(.25,.36),(.20,.06),(0,-.08),(-.20,.06)],'#ffd23f',.040);k.line([(0,-.06),(0,-.22)],.10);k.line([(0,-.06),(0,-.22)],.05,'#e8b02e');k.path([(-.19,-.36),(.19,-.36),(.14,-.21),(-.14,-.21)],'#7a4a2c',.036,True,False);k.oval(-.09,.22,.035,.09,'#fff6c8',0);c.restore()
