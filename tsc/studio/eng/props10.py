# tenth batch: tennis - ball fellow, racket, harvest mouse, tv picture
from props9 import *
from props9 import _face
def ballc(c,S=.6,t=0,seed=0,cc='#e2f23a',expr='happy',talk=0,arms=None,legs=1,w=0,ph=0,look=0,roll=0,sq=0,hat=None,hole=0,shade_=0,band=0,item=None,face=1,al=1,glow=0):
    """tennis ball fellow; origin at the feet; body radius .5 S"""
    k=Cv(c);c.save();c.scale(S*(1+sq),S*(1-sq));y0=.68 if legs else .5;D=sh7(cc,.80);LT=sh7(cc,1.14);dark=cc in('#2b2f3a',)
    if glow:c.drawCircle(0,y0,.72+.03*math.sin(t*6),skia.Paint(Color=skia.Color(240,255,90,int(95*glow)),AntiAlias=True))
    if legs:
        for sd in(-1,1):
            q=math.sin(ph+(0 if sd>0 else math.pi))*w;up=max(0,math.cos(ph+(0 if sd>0 else math.pi)))*.10*w;L=[(sd*.17,.26),(sd*.19+.06*q,.13+up),(sd*.19+.15*q,.03+up)];k.line(L,.085);k.line(L,.038,'#ffffff');k.line([(sd*.19+.15*q-.02,.03+up),(sd*.19+.15*q+.10*(1 if look>=0 else -1),.03+up)],.10);k.line([(sd*.19+.15*q-.01,.035+up),(sd*.19+.15*q+.09*(1 if look>=0 else -1),.035+up)],.050,'#ffffff')
    if arms is not None or legs:
        for nm,sd in(('l',-1),('r',1)):h=(arms or {}).get(nm,(.72,.46+.04*math.sin(t*5+sd)));L=[(sd*.44,y0-.06),(sd*(.24+h[0]*.55),(y0+h[1])/2-.05),(sd*h[0],h[1])];k.line(L,.085);k.line(L,.040,cc);k.oval(sd*h[0],h[1],.055,.055,'#ffffff',.026)
    n=44;P=[]
    for i in range(n):a=2*math.pi*i/n;r=.50+.012*math.sin(i*7.3+seed)+(.010 if i%2 else -.006);P.append((r*math.cos(a),y0+r*math.sin(a)))
    p=k.path(P,cc,.050);k.shade(p,.07,.05,34);c.save();c.clipPath(p,True);c.translate(0,y0);c.rotate(roll)
    for sd in(-1,1):
        A=[(sd*(.52-.30*math.cos(a)),.62*math.sin(a)) for a in np.linspace(-1.35,1.35,13)];k.line(A,.075,D);k.line(A,.048,'#ffffff' if cc!='#ffffff' else '#c9d2dc')
    r_=random.Random(seed)
    for _ in range(46):a,q=r_.uniform(0,6.28),.46*math.sqrt(r_.random());x,y=q*math.cos(a),q*math.sin(a);k.line([(x,y),(x+.035*math.cos(a+1),y+.035*math.sin(a+1))],.013,LT if r_.random()<.6 else D)
    c.restore();k.path(P,None,.050)
    if hole:k.oval(0,y0+.02,.20*hole,.20*hole,'#3a2a20',.036)
    if face and not hole:
        if dark:
            for sd in(-1,1):k.oval(sd*.13,y0+.08,.13,.14,'#ffffff',0)
        _face(k,0,y0-.02,1.08,t,seed,expr,talk,look,.125,.034)
        if shade_:k.path([(-.32,y0+.17),(.32,y0+.17),(.27,y0-.03),(.05,y0-.03),(0,y0+.07),(-.05,y0-.03),(-.27,y0-.03)],'#20242c',.03,True,False);k.line([(-.23,y0+.12),(-.14,y0+.02)],.026,'#8fa0b5');k.line([(.10,y0+.12),(.19,y0+.02)],.026,'#8fa0b5')
    if band:k.path([(-.47,y0+.22),(0,y0+.30),(.47,y0+.22),(.42,y0+.33),(0,y0+.41),(-.42,y0+.33)],'#e8483a',.036)
    if hat:c.save();c.translate(0,y0+.46);hat(k);c.restore()
    if item:c.save();c.translate((arms or {}).get('r',(.7,.5))[0],(arms or {}).get('r',(.7,.5))[1]);item(c);c.restore()
    c.restore()
