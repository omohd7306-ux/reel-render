# second batch of creatures and machines: cow, ant, caterpillar, butterfly, single-rail train, camel, net
import inspect,cv2
import props as _P
from props import *
from props import _weevil
# ---------------- ant = weevil body plan without the snout, own colours, big abdomen
_s=inspect.getsource(_weevil).replace('def weevil(','def _ant(').replace("A1,A2,BL='#a8502c','#7c341d','#f0c98a';legc='#3a2119'","A1,A2,BL='#c4532e','#8a321c','#e08a55';legc='#5a2418'").replace("'#b85c33'","'#cf5f36'")
i=_s.index('        def snout():');j=_s.index('        front=math.cos(yaw)>-.15')
_s=_s[:i]+'''        def snout():
            for sd in(-1,1):
                a,b=fp(sd*20,-52,1.0),fp(sd*7,-66,1.20)
                if a[2]>.0:k.line([a[:2],b[:2]],.052*S,INK);k.line([a[:2],b[:2]],.022*S,'#7a2c18')
'''+_s[j:]
_s=_s.replace("    def body():\n","    def abd():\n        a=P(0,-.44,.34);p_=k.path([(a[0]+.27*S*math.cos(q),a[1]+.24*S*math.sin(q)) for q in np.linspace(0,6.283,12,endpoint=False)],A1,.034*S);k.shade(p_,.05*S,0,46);[k.line([(a[0]-.2*S,a[1]+d*S),(a[0],a[1]+(d-.04)*S),(a[0]+.2*S,a[1]+d*S)],.014*S,A2) for d in(-.08,.06)]\n    def body():\n",1).replace("    if feet:[leg","    if order:abd()\n    if feet:[leg",1).replace("    if order:headf()\n    arm(-near,0)","    if not order:abd()\n    if order:headf()\n    arm(-near,0)",1)
exec(_s)
def ant(c,pr,x,y,z,h,S=.5,**k):
    k=rig.ease_pose(('ant',k.get('seed',0),round(S,2)),x,y,k,lambda n:(.36,.12,.46))
    if k is not None:return _ant(c,pr,x,y,z,h,S,**k)
