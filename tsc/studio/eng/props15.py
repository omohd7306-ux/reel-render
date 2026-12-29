# space batch: rocket, busts, TV screen, capsule on a parachute, station toy, food, flag, sign, soup
from props14 import *
import props as _pp
from props9 import _face
import math,random
def bust(c,s=1,t=0,seed=0,expr='happy',talk=0,look=0,hat=None,top='#f39a2e',must=0,hair='#6b3a22',glass=0,body=1):
    """head and shoulders, origin at the chin; head about .62 s wide"""
    k=Cv(c);c.save();c.scale(s,s)
    if body:k.path([(-.42,-.46),(-.38,-.12),(-.16,.0),(.16,.0),(.38,-.12),(.42,-.46)],top,.05,True,False);k.path([(-.13,.0),(0,-.15),(.13,.0)],'#ffffff',.032,True,False)
    k.oval(0,.27,.31,.31,'#ffffff',.048)
    if hat is None:k.path([(-.30,.36),(-.27,.55),(-.05,.64),(.20,.60),(.31,.38),(.20,.46),(.02,.45),(-.14,.49)],hair,.036)
    _face(k,look*.06,.24,.92,t,seed,expr,talk,look,.12,.036)
    if must:k.path([(-.13,.155),(0,.20),(.13,.155),(.0,.165)],hair,.03)
    if hat=='off':c.translate(0,.085);k.path([(-.33,.40),(-.36,.60),(0,.70),(.36,.60),(.33,.40)],'#4f6a4a',.044);k.path([(-.34,.40),(.34,.40),(.30,.33),(-.30,.33)],'#c8433a',.032,True,False);k.oval(0,.54,.05,.05,'#ffd23f',.022)
    if hat=='head':k.line([(-.31,.27),(-.27,.52),(0,.63),(.27,.52),(.31,.27)],.070);k.line([(-.31,.27),(-.27,.52),(0,.63),(.27,.52),(.31,.27)],.034,'#c9cfd4');[k.oval(sd*.33,.27,.085,.115,'#3f7fd8',.034) for sd in(-1,1)];k.line([(.33,.19),(.22,.06),(.12,.09)],.045)
    c.restore()
def rocketc(c,s=1,t=0,fire=0,who=None):
    """toy Soyuz: origin at the nozzles, about 9.2 s tall"""
    k=Cv(c);c.save();c.scale(s,s)
    if fire>0:
        for j,(w,cc) in enumerate(((1.25,'#ff7a2e'),(.85,'#ffc23f'),(.42,'#fff6c8'))):
            L=(3.6-.8*j)*fire*(1+.10*math.sin(t*41+j)+.07*math.sin(t*67));k.path([(-w,.1),(-w*.8,-L*.4),(-.18+.1*math.sin(t*33),-L),(.0,-L*.8),(.2+.1*math.sin(t*37),-L*1.04),(w*.8,-L*.42),(w,.1)],cc,.10 if j==0 else 0)
    wh,gr='#f4f1e6','#8fa39a'
    for sd in(-1,1):k.path([(sd*.52,3.7),(sd*.70,3.1),(sd*1.28,.75),(sd*1.32,.0),(sd*.50,.0)],wh,.12,True,False);k.path([(sd*1.0,1.85),(sd*1.30,.60),(sd*1.32,.0),(sd*.50,.0),(sd*.52,1.85)],'#e8783a',.09,True,False);k.path([(sd*1.1,.0),(sd*.72,.0),(sd*.66,-.28),(sd*1.16,-.28)],'#4a4f58',.09,True,False)
    k.path([(-.50,0),(.50,0),(.56,4.2),(.70,4.6),(.70,7.0),(.44,7.9),(.16,8.4),(.10,9.2),(-.10,9.2),(-.16,8.4),(-.44,7.9),(-.70,7.0),(-.70,4.6),(-.56,4.2)],wh,.12,True,False)
    k.path([(-.53,2.0),(.53,2.0),(.55,3.2),(-.55,3.2)],gr,.07,True,False);k.path([(-.70,4.75),(.70,4.75),(.70,5.05),(-.70,5.05)],'#e8783a',.07,True,False);k.path([(-.44,7.9),(.44,7.9),(.16,8.4),(-.16,8.4)],gr,.07,True,False);k.path([(.34,0),(.38,0),(.60,4.6),(.60,7),(.44,7.4)],'#d9d2bd',0,True,False) if 0 else None
    k.path([(-.36,0),(.36,0),(.30,-.26),(-.30,-.26)],'#4a4f58',.09,True,False);k.oval(0,6.05,.60,.60,'#c9cfd4',.10);k.oval(0,6.05,.47,.47,'#bfe6f2',.07)
    if who:
        import skia;p=skia.Path();p.addOval(skia.Rect.MakeLTRB(-.46,5.59,.46,6.51));c.save();c.clipPath(p,doAntiAlias=True);c.translate(0,5.80);who(c);c.restore()
    c.restore()
