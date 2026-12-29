# tower things: the leaning tower as a character, jelly soil, lead blocks, drill, barrier, level, little house
import math,numpy as np,skia
from chars import Cv,INK,col
from props import mouth,eye
import props as _pp
CR='#fff3da';CR2='#ffffff';DK='#b08d62';TR='#ecd9b4'
def tface(k,x,y,s,t,seed,expr,talk,look=0):
    o,rd=_pp.LIP(t) if talk else (0,0);bk=(t+seed*.61)%2.7<.1
    for sd in(-1,1):
        ex=x+(sd*.145+look*.035)*s;eye(k,ex,y+.06*s,.105*s*(1.2 if expr=='shock' else 1),look,0,.45 if expr=='smug' else .55 if expr=='sleepy' else 0,(bk and expr!='shock') or expr=='sleep',expr=='joy',.026*s)
        if expr in('angry','sad','shock','strain'):
            q={'angry':-.045,'strain':-.05,'sad':.045,'shock':0}[expr];b=y+(.27 if expr=='shock' else .235)*s;k.line([(ex+sd*.09*s,b-q*s),(ex-sd*.08*s,b+q*s)],.040*s)
        if expr in('happy','joy','smug'):k.oval(x+sd*.30*s,y-.07*s,.05*s,.032*s,'#ffb0a0',0)
    if expr=='shock' and not talk:k.oval(x+look*.05*s,y-.17*s,.065*s,.095*s,'#5a1f22',.022*s)
    elif expr=='strain' and not talk:k.path([(x-.13*s,y-.11*s),(x+.13*s,y-.11*s),(x+.13*s,y-.21*s),(x-.13*s,y-.21*s)],'#ffffff',.026*s);[k.line([(x+q*s,y-.11*s),(x+q*s,y-.21*s)],.016*s) for q in(-.06,0,.06)]
    else:mouth(k,x+look*.05*s,y-.12*s,.13*s,.24*s,o*talk,rd,.024*s,.8 if expr not in('sad','angry','strain') else -.6)
TH=[.62]+[.33]*6+[.40]
def pisa(c,S=1,t=0,floors=8,lean=4,bend=2,expr='happy',talk=0,look=0,arms=None,found=0,seed=1,drop=0,face=1,sway=0,lock=0,fs=1.):
    """the tower; origin at the middle of its foot; lean in degrees to the right"""
    c.save();c.scale(S,S);k=Cv(c);n=int(math.ceil(floors-1e-6));Ht=sum(TH[:n]);p=np.array([0.,0.]);FR=[]
    for i in range(n):
        q=sum(TH[:i])/3.0;a=math.radians(lean-bend*q+sway*q);FR.append((p.copy(),a));p=p+np.array([math.sin(a),math.cos(a)])*TH[i]
    if found:
        a=FR[0][1];c.save();c.rotate(-math.degrees(a));k.path([(-.56,.02),(.56,.02),(.60,-.40),(-.60,-.40)],'#c2b08c',.034,True,False);[k.line([(-.57,-.14*j),(.57,-.14*j)],.018,'#8a7a5c') for j in(1,2)];[k.line([(q+(.12 if j%2 else 0),-.14*j),(q+(.12 if j%2 else 0),-.14*j-.13)],.018,'#8a7a5c') for j in range(3) for q in(-.4,-.12,.16,.36)];c.restore()
    fh=max(.36,min(Ht*.60,1.78)) if n>1 else .30
    def arm(sd,A):
        j=min(n-1,max(0,int(next((m for m in range(n) if sum(TH[:m+1])>=fh-.30),n-1))));o,a=FR[j];b=np.array([o[0]+sd*.44*math.cos(a)+.12*math.sin(a),o[1]-sd*.44*math.sin(a)+.12*math.cos(a)]);h=b+np.array([sd*A[0],A[1]]);m=(b+h)/2+np.array([sd*.06,-.10])
        L=[tuple(b),tuple(m),tuple(h)];k.line(L,.105);k.line(L,.058,TR);k.oval(h[0],h[1],.075,.075,'#ffffff',.028)
    if arms:
        for nm,sd in(('l',-1),('r',1)):
            if arms.get(nm) and not arms.get('front'):arm(sd,arms[nm])
    for i in range(n):
        o,a=FR[i];h=TH[i];r=.46 if i<7 else .35;fr=floors-i if i==n-1 and floors<n else 1
        c.save();c.translate(float(o[0]),float(o[1])+(1-fr)*1.1);c.rotate(-math.degrees(a))
        if i==n-1 and floors<n and fr<=.02:c.restore();continue
        if i:k.path([(-r-.055,-.03),(r+.055,-.03),(r+.055,.035),(-r-.055,.035)],CR2,.030,True,False)
        w=k.path([(-r,.03),(r,.03),(r,h),(-r,h)],CR,.034,True,False);k.shade(w,-.10,0,34)
        z0=sum(TH[:i]);skip=face and z0<fh+.22 and z0+h>fh-.30 and fr>=1
        N=7 if i<7 else 5
        for j in range(N):
            b=math.radians(-72+144*j/(N-1));u=r*math.sin(b);wd=r*.21*math.cos(b)+.012
            if skip and abs(u)<.30:continue
            if i==0 and abs(u)<.13:continue
            a0=.075 if i else .10;a1=h*.60 if i else h*.62;A=[(u-wd,a0),(u-wd,a1)]+[(u-wd*math.cos(g),a1+wd*1.05*math.sin(g)) for g in np.linspace(.3,math.pi-.3,5)]+[(u+wd,a1),(u+wd,a0)]
            k.path(A,DK if i else '#d8bd90',.014,True,False)
        if i==0 and (not skip or n>2):k.path([(-.09,.03),(-.09,.27),(-.05,.34),(0,.36),(.05,.34),(.09,.27),(.09,.03)],'#7a4a2c',.024,True,False);k.oval(.045,.16,.014,.014,'#ffd23f',.006)
        if i==0 and lock:
            c.save();c.translate(0,.13);c.scale(lock,lock);from props16 import lockp;lockp(c,1.5);c.restore()
        if i==n-1:k.path([(-r-.045,h-.035),(r+.045,h-.035),(r+.045,h+.03),(-r-.045,h+.03)],CR2,.030,True,False)
        if i==7:
            k.path([(-.34,h+.03),(.34,h+.03),(.30,h+.09),(-.30,h+.09)],TR,.024,True,False);k.line([(0,h+.08),(0,h+.36)],.030);w_=.03*math.sin(t*6);k.path([(0,h+.36),(.13,h+.34+w_),(.25,h+.35-w_),(.25,h+.22-w_),(.13,h+.21+w_),(0,h+.22)],'#e8432f',.020)
        c.restore()
    if face:
        j=next((m for m in range(n) if sum(TH[:m+1])>=fh),n-1);o,a=FR[j];d=fh-sum(TH[:j]);x=o[0]+math.sin(a)*d;y=o[1]+math.cos(a)*d;c.save();c.translate(float(x),float(y));c.rotate(-math.degrees(a));tface(k,0,0,.95*fs*(1 if n>1 else .7),t,seed,expr,talk,look);c.restore()
    if arms and arms.get('front'):
        for nm,sd in(('l',-1),('r',1)):
            if arms.get(nm):arm(sd,arms[nm])
    c.restore()
