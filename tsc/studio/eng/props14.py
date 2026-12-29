# banana people, new fungus boss, sprout, watering can
from props13 import *
import props as _pp
from props9 import _face
from props10 import tophat,crownh
import math,random
def bana(c,S=1,t=0,seed=0,cc='#ffdc3a',expr='happy',talk=0,arms=None,legs=1,w=0,ph=0,look=0,ang=0,lean=0,big=0,hat=None,must=0,sick=0,item=None,spots=2,shade_=0,peel=0,sq=0,bow=0,head=0):
    """banana fellow; origin at the feet, about 1.55 S tall; crescent opening to the right"""
    k=Cv(c);c.save();c.rotate(ang);c.scale(S*(1+sq),S*(1-sq));cc_=cc
    if sick>0:
        a=[int(cc[i:i+2],16) for i in(1,3,5)];b=(122,92,52);cc_='#%02x%02x%02x'%tuple(int(p+(q-p)*min(1,sick)) for p,q in zip(a,b))
    D=sh7(cc_,.80);LT=sh7(cc_,1.16);W=.27+.07*big;y0=.30;H=1.22+.10*big;b_=.05*math.sin(t*2.1+seed)+lean+.45*sick*0
    cx=lambda u:-.20*math.sin(math.pi*(u*.92+.04))+.12+b_*u*u+.10*u*u
    wd=lambda u:W*(math.sin(math.pi*min(1,max(0,.07+u*.86)))**.55)*(1+head*max(0,u-.45)*1.6)
    if legs:
        for sd in(-1,1):
            q=math.sin(ph+(0 if sd>0 else math.pi))*w;up=max(0,math.cos(ph+(0 if sd>0 else math.pi)))*.10*w;L=[(sd*.10,.36),(sd*.12+.06*q,.18+up),(sd*.13+.16*q,.035+up)];k.line(L,.088);k.line(L,.040,cc_);fx=sd*.13+.16*q;d=1 if look>=0 else -1;k.line([(fx-.03,.035+up),(fx+.10*d,.035+up)],.11);k.line([(fx-.02,.04+up),(fx+.09*d,.04+up)],.055,'#7a4a2a')
    ar=arms or {}
    def arm(nm,sd,bk):
        h=ar.get(nm,(.50,.60+.04*math.sin(t*4+sd+seed)));x0,y_=cx(.38)+sd*W*.86,y0+H*.36;L=[(x0,y_),((x0+sd*h[0])/2+sd*.05,(y_+h[1])/2-.05),(sd*h[0],h[1])];k.line(L,.086);k.line(L,.040,cc_);k.oval(sd*h[0],h[1],.060,.060,'#ffffff',.028)
        if item and nm in item:c.save();c.translate(sd*h[0],h[1]);item[nm](c);c.restore()
    N=16;Lp=[(cx(i/N)-wd(i/N),y0+H*i/N) for i in range(N+1)];Rp=[(cx(i/N)+wd(i/N),y0+H*i/N) for i in range(N+1)]
    st=[(cx(1)-.055,y0+H-.02),(cx(1)-.03+.05,y0+H+.20),(cx(1)+.10+.05,y0+H+.18),(cx(1)+.065,y0+H-.02)]
    if not peel:k.path(st,'#8f7a3a' if not sick else '#5a4326',.042,True,False)
    p=k.path(Lp+Rp[::-1],cc_,.050);c.save();c.clipPath(p,True)
    k.path([(cx(i/N)+wd(i/N)*.42,y0+H*i/N) for i in range(N+1)]+[(cx(i/N)+wd(i/N)*1.3,y0+H*i/N) for i in range(N,-1,-1)],D,0);k.line([(cx(u)-wd(u)*.62,y0+H*u) for u in(.12,.25,.38)],.045,LT);k.line([(cx(u)+wd(u)*.42,y0+H*u) for u in np.linspace(.05,.95,9)],.018,sh7(cc_,.68))
    k.oval(cx(0),y0-.01,.12,.06,'#6b4a2a',0);r=random.Random(seed*0+3)
    for i in range(int(spots+9*sick)):u=r.uniform(.12,.95);k.oval(cx(u)+wd(u)*r.uniform(-.6,.8),y0+H*u,.028+.03*sick*r.random(),.02+.035*sick*r.random(),'#8a5a2a' if not sick else '#46301a',0)
    c.restore();k.path(Lp+Rp[::-1],None,.050)
    if peel:
        q=min(1,peel);yy=y0+H*.80;x=cx(.8);k.path([(x-.13,yy-.1),(x-.12,yy+.30),(x-.02,yy+.42),(x+.10,yy+.32),(x+.14,yy-.1)],'#fff6d0',.045);[k.path([(x+sd*.05,yy-.10),(x+sd*(.18+.12*q),yy+.06-.03*q),(x+sd*(.34+.12*q),yy-.12-.22*q),(x+sd*(.20+.05*q),yy-.14)],cc_,.040) for sd in(-1,1)]
    u=.64;_face(k,cx(u),y0+H*u,.98*(1+.35*head),t,seed,expr if not(sick and expr=='happy') else 'sad',talk,look,.120,.034)
    if must:
        x,y=cx(.55),y0+H*.575
        for sd in(-1,1):k.path([(x,y),(x+sd*.08,y+.05),(x+sd*.19,y+.035),(x+sd*.25,y+.10),(x+sd*.17,y-.045),(x+sd*.06,y-.04)],'#4a2f1e',.022)
    if shade_:x,y=cx(.7),y0+H*.735;[k.path([(x+sd*.13-.10,y+.05),(x+sd*.13+.10,y+.05),(x+sd*.13+.07,y-.08),(x+sd*.13-.07,y-.08)],'#20242c',.026,True,False) for sd in(-1,1)];k.line([(x-.04,y+.03),(x+.04,y+.03)],.034)
    if bow:x,y=cx(.40),y0+H*.40;[k.path([(x,y),(x+sd*.13,y+.07),(x+sd*.13,y-.07)],'#e8432f',.028,True,False) for sd in(-1,1)];k.oval(x,y,.034,.034,'#e8432f',.022)
    for nm,sd in(('l',-1),('r',1)):arm(nm,sd,0)
    if hat:c.save();c.translate(cx(1)+.02,y0+H+.02);c.scale(.95+.35*head,.95+.35*head);hat(k);c.restore()
    c.restore()