def plume(c,q,s=1,t=0,seed=0):
    r=random.Random(seed);k=Cv(c)
    for j in range(26):
        a=r.uniform(-1,1);u=min(1,q*1.25-.012*j)
        if u>0:k.oval(a*s*(1.2+3.4*u)+.05*math.sin(t*3+j),r.uniform(.0,.9)*s*(1-abs(a)*.6)*(1+.8*u),s*(.35+.55*u)*r.uniform(.7,1.2),s*(.30+.5*u)*r.uniform(.7,1.1),r.choice(('#ffffff','#f4efe4','#e6dfd2')),.05*s)
def tvs(c,w=1.3,h=1.1,t=0,fn=None,noise=0,bg='#ffe3a0'):
    """retro video screen, centre at origin"""
    import skia
    k=Cv(c);k.path([(-w/2-.09,-h/2-.09),(w/2+.09,-h/2-.09),(w/2+.09,h/2+.09),(-w/2-.09,h/2+.09)],'#3f4a55',.05,True,False);k.path([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],bg,.03,True,False)
    k.line([(-.05,h/2+.10),(-.28,h/2+.40)],.045);k.line([(.05,h/2+.10),(.28,h/2+.40)],.045);[k.oval(q,h/2+.41,.045,.045,'#e8432f',.022) for q in(-.28,.28)]
    c.save();c.clipRect(skia.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2))
    if fn:fn(c)
    r=random.Random(int(t*15))
    for _ in range(int(26*noise)):y=r.uniform(-h/2,h/2);x=r.uniform(-w/2,w/2);k.line([(x,y),(x+r.uniform(.1,.5),y)],.022,'#ffffff',False)
    y=((t*.5)%1-.5)*h;k.line([(-w/2,-y),(w/2,-y)],.035,skia.Color(255,255,255,70),False);c.restore()
def chute(c,s=1,t=0,who=None):
    """capsule under an orange and white parachute, origin at the capsule foot"""
    k=Cv(c);c.save();c.scale(s,s);c.rotate(4*math.sin(t*1.7));n=8;X=[-2.1+4.2*i/n for i in range(n+1)]
    for x in X:k.line([(x,3.9+.10*math.cos(x)),(0,1.5)],.030)
    top=lambda u:5.5*math.cos(u*.5)**.9
    for i in range(n):
        a,b=X[i],X[i+1];f=lambda x:3.9+1.9*math.sqrt(max(0,1-(x/2.1)**2));k.path([(a,3.9),(a*.98,(f(a)+3.9)/2 if abs(a)<2.05 else 3.95),(a*.75 if 0 else a,f(a)),((a+b)/2,f((a+b)/2)+.03),(b,f(b)),(b,3.9),((a+b)/2,3.72)],('#ff8a2e','#fff6ea')[i%2],.055,True,False)
    k.path([(-.62,.0),(.62,.0),(.66,.18),(.54,.85),(.30,1.38),(-.30,1.38),(-.54,.85),(-.66,.18)],'#8a7f72',.075,True,False);k.path([(-.64,.05),(.64,.05),(.66,.18),(-.66,.18)],'#d8d4cc',.045,True,False);k.oval(0,.72,.31,.31,'#c9cfd4',.055);k.oval(0,.72,.235,.235,'#bfe6f2',.035)
    if who:
        import skia;p=skia.Path();p.addOval(skia.Rect.MakeLTRB(-.23,.49,.23,.95));c.save();c.clipPath(p,doAntiAlias=True);c.translate(0,.58);who(c);c.restore()
    c.restore()