def mush(c,W=2.6,H=1.25,t=0,sq=0,amp=1.,sp=3.,expr='happy',talk=0,shades=0,arms=None,cc='#b98f6a',face=1,look=0):
    """wobbly soft layer, top edge at 0"""
    k=Cv(c);T=[(x,-.02-sq*math.exp(-(x/.75)**2)+.035*amp*math.sin(x*3.1+t*sp)) for x in np.linspace(-W,W,33)];B=[(x,-H+.05*amp*math.sin(x*2.3-t*sp*.8+1)) for x in np.linspace(W,-W,25)]
    p=k.path(T+B,cc,.050);k.shade(p,0,.10,34);k.line([(x,y-.09) for x,y in T[2:-2]],.030,'#dbb48c')
    r_=np.random.RandomState(4)
    for j in range(22):
        x,y=r_.uniform(-W*.95,W*.95),-r_.uniform(.25,H-.15)
        if face and abs(x)<.62 and y>-H*.86:continue
        k.oval(x+.03*math.sin(t*2+j),y+.03*math.sin(t*sp*.7+j),.030+.04*r_.rand(),.024+.03*r_.rand(),'#9a7350',0)
    if arms:
        for sd in(-1,1):
            A=arms['l' if sd<0 else 'r'];b=(sd*.55,-.45);h=(sd*A[0],A[1]);m=((b[0]+h[0])/2+sd*.18,(b[1]+h[1])/2-.05);L=[b,m,h];k.line(L,.17);k.line(L,.105,'#d0a47a');k.oval(h[0],h[1],.10,.10,'#ffffff',.034)
    if face:
        tface(k,0,-.62,1.15,t,3,expr,talk,look)
        if shades:
            y=-.55+.5*(1-shades);[k.path([(sd*.05,y+.09),(sd*.33,y+.10),(sd*.30,y-.09),(sd*.09,y-.10)],'#1f242e',.034,True,False) or k.line([(sd*.12,y+.05),(sd*.20,y-.04)],.026,'#7f93b0') for sd in(-1,1)];k.line([(-.06,y+.07),(.06,y+.07)],.036)
