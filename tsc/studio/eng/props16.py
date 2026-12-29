# electric bell batch
from props15 import *
import props as _pp
from props9 import _face
import math,random
def belle(c,r=.21,t=0,seed=0,expr='happy',talk=0,look=0,shake=0,cc='#f2b83a'):
    """brass bell fellow, origin at the hanging point"""
    k=Cv(c);c.save();c.rotate(shake*7*math.sin(t*46));k.line([(0,.05),(0,-.02)],.05)
    P=[(-.18*r,0),(.18*r,0),(.62*r,-.22*r),(.80*r,-.80*r),(.90*r,-1.45*r),(1.16*r,-1.80*r),(-1.16*r,-1.80*r),(-.90*r,-1.45*r),(-.80*r,-.80*r),(-.62*r,-.22*r)];p=k.path(P,cc,.028);k.shade(p,.05*r/.2,.0,40);k.line([(-1.06*r,-1.62*r),(1.06*r,-1.62*r)],.024,'#c98a1e');k.line([(-.55*r,-.42*r),(-.62*r,-.95*r)],.030,'#fff0b0');_face(k,0,-.92*r,1.62*r/.62*.62,t,seed,expr,talk,look,.13,.040);c.restore()
def steelb(c,r=.085,t=0,seed=0,expr='happy',talk=0,look=0,arms=0,cc='#cfd8e0'):
    k=Cv(c)
    if arms:
        for sd in(-1,1):a=.5*math.sin(t*9+sd);L=[(sd*r*.85,0),(sd*r*1.5,r*(.3+a)),(sd*r*1.9,r*(.9+a))];k.line(L,r*.30);k.line(L,r*.12,cc);k.oval(sd*r*1.9,r*(.9+a),r*.2,r*.2,'#ffffff',r*.10)
    p=k.path([(r*math.cos(a),r*math.sin(a)) for a in [i*math.pi/10 for i in range(20)]],cc,.030 if r<.12 else .04);k.oval(-r*.45,r*.50,r*.20,r*.26,'#ffffff',0);_face(k,0,-r*.06,r*1.75,t,seed,expr,talk,look,.14,.042)
def pilet(c,h=.62,w=.105,lab=0,face=None,t=0,crack=0):
    """dry pile tube, origin at the bottom; sulfur-yellow"""
    k=Cv(c);p=k.path([(-w,0),(w,0),(w,h),(-w,h)],'#e8cf4a',.034,True,False);k.shade(p,.04,.0,34);r=random.Random(3)
    for j in range(7):k.oval(r.uniform(-w*.6,w*.6),r.uniform(.06,h-.06),.018,.012,'#c9a92e',0)
    for y in(0,h):k.path([(-w*1.25,y-.03),(w*1.25,y-.03),(w*1.25,y+.03),(-w*1.25,y+.03)],'#8a5a34',.028,True,False)
    k.line([(-w*.55,h*.16),(-w*.55,h*.82)],.024,'#fff6b8')
    if lab:k.line([(-.045,h*.5),(.045,h*.5)],.030);lab>0 and k.line([(0,h*.5-.045),(0,h*.5+.045)],.030)
    if face:_face(k,0,h*.56,w*2.3,t,5,face,0,0,.13,.045)
def sgn(c,s=.16,plus_=1):k=Cv(c);k.oval(0,0,s,s,'#ff5a4a' if plus_ else '#3f8fe8',s*.26);k.line([(-s*.5,0),(s*.5,0)],s*.28,'#ffffff');plus_ and k.line([(0,-s*.5),(0,s*.5)],s*.28,'#ffffff')
def swing(tv,amp=1.):
    """-1..1, a hit every half second of voice time"""
    p=(tv*2)%2;return amp*((1-2*p) if p<1 else (2*p-3))