def sandw(c,s=1,a=0):k=Cv(c);c.save();c.rotate(a);c.scale(s,s);k.path([(-.2,-.08),(.2,-.08),(.2,-.02),(-.2,-.02)],'#e0a860',.03);k.line([(-.21,.0),(-.1,-.02),(0,.01),(.1,-.02),(.21,.0)],.05,'#5cb048');k.path([(-.2,.04),(.2,.04),(.17,.13),(0,.17),(-.17,.13)],'#e0a860',.03);c.restore()
def apple(c,s=1,a=0):k=Cv(c);c.save();c.rotate(a);c.scale(s,s);k.path([(0,.11),(.10,.14),(.17,.04),(.12,-.11),(0,-.13),(-.12,-.11),(-.17,.04),(-.10,.14)],'#e8432f',.032);k.line([(0,.12),(.03,.21)],.03);k.oval(.08,.20,.055,.03,'#5cb048',.018);k.oval(-.07,.05,.03,.045,'#ffffff',0);c.restore()
def blobw(c,s=.1,t=0,seed=0,cc='#8fd4ff'):k=Cv(c);k.path([(s*(1+.12*math.sin(3*a+t*4+seed))*math.cos(a),s*(1+.12*math.cos(2*a+t*5+seed))*math.sin(a)) for a in [i*math.pi/6 for i in range(12)]],cc,s*.22);k.oval(-s*.35,s*.35,s*.18,s*.25,'#ffffff',0)
def flagp(c,s=1,t=0,seed=0,c1='#3f7fd8',c2='#ffd23f',kind=0,H=1.3):
    """made-up flags only"""
    k=Cv(c);c.save();c.scale(s,s);k.line([(0,0),(0,H)],.085);k.line([(0,0),(0,H)],.042,'#d9b48a');k.oval(0,H+.03,.05,.05,'#ffd23f',.026)
    w=lambda x:.045*math.sin(x*6-t*6+seed);X=[.02+.70*i/7 for i in range(8)];k.path([(x,H-.02+w(x)) for x in X]+[(x,H-.48+w(x)) for x in X[::-1]],c1,.045,True,False)
    if kind%4==0:k.oval(.36,H-.25+w(.36),.12,.12,c2,.0)
    elif kind%4==1:k.path([(x,H-.17+w(x)) for x in X]+[(x,H-.33+w(x)) for x in X[::-1]],c2,0,True,False)
    elif kind%4==2:k.path([(.04,H-.05+w(0)),(.34,H-.25+w(.34)),(.04,H-.45+w(0))],c2,0,True,False)
    else:[k.oval(q,H-.25+w(q),.065,.065,c2,0) for q in(.20,.52)]
    c.restore()
def signp(c,s=1,fn=None,w=1.0,h=.52,cc='#fff3d0',H=1.35):
    k=Cv(c);c.save();c.scale(s,s);k.line([(0,0),(0,H)],.14);k.line([(0,0),(0,H)],.085,'#a9743a');k.path([(-w/2,H-h/2+.1),(w/2,H-h/2+.1),(w/2,H+h/2+.1),(-w/2,H+h/2+.1)],cc,.055,True,False)
    if fn:c.save();c.translate(0,H+.1);fn(c);c.restore()
    c.restore()
def soupb(k,u,v,s=1,t=0):
    k.path([(u-.17*s,v+.05*s),(u+.17*s,v+.05*s),(u+.11*s,v-.12*s),(u-.11*s,v-.12*s)],'#4f9fd8',.036*s,True,False);k.oval(u,v+.05*s,.17*s,.045*s,'#ff9a3a',.028*s);[k.oval(u+q*s,v+.055*s,.025*s,.015*s,'#5cb048',0) for q in(-.07,.05)]
    for j in range(3):q=(t*.6+j/3)%1;k.line([(u+(-.08+.08*j)*s+.025*math.sin(q*9+j),v+(.12+.24*q)*s),(u+(-.08+.08*j)*s+.025*math.sin(q*9+j+1.3),v+(.20+.24*q)*s)],.030*s*(1-q)+.004,'#ffffff')
def purse(k,u,v,s=1,op=1):k.path([(u-.19*s,v+.06*s),(u+.19*s,v+.06*s),(u+.23*s,v-.14*s),(u,v-.22*s),(u-.23*s,v-.14*s)],'#a8553a',.036*s);k.line([(u-.19*s,v+.07*s),(u-.10*s,v+.07*s+.13*s*op),(u+.10*s,v+.07*s+.13*s*op),(u+.19*s,v+.07*s)],.060*s);k.line([(u-.19*s,v+.07*s),(u-.10*s,v+.07*s+.13*s*op),(u+.10*s,v+.07*s+.13*s*op),(u+.19*s,v+.07*s)],.028*s,'#ffd23f')
def lolly(k,u,v,s=1):
    k.line([(u,v-.12*s),(u,v+.16*s)],.045*s);k.line([(u,v-.12*s),(u,v+.16*s)],.020*s,'#ffffff');k.oval(u,v+.28*s,.15*s,.15*s,'#ff7fb0',.036*s);k.line([(u+.02*s*q*math.cos(q),v+.28*s+.02*s*q*math.sin(q)) for q in [i*.5 for i in range(13)]],.026*s,'#ffffff')
def wrench(k,u,v,a=0,s=1):c=k.c;c.save();c.translate(u,v);c.rotate(a);c.scale(s,s);k.line([(0,-.12),(0,.24)],.095);k.line([(0,-.12),(0,.24)],.050,'#c9d2da');k.path([(-.10,.40),(-.10,.27),(0,.20),(.10,.27),(.10,.40),(.045,.40),(.045,.31),(-.045,.31),(-.045,.40)],'#c9d2da',.030,True,False);c.restore()
def handbag_(c):pass