def fung(c,S=.5,t=0,seed=0,cc='#8f5fd0',expr='evil',talk=0,arms=None,boss=0,look=0,ang=0):
    """fungus villain: a purple mushroomy blob with threads for legs; origin at the ground"""
    k=Cv(c);c.save();c.rotate(ang);c.scale(S,S);D=sh7(cc,.75)
    for i in range(6):x=-.42+.17*i;a=.06*math.sin(t*7+i*1.3+seed);L=[(x*.8,.30),(x+a,.13),(x*1.25-a,.0)];k.line(L,.10);k.line(L,.050,cc)
    P=[]
    for i in range(26):a=2*math.pi*i/26;r=.52+.035*math.sin(a*6+t*3+seed);P.append((r*math.cos(a)*1.0,.66+r*math.sin(a)*.86))
    p=k.path(P,cc,.055);k.shade(p,.09,.05,36);[k.oval(x,y,q,q*.8,sh7(cc,1.35),.0) for x,y,q in((-.30,.92,.08),(.24,1.0,.065),(.36,.78,.05),(-.40,.62,.05))]
    ar=arms or {}
    for nm,sd in(('l',-1),('r',1)):
        h=ar.get(nm,(.80,.62+.06*math.sin(t*6+sd)));L=[(sd*.48,.62),((sd*.48+sd*h[0])/2+sd*.04,(.62+h[1])/2-.06),(sd*h[0],h[1])];w=.10+.07*boss;k.line(L,w+.05);k.line(L,w,cc)
        if boss:k.oval((sd*.48+sd*h[0])/2+sd*.05,(.62+h[1])/2+.0,.12,.11,cc,.035)
        [k.line([(sd*h[0],h[1]),(sd*(h[0]+.09*math.cos(q)),h[1]+.09*math.sin(q))],.045) for q in(-.7,0,.7,1.4)]
    _face(k,0,.62,1.05,t,seed,'smug' if expr=='evil' else expr,talk,look,.14,.036)
    if expr=='evil':
        [k.line([(sd*.06,.80),(sd*.26,.90)],.06) for sd in(-1,1)]
        not talk and k.path([(-.12,.47),(-.05,.50),(-.08,.40)],'#ffffff',.016,True,False) 
    if boss:k.path([(-.34,.80),(.34,.80),(.30,.62),(.06,.62),(0,.72),(-.06,.62),(-.30,.62)],'#20242c',.03,True,False);k.line([(-.24,.76),(-.15,.66)],.026,'#8fa0b5');k.path([(-.40,1.04),(.40,1.04),(.38,1.14),(-.38,1.14)],'#e8432f',.04,True,False);k.path([(.38,1.10),(.60,1.20+.04*math.sin(t*9)),(.58,1.02+.04*math.sin(t*9))],'#e8432f',.034,True,False)
    c.restore()
