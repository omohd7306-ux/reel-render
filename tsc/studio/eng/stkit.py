# shared staging helpers, exec'd inside comp's namespace
import props2 as p2
from props2 import *
from rig import sm
PS=(-.9,.9,-.12,2.1);GL=[];W_={}
R_D=math.radians
def TINT(s,v,t):return np.array(t,float)
def wk(key,lk,way,face=None,**k):
    if key not in W_:W_[key]=Walker(lk,[(a/SP,x,y) for a,x,y in way],[(a/SP,g) for a,g in face] if face else None,**k)
    return W_[key]
def gait(way,v,face=None):
    """way: [(voice sec,x,y)...] -> x,y,heading,distance,moving 0..1"""
    T=[w[0] for w in way];X_=[w[1] for w in way];Y_=[w[2] for w in way];x,y=np.interp(v,T,X_),np.interp(v,T,Y_);d=0
    for a,b in zip(way,way[1:]):
        L=math.hypot(b[1]-a[1],b[2]-a[2]);d+=L*min(1,max(0,(v-a[0])/(b[0]-a[0])))
    def at(q):return np.interp(q,T,X_),np.interp(q,T,Y_)
    x0,y0=at(v-.12);x1,y1=at(v+.12);sp=math.hypot(x1-x0,y1-y0)/.24
    if sp>.05:h=math.atan2(x1-x0,y1-y0)
    else:
        i=max(0,min(len(way)-2,sum(q<=v for q in T)-1));h=None
        for j in list(range(i,-1,-1))+list(range(i,len(way)-1)):
            a,b=way[j],way[j+1]
            if math.hypot(b[1]-a[1],b[2]-a[2])>.02:h=math.atan2(b[1]-a[1],b[2]-a[2]);break
        h=h or 0
    if face is not None and sp<.05:h=R_D(face)
    return float(x),float(y),h,d,min(1,sp/.4)
class Kit:
    def __init__(s,L,t,v):s.L,s.t,s.v=L,t,v
    def A(s,w,sh=1.,tol=.06,**k):t=s.t;x,y,z=w.pos(t);s.L.append(It(x,y,lambda c,pr:w.draw(c,pr,t,**k),z=0,ext=PS,p3=True,tol=tol,sh=sh));return w
    def Q(s,lk,x,y,deg,z=0,sh=1.,tol=.06,**k):t=s.t;k['expr']={'joy':'laugh','love':'happy'}.get(k.get('expr'),k.get('expr') or 'calm');k['hold']={a:(b if isinstance(b,tuple) else ('over',b)) for a,b in (k.get('hold') or {}).items()};h=R_D(deg);s.L.append(It(x,y,lambda c,pr:person(c,pr,lk,x,y,h,z=z,t=t,**k),z=z,ext=PS,p3=True,tol=tol,sh=sh))
    def X(s,x,y,z,fn,tol=.3,sh=0,ext=PS):s.L.append(It(x,y,fn,z=z,ext=ext,tol=tol,sh=sh))
    def P3(s,x,y,z,fn,tol=.1,sh=1.,ext=PS,big=1.):s.L.append(It(x,y,fn,z=z,ext=ext,p3=True,tol=tol,sh=sh,big=big))
    def cow(s,x,y,deg,S=1,z=0,sh=1.,tol=.10,h=None,**k):t=s.t;h=R_D(deg) if h is None else h;s.L.append(It(x,y,lambda c,pr:cow(c,pr,x,y,z,h,S,t=t,**k),z=z,ext=(-1.4,1.4,-.1,2.),p3=True,tol=tol,sh=sh,big=1.2))
    def cowgo(s,way,S=1,face=None,z=0,**k):x,y,h,d,m=gait(way,s.v,face);s.cow(x,y,0,S,z,h=h,ph=d*4.2/S,w=m,**k);return x,y
    def ant(s,x,y,deg,S=.9,z=0,sh=1.,tol=.08,h=None,**k):t=s.t;h=R_D(deg) if h is None else h;s.L.append(It(x,y,lambda c,pr:ant(c,pr,x,y,z,h,S,t=t,**k),z=z,ext=(-.9,.9,-.1,1.5),p3=True,tol=tol,sh=sh))
    def antgo(s,way,S=.9,face=None,z=0,**k):x,y,h,d,m=gait(way,s.v,face);s.ant(x,y,0,S,z,h=h,ph=d*9/S,w=m,**k);return x,y,h
    def cat(s,x,y,deg,S=.9,z=0,sh=1.,tol=.08,h=None,**k):t=s.t;h=R_D(deg) if h is None else h;s.L.append(It(x,y,lambda c,pr:cater(c,pr,x,y,z,h,S,t=t,**k),z=z,ext=(-1.2,1.2,-.1,1.),p3=True,tol=tol,sh=sh))
    def fly(s,x,y,z,S=.3,seed=0,al=1.,ang=None,sp=1,**k):t=s.t;s.X(x,y,z,lambda c:butter(c,S,t*11*sp+seed*1.7,(12*math.sin(t*2.2+seed) if ang is None else ang),al=al,**k),tol=.12,sh=0)
    def swarm(s,n,cx,cy,cz,rx=2.,ry=2.,rz=.5,S=.26,seed=0,al=1.):
        for j in range(n):q=s.t*(.7+.05*(j%5))+j*2.4+seed;s.fly(cx+rx*math.sin(q+j)*math.cos(.4*q),cy+ry*math.cos(q*.8+j*1.3),cz+rz*math.sin(q*1.7+j)+.06*math.sin(s.t*9+j),S*(.8+.35*((j*7)%5)/4),j+seed,al)
def poof(k,x,y,z,a,v,r=.35,colr=('#ffffff','#dff0ff','#bcd8f5')):
    q=(v-a)/.5
    if 0<q<1:k.X(x,y,z,lambda c:dust(c,q,r,16,3,colr,False),tol=.4)
