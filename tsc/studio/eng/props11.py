# eleventh batch: striped cows, biting fly, paint, trophy
from props10 import *
import props2 as _p2
import inspect as _in
_src=_in.getsource(_p2.cow).replace('def cow(','def _zcow(').replace("calf=0):\n","calf=0,zeb=0,zc='#ffffff',patch=0):\n",1)
_a=_src.index("        for l,f,u,a,b in((.36,-.45");_b=_src.index("        c.restore();k.shade(p,.02*S,.09*S,40)")
_src=_src[:_a]+"""        if zeb>0:
            ns=9
            for i in range(ns):
                if i>=zeb*ns:break
                f0=-.98+1.86*i/(ns-1);wd=(.085+.02*math.sin(i*2.7))*S*max(.34,min(1,abs(math.sin(h-pr.va))*1.25));gq=min(1,zeb*ns-i)
                for sd in(-1,1):
                    Q=[P(sd*(.10+.30*math.sin(math.pi*min(1,.15+q*.75))),f0+.07*math.sin(q*5+i*1.7),1.42-.92*q*gq) for q in np.linspace(0,1,9)];m=P(0,f0,1.)
                    if P(sd*.36,f0,1.)[2]<m[2]+.02:k.line([q[:2] for q in Q],wd,zc)
"""+_src[_b:]
# striped legs and neck
_src=_src.replace("k.line(L,.140*S,cola);e=(b[0]","k.line(L,.140*S,cola);[k.line([(a[0]+(b[0]-a[0])*q-.055*S,a[1]+(b[1]-a[1])*q),(a[0]+(b[0]-a[0])*q+.055*S,a[1]+(b[1]-a[1])*q+.02*S)],.036*S,zc) for q in(.42,.58,.74) if zeb>=1];e=(b[0]")
_src=_src.replace("k.line([a[:2],b[:2]],.37*S,cola)\n","k.line([a[:2],b[:2]],.37*S,cola)\n        if zeb>.9:[k.line([(a[0]+(b[0]-a[0])*q-.15*S,a[1]+(b[1]-a[1])*q-.03*S),(a[0]+(b[0]-a[0])*q+.15*S,a[1]+(b[1]-a[1])*q+.05*S)],.055*S,zc) for q in(.30,.52)]\n",1)
_ns=dict(_p2.__dict__);exec(_src,_ns)
def zcow(c,pr,x,y,z,h,S=1,t=0,**k):_ns['LIP']=LIP if not hasattr(_p2,'LIP') else _p2.LIP;_ns['zeb']=0;_ns['_zcow'](c,pr,x,y,z,h,S,t=t,**{**dict(cola='#3d3638',colb='#2a2426',bell=0),**k})
def flyb(c,S=.3,t=0,seed=0,expr='evil',talk=0,ang=0,look=0,arms=None,flap=1,item=None,spin=0,hat=None):
    """biting fly fellow, front view, centre origin, about 1.1 S wide"""
    k=Cv(c);c.save();c.rotate(ang);c.scale(S,S);f=math.sin(t*70+seed)*flap
    for sd in(-1,1):
        c.save();c.translate(sd*.20,.14);c.rotate(sd*(-30-20*f));p=skia.Path();p.addOval(skia.Rect.MakeLTRB(-.16 if sd<0 else -.12,-.02,.12 if sd<0 else .16,.68));c.drawPath(p,skia.Paint(Color=skia.Color(226,244,255,205),AntiAlias=True));c.drawPath(p,skia.Paint(Color=skia.Color(23,18,15,255),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.034));c.restore()
    for sd in(-1,1):
        for j,y in enumerate((-.10,-.24)):q=.03*math.sin(t*11+j+sd);k.line([(sd*.20,y),(sd*.38,y-.05+q),(sd*.42,y-.20+q)],.045)
        h=(arms or {}).get('l' if sd<0 else 'r')
        if h:k.line([(sd*.20,.02),(sd*(.12+h[0]*.6),h[1]*.5-.04),(sd*h[0],h[1])],.055);k.oval(sd*h[0],h[1],.045,.045,'#6d6a78',.024)
    p=k.path([(-.20,.06),(-.27,-.16),(-.15,-.42),(0,-.50),(.15,-.42),(.27,-.16),(.20,.06)],'#5b5866',.045);k.shade(p,.05,0,40);[k.line([(-.17+.02*i,-.12-.12*i),(.17-.02*i,-.12-.12*i)],.040,'#f0c040') for i in range(3)]
    p=k.path([(-.30,.12),(-.24,.34),(0,.43),(.24,.34),(.30,.12),(.17,-.05),(0,-.09),(-.17,-.05)],'#6d6a78',.045);k.shade(p,.04,.03,34)
    for sd in(-1,1):
        x=sd*.185+look*.03
        if spin:
            k.oval(x,.20,.165,.175,'#ffffff',.034);L=[(x+.13*q*math.cos(q*13+t*14*sd),.20+.13*q*math.sin(q*13+t*14*sd)) for q in np.linspace(.08,1,26)];k.line(L,.024)
        else:
            k.oval(x,.20,.165,.175,'#d8453a',.034);k.oval(x+look*.05,.18,.070,.082,INK,0) if 0 else k.oval(x+look*.05,.18,.070,.082,'#17120f',0);k.oval(x+look*.05+.025,.215,.024,.024,'#ffffff',0);[k.oval(x-.08+.06*i,.29-.012*i,.012,.012,'#ff9a8a',0) for i in range(3)]
            if expr=='evil':k.line([(x+sd*.15,.40),(x-sd*.13,.31)],.050)
            if expr=='shock':k.line([(x+sd*.12,.43),(x-sd*.08,.43)],.040)
            if expr=='sad':k.line([(x+sd*.13,.33),(x-sd*.10,.42)],.045)
    if expr=='shock' and not talk or spin and not talk:k.oval(0,-.01,.05,.055,'#5a1f22',.022)
    else:
        o,rd=LIP(t) if talk else (0,0);mouth(k,0,.02,.10,.16,o,rd,.026,.9 if expr!='sad' else -.6);expr=='evil' and not talk and [k.path([(q-.022,.0),(q+.022,.0),(q,-.055)],'#ffffff',.010,True,False) for q in(-.045,.045)]
    if hat:c.save();c.translate(0,.42);hat(k);c.restore()
    if item:item(k)
    c.restore()