def tophat(k):k.path([(-.36,-.02),(.36,-.02),(.36,.05),(-.36,.05)],'#2b2f3a',.04,True,False);k.path([(-.22,.05),(.22,.05),(.25,.42),(-.25,.42)],'#2b2f3a',.04,True,False);k.path([(-.22,.07),(.22,.07),(.225,.15),(-.225,.15)],'#b23a2e',0,True,False)
def hardhat(k):k.path([(-.34,-.02),(-.28,.18),(0,.28),(.28,.18),(.34,-.02)],'#ffc62e',.044);k.line([(-.42,-.03),(.42,-.03)],.085);k.line([(-.42,-.03),(.42,-.03)],.045,'#ffc62e')
def crownh(k):k.path([(-.26,-.03),(.26,-.03),(.32,.27),(.13,.12),(0,.33),(-.13,.12),(-.32,.27)],'#ffd23f',.042,True,False);k.oval(0,.05,.04,.04,'#e8483a',.018)
def racket(k,u,v,a=0,s=1):
    c=k.c;c.save();c.translate(u,v);c.rotate(a);c.scale(s,s);k.line([(0,-.10),(0,.30)],.080);k.line([(0,-.10),(0,.30)],.040,'#c98a4a');[k.line([(q,.36),(q,.78)],.010,'#fffbe8') for q in np.linspace(-.12,.12,5)];[k.line([(-.15,q),(.15,q)],.010,'#fffbe8') for q in np.linspace(.40,.74,6)];k.oval(0,.57,.185,.25,None,.066);k.oval(0,.57,.185,.25,None,.034,col('#e0b070'));c.restore()
def mouse(c,S=.5,t=0,seed=0,expr='happy',talk=0,arms=None,peek=0,look=0,item=None):
    """harvest mouse, front view; origin at the feet; peek=1: only head and paws (origin at the chin)"""
    k=Cv(c);c.save();c.scale(S,S);A='#dd9548';B='#b8702e';y=.62 if not peek else .24
    if not peek:
        T=[(.14,.10),(.46,.04),(.62,.22),(.52+.06*math.sin(t*3),.46)];k.line(T,.070);k.line(T,.034,'#e8b08a');[(k.oval(sd*.13,.03,.11,.05,'#f2b8a0',.03)) for sd in(-1,1)]
        p=k.path([(-.20,.44),(-.28,.18),(-.16,.03),(.16,.03),(.28,.18),(.20,.44)],A,.045);k.shade(p,.05,0,36);k.oval(0,.20,.15,.17,'#fff0dc',0)
    for sd in(-1,1):k.oval(sd*.25,y+.25,.145,.15,A,.042);k.oval(sd*.25,y+.24,.085,.09,'#f2a99a',0)
    p=k.path([(-.32,y),(-.26,y+.24),(0,y+.32),(.26,y+.24),(.32,y),(.18,y-.18),(0,y-.23),(-.18,y-.18)],A,.045);k.shade(p,.05,.03,34);k.path([(-.18,y-.04),(0,y+.02),(.18,y-.04),(.12,y-.17),(0,y-.21),(-.12,y-.17)],'#fff0dc',0)
    bk=(t+seed*.6)%2.6<.1
    for sd in(-1,1):
        ex=sd*.145+look*.04;r=.075*(1.2 if expr=='shock' else 1)
        if expr=='joy' or bk:g_=1 if expr=='joy' else -.4;k.line([(ex-.075,y+.06-.02*g_),(ex,y+.07+.05*g_),(ex+.075,y+.06-.02*g_)],.034)
        else:k.oval(ex,y+.07,r,r*1.1,'#17120f',0);k.oval(ex+.025,y+.10,.026,.026,'#ffffff',0)
        k.oval(sd*.22,y-.05,.05,.03,'#ff9a8a',0);[k.line([(sd*.14,y-.07+.02*q),(sd*.42,y-.05+.07*q)],.012) for q in(-1,1)]
    k.oval(look*.05,y-.02,.040,.030,'#e8707a',.018);o,rd=LIP(t) if talk else (0,0);mouth(k,look*.05,y-.09,.07,.14,o,rd,.024,.9 if expr!='sad' else -.6)
    ar=arms or {}
    for nm,sd in(('l',-1),('r',1)):
        h=ar.get(nm,(.30,.26) if not peek else (.20,-.01));y1=.38 if not peek else -.06;L=[(sd*.18,y1),(sd*(.12+h[0]*.6),(y1+h[1])/2-.02),(sd*h[0],h[1])]
        if not peek:k.line(L,.075);k.line(L,.036,A)
        k.oval(sd*h[0],h[1],.055,.045,'#f2b8a0',.024)
    if item:c.save();c.translate(ar.get('r',(.3,.26))[0],ar.get('r',(.3,.26))[1]);item(c);c.restore()
    c.restore()