def sprout(c,s=1,t=0,roots=1,g=1.):
    """little banana sucker"""
    k=Cv(c);c.save();c.scale(s,s*(.3+.7*g))
    if roots:[k.line([(x*.4,.02),(x,-.12-.05*abs(math.sin(x*30)))],.030,'#a87a4a') for x in(-.12,-.05,.03,.10)]
    k.path([(-.09,0),(.09,0),(.055,.46),(-.055,.46)],'#a8cc6a',.040)
    for a,L in((-48,.52),(46,.50),(-12,.62),(16,.56)):
        c.save();c.translate(0,.42);c.rotate(-a+3*math.sin(t*2+a));p=k.path([(-.02,0),(-.12,L*.35),(-.10,L*.75),(0,L),(.10,L*.75),(.12,L*.35),(.02,0)],'#6cc04a',.036);k.line([(0,.02),(0,L*.85)],.020,'#d8f29a');c.restore()
    c.restore()
def wcan(k,u,v,s=1,a=0,t=0,pour=1):
    c=k.c;c.save();c.translate(u,v);c.scale(s,s);c.rotate(a);k.line([(.02,.10),(-.02,.24),(-.18,.22),(-.17,.05)],.030);k.path([(-.17,.10),(.13,.10),(.15,-.18),(-.19,-.18)],'#5fa8b8',.038,True,False);k.line([(.13,-.10),(.36,.10)],.075);k.line([(.13,-.10),(.36,.10)],.036,'#5fa8b8');k.path([(.31,.13),(.40,.05),(.45,.12),(.37,.19)],'#5fa8b8',.028,True,False);c.restore()
    if pour:
        A=math.radians(a);x,y=u+s*(.42*math.cos(A)-.12*math.sin(A)),v+s*(.42*math.sin(A)+.12*math.cos(A))
        for i in range(9):q=(t*1.7+i/9)%1;k.oval(x+.12*q+.02*(i%3),y-.62*q*q,.014,.026,'#7fd0f5',.008)
def snowf(c,t,n=26,w=1.2,h=1.4,seed=0):
    r=random.Random(seed)
    for i in range(n):x,y,s=r.uniform(-w,w),r.uniform(0,h),r.uniform(.5,1.);c.drawCircle(x+.05*math.sin(t*1.5+i),(y-t*.22*s)%h,.014*s,skia.Paint(Color=skia.Color(255,255,255,230),AntiAlias=True))
def tube_(k,u,v,s=1,cc='#7fe06a'):k.path([(u-.055*s,v+.26*s),(u+.055*s,v+.26*s),(u+.055*s,v-.06*s),(u,v-.13*s),(u-.055*s,v-.06*s)],'#e6f6fa',.030*s);k.path([(u-.04*s,v+.10*s),(u+.04*s,v+.10*s),(u+.04*s,v-.05*s),(u,v-.10*s),(u-.04*s,v-.05*s)],cc,0);k.line([(u-.075*s,v+.26*s),(u+.075*s,v+.26*s)],.035*s)