def pbucket(k,u,v,s=1,cc='#ffffff'):k.path([(u-.13*s,v+.10*s),(u+.13*s,v+.10*s),(u+.10*s,v-.16*s),(u-.10*s,v-.16*s)],'#9fb4c4',.036*s,True,False);k.oval(u,v+.10*s,.13*s,.045*s,cc,.030*s);k.line([(u-.13*s,v+.10*s),(u-.11*s,v+.27*s),(u+.11*s,v+.27*s),(u+.13*s,v+.10*s)],.022*s);k.path([(u-.10*s,v+.08*s),(u-.04*s,v+.08*s),(u-.05*s,v-.06*s),(u-.08*s,v-.03*s)],cc,.018*s)
def pbrush(k,u,v,a=0,s=1,cc='#ffffff'):c=k.c;c.save();c.translate(u,v);c.rotate(a);c.scale(s,s);k.line([(0,-.12),(0,.22)],.070);k.line([(0,-.12),(0,.22)],.034,'#c98a4a');k.path([(-.09,.22),(.09,.22),(.09,.32),(-.09,.32)],'#c4ccd4',.030,True,False);k.path([(-.085,.32),(.085,.32),(.07,.50),(0,.54),(-.07,.50)],cc,.032);c.restore()
def stomtr(c,s=1,t=0):
    """little plastic stomach on a wooden stand"""
    k=Cv(c);c.save();c.scale(s,s);k.path([(-.26,0),(.26,0),(.22,.12),(-.22,.12)],'#9a6a42',.036,True,False);k.line([(0,.12),(0,.26)],.07);k.line([(0,.12),(0,.26)],.03,'#ffd23f');p=k.path([(-.02,.92),(.08,.92),(.10,.74),(.26,.70),(.30,.48),(.16,.28),(-.10,.24),(-.28,.32),(-.32,.42),(-.20,.44),(-.06,.44),(.02,.56),(-.03,.74)],'#ff9aa8',.040);k.shade(p,.03,.03,34);k.line([(.12,.62),(.18,.50)],.030,'#ffd6dc');c.restore()
