# 3D skeleton -> 2D ink puppet. World metres, z up. heading h: direction the character faces (atan2(dx,dy) => 0 = +y)
import math,skia,numpy as np
from functools import lru_cache
from chars import Cv,INK,col
class Pr:
    """projects a world point to billboard canvas coords (u right, v up, depth)"""
    def __init__(s,C,R,ft,org):
        s.C=np.asarray(C,float);s.R=np.asarray(R,float);s.o=np.asarray(org,float);q=s.R@(s.o-s.C);s.d0=q[2];s.u0=q[0]/q[2];s.v0=q[1]/q[2]
        fh=np.array([s.R[2][0],s.R[2][1]]);v=s.o[:2]-s.C[:2];s.va=math.atan2(v[0],v[1]);s.pitch=math.asin(max(-1,min(1,(s.C[2]-s.o[2]-1.2)/max(.5,np.linalg.norm(s.o-s.C)))))
    def __call__(s,p):
        q=s.R@(np.asarray(p,float)-s.C);z=max(q[2],.15);return ((q[0]/z-s.u0)*s.d0,(q[1]/z-s.v0)*s.d0,q[2])
class Sh:
    """orthographic side projector for the shadow plane"""
    def __init__(s,side,nv,org):s.sd=side;s.nv=nv;s.o=np.asarray(org,float);s.va=math.atan2(nv[0],nv[1]);s.pitch=0
    def __call__(s,p):q=np.asarray(p,float)-s.o;return (float(q@s.sd),float(q[2]),float(q@s.nv))