# ---------------- cow
def cow(c,pr,x,y,z,h,S=1,t=0,ph=0,w=0,expr='calm',talk=0,head=0,graze=0,munch=0,seed=0,jump=0,cola='#f6efe2',colb='#8a4a2c',bell=1,roll=0,calf=0):
    k=Cv(c);F,Lf=fr(h);O=np.array([x,y,z],float);bob=.02*math.cos(2*ph)*w
    P=lambda l,f,u:pr(O+Lf*l*S+F*f*S+np.array([0,0,(u+bob)*S+jump]))
    lg=1.12 if calf else 1
    def leg(l,f,q):
        s_=math.sin(ph+q)*w;up=max(0,math.cos(ph+q))*.10*w;a=P(l,f,.72);kn=P(l,f+.13*s_,.36+up*.6);b=P(l,f+.22*s_,.07+up-bob);L=[a[:2],kn[:2],b[:2]];k.line(L,.200*S);k.line(L,.140*S,cola);e=(b[0],b[1]-.03*S);k.line([b[:2],e],.205*S);k.line([b[:2],e],.15*S,'#4a3a34')
    LG=[(-.21,-.52,0),(.21,-.52,math.pi),(-.21,.50,math.pi),(.21,.50,0)];LG.sort(key=lambda q:-P(q[0],q[1],.2)[2]);[leg(*q) for q in LG]
    def body():
        pts=[]
        for f,u,r in((-.62,.99,.35),(-.2,.95,.38),(.25,.96,.38),(.60,1.02,.34)):
            q=P(0,f,u);pts+=[(q[0]+r*S*math.cos(a),q[1]+r*S*math.sin(a)) for a in np.linspace(0,6.283,18,endpoint=False)]
        ud=P(0,-.36,.60);k.oval(ud[0],ud[1],.13*S,.12*S,'#f3b0a8',.028*S) if not calf else None
        hu=cv2.convexHull(np.array(pts,np.float32))[:,0];hu=hu[::max(1,len(hu)//14)];p=k.path([tuple(map(float,q)) for q in hu],cola,.036*S);c.save();c.clipPath(p,True)
        for l,f,u,a,b in((.36,-.45,1.10,.24,.20),(.36,.20,.88,.20,.24),(.34,.62,1.16,.16,.15),(-.36,-.25,.92,.26,.22),(-.36,.45,1.12,.22,.17),(.0,-.95,1.10,.20,.20),(0,.92,.92,.18,.2)):
            q=P(l,f,u);m=P(0,f if abs(l)>.1 else 0,u)
            if q[2]<m[2]+.02:
                fs=max(.35,abs(math.cos(h-pr.va)) if abs(l)<.1 else abs(math.sin(h-pr.va)));k.path([(q[0]+a*S*fs*(1+.22*math.sin(i*2.1+seed+f*9))*math.cos(i*.785),q[1]+b*S*(1+.2*math.cos(i*1.7+f*5))*math.sin(i*.785)) for i in range(8)],colb,0)
        c.restore();k.shade(p,.02*S,.09*S,40)
    def tail():
        a,b,d=P(0,-.95,1.18),P(.10*math.sin(t*3+seed),-1.12,.85),P(.22*math.sin(t*3+seed+.6),-1.10,.50);L=[q[:2] for q in(a,b,d)];k.line(L,.066*S);k.line(L,.030*S,cola);k.oval(d[0],d[1],.055*S,.085*S,colb,.024*S)
    g=sm(graze);hc=(0,.98+.16*g,1.30-.86*g)
    def neck():
        a=P(0,.66,1.10);b=P(0,hc[1]-.10,hc[2]-.06);k.line([a[:2],b[:2]],.44*S);k.line([a[:2],b[:2]],.37*S,cola)
    def headf():
        hh=h+math.radians(head);yaw=math.atan2(math.sin(hh-pr.va),-math.cos(hh-pr.va));cx,cy,_=P(*hc);cy+=.025*S*abs(math.sin(t*8+seed))*munch;fx,fz=math.sin(yaw),math.cos(yaw);R=.25*S
        fp=lambda l,f,u:(cx+R*(l*fz+f*fx),cy+R*u,-l*fx+f*fz)
        for sd in(-1,1):
            a,b,d=fp(sd*.62,-.05,.85),fp(sd*1.02,-.05,1.15),fp(sd*1.0,.05,1.62)
            if not calf:k.line([a[:2],b[:2],d[:2]],.105*S);k.line([a[:2],b[:2],d[:2]],.058*S,'#efe0b8')
            a,b=fp(sd*.8,-.1,.45),fp(sd*1.75,-.2,.30+.14*math.sin(t*3+sd+seed)-(.35 if expr=='sad' else 0));k.line([a[:2],b[:2]],.170*S);k.line([a[:2],b[:2]],.112*S,colb)
        mz=fp(0,.80,-.62)
        q=[(cx-R*.92,cy+R*.35),(cx-R*.62,cy+R*.95),(cx+R*.62,cy+R*.95),(cx+R*.92,cy+R*.35),(mz[0]+R*.66,mz[1]-R*.05),(mz[0]-R*.66,mz[1]-R*.05)];p=k.path(q,cola,.032*S);c.save();c.clipPath(p,True)
        a=fp(-.62,.45,.42);k.oval(a[0],a[1],R*.55,R*.62,colb,0);c.restore();k.shade(p,.05*S,.0,30)
        o,rd=LIP(t) if talk else (0,0);bk=(t+seed*1.7)%3.1<.1
        if fz>-.25:
            jaw=(o*.32 if talk else .16*abs(math.sin(t*8+seed)) if munch else 0);side=.10*math.sin(t*8+seed)*munch
            if jaw>.03:k.oval(mz[0]+side*R,mz[1]-R*(.42+jaw),R*.50*(1-.3*rd),R*(.22+jaw*.8),'#6a2628',.026*S);k.oval(mz[0]+side*R,mz[1]-R*(.55+jaw*1.3),R*.30,R*.13,'#e0707a',0)
            k.oval(mz[0],mz[1]-R*.14,R*.78,R*.50,'#f3b8ac',.030*S)
            for sd in(-1,1):n=fp(sd*.34,1.02,-.66);k.oval(n[0],n[1],R*.10,R*.13,'#a55a58',0)
            if jaw<=.03:k.line([(mz[0]-R*.34,mz[1]-R*.38),(mz[0],mz[1]-R*(.46 if expr!='sad' else .32)),(mz[0]+R*.34,mz[1]-R*.38)],.018*S)
            if munch:a=(mz[0]+R*.5,mz[1]-R*.45);[k.line([a,(a[0]+R*(.55+.1*i),a[1]+R*(.35-.28*i+.1*math.sin(t*8+i)))],.026*S,'#4f9e24') for i in range(3)]
        for sd in(-1,1):
            e=fp(sd*.46,.62,.34)
            if e[2]>-.05:
                eye(k,e[0],e[1],.076*S*(1.25 if expr=='shock' else 1),fx*.6,-.2,.45 if expr=='smug' else .0,bk and expr!='shock',expr=='joy',.018*S,max(.5,min(1,e[2]+.35)))
                if expr in('sad','shock'):d_=.035*sd*S;k.line([(e[0]-.07*S,e[1]+.13*S+(d_ if expr=='sad' else 0)),(e[0]+.07*S,e[1]+.13*S-(d_ if expr=='sad' else 0))],.026*S)
        if bell and g<.5 and not talk:b=fp(0,.1,-1.15);k.path([(b[0]-.05*S,b[1]+.06*S),(b[0]+.05*S,b[1]+.06*S),(b[0]+.08*S,b[1]-.07*S),(b[0]-.08*S,b[1]-.07*S)],'#e0ad35',.024*S,True,False)
    if P(*hc)[2]<P(0,0,1)[2]:tail();body();neck();headf()
    else:headf();neck();body();tail()
# ---------------- caterpillar crawling along its heading
def cater(c,pr,x,y,z,h,S=.4,t=0,go=0,expr='happy',talk=0,feel=0,munch=0,seed=0,lift=0,jump=0,n=6,rx=0):
    k=Cv(c);F,Lf=fr(h);O=np.array([x,y,z],float);Q=[]
    for i in range(n):
        q=i/(n-1);w=math.sin(t*7-i*1.1)*go;Q.append((0+.05*math.sin(t*3+i),-.95*q*1.35,.22+.09*max(0,w)+lift*(1-q)**2*.7,i))
    P=lambda l,f,u:pr(O+Lf*l*S+F*f*S+np.array([0,0,u*S+jump]))
    D=[(P(*q[:3]),q[3]) for q in Q];D.sort(key=lambda q:-q[0][2])
    for (px,py,_),i in D:
        r=(.235-.012*i)*S;hd=i==0
        if not hd:
            for sd in(-1,1):a=P(sd*.12,Q[i][1],.05);k.oval(a[0],a[1],.045*S,.05*S,'#a85a6a',.018*S)
        k.oval(px,py,r+.022*S,r+.022*S,'#17120f',0);k.oval(px,py,r,r,'#f2a9b4' if i%2==0 else '#e88fa0',0);k.oval(px-r*.3,py+r*.4,r*.35,r*.25,'#ffd6dc',0)
        if hd:
            yaw=math.atan2(math.sin(h-pr.va),-math.cos(h-pr.va));fx,fz=math.sin(yaw),math.cos(yaw)
            for sd in(-1,1):
                if feel:a=(px+r*(sd*.45*fz),py+r*.8);b=(a[0]+sd*r*.45*feel,a[1]+r*.9*feel);d=(b[0]+sd*r*.55*feel,b[1]+r*(.1+.2*math.sin(t*9+sd))*feel);k.line([a,b,d],.050*S);k.line([a,b,d],.018*S,'#7a4a30');k.oval(d[0],d[1],.045*S,.045*S,'#cf5f36',.016*S)
            if fz>-.35:
                o,rd=LIP(t) if talk else (0,0)
                for sd in(-1,1):e=(px+r*(sd*.42*max(.4,fz)+.6*fx),py+r*.18);eye(k,e[0],e[1],r*.34,fx*.6,0,.45 if expr=='smug' else 0,(t+seed)%2.6<.1,expr=='joy',.018*S)
                m=(px+r*.62*fx,py-r*.38)
                mouth(k,m[0],m[1],r*.38,r*.5,(.15+.6*abs(math.sin(t*10))) if munch else o*talk,rd,.018*S,.7)
                [k.oval(px+r*(sd*.72*fz+.5*fx),py-r*.22,r*.13,r*.08,'#ff7a92',0) for sd in(-1,1)]
def grub(c,s=.2,t=0,seed=0,sad=0):
    k=Cv(c);c.save();c.scale(s,s);p=k.path([(-.5,-.2),(-.55,.25),(-.2,.62),(.25,.60),(.55,.22),(.48,-.22),(0,-.34)],'#fdf6e6',.06);k.shade(p,0,.12,26);[k.line([(-.3+.3*i,-.26),(-.34+.3*i,-.05)],.03,'#d8c9a8') for i in range(3)]
    for sd in(-1,1):eye(k,sd*.18,.22,.11,0,0,0,(t+seed)%2.2<.12 or not sad,0,.04)
    mouth(k,0,.02,.10,.12,.5 if sad else 0,.8,.04);c.restore()
# ---------------- butterfly, drawn in place; f = flap phase
def butter(c,S=1,f=0,ang=0,face=1,colr='#5aa6ee',al=1.):
    k=Cv(c);c.save();c.rotate(ang);c.scale(S,S)
    if al<1:c.saveLayerAlpha(None,int(255*al))
    q=.30+.70*abs(math.cos(f))
    for sd in(-1,1):
        X=lambda P:[(sd*(.03+x*q),y) for x,y in P]
        lo=k.path(X([(0,-.02),(.34,.02),(.52,-.22),(.34,-.50),(.06,-.26)]),'#3f86d6',.045);up=k.path(X([(0,.02),(.16,.50),(.62,.62),(.74,.30),(.42,.02)]),colr,.045)
        c.save();c.clipPath(up,True);k.path(X([(.16,.50),(.62,.62),(.74,.30),(.42,.02)]),None,.13,False,True,col('#2b3f6b'));c.restore()
        for x,y,r in((.34,.36,.055),(.46,.24,.045),(.28,.20,.04),(.30,-.22,.035),(.38,-.32,.03)):a=X([(x,y)])[0];k.oval(a[0],a[1],r*q,r,'#1b2a4c',0)
    k.line([(0,.16),(0,-.26)],.13);k.line([(0,.14),(0,-.24)],.075,'#5a6b8a')
    for sd in(-1,1):k.line([(0,.24),(sd*.10,.42),(sd*.17,.50)],.028)
    k.oval(0,.20,.10,.10,'#7d90b5',.032)
    if face:[k.oval(sd*.042,.22,.034,.040,'#ffffff',.010) or k.oval(sd*.042,.215,.016,.02,'#17120f',0) for sd in(-1,1)];k.line([(-.03,.155),(0,.14),(.03,.155)],.014)
    if al<1:c.restore()
    c.restore()
def net(k,u,v,S,a=-20):
    c=k.c;c.save();c.translate(u,v);c.rotate(a);k.line([(0,-.35),(0,.85)],.062);k.line([(0,-.35),(0,.85)],.034,'#c08a4a')
    p=k.path([(-.20,1.02),(-.24,.72),(-.50,.60),(-.42,.86)],'#f2f5ee',.022);k.path([(0,.85),(-.13,.92),(-.24,1.05),(-.05,1.22),(.15,1.10),(.10,.92)],None,.050,True);k.path([(0,.85),(-.13,.92),(-.24,1.05),(-.05,1.22),(.15,1.10),(.10,.92)],None,.022,True,True,col('#c9a24a'));c.restore()
def glassm(k,u,v,S):
    k.line([(u,v-.12),(u+.03,v+.08)],.055);k.line([(u,v-.12),(u+.03,v+.08)],.03,'#8a5a34');k.oval(u+.06,v+.21,.13,.13,'#cfeefb',.040);k.line([(u+.0,v+.25),(u+.05,v+.29)],.02,'#ffffff')
def note(c,s=1,colr='#ffd23f'):
    k=Cv(c);k.line([(.06*s,-.1*s),(.06*s,.18*s),(.16*s,.12*s)],.05*s);k.oval(.0,-.12*s,.085*s,.065*s,colr,.03*s);k.line([(.06*s,-.1*s),(.06*s,.18*s),(.16*s,.12*s)],.018*s,colr)
def shades(k,x,y,r):[k.path([(x+sd*r*1.0-r*.8,y+r*.4),(x+sd*r*1.0+r*.8,y+r*.4),(x+sd*r*1.0+r*.55,y-r*.6),(x+sd*r*1.0-r*.55,y-r*.6)],'#20242c',r*.2,True,False) for sd in(-1,1)]
# ---------------- solid boxes for the train. frame: lateral, forward, up; roll about the rail
RAILZ=1.05
class Fr:
    def __init__(s,x,y,h,roll=0,z=0,jump=0):
        F,L=fr(h);s.o=np.array([x,y,z+RAILZ+jump],float);cr,sr=math.cos(roll),math.sin(roll);U=np.array([0,0,1.]);s.F=F;s.L=L*cr-U*sr;s.U=L*sr+U*cr
    def w(s,l,f,u):return s.o+s.L*l+s.F*f+s.U*(u-RAILZ)
_FC=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
def shd(cc,m):
    v=cc.lstrip('#');return '#%02x%02x%02x'%tuple(max(0,min(255,int(int(v[i:i+2],16)*m))) for i in(0,2,4))
class Solid:
    def __init__(s,c,pr,fr_):s.k=Cv(c);s.c=c;s.pr=pr;s.fr=fr_;s.q=[]
    def P(s,l,f,u):return s.pr(s.fr.w(l,f,u))
    def box(s,l0,l1,f0,f1,u0,u1,colr,lw=.032,deco=None):
        V=[s.P(l,f,u) for l in(l0,l1) for f in(f0,f1) for u in(u0,u1)];d=sum(v[2] for v in V)/8;m=s.P((l0+l1)/2,(f0+f1)/2,(u0+u1)/2)[2]
        def dr():
            for n,Fc in enumerate(_FC):
                p=[V[i] for i in Fc];A=sum(p[i][0]*p[(i+1)%4][1]-p[(i+1)%4][0]*p[i][1] for i in range(4))
                if A>=-0.0005:continue
                s.k.path([q[:2] for q in p],shd(colr,(.80,.80,.90,.90,.66,1.12)[n]),lw,True,False)
            if deco:deco(s)
        s.q.append((m,dr))
    def cyl(s,l,f0,f1,u,r,colr,cap='#3a4146',lw=.032):
        A=np.linspace(0,6.283,18,endpoint=False);a0=[s.P(l+r*math.cos(a),f0,u+r*math.sin(a)) for a in A];a1=[s.P(l+r*math.cos(a),f1,u+r*math.sin(a)) for a in A]
        def dr():
            hu=cv2.convexHull(np.array([q[:2] for q in a0+a1],np.float32))[:,0];p=s.k.path([tuple(map(float,q)) for q in hu],colr,lw,True,False);s.k.shade(p,0,.10,48)
            for f in np.linspace(f0,f1,4)[1:-1]:
                L=[s.P(l+r*math.cos(a),f,u+r*math.sin(a)) for a in np.linspace(0,6.283,25)];mz=s.P(l,f,u)[2];L=[q[:2] for q in L if q[2]<mz+.01];len(L)>2 and s.k.line(L[:],.018,'#d9a63a') if False else None
            e=a0 if s.P(l,f0,u)[2]<s.P(l,f1,u)[2] else a1;s.k.path([q[:2] for q in e],cap,lw*.9,True,False)
        s.q.append((s.P(l,(f0+f1)/2,u)[2],dr))
    def pipe(s,l,f,u0,u1,r,colr,top=None):
        def dr():
            a,b=s.P(l,f,u0),s.P(l,f,u1);s.k.line([a[:2],b[:2]],2*r+.05,smooth=False);s.k.line([a[:2],b[:2]],2*r,colr,False)
            if top:s.k.oval(b[0],b[1],r*1.6,r*.8,top,.03)
        s.q.append((s.P(l,f,(u0+u1)/2)[2],dr))
    def item(s,l,f,u,fn):s.q.append((s.P(l,f,u)[2],fn))
    def draw(s):
        s.q.sort(key=lambda q:-q[0]);[d() for _,d in s.q]
def loco(s,f,t,roll=0,col1='#2f6b4a',puff=True):
    """twin-boiler engine sitting astride the rail; f = front of the engine, extends back 3.4"""
    for sd in(-1,1):
        s.box(sd*.52-.42,sd*.52+.42,f-2.9,f-.25,.30,.92,'#8f2f2a');s.cyl(sd*.52,f-2.0,f,1.42,.37,col1);s.pipe(sd*.52,f-.38,1.75,2.38,.105,'#2b3036','#4a5258');s.pipe(sd*.52,f-1.2,1.72,1.98,.13,'#d9a63a','#f0c95a')
        def lamp_(sd=sd):q=s.P(sd*.52,f+.03,1.42);s.k.oval(q[0],q[1],.16,.16,'#d9a63a',.028);s.k.oval(q[0],q[1],.085,.085,'#2b3036',.014)
        s.q.append((s.P(sd*.52,f,1.42)[2]-.42,lamp_)) if s.P(0,f,1)[2]<s.P(0,f-2,1)[2] else None
    s.box(-.98,.98,f-3.35,f-2.05,.92,1.62,col1);s.box(-1.08,1.08,f-3.45,f-1.95,2.42,2.54,'#2b3036')
    for sd in(-1,1):
        for q in(-3.3,-2.1):s.pipe(sd*.90,f+q,1.60,2.42,.045,'#d9a63a')
    def fl():q=s.P(0,f+.02,1.12);s.k.oval(q[0],q[1],.13,.13,'#ffe9a0',.03)
    s.q.append((s.P(0,f,1.1)[2]-.05,fl)) if s.P(0,f,1)[2]<s.P(0,f-2,1)[2] else None
def coach(s,f,L=3.0,col1='#7a2f3a',cream='#f3e6c4',ppl=None):
    """closed coach in two halves hanging either side of the rail; front at f"""
    s.box(-1.05,1.05,f-L,f,1.28,2.28,cream);s.box(-1.14,1.14,f-L-.06,f+.06,2.28,2.40,'#4a5258')
    for sd in(-1,1):s.box(sd*.64-.41,sd*.64+.41,f-L,f,.36,1.28,col1)
    def win():
        for sd in(-1,1):
            if s.P(sd*1.05,f-L/2,1.8)[2]<s.P(0,f-L/2,1.8)[2]:
                for i in range(3):
                    a,b=f-L*(i+.18)/3,f-L*(i+.82)/3;q=[s.P(sd*1.055,a,1.46),s.P(sd*1.055,b,1.46),s.P(sd*1.055,b,2.10),s.P(sd*1.055,a,2.10)];p=s.k.path([v[:2] for v in q],'#8fc3d6',.026,True,False)
                    if ppl:s.c.save();s.c.clipPath(p,True);m=s.P(sd*1.055,(a+b)/2,1.62);ppl(s,sd,i,m);s.c.restore()
        e=f if s.P(0,f,1.8)[2]<s.P(0,f-L,1.8)[2] else f-L
        for sd in(-1,1):s.k.path([s.P(sd*.52-.30,e,1.5)[:2],s.P(sd*.52+.30,e,1.5)[:2],s.P(sd*.52+.30,e,2.08)[:2],s.P(sd*.52-.30,e,2.08)[:2]],'#8fc3d6',.026,True,False)
    s.q.append((min(s.P(l,f-q,1.8)[2] for l in(-1.05,1.05) for q in(0,L))-.01,win))
def wagon(s,f,L=2.4,colr='#a9743a'):
    """open wagon: a tray on either side of the rail"""
    for sd in(-1,1):
        s.box(sd*.78-.56,sd*.78+.56,f-L,f,.40,.50,colr);[s.pipe(sd*.78+q,f-e,.5,1.12,.035,'#7a4a26') for q in(-.54,.54) for e in(.02,L-.02)]
    s.box(-.16,.16,f-L,f,1.06,1.20,'#4a5258');[s.pipe(sd*.22,f-e,.45,1.12,.05,'#4a5258') for sd in(-1,1) for e in(.1,L/2,L-.1)]
def smoke(c,t,n=7,s=1,seed=0,colr='#f4f1ea'):
    for i in range(n):q=((t*.8+i/n+seed)%1);r=(.10+.34*q)*s;c.drawCircle((-.5*q-.25*q*q)*s,(1.25*q)*s,r+.02,skia.Paint(Color=skia.Color(60,50,60,int(150*(1-q)**1.3)),AntiAlias=True));c.drawCircle((-.5*q-.25*q*q)*s,(1.25*q)*s,r,skia.Paint(Color=skia.Color(*[int(colr[j:j+2],16) for j in(1,3,5)],int(235*(1-q)**1.2)),AntiAlias=True))
# ---------------- camel with two equal loads
def camel(c,pr,x,y,z,h,S=1,t=0,ph=0,w=0,load=1,expr='smug',swing=0,seed=0):
    k=Cv(c);F,Lf=fr(h);O=np.array([x,y,z],float);bob=.03*math.cos(2*ph)*w;P=lambda l,f,u:pr(O+Lf*l*S+F*f*S+np.array([0,0,(u+bob)*S]));A='#d9a562';B='#b98243'
    def leg(l,f,q):
        s_=math.sin(ph+q)*w;up=max(0,math.cos(ph+q))*.14*w;a=P(l,f,1.25);kn=P(l,f+.16*s_,.66+up*.6);b=P(l,f+.28*s_,.05+up-bob);L=[a[:2],kn[:2],b[:2]];k.line(L,.170*S);k.line(L,.115*S,A);k.oval(b[0],b[1]-.01*S,.10*S,.055*S,B,.026*S);k.oval(kn[0],kn[1],.075*S,.075*S,B,0)
    LG=[(-.20,-.50,0),(.20,-.50,math.pi),(-.20,.48,math.pi),(.20,.48,0)];LG.sort(key=lambda q:-P(q[0],q[1],.2)[2]);[leg(*q) for q in LG]
    def body():
        pts=[]
        for f,u,r in((-.55,1.42,.33),(0,1.46,.36),(.52,1.46,.33),(0,1.92,.16)):q=P(0,f,u);pts+=[(q[0]+r*S*math.cos(a),q[1]+r*S*math.sin(a)) for a in np.linspace(0,6.283,18,endpoint=False)]
        hu=cv2.convexHull(np.array(pts,np.float32))[:,0];hu=hu[::max(1,len(hu)//14)];p=k.path([tuple(map(float,q)) for q in hu],A,.036*S);k.shade(p,.02*S,.10*S,40)
    def pan(sd):
        if not load:return
        q=P(sd*(.52+.03*math.sin(t*5)*swing),0,1.26);m=P(0,0,1.95);k.line([m[:2],(q[0],q[1]+.2*S)],.05*S);k.line([m[:2],(q[0],q[1]+.2*S)],.022*S,'#c8402f')
        p=k.path([(q[0]-.27*S,q[1]+.26*S),(q[0]+.27*S,q[1]+.26*S),(q[0]+.31*S,q[1]-.22*S),(q[0]-.31*S,q[1]-.22*S)],'#3f7fb5' if load==1 else '#c8402f',.034*S);k.shade(p,.03*S,.05*S,40);[k.line([(q[0]-.28*S,q[1]+d*S),(q[0]+.28*S,q[1]+d*S)],.030*S,'#ffd23f') for d in(.10,-.08)]
    def headn():
        a,b,d=P(0,.72,1.45),P(0,1.10,1.52),P(0,1.20,2.10);L=[q[:2] for q in(a,b,d)];k.line(L,.30*S);k.line(L,.235*S,A)
        yaw=math.atan2(math.sin(h-pr.va),-math.cos(h-pr.va));fx,fz=math.sin(yaw),math.cos(yaw);cx,cy=d[0],d[1]+.05*S;R=.20*S;fp=lambda l,f,u:(cx+R*(l*fz+f*fx),cy+R*u,-l*fx+f*fz)
        for sd in(-1,1):e=fp(sd*.8,-.3,.9);k.oval(e[0],e[1],.05*S,.07*S,B,.022*S)
        m=fp(0,1.25,-.25);L=[(cx,cy),m[:2]];k.line(L,.40*S);k.line(L,.335*S,A);k.oval(m[0],m[1]-.03*S,.155*S,.12*S,'#e8c48a',.0)
        k.line([(m[0]-.09*S,m[1]-.05*S),(m[0],m[1]-.075*S+.02*S*math.sin(t*7)),(m[0]+.09*S,m[1]-.045*S)],.02*S)
        for sd in(-1,1):
            e=fp(sd*.62,.45,.38)
            if e[2]>-.1:eye(k,e[0],e[1],.062*S,fx*.5,0,.45 if expr=='smug' else 0,(t+seed)%2.8<.1,expr=='joy',.018*S,max(.5,min(1,e[2]+.4)))
    far=-1 if P(-.5,0,1.2)[2]>P(.5,0,1.2)[2] else 1
    if P(0,1.2,2)[2]>P(0,0,1.4)[2]:headn();pan(far);body();pan(-far)
    else:pan(far);body();pan(-far);headn()
# extra people
rig.LK.update({'uncle':{'top':'#a8433a','top2':'#7d2f29','leg':'#4a4f63','hair':'#8a8a92','shoe':'#201713','hat':'bowler','must':1.2,'vest':'#e8c25a','fat':1.55},
'guard':{'top':'#2f4a7a','top2':'#22365c','leg':'#22365c','hair':'#c4752e','shoe':'#17120f','hat':'cap','must':.8,'vest':'#d9a63a'},
'lart':{'top':'#6b4f7f','top2':'#503a61','leg':'#5a5348','hair':'#2a1d17','shoe':'#201713','hat':'top','must':1.1,'vest':'#e8dcc0'},
'coll':{'top':'#8f7a4a','top2':'#6b5a34','leg':'#6b5a34','hair':'#c4752e','shoe':'#2b1d18','hat':'safari','must':1.0,'glass':1,'vest':'#c8543a'},
'sci2':{'top':'#f1f1ea','top2':'#d2d2c8','skirt':'#5a7a8f','hair':'#8a4b25','shoe':'#2b1d18','hat':None,'female':1,'glass':1},
'tour':{'top':'#e8c23a','top2':'#c49c22','leg':'#3f6fa5','hair':'#3a2419','shoe':'#f1f1ea','hat':'cap','must':0},
'tour2':{'top':'#e8607a','top2':'#c4465f','skirt':'#3f6fa5','hair':'#d19a3c','shoe':'#f1f1ea','hat':None,'female':1}})