def oxbell(c,S=1,t=0,x=0,le='happy',re='happy',lt=0,rt=0,ls=0,rs=0,be='happy',btalk=0,sig=None,glass=1,hl=0,pf=None,alive=1,barm=0,bsign=0,q=0,open_=0):
    """the whole apparatus on its wooden foot; origin at the foot; x = ball -1 (left bell) .. 1"""
    k=Cv(c);c.save();c.scale(S,S);k.path([(-.66,0),(.66,0),(.62,.12),(-.62,.12)],'#8a5a34',.036,True,False);k.line([(-.56,.07),(.56,.07)],.016,'#b98350')
    X=.335
    for sd in(-1,1):k.line([(sd*.56,.12),(sd*.56,1.36)],.050);k.line([(sd*.56,.12),(sd*.56,1.36)],.022,'#c9a04a')
    k.line([(-.58,1.38),(.58,1.38)],.075);k.line([(-.58,1.38),(.58,1.38)],.040,'#8a5a34')
    for sd in(-1,1):
        c.save();c.translate(sd*X,.70);pilet(c,.62,.105,0,pf,t)
        if open_ and sd>0:pass
        c.restore()
    bx=x*.052
    k.line([(0,1.36),(bx,.40)],.016,'#4a4038');hit=lambda sd:max(0,1-abs(x-sd)/.35) if alive else 0
    for sd,e,tk,sh in((-1,le,lt,ls),(1,re,rt,rs)):c.save();c.translate(sd*X,.655);belle(c,.205,t,sd+3,e,tk,-sd*.6 if e!='calm' else 0,max(sh,hit(sd)*.8));c.restore()
    c.save();c.translate(bx,.335);steelb(c,.078,t,2,be,btalk,x*.6,barm);bsign and (c.translate(.0,.18),sgn(c,.065,bsign>0));c.restore()
    if alive:
        for sd in(-1,1):
            if hit(sd)>.05:
                for j in(-1,0,1):a=j*.5;k.line([(sd*(.60+.03),.42+.10*j),(sd*(.70+.04*hit(sd)),.42+.14*j)],.026,'#ffe04a')
    if hl:
        a=.5+.5*math.sin(t*9);w=.035+.02*a
        if hl==1:[k.oval(sd*X,.45,.27,.27,None,w,ink=col('#ff5a4a')) for sd in(-1,1)] if 0 else [k.line([(sd*X+.29*math.cos(u),.46+.29*math.sin(u)) for u in [i*.3 for i in range(22)]],w,'#ffffff',True) for sd in(-1,1)]
        if hl==2:[k.line([(sd*X-.17,.66),(sd*X+.17,.66),(sd*X+.17,1.36),(sd*X-.17,1.36),(sd*X-.17,.66)],w,'#ffffff',False) for sd in(-1,1)]
        if hl==3:k.line([(bx+.14*math.cos(u),.335+.14*math.sin(u)) for u in [i*.3 for i in range(22)]],w,'#ffffff',True)
    if glass:
        G=[(-.76,.02),(-.76,1.10)]+[(-.76*math.cos(u),1.10+.62*math.sin(u)) for u in [i*math.pi/14 for i in range(1,14)]]+[(.76,1.10),(.76,.02)];p=skia.Path();p.moveTo(*G[0]);[p.lineTo(*g) for g in G[1:]];p.close();c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(190,232,255,46)));k.line(G,.052,skia.Color(30,34,44,235),True);k.line(G,.020,'#d8f2ff',True)
        if glass>1:H=[(x_*.90,.05+(y_-.02)*.93) for x_,y_ in G];k.line(H,.026,skia.Color(120,170,200,220),True)
        k.line([(-.62,.35),(-.62,1.10),(-.50,1.42)],.040,skia.Color(255,255,255,150),True);k.oval(0,1.77,.075,.075,'#d8f2ff',.034)
    c.restore()