def leadb(c,w=.62,h=.20):k=Cv(c);k.path([(-w/2,0),(w/2,0),(w/2-.02,h),(-w/2+.02,h)],'#7f8a9a',.036,True,False);k.line([(-w/2+.07,h-.05),(w/2-.07,h-.05)],.026,'#c2ccd8');[k.oval(q*w*.36,h*.42,.018,.018,'#5a6472',0) for q in(-1,1)]
def drillp(c,L=2.4,a=-35,spin=0,soil=0,t=0):
    """long drill pipe entering from the upper left; the tip is at the origin"""
    k=Cv(c);c.save();c.rotate(a);k.line([(-L,0),(-.10,0)],.20,INK,False);k.line([(-L,0),(-.10,0)],.13,'#c9d2da',False)
    for j in range(int(L/.16)):
        x=-L+.16*j+(spin*.16)%.16
        if x<-.14:k.line([(x-.03,-.06),(x+.03,.06)],.026,'#7f8a9a')
    k.path([(-.12,.13),(.16,0),(-.12,-.13)],'#ffc62e',.034,True,False)
    if soil:
        for j in range(6):q=(t*.55+j/6)%1;k.oval(-.2-q*(L-.3),.0,.055,.045,'#8a5f3e',.018)
    c.restore()
def barrier(c,s=1,q=1):
    k=Cv(c);c.save();c.scale(s,s)
    for x in(-.9,.9):k.line([(x,0),(x,.72)],.085,INK,False);k.line([(x,0),(x,.72)],.046,'#e6e8ec',False)
    c.save();c.translate(-.9,.62);c.rotate((1-q)*62);p=k.path([(-.08,-.08),(1.92,-.08),(1.92,.08),(-.08,.08)],'#ffffff',.036,True,False);c.save();c.clipPath(p,True);[k.path([(x,-.1),(x+.16,-.1),(x+.26,.1),(x+.10,.1)],'#e8432f',0,True,False) for x in np.arange(-.1,2.,.36)];c.restore();k.path([(-.08,-.08),(1.92,-.08),(1.92,.08),(-.08,.08)],None,.036,True,False);c.restore();c.restore()
def level_(c,s=1,a=0,b=0):
    """spirit level, bubble offset b"""
    k=Cv(c);c.save();c.rotate(a);c.scale(s,s);k.path([(-.55,-.10),(.55,-.10),(.55,.10),(-.55,.10)],'#ffc62e',.040,True,False);k.path([(-.20,-.055),(.20,-.055),(.20,.055),(-.20,.055)],'#c8f06a',.024);k.oval(b*.13,.0,.045,.036,'#ffffff',.014);c.restore()
def house(c,s=1,sh=0,cr=0,expr='shock',t=0):
    """small stiff house that cracks"""
    k=Cv(c);c.save();c.scale(s,s);c.rotate(sh);k.path([(-.42,0),(.42,0),(.42,.72),(-.42,.72)],'#f0a868',.040,True,False);k.path([(-.54,.70),(.54,.70),(0,1.14)],'#c8483a',.040,True,False);tface(k,0,.40,.85,t,5,expr,0)
    if cr>0:L=[(.10,.72),(.16,.58),(.04,.46),(.20,.30),(.10,.14),(.18,.0)];m=max(2,int(1+cr*5));k.line(L[:m],.045,INK,False);L=[(-.42,.60),(-.28,.52),(-.32,.38),(-.20,.24)];m=max(2,int(1+cr*3));k.line(L[:m],.038,INK,False)
    c.restore()
def shieldp(k,u,v,s=1,cc='#e8432f'):k.path([(u-.17*s,v+.20*s),(u+.17*s,v+.20*s),(u+.16*s,v-.02*s),(u,v-.24*s),(u-.16*s,v-.02*s)],cc,.036*s,True,False);k.line([(u,v+.18*s),(u,v-.18*s)],.045*s,'#ffffff');k.line([(u-.14*s,v+.05*s),(u+.14*s,v+.05*s)],.045*s,'#ffffff')
def spear(k,u,v,s=1):k.line([(u,v-.8*s),(u,v+.9*s)],.060*s);k.line([(u,v-.8*s),(u,v+.9*s)],.028*s,'#b98350');k.path([(u-.06*s,v+.88*s),(u+.06*s,v+.88*s),(u,v+1.12*s)],'#cfd8e0',.026*s,True,False)
def hammr(k,u,v,s=1,a=0):c=k.c;c.save();c.translate(u,v);c.rotate(a);c.scale(s,s);k.line([(0,-.1),(0,.24)],.065);k.line([(0,-.1),(0,.24)],.032,'#b98350');k.path([(-.12,.22),(.12,.22),(.12,.34),(-.12,.34)],'#8a93a0',.030,True,False);c.restore()