def tvpic(c,w,h,t,mode='match',ball=1):
    """the picture on the tv; centre origin"""
    k=Cv(c);c.save();r=skia.Path();r.addRoundRect(skia.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2),.10,.10);c.clipPath(r,True)
    if mode=='bars':
        for i,q in enumerate(('#ff4f5a','#ff9a2e','#ffe23f','#5fd04a','#3fb0f0','#6a5ae0','#d85ad0')):x=-w/2+w*i/7;c.drawRect(skia.Rect.MakeLTRB(x,-h/2,x+w/7+.01,h/2),skia.Paint(Color=skia.Color(*[int(q[j:j+2],16) for j in(1,3,5)]),AntiAlias=True))
    elif mode=='face':
        k.oval(0,0,w,h,'#8fdcff',0);_face(k,0,-.02,1.5,t,1,'smug',0,0,.13,.034)
    elif mode=='off':k.oval(0,0,w,h,'#26323a',0);k.line([(-w*.36,h*.1),(-w*.2,h*.34)],.05,'#4a5a64')
    else:
        k.oval(0,0,w,h,'#4fae40',0);[c.drawRect(skia.Rect.MakeLTRB(-w/2,-h/2+h*i/5,w/2,-h/2+h*(i+.5)/5),skia.Paint(Color=skia.Color(98,190,78),AntiAlias=True)) for i in range(5)];q=.34
        for a,b in(((-w*.30,h*.40),(-w*.42,-h*.42)),((w*.30,h*.40),(w*.42,-h*.42)),((-w*.42,-h*.42),(w*.42,-h*.42)),((-w*.30,h*.40),(w*.30,h*.40)),((-w*.33,h*.2),(w*.33,h*.2)),((-w*.39,-h*.22),(w*.39,-h*.22)),((0,h*.2),(0,-h*.22))):k.line([a,b],.018,'#ffffff')
        k.line([(-w*.40,0),(w*.40,0)],.030,'#2f4a3a');k.line([(-w*.40,.03),(w*.40,.03)],.018,'#ffffff')
        for sd in(-1,1):x=.25*w*math.sin(t*2.4+sd)+.0;y=sd*h*.33;s=.8 if sd>0 else 1.1;k.line([(x-.02*s,y-.07*s),(x-.03*s,y-.13*s)],.022,'#ffffff');k.line([(x+.02*s,y-.07*s),(x+.03*s,y-.13*s)],.022,'#ffffff');k.oval(x,y,.050*s,.070*s,'#ffffff',.012);k.oval(x,y+.10*s,.036*s,.036*s,'#f2d0b0',.010)
        if ball:u=.5+.5*math.sin(t*4.2);k.oval(.22*w*math.sin(t*2.1),-h*.30+h*.6*u,.012,.012,'#ffffff',0)
    c.restore()