def oldbat(c,S=1,t=0,expr='happy',talk=0):
    """very old battery with moustache, glasses and a stick"""
    k=Cv(c);c.save();c.scale(S,S);c.rotate(2.5*math.sin(t*2))
    for sd in(-1,1):k.line([(sd*.10,.30),(sd*.12,.05)],.085);k.line([(sd*.10,.30),(sd*.12,.05)],.04,'#e8cf4a');k.line([(sd*.10,.04),(sd*.20,.04)],.10)
    k.line([(.27,.75),(.50,.62)],.085);k.line([(.27,.75),(.50,.62)],.04,'#e8cf4a');k.line([(-.27,.75),(-.44,.92+.05*math.sin(t*7))],.085);k.line([(-.27,.75),(-.44,.92+.05*math.sin(t*7))],.04,'#e8cf4a');k.oval(-.45,.95+.05*math.sin(t*7),.055,.055,'#ffffff',.028)
    k.line([(.52,.03),(.52,.66),(.44,.72),(.38,.66)],.075);k.line([(.52,.03),(.52,.66),(.44,.72),(.38,.66)],.036,'#a9743a');k.oval(.50,.62,.055,.055,'#ffffff',.028)
    p=k.path([(-.27,.26),(.27,.26),(.27,1.24),(-.27,1.24)],'#e8cf4a',.048,True,False);k.shade(p,.07,.0,34);[k.path([(-.31,y-.05),(.31,y-.05),(.31,y+.05),(-.31,y+.05)],'#8a5a34',.040,True,False) for y in(.28,1.24)];k.path([(-.10,1.29),(.10,1.29),(.10,1.38),(-.10,1.38)],'#c9d2da',.036,True,False)
    _face(k,0,.92,.70,t,1,expr,talk,0,.13,.045);[k.line([(sd*.10+.10*math.cos(u),.99+.10*math.sin(u)) for u in [i*.33 for i in range(20)]],.022,'#17120f',True) for sd in(-1,1)];k.path([(-.20,.80),(-.10,.88),(0,.85),(.10,.88),(.20,.80),(.08,.80),(0,.82),(-.08,.80)],'#ffffff',.030)
    k.line([(0,.40),(0,.56)],.045);k.line([(-.08,.48),(.08,.48)],.045);c.restore()
def lockp(c,s=1):k=Cv(c);c.save();c.scale(s,s);L=[(-.10,.08)]+[(-.10*math.cos(u),.18+.12*math.sin(u)) for u in [i*math.pi/8 for i in range(9)]]+[(.10,.08)];k.line(L,.085);k.line(L,.040,'#c9d2da');k.path([(-.17,-.16),(.17,-.16),(.17,.10),(-.17,.10)],'#f2b83a',.040,True,False);k.oval(0,.0,.035,.035,'#17120f',0);k.line([(0,0),(0,-.08)],.035);c.restore()
def phonec(k,u,v,s=1,dead=1,t=0):
    k.path([(u-.13*s,v-.22*s),(u+.13*s,v-.22*s),(u+.13*s,v+.22*s),(u-.13*s,v+.22*s)],'#2b2f3a',.040*s,True,False);k.path([(u-.10*s,v-.17*s),(u+.10*s,v-.17*s),(u+.10*s,v+.17*s),(u-.10*s,v+.17*s)],'#11131a' if dead else '#bfe6f2',.012*s,True,False)
    if dead and (t*2.2)%1<.65:k.path([(u-.065*s,v-.035*s),(u+.055*s,v-.035*s),(u+.055*s,v+.035*s),(u-.065*s,v+.035*s)],None if 0 else '#11131a',.018*s,True,False,);k.line([(u-.065*s,v-.035*s),(u+.055*s,v-.035*s),(u+.055*s,v+.035*s),(u-.065*s,v+.035*s),(u-.065*s,v-.035*s)],.014*s,'#ffffff',False);k.line([(u-.045*s,v-.018*s),(u-.045*s,v+.018*s)],.022*s,'#ff4a3a')
def canop(k,u,v,s=1,a=0):c=k.c;c.save();c.translate(u,v);c.rotate(a);c.scale(s,s);k.line([(0,-.18),(0,.18)],.090);k.line([(0,-.18),(0,.18)],.048,'#e8432f');k.path([(-.05,.18),(.05,.18),(.10,.36),(.0,.32),(-.04,.38)],'#c9d2da',.034,True,False);c.restore()