CUR={}
LIP=lambda t:(abs(math.sin(t*14))*(.6+.4*math.sin(t*5.7)),0)
# ---------------- locomotion
def sm(x):x=min(1,max(0,x));return x*x*(3-2*x)
class Path:
    """way: list of (t,x,y). constant speed per leg with eased starts/stops when consecutive points are equal. face: list of (t,angle_deg) overrides when standing"""
    def __init__(s,way,face=None,L=.46,z=None,run=False):
        s.L=L;s.z=z or (lambda x,y:0.);s.run=run
        t=np.array([w[0] for w in way],float);P=np.array([w[1:3] for w in way],float)
        T=np.arange(t[0]-1,t[-1]+1,1/120.);X=np.stack([np.interp(T,t,P[:,0]),np.interp(T,t,P[:,1])],1)
        n=41 if not run else 25;k=np.hanning(n);k/=k.sum();pad=np.pad(X,((n//2,n//2),(0,0)),'edge');X=np.stack([np.convolve(pad[:,i],k,'valid') for i in(0,1)],1)
        dX=np.gradient(X,1/120.,axis=0);sp=np.linalg.norm(dX,axis=1);s.T=T;s.X=X;s.S=np.concatenate([[0],np.cumsum((sp[1:]+sp[:-1])/2/120.)]);s.V=sp
        h=np.full(len(T),np.nan);mv=sp>.06;h[mv]=np.arctan2(dX[mv,0],dX[mv,1])
        idx=np.where(mv)[0]
        if len(idx):
            h=np.where(mv,h,np.nan);last=h[idx[0]]
            for i in range(len(h)):
                if np.isnan(h[i]):h[i]=last
                last=h[i]
        else:h[:]=0
        s.mv=mv;h=np.unwrap(h)
        if face:
            for a,(t0,ang) in enumerate(face):
                t1=face[a+1][0] if a+1<len(face) else 1e9;m=(T>=t0)&(T<t1)&(~mv);tg=math.radians(ang)
                if m.any():h[m]=tg
            h=np.unwrap(h)
        n=55;k=np.hanning(n);k/=k.sum();s.H=np.convolve(np.pad(h,(n//2,n//2),'edge'),k,'valid')
    def at(s,t):
        g=lambda A:float(np.interp(t,s.T,A));return g(s.X[:,0]),g(s.X[:,1]),g(s.S),g(s.V),g(s.H)
    def onpath(s,d):
        if d<=0:a=s.X[0]+(s.X[min(len(s.X)-1,60)]-s.X[0])*0;return float(s.X[0,0]),float(s.X[0,1])
        d=min(d,s.S[-1]);i=np.searchsorted(s.S,d);i=min(max(i,1),len(s.S)-1);w=(d-s.S[i-1])/max(1e-9,s.S[i]-s.S[i-1]);p=s.X[i-1]*(1-w)+s.X[i]*w;return float(p[0]),float(p[1])
    def headat(s,d):
        i=min(np.searchsorted(s.S,max(0,min(d,s.S[-1]))),len(s.H)-1);return float(s.H[i])
    def feet(s,t,wid=.085):
        """world foot positions: each foot is locked to the ground during stance. returns [(x,y,z,toe pitch)]*2 (left,right), phase, walkweight"""
        x,y,d,v,h=s.at(t);L=s.L;out=[];duty=.60 if not s.run else .38;w=sm(v/.35)
        for i in(0,1):
            c=d/(2*L)+i*.5;n=math.floor(c);f=c-n;lat=wid*(1 if i==0 else -1)
            def plant(m):
                dd=(m-i*.5+duty/2)*2*L;px,py=s.onpath(dd);hh=s.headat(dd)
                ex=dd-min(max(dd,0),s.S[-1]);px+=math.sin(hh)*ex*.0;py+=math.cos(hh)*ex*.0
                return np.array([px+math.cos(hh)*lat*-1,py+math.sin(hh)*lat])
            if f<duty:
                p=plant(n);q=f/duty;zz=0;pit=0
                if q<.14:pit=(1-q/.14)*.42
                elif q>.72:pit=-(q-.72)/.28*.75;zz=max(0,(q-.72)/.28)*.045
            else:
                q=(f-duty)/(1-duty);e=q*q*(3-2*q);p=plant(n)*(1-e)+plant(n+1)*e;zz=math.sin(math.pi*q)*(.10 if not s.run else .22)+.045*(1-q)**2;pit=-.75*(1-q)**1.5+.42*q**2
            nx=x-math.cos(h)*lat*1.15;ny=y+math.sin(h)*lat*1.15
            p=p*w+np.array([nx,ny])*(1-w);out.append((float(p[0]),float(p[1]),zz*w+(1-w)*0+(.05*math.sin(math.pi*w) if 0<w<1 and i==0 else 0),pit*w))
        return out,d/(2*L)*2*math.pi,w
# ---------------- looks
LK={'ruth':dict(top='#7b3f61',top2='#5e2d49',skirt='#7b3f61',hair='#6e3b22',shoe='#2b1d18',hat='boater',female=1,apron=None),
'ruth_old':dict(top='#7b3f61',top2='#5e2d49',skirt='#7b3f61',hair='#9fa0ad',shoe='#2b1d18',hat='boater',female=1,old=1),
'boss':dict(top='#2b2f3d',top2='#1d2029',leg='#4a4f63',hair='#2a1d17',shoe='#17120f',hat='top',must=1.15,vest='#b23a2e',fat=1.22,mono=1),
'shop':dict(top='#f3ead6',top2='#d9ccb0',leg='#5a4a3c',hair='#8a4b25',shoe='#3a261b',hat=None,must=.9,apron='#3f7a5a'),
'gent':dict(top='#4f6f8f',top2='#3b566f',leg='#38404f',hair='#3a2a20',shoe='#201713',hat='cap',must=.0,vest='#d8b56a'),
'gent2':dict(top='#8a5a34',top2='#6b4526',leg='#4a3d34',hair='#c4752e',shoe='#201713',hat='bowler',must=.7,vest='#e8dcc0'),
'gent3':dict(top='#5d7a4a',top2='#486039',leg='#4d4436',hair='#2a1d17',shoe='#201713',hat='cap',must=.5,vest='#e0cfa4'),
'lady':dict(top='#3f7f86',top2='#2f6268',skirt='#3f7f86',hair='#d19a3c',shoe='#2b1d18',hat='bonnet',female=1),
'lady2':dict(top='#c98a2e',top2='#a56e1f',skirt='#c98a2e',hair='#3a2419',shoe='#2b1d18',hat='boater',female=1),
'w1':dict(top='#3f7fb5',top2='#2f6390',leg='#5a5348',hair='#2a1d17',shoe='#2b1d18',hat='straw',must=0),
'w2':dict(top='#c8543a',top2='#a5402b',leg='#4a4f63',hair='#2a1d17',shoe='#2b1d18',hat='straw',must=.6,hb='#2f5f7a'),
'w3':dict(top='#5d8a4a',top2='#486f39',leg='#6b5a44',hair='#3a2419',shoe='#2b1d18',hat='straw',must=0,hb='#d9a63a'),
'w4':dict(top='#d9a23a',top2='#b5822a',skirt='#8f3f63',hair='#2a1d17',shoe='#2b1d18',hat='straw',female=1,hb='#8f3f63'),
'dav':dict(top='#d8c08a',top2='#b89f6a',leg='#8a734a',hair='#b5743a',shoe='#4a2f1e',hat='safari',must=.75),
'sci':dict(top='#f1f1ea',top2='#d2d2c8',leg='#4f6a7a',hair='#231a17',shoe='#2b1d18',hat=None,must=.55,glass=1,vest='#7fae9a'),
'edwin':dict(top='#4a6f8f',top2='#7a5a34',leg='#5a4a3c',hair='#7a4524',shoe='#2b1d18',hat='cap',must=0,vest='#d98a3a'),
'mower1':dict(top='#e9dcc0',top2='#cbb98f',leg='#6b5a44',hair='#8a4b25',shoe='#2b1d18',hat='straw',must=.8,vest='#8a5a34',hb='#4a2f1e'),
'mower2':dict(top='#d9c7a8',top2='#b9a57f',leg='#4f5a4a',hair='#2a1d17',shoe='#2b1d18',hat='bowler',must=.4,vest='#5d7a4a'),
'mali':dict(top='#f1e6cc',top2='#d5c7a2',leg='#5a4a3c',hair='#c4752e',shoe='#2b1d18',hat='straw',must=1.0,apron='#4f8a4a',hb='#2f6b3a'),
'bat':dict(top='#fbfaf2',top2='#2f5fa8',leg='#efece0',hair='#2a1d17',shoe='#ffffff',hat='cap',must=0),
'bowl':dict(top='#fbfaf2',top2='#b23a2e',leg='#efece0',hair='#6e3b22',shoe='#ffffff',hat='cap',must=.4),
'foot':dict(top='#d8343a',top2='#ffffff',leg='#ffffff',hair='#2a1d17',shoe='#17120f',hat=None,must=0),
'foot2':dict(top='#2f6fd0',top2='#ffffff',leg='#ffffff',hair='#c4752e',shoe='#17120f',hat=None,must=0),
'boy':dict(top='#b5533a',top2='#8f3e2a',leg='#5a5348',hair='#5a351f',shoe='#201713',hat='cap',must=0)}
N=184
_y,_x=np.mgrid[0:N,0:N];_u=(_x+.5)/N*2.3-1.15;_v=1.15-(_y+.5)/N*2.3;_r=np.sqrt(_u*_u+_v*_v);_n=np.sqrt(np.clip(1-_u*_u-_v*_v,0,1));PX=2.3/N
def _hx(h):h=h.lstrip('#');return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)])
@lru_cache(maxsize=900)
def headimg(yq,tq,hair,style,fem,bald):
    """yq: yaw of the head relative to viewer in 4 deg steps (0 = facing viewer, + = facing viewer's right)"""
    a=math.radians(yq*4);p=math.radians(tq*4)
    def toview(az,el):# direction on head -> view (u right,v up,n to viewer)
        x=math.sin(az)*math.cos(el);y=math.cos(az)*math.cos(el);z=math.sin(el)
        y,z=y*math.cos(p)-z*math.sin(p),y*math.sin(p)+z*math.cos(p)
        return np.array([x*math.cos(a)+y*math.sin(a),z,-x*math.sin(a)+y*math.cos(a)])
    ss=lambda d,w=PX*1.1:np.clip(d/w+.5,0,1)
    disc=ss(1-_r);c=np.ones((N,N,3));sh=np.clip((np.sqrt((_u+.25)**2+(_v-.32)**2)-.95)/.55,0,1)[...,None];c=c*(1-sh*.22)+np.array([.55,.5,.72])*sh*.22
    H=_hx(hair)
    if bald:h=toview(math.pi,math.radians(-22));k=math.cos(math.radians(74))
    elif fem:h=toview(math.pi,math.radians(34));k=math.cos(math.radians(112))
    else:h=toview(math.pi,math.radians(26));k=math.cos(math.radians(102))
    q=_u*h[0]+_v*h[1]+_n*h[2]-k;m=ss(q)*disc
    band=np.abs(q)<.055;mi=np.clip(1-np.abs(q)/.055+.35,0,1)*(np.abs(q)<.075)*disc
    HS=H*(1-.22*np.clip((_u*.6-_v*.5),0,1)[...,None]);st=(np.sin((_u*h[1]-_v*h[0])*22+_v*4)>.93)[...,None]*.12
    c=c*(1-m[...,None])+(HS-st*H*.45)*m[...,None]
    ink=np.array([.09,.07,.06]);c=c*(1-mi[...,None])+ink*mi[...,None]
    rim=ss(_r-.905)*disc;c=c*(1-rim[...,None])+ink*rim[...,None]
    o=(np.dstack([c*disc[...,None],disc])*255+.5).astype(np.uint8);return skia.Image.fromarray(np.ascontiguousarray(o),skia.kRGBA_8888_ColorType)
def ik3(a,b,l1,l2,pole):
    a=np.asarray(a,float);b=np.asarray(b,float);d=b-a;D=np.linalg.norm(d)+1e-6
    if D>(l1+l2)*.998:b=a+d/D*(l1+l2)*.998;d=b-a;D=np.linalg.norm(d)
    h=(l1*l1-l2*l2+D*D)/(2*D);k=math.sqrt(max(0,l1*l1-h*h));u=d/D;p=np.asarray(pole,float);p=p-u*(p@u);p/=np.linalg.norm(p)+1e-6;return a+u*h+p*k,b
def person(c,pr,look,x,y,h,z=0,t=0,feet=None,ph=0,w=0,expr='calm',talk=0,arms=None,head=0,nod=0,lean=0,hold=None,seed=0,jump=0,run=False,scale=1,sit=False,old=0,sq=0):
    """arms: {'l':(side,fwd,up),'r':...} local hand targets relative to the feet origin; hold: {'r':fn(k,u,v,s)}; head: head yaw offset deg"""
    k=Cv(c);K=LK[look];S=scale;arms=arms or {};hold={a:(b if isinstance(b,tuple) else ('over',b)) for a,b in (hold or {}).items()};expr={'joy':'laugh','love':'happy'}.get(expr,expr);fat=K.get('fat',1.);fem=K.get('female')
    F=np.array([math.sin(h),math.cos(h),0.]);Lf=np.array([-math.cos(h),math.sin(h),0.]) # character's left
    O=np.array([x,y,z],float)
    va=pr.va;rel=h-va # 0 => facing away from viewer
    vis=-math.cos(rel) # +1 facing the viewer
    sw=math.sin(ph);bob=(.022*math.cos(2*ph+.5)*w)*(2.0 if run else 1);sway=.022*math.sin(ph)*w
    hipz=.62*S+bob*S+jump-(.0 if not run else .02)
    lean_=lean+(.05*w if not run else .22*w)+(.16 if old else 0)
    def W(l,f,u,ln=True):
        u=u*S;l*=S;f*=S
        ff=f+(math.sin(lean_)*max(0,u-.62*S) if ln else 0);return O+Lf*(l-sway*0)+F*ff+np.array([0,0,u+(bob*S if ln else 0)+jump])
    if feet is None:feet=[(x-math.cos(h)*.1*S,y+math.sin(h)*.1*S,0,0),(x+math.cos(h)*.1*S,y-math.sin(h)*.1*S,0,0)]
    P=lambda q:pr(q)
    CUR.update(P=P,W=W,k=k,S=S)
    parts=[]
    lw=.05*S
    def cap(pts,wd,colr,ow=None):
        Q=[P(q)[:2] for q in pts];k.line(Q,wd*S+(.046*S if ow is None else ow),INK,False);k.line(Q,wd*S,colr,False)
    # legs
    knees=[]
    for i in(0,1):
        fx,fy,fz,pit=feet[i];side=1 if i==0 else -1
        A=np.array([fx,fy,z+fz+.075*S+(jump if w<.5 else jump*.6)]);Hp=O+Lf*side*.085*S+np.array([0,0,hipz])
        if sit:Hp=O+Lf*side*.09*S+np.array([0,0,.46*S]);A=O+Lf*side*.10*S+F*.34*S+np.array([0,0,.07*S])
        if sit==2:A=O+Lf*side*.15*S+F*.52*S+np.array([0,0,.44*S]);pit=1.0
        kn,A=ik3(Hp,A,.288*S,.288*S,F+Lf*side*.12)
        knees.append((Hp,kn,A,pit,side))
    def drawleg(i):
        Hp,kn,A,pit,side=knees[i];lc=K.get('leg','#3a2f2b')
        if fem:
            cap([kn,A],.075,'#3a2f2b')
        else:cap([Hp,kn,A],.105,lc);
        if K.get('short') and not fem:mid=Hp*.12+kn*.88;cap([Hp,mid],.150,K['short'])
        toe=A+F*.135*S*math.cos(pit)+np.array([0,0,(-.045+.135*math.sin(pit))*S]);heel=A-F*.045*S+np.array([0,0,-.045*S-(.03*math.sin(pit) if pit<0 else 0)*S]);
        a,b=P(heel)[:2],P(toe)[:2];an=P(A)[:2]
        k.line([an,a],.115*S,INK,False);k.line([a,b],.118*S,INK,False);k.line([an,a],.072*S,K['shoe'],False);k.line([a,b],.074*S,K['shoe'],False)
    dl=[P(q[2])[2] for q in knees];order=(0,1) if dl[0]>dl[1] else (1,0)
    for i in order:parts.append((P(knees[i][2])[2]+(.0),'leg',i))
    # torso frame
    shz=1.10;hw=lambda a,b:math.sqrt((a*math.cos(rel))**2+(b*math.sin(rel))**2)*fat*S
    ctr=lambda u:P(W(0,0,u))[:2]
    def torso():
        a=ctr(shz+.03);m=ctr(.88);b=ctr(.58 if not fem else .74);ws,wm,wb=hw(.185,.125),hw(.20,.155),hw(.195,.15)
        if sit:b=ctr(.44)
        if fem:ws,wm,wb=hw(.165,.115),hw(.145,.115),hw(.15,.125)
        tilt=.018*S*math.sin(ph)*w*math.cos(rel)
        return k.path([(a[0]-ws*.55,a[1]+.035*S),(a[0]+ws*.55,a[1]+.035*S),(a[0]+ws,a[1]-.05*S+tilt),(m[0]+wm,m[1]),(b[0]+wb,b[1]),(b[0],b[1]-.03*S),(b[0]-wb,b[1]),(m[0]-wm,m[1]),(a[0]-ws,a[1]-.05*S-tilt)],K['top'],.028*S)
    def surf(ang,u,rx,ry):
        """point on body surface at angle ang from the front; returns (u,v,visible)"""
        a=math.radians(ang);q=W(math.sin(a)*rx*fat,math.cos(a)*ry*fat,u);nrm=-math.cos(rel+0-a*-1) if False else None
        n=Lf*math.sin(a)+F*math.cos(a);vd=np.array([math.sin(va),math.cos(va),0]);return (*P(q)[:2],-(n@vd))
    def skirt():
        if not fem:return
        b0=ctr(.80);ww=hw(.15,.125);pts=[];hz=.235
        xs=[];lo=[]
        for Hp,kn,A,pit,side in knees:
            q=A*.8+kn*.2;u_,v_,_=P(np.array([q[0],q[1],max(q[2],z+hz*S)]));xs.append(u_)
        cen=P(O+np.array([0,0,hz*S]))[:2];wd=hw(.255,.25)
        l=min(min(xs)-.115*S,cen[0]-wd);r=max(max(xs)+.115*S,cen[0]+wd);vv=cen[1]+.012*S*math.sin(2*ph)*w
        fl=.02*S*math.sin(ph)*w
        p=k.path([(b0[0]-ww,b0[1]),(b0[0]+ww,b0[1]),((r+b0[0]+ww)/2+.035*S,(vv+b0[1])/2),(r,vv+fl),((l+r)/2,vv-.035*S),(l,vv-fl),((l+b0[0]-ww)/2-.035*S,(vv+b0[1])/2)],K['skirt'],.028*S);k.shade(p,.06*S,.0,38)
        for q in(-.5,-.1,.32):
            xx=(l+r)/2+q*(r-l)*.72;k.line([(b0[0]+q*ww*1.5,b0[1]-.08*S),(xx,vv+.015*S)],.012*S,K['top2'])
        k.line([(l+.02*S,vv+.055*S-fl),((l+r)/2,vv+.02*S),(r-.02*S,vv+.055*S+fl)],.016*S,K['top2'])
    def front():
        rx,ry=(.20,.155) if not fem else (.150,.118)
        if K.get('vest') and vis>-.25:
            A_=[surf(a,u,rx,ry) for a,u in((-24,1.06),(-20,.84),(-26,.66),(26,.66),(20,.84),(24,1.06))]
            if surf(0,.85,rx,ry)[2]>.12:k.path([q[:2] for q in A_],K['vest'],.016*S,True,False)
        if K.get('apron'):
            q=[surf(a,u,rx*1.03,ry*1.03) for a,u in((-30,1.02),(30,1.02),(38,.78),(58,.60),(-58,.60),(-38,.78))]
            if surf(0,.85,rx,ry)[2]>.05:k.path([v[:2] for v in q],K['apron'],.02*S,True,False)
            else:
                a,b=surf(150,.80,rx,ry),surf(210,.80,rx,ry);k.line([a[:2],b[:2]],.03*S,K['apron'])
        for u in((1.0,.92,.84,.76) if not fem else (1.02,.95,.88,.81)):
            s_=surf(0,u,rx*1.0,ry*1.0)
            if s_[2]>.1 and not K.get('apron'):k.oval(s_[0],s_[1],.014*S*max(.3,s_[2]),.014*S,'#e9c65a',.006*S)
        if fem:
            q=[surf(a,1.10+.02,rx*.8,ry*.8) for a in(-60,-30,0,30,60)];q=[v[:2] for v in q if v[2]>0]
            if len(q)>1:k.line(q,.05*S);k.line(q,.028*S,'#fff6ea')
            s_=surf(0,1.075,rx,ry)
            if s_[2]>.1:k.oval(s_[0],s_[1],.028*S,.03*S,'#e8b84a',.012*S)
        elif not K.get('apron'):
            s_=surf(0,1.07,rx,ry)
            if s_[2]>.1:
                for d in(-1,1):k.path([(s_[0],s_[1]),(s_[0]+d*.06*S,s_[1]+.03*S),(s_[0]+d*.06*S,s_[1]-.03*S)],'#c8342c' if look=='boss' else '#26324a',.012*S,True,False)
        b=ctr(.80 if fem else .60)
        if look=='boss' :
            a_,b_=surf(-20,.80,rx,ry),surf(28,.80,rx,ry)
            if a_[2]>.05 or b_[2]>.05:k.line([a_[:2],((a_[0]+b_[0])/2,(a_[1]+b_[1])/2-.05*S),b_[:2]],.018*S,'#ffd23f')
    # arms
    AR={}
    for nm,side in(('l',1),('r',-1)):
        sh_=W(side*.185*(fat*.5+.5) if not fem else side*.165,0,1.055)
        if nm in arms and arms[nm] is not None:
            a=arms[nm];hd=W(a[0]*side,a[1],a[2])
        else:
            s_=math.sin(ph+(0 if side>0 else math.pi))*-1 # opposite to same-side leg
            am=(.20 if not run else .30)*w;fw=s_*am+.02;up=.64+(abs(fw)*.30 if fw>0 else abs(fw)*.18)+(0 if not run else .26)
            hd=W(side*(.235 if not fem else .225)*(fat*.5+.5),fw+(.10 if run else 0),up)
        el,hd=ik3(sh_,hd,.235*S,.235*S,-F*1.0+Lf*side*.45+np.array([0,0,-.35]));AR[nm]=(sh_,el,hd,side)
    def arm(nm):
        sh_,el,hd,side=AR[nm];u,v,_=P(hd)
        if nm in hold and hold[nm][0]=='under':hold[nm][1](k,u,v,S)
        cap([sh_,el,hd],.082,K['top']);k.oval(u,v,.055*S,.055*S,'#ffffff',.021*S)
        if nm in hold and hold[nm][0]!='under':hold[nm][1](k,u,v,S)
    dT=P(W(0,0,.9))[2]
    def armfront(nm):
        sh_,el,hd,_=AR[nm];d=P(el)[2]*.45+P(hd)[2]*.35+P(sh_)[2]*.2;return d<dT-.004 if abs(math.cos(rel))<.985 or abs(d-dT)>.03 else vis>0
    # ---- draw order
    for nm in('l','r'):
        if not armfront(nm):arm(nm)
    hd_draw=lambda:headf()
    for i in order:drawleg(i)
    skirt() if fem else None
    p=torso();k.shade(p,.065*S,0,40);front()
    # head
    def headf():
        R=.238*S;hh=h+math.radians(head);rl=hh-va;yaw=math.pi-rl # 0 facing viewer; + => to viewer's right?
        fx=math.sin(rl) # +: facing screen right
        yaw=math.atan2(fx,-math.cos(rl)) # 0 facing viewer, +90 right, 180 away
        cc=P(W(0,.03+.05*(1 if old else 0),1.375))[:2];cx,cy=cc[0],cc[1]+.006*S*math.sin(2*ph+1.2)*w
        nodr=math.radians(nod)
        def fp(az,el,rr=1.0):
            """point on the head; az + = character's left... mirrored so + is viewer right when facing viewer"""
            a=math.radians(az);e=math.radians(el);X=math.sin(a)*math.cos(e);Y=math.cos(a)*math.cos(e);Z=math.sin(e)
            Y,Z=Y*math.cos(nodr)-Z*math.sin(nodr),Y*math.sin(nodr)+Z*math.cos(nodr)
            return cx+R*rr*(X*math.cos(yaw)+Y*math.sin(yaw)),cy+R*rr*Z,-X*math.sin(yaw)+Y*math.cos(yaw)
        # bun behind
        bun=None
        if fem and K['hat']!='bonnet':
            b=fp(180,30,1.12);bun=b
            if b[2]<0:k.oval(b[0],b[1],.105*S,.10*S,K['hair'],.024*S)
        yq=int(round(math.degrees(yaw)/4));im=headimg(yq,int(round(nod/4)),K['hair'],0,bool(fem),K['hat'] is None and look=='shop')
        q=R*1.15*1.045;c.save();c.translate(cx,cy);c.scale(q*2/N,-q*2/N);c.drawImage(im,-N/2,-N/2,skia.SamplingOptions(skia.CubicResampler.Mitchell()));c.restore()
        if bun and bun[2]>=0:k.oval(bun[0],bun[1],.105*S,.10*S,K['hair'],.024*S);k.oval(bun[0]+.01*S,bun[1],.05*S,.045*S,None,.012*S)
        # ears
        for sd in(-1,1):
            e=fp(sd*92,-4,1.0)
            if e[2]>-.25 and not (fem and K['hat']=='bonnet'):k.oval(e[0],e[1],.030*S*max(.45,min(1,abs(e[2])+.5)),.045*S,'#ffffff',.019*S)
        bk=((t+seed*1.7)%2.9)<.11;rr=.985
        def pl(pts,wd,colr=INK,close=None,lw=.0):
            Q=[fp(a,b,rr) for a,b in pts]
            if close:
                if min(q_[2] for q_ in Q)<-.02:return
            else:
                Q=[q_ for q_ in Q if q_[2]>.02]
                if len(Q)<2:return
            Q=[q_[:2] for q_ in Q]
            if close:k.path(Q,close,lw*S)
            else:k.line(Q,wd*S,colr)
        big=1.5 if expr=='shock' else 1.1
        if expr in('happy','smug','laugh','proud'):
            for sd in(-1,1):
                e=fp(sd*38,-14,rr)
                if e[2]>.15:k.oval(e[0],e[1],.040*S*e[2],.024*S,'#ffb9b0',0)
        hc=K['hair'] if K['hair']!='#9fa0ad' else '#8a8a94'
        for sd in(-1,1):
            e=fp(sd*21,5,rr)
            if e[2]<.10:continue
            fs=max(.35,e[2])
            if expr in('happy','laugh') or bk:
                s_=1 if expr in('happy','laugh') else -.5;pl([(sd*21-9,5-2.4*s_),(sd*21,5+5*s_),(sd*21+9,5-2.4*s_)],.02)
            else:
                k.oval(e[0],e[1],.036*S*big*fs,.046*S*big,'#ffffff',.015*S);gz=math.sin(yaw)*.010*S
                k.oval(e[0]+gz,e[1],(.017 if expr!='shock' else .012)*S*fs,(.022 if expr!='shock' else .014)*S,'#17120f',0)
                if expr in('smug','proud'):k.path([(e[0]-.045*S*fs,e[1]+.052*S),(e[0]+.045*S*fs,e[1]+.052*S),(e[0]+.045*S*fs,e[1]+.012*S),(e[0]-.045*S*fs,e[1]+.012*S)],'#ffffff',0,True,False);k.line([(e[0]-.045*S*fs,e[1]+.012*S),(e[0]+.045*S*fs,e[1]+.012*S)],.018*S)
            b={'calm':(24,24),'smug':(25,21),'proud':(27,25),'shock':(37,37),'happy':(27,27),'laugh':(28,26),'sad':(21,30),'angry':(29,15),'think':(30,23)}[expr];o_,i_=b
            pl([(sd*32,o_),(sd*21,(o_+i_)/2+2),(sd*10,i_)],.026,hc)
            if K.get('mono') and sd==1:k.oval(e[0],e[1],.066*S*fs,.066*S,None,.018*S,col('#d9a63a'));k.line([(e[0]+.05*S*fs,e[1]-.045*S),(e[0]+.07*S,e[1]-.24*S)],.010*S,'#d9a63a')
        if K.get('glass'):
            for sd in(-1,1):
                e=fp(sd*21,5,1.0)
                if e[2]>.1:k.oval(e[0],e[1],.066*S*max(.35,e[2]),.066*S,None,.017*S)
            a_,b_=fp(-9,6,1.0),fp(9,6,1.0)
            if a_[2]>0 and b_[2]>0:k.line([a_[:2],b_[:2]],.015*S)
        # nose
        n_=fp(0,-7,1.03)
        if n_[2]>-.1:
            a=.012*S+.03*S*abs(math.sin(yaw));dr=1 if math.sin(yaw)>=0 else -1
            if abs(math.sin(yaw))>.25:k.line([(n_[0]-dr*.01*S,n_[1]+.03*S),(n_[0]+dr*.028*S,n_[1]-.01*S),(n_[0]-dr*.012*S,n_[1]-.022*S)],.018*S)
        _o,_r_=LIP(t) if talk else (0,0);tk=_o*talk;mw=13-5.5*_r_*min(1,tk*2)
        if expr=='shock':
            m=fp(0,-30,rr)
            if m[2]>.08:k.oval(m[0],m[1],.045*S*max(.4,m[2]),(.066+.006*math.sin(t*30))*S,'#5a1f22',.018*S)
        elif (expr=='laugh' and not talk) or tk>.10:
            o=17+6*abs(math.sin(t*12)) if expr=='laugh' and not talk else 4+20*tk;pl([(-mw-3,-24),(0,-26),(mw+3,-24),(8,-26-o),(-8,-26-o)],0,INK,'#5a1f22',.017);pl([(-mw+1,-26),(mw-1,-26),(mw-3,-30),(-mw+3,-30)],0,INK,'#ffffff',0)
        elif expr in('happy','smug','proud'):pl([(-mw-2,-24),(0,-31),(mw+2,-23)],.02)
        elif expr=='sad':pl([(-mw,-32),(0,-26),(mw,-32)],.02)
        elif expr=='angry':pl([(-mw,-28),(mw,-28)],.022)
        else:pl([(-9,-28),(9,-28)],.018)
        mu=K.get('must',0)
        if mu:
            w_=(7*tk if talk else 2.5*math.sin(t*9)*(1 if expr=='laugh' else 0))
            for sd in(-1,1):pl([(0,-13),(sd*14*mu,-12),(sd*30*mu,-16+w_),(sd*42*mu,-5+w_),(sd*30*mu,-24+w_),(sd*13*mu,-22),(0,-20)],0,INK,K['hair'],.013)
        if expr=='shock':
            for i in range(2):q_=(t*1.6+i*.5)%1;sd=-1 if math.sin(yaw)>=0 else 1;k.oval(cx+sd*(R+.05*S+.08*q_*S),cy+.08*S-.12*q_*S,.016*S,.025*S,'#69c3f2',.009*S)
        # hats (rotation symmetric + visor / flower placed in 3D)
        pt=max(-.5,min(.5,pr.pitch));ty=.10+.55*math.sin(pt)
        hp=.03*S+.02*S*math.sin(t*22) if expr=='shock' else .008*S*math.sin(2*ph+2)*w
        c.save();c.translate(cx,cy+hp);c.rotate(-math.degrees(math.sin(yaw))*.05)
        ht=K['hat']
        def disc(v,rx,colr,lw_=.026):k.oval(0,v*S,rx*S,max(.028,rx*abs(ty))*S,colr,lw_*S)
        def crown(v0,v1,r0,r1,colr,band=None):
            e0,e1=r0*abs(ty),r1*abs(ty);p=skia.Path();p.moveTo(-r0*S,v0*S);p.lineTo(-r1*S,v1*S);p.arcTo(skia.Rect.MakeLTRB(-r1*S,(v1-e1)*S,r1*S,(v1+e1)*S),180,-180,False);p.lineTo(r0*S,v0*S);p.arcTo(skia.Rect.MakeLTRB(-r0*S,(v0-e0)*S,r0*S,(v0+e0)*S),0,-180,False);p.close()
            c.drawPath(p,skia.Paint(Color=col(colr),AntiAlias=True));k.shade(p,.06*S,0,40);c.drawPath(p,skia.Paint(Color=INK,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.026*S,StrokeJoin=skia.Paint.kRound_Join))
            if band:
                c.save();c.clipPath(p,True);k.line([(-r0*S*1.05,(v0+.045)*S),(0,(v0+.045-e0)*S),(r0*S*1.05,(v0+.045)*S)],.062*S,band);c.restore();c.drawPath(p,skia.Paint(Color=INK,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.022*S))
        if ht=='straw':disc(.125,.40,K.get('hc','#e2c27a'));crown(.14,.33,.20,.09,K.get('hc','#e2c27a'),K.get('hb','#a8452e'))
        elif ht=='safari':disc(.12,.35,K.get('hc','#d9c79a'));crown(.14,.30,.205,.16,K.get('hc','#d9c79a'),'#8a6a3a')
        elif ht=='boater':
            c.rotate(4*math.cos(yaw)*0);disc(.135,.335,'#e8cf8e');crown(.15,.265,.19,.18,'#efdba6','#b8324a')
            fl=(math.sin(math.radians(60)-0)*math.cos(yaw)+math.cos(math.radians(60))*math.sin(yaw));dz=-math.sin(math.radians(60))*math.sin(yaw)+math.cos(math.radians(60))*math.cos(yaw)
            if dz>-.35:
                for i in range(5):a=i*1.256;k.oval((fl*.20+.035*math.cos(a))*S,(.20+.035*math.sin(a))*S,.027*S,.027*S,'#ff8fa8',.011*S)
                k.oval(fl*.20*S,.20*S,.022*S,.022*S,'#ffd23f',.008*S)
        elif ht=='top':
            crown(.16,.52,.185,.20,'#23262f','#7a2430');disc(.15,.30,'#23262f') if ty<.0 else None
            p0=skia.Paint(Color=INK,AntiAlias=True);k.path([(-.31*S,.175*S),(-.16*S,.135*S),(0,.12*S),(.16*S,.135*S),(.31*S,.175*S),(.17*S,.165*S),(0,.155*S),(-.17*S,.165*S)],'#23262f',.024*S)
        elif ht=='toque':
            crown(.15,.40,.175,.16,'#ffffff','#e8e8e8');[k.oval(q*S,.47*S,.11*S,.09*S,'#ffffff',.022*S) for q in(-.10,0,.10)]
        elif ht=='bowler':
            p=k.path([(-.20*S,.14*S),(-.195*S,.24*S),(-.10*S,.335*S),(.10*S,.335*S),(.195*S,.24*S),(.20*S,.14*S)],K.get('hc','#5a3a28'),.026*S);k.shade(p,.06*S,0,40);c.save();c.clipPath(p,True);k.line([(-.21*S,.175*S),(0,.15*S),(.21*S,.175*S)],.05*S,'#2b1d18');c.restore()
            k.path([(-.30*S,.17*S),(-.16*S,.125*S),(0,.11*S),(.16*S,.125*S),(.30*S,.17*S),(.17*S,.158*S),(0,.148*S),(-.17*S,.158*S)],K.get('hc','#5a3a28'),.024*S)
        elif ht=='cap':
            vx=math.sin(yaw);vz=math.cos(yaw);cc_=K['top2']
            def visor():k.path([((vx*.13-.13*abs(vz)-.03)*S,.13*S),((vx*.31-.10*abs(vz))*S,(.10-.03*vz)*S),((vx*.31+.10*abs(vz))*S,(.10-.03*vz)*S),((vx*.13+.13*abs(vz)+.03)*S,.13*S)],K['top2'],.024*S)
            if vz<0:visor()
            p=k.path([(-.225*S,.125*S),(-.255*S,.20*S),(-.15*S,.285*S),(.05*S+vx*.05*S,.285*S),(.22*S+vx*.03*S,.215*S),(.225*S,.125*S),(0,.105*S)],K['top2'],.028*S);k.shade(p,.06*S,0,40)
            if vz>=0:visor()
        elif ht=='tric':
            hc=K.get('hc','#2b2f45');p=k.path([(-.36*S,.24*S),(-.20*S,.13*S),(0,.10*S),(.20*S,.13*S),(.36*S,.24*S),(.17*S,.32*S),(0,.25*S),(-.17*S,.32*S)],hc,.028*S);k.shade(p,.03*S,-.02*S,36);k.path([(-.33*S,.235*S),(-.19*S,.155*S),(0,.125*S),(.19*S,.155*S),(.33*S,.235*S)],None,.020*S,False,True,col(K.get('hb','#ffd23f')))
        elif ht in('wigk','wigq'):
            wh='#f4f1ea';vz=math.cos(yaw);tall=.20 if ht=='wigq' else 0
            for sd in(-1,1):[k.oval(sd*.225*S,(.045-.105*j)*S,.075*S,.058*S,wh,.022*S) for j in range(3)]
            p=k.path([(-.225*S,.08*S),(-.25*S,(.22+tall*.5)*S),(-.15*S,(.34+tall)*S),(.15*S,(.34+tall)*S),(.25*S,(.22+tall*.5)*S),(.225*S,.08*S),(.10*S,.15*S),(-.10*S,.15*S)],wh,.028*S);k.shade(p,.04*S,0,30);[k.path([(q*S,.18*S),(q*1.15*S,(.27+tall)*S)],None,.014*S,False,True,col('#cfc8ba')) for q in(-.10,0,.10)]
            if ht=='wigk' or K.get('crn'):z=(.30+tall)*S;k.path([(-.15*S,z),(.15*S,z),(.19*S,z+.18*S),(.075*S,z+.09*S),(0,z+.22*S),(-.075*S,z+.09*S),(-.19*S,z+.18*S)],'#ffd23f',.026*S,True,False)
            fl=K.get('fl',0)
            if fl:
                z=(.30+tall)*S;k.oval(0,z,.34*S*min(1,fl),.075*S,'#e85a8a',.026*S)
                for j,(a_,b_) in enumerate(((-.22,.05),(-.08,.10),(.08,.10),(.22,.05),(0,.20))):
                    if fl>j*.2:
                        for m in range(5):q=m*1.2566+.3;k.oval((a_+.052*math.cos(q))*S,z+(b_+.052*math.sin(q))*S,.042*S,.042*S,('#ffffff','#d9b8ff')[j%2],.012*S)
                        k.oval(a_*S,z+b_*S,.032*S,.032*S,'#ffd23f',.012*S)
        elif ht=='bonnet':
            p=k.path([(-.225*S,.10*S),(-.24*S,.20*S),(-.13*S,.31*S),(.13*S,.31*S),(.24*S,.20*S),(.225*S,.10*S),(0,.13*S)],'#f4ead2',.026*S);k.shade(p,.06*S,0,36);k.line([(-.23*S,.14*S),(0,.165*S),(.23*S,.14*S)],.04*S,'#3f7f86')
        c.restore()
    headf()
    for nm in('l','r'):
        if armfront(nm):arm(nm)
class Walker:
    def __init__(s,look,way,face=None,L=None,scale=1,run=False,z=None,**kw):
        s.look=look;s.scale=scale
        if L is None:
            D_=sum(math.hypot(b[1]-a[1],b[2]-a[2]) for a,b in zip(way,way[1:]));T_=sum(b[0]-a[0] for a,b in zip(way,way[1:]) if math.hypot(b[1]-a[1],b[2]-a[2])>.02);sp=D_/max(.1,T_)/scale;L=max(.34,min(.54,.22+.21*sp)) if not run else max(.62,min(.95,.30+.17*sp))
        s.p=Path(way,face,L*scale,z,run);s.kw=kw;s.run=run
    def pos(s,t):x,y,_,_,_=s.p.at(t);return x,y,s.p.z(x,y)
    def draw(s,c,pr,t,**ov):
        x,y,d,v,h=s.p.at(t);ft,ph,w=s.p.feet(t,.085*s.scale);z=s.p.z(x,y);kw=dict(s.kw);kw.update(ov)
        ft=[(a,b,q+(s.p.z(a,b)-z),pt) for a,b,q,pt in ft]
        person(c,pr,s.look,x,y,h,z=z,t=t,feet=ft,ph=ph,w=w,run=s.run,scale=s.scale,**kw)
def watch(k,u,v,s=1,t=0,big=False,mood='happy',hh=10,mm=9):
    r=.105*s*(1 if not big else 1);k.line([(u,v),(u,v-.03*s)],.02*s)
    y=v-.03*s-r-.03*s;k.oval(u,y+r+.016*s,.022*s,.022*s,'#cfd6da',.012*s);k.oval(u,y,r,r,'#cfd6da',.022*s);k.oval(u,y,r*.80,r*.80,'#fffaf0',.010*s)
    if big:
        for i in range(12):
            a=i*math.pi/6;k.line([(u+math.sin(a)*r*.70,y+math.cos(a)*r*.70),(u+math.sin(a)*r*.62,y+math.cos(a)*r*.62)],.010*s*(2 if i%3==0 else 1.1))
        bk=(t%2.4)<.11
        for sd in(-1,1):
            ex,ey=u+sd*r*.27,y+r*.17
            if bk or mood=='laugh':k.line([(ex-r*.11,ey-r*.03),(ex,ey+r*.07),(ex+r*.11,ey-r*.03)],r*.06)
            else:k.oval(ex,ey,r*.12,r*.155,'#ffffff',r*.05);k.oval(ex+r*.02*math.sin(t*2),ey,r*.055,r*.075,'#17120f',0)
        w=.02*r*math.sin(t*6);k.path([(u,y-r*.02),(u+r*.20,y-r*.0),(u+r*.44,y+r*.12+w),(u+r*.22,y-r*.17),(u,y-r*.10),(u-r*.22,y-r*.17),(u-r*.44,y+r*.12+w),(u-r*.20,y-r*.0)],'#4a3222',r*.04)
        k.path([(u-r*.16,y-r*.24),(u,y-r*.27),(u+r*.16,y-r*.24),(u,y-r*(.40+.06*abs(math.sin(t*9))))],'#8a2f2a',r*.04)
    else:
        for a,l in((math.radians(hh*30+mm/2),.45),(math.radians(mm*6),.66)):k.line([(u,y),(u+math.sin(a)*r*l,y+math.cos(a)*r*l)],.012*s)
# ---------------- pose easing: arm / head targets are averaged over the last frames so gestures never snap
REC=None;HIST=[];_WT=[1,2,3,3,2,1]
def _parm(look,k,side):
    K=LK[look];fat=K.get('fat',1.);fem=K.get('female');w=k.get('w',0);run=k.get('run',False);s_=-math.sin(k.get('ph',0)+(0 if side>0 else math.pi));fw=s_*(.20 if not run else .30)*w+.02
    return (.235 if not fem else .225)*(fat*.5+.5),fw+(.10 if run else 0),.64+(abs(fw)*.30 if fw>0 else abs(fw)*.18)+(.26 if run else 0)
def ease_pose(key,x,y,k,default):
    """returns k with smoothed arms/head/nod/lean, or None in record mode"""
    if REC is not None:
        REC.append((key,x,y,{n:(k.get('arms') or {}).get(n) for n in 'lr'},{n:default(n) for n in 'lr'},[k.get(q,0) for q in('head','nod','lean')]));return None
    if not HIST:return k
    k=dict(k);arms=dict(k.get('arms') or {});seq=[]
    for fr in HIST:
        c=[r for r in fr if r[0]==key and math.hypot(r[1]-x,r[2]-y)<.45]
        if not c:seq=[];continue
        seq.append(min(c,key=lambda r:math.hypot(r[1]-x,r[2]-y)))
    if not seq:return k
    cur=(key,x,y,{n:arms.get(n) for n in 'lr'},{n:default(n) for n in 'lr'},[k.get(q,0) for q in('head','nod','lean')]);seq.append(cur)
    seq=[seq[0]]*(len(_WT)-len(seq))+seq[-len(_WT):];sw=sum(_WT)
    for n in 'lr':
        if all(r[3][n] is None for r in seq):continue
        arms[n]=tuple(sum(w*(r[3][n] or r[4][n])[i] for w,r in zip(_WT,seq))/sw for i in range(3))
    k['arms']=arms
    for i,q in enumerate(('head','nod','lean')):
        if any(r[5][i]!=cur[5][i] for r in seq):k[q]=sum(w*r[5][i] for w,r in zip(_WT,seq))/sw
    return k
_person=person
def person(c,pr,look,x,y,h,**k):
    k=ease_pose((look,k.get('seed',0)),x,y,k,lambda n:_parm(look,k,1 if n=='l' else -1))
    if k is not None:return _person(c,pr,look,x,y,h,**k)
