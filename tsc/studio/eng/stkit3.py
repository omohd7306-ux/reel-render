exec(open(E_+'/stkit.py').read())
import props3 as p3,props4 as p4
from props3 import *
from props4 import *
def walk(K,lk,way,z=0,scale=1,face=None,cad=6.2,**k):
    x,y,h,d,m=gait(way,K.v,face);t=K.t;zz=z(x,y) if callable(z) else z;K.L.append(It(x,y,lambda c,pr:person(c,pr,lk,x,y,h,z=zz,t=t,ph=d*cad/scale,w=m,scale=scale,**k),z=zz,ext=PS,p3=True,tol=.1,sh=1));return x,y,h
def Bt(K,x,y,z,S=.5,seed=0,mode='fly',expr='happy',tol=.3,ang=0,sh=0,**k):t=K.t;K.X(x,y,z,lambda c:(c.rotate(ang),bat(c,S,t,seed,mode,expr,**k)),tol=tol,sh=sh)
def Pg(K,x,y,deg,S=.8,z=0,sh=1.,tol=.10,h=None,**k):t=K.t;h=R_D(deg) if h is None else h;K.L.append(It(x,y,lambda c,pr:pig(c,pr,x,y,z,h,S,t=t,**k),z=z,ext=(-1.2,1.2,-.1,1.5),p3=True,tol=tol,sh=sh,big=1.1))
def Pgo(K,way,S=.8,face=None,z=0,run=1,cad=None,**k):
    x,y,h,d,m=gait(way,K.v,face);cad=cad or (4.4 if run else 7.);Pg(K,x,y,0,S,z,h=h,ph=d*cad/S,w=m,run=run,jump=k.pop('jump',0)+(abs(math.sin(d*cad/S))*.10*S*m if run else 0),**k);return x,y,h
def Mq(K,x,y,z,s=.10,seed=0,ang=0,**k):t=K.t;K.X(x,y,z,lambda c:mosq(c,s,t,seed,ang=ang,**k),tol=.3)
def mqs(K,n,cx,cy,cz,r=.7,rz=.4,s=.09,seed=0,**k):
    for j in range(n):q=K.t*(1.6+.17*(j%4))+j*2.1+seed;Mq(K,cx+r*math.cos(q)*(.7+.3*math.sin(j)),cy+.45*r*math.sin(q*1.1+j),cz+rz*math.sin(q*1.7+j)+.03*math.sin(K.t*23+j),s,j,ang=14*math.sin(q*3),**k)
def far(K,P,s=.16,tol=2.):
    for j,(x,y,z) in enumerate(P):K.X(x,y,z,lambda c,j=j:farbat(c,s*(.8+.4*((j*7)%5)/5),K.t,j),tol=tol)
def solid(K,x,y,deg,fn,tol=.6,ext=(-1.6,1.6,-.1,1.6),big=1.2,sh=1,z=0):
    def dr(c,pr):s=p2.Solid(c,pr,p2.Fr(x,y,R_D(deg),0,z));fn(s);s.draw()
    K.P3(x,y,z,dr,tol=tol,ext=ext,big=big,sh=sh)
def lerp(a,b,q):return tuple(p+(r-p)*q for p,r in zip(a,b))
def U(v,a,b):return min(1,max(0,(v-a)/(b-a)))
def hopz(q,h=.5):return h*4*q*(1-q) if 0<q<1 else 0
def cheer(t,j=0,a=.24,b=1.44):return {'l':(a,.08,b+.08*math.sin(t*11+j)),'r':(a,.08,b+.08*math.cos(t*11+j))}
def zzz(K,x,y,z,seed=0,s=.16):
    for i in range(3):
        q=(K.t*.45+i/3+seed*.29)%1;K.X(x+.25*q+.05*math.sin(q*6),y,z+.6*q,lambda c,q=q:Cv(c).line([(-s*q,s*q),(s*q,s*q),(-s*q,-s*q),(s*q,-s*q)],.028,'#ffffff',False),tol=.5)
def Pet(K,x,y,deg,S=.55,z=0,sh=1.,tol=.10,h=None,**k):t=K.t;h=R_D(deg) if h is None else h;K.L.append(It(x,y,lambda c,pr:pet(c,pr,x,y,z,h,S,t=t,**k),z=z,ext=(-.9,.9,-.1,1.2),p3=True,tol=tol,sh=sh))
def Petgo(K,way,S=.55,face=None,z=0,run=0,cad=None,**k):
    x,y,h,d,m=gait(way,K.v,face);cad=cad or (5. if run else 8.);zz=z(x,y) if callable(z) else z;Pet(K,x,y,0,S,zz,h=h,ph=d*cad/S*.6,w=m,run=run,jump=k.pop('jump',0)+(abs(math.sin(d*cad/S*.6))*.16*S*m if run else 0),**k);return x,y,h
def Hs(K,x,y,deg,S=1,z=0,sh=1.,tol=.12,h=None,**k):t=K.t;h=R_D(deg) if h is None else h;K.L.append(It(x,y,lambda c,pr:horse(c,pr,x,y,z,h,S,t=t,**k),z=z,ext=(-1.5,1.5,-.1,2.6),p3=True,tol=tol,sh=sh,big=1.25))
def Hsgo(K,way,S=1,face=None,z=0,**k):x,y,h,d,m=gait(way,K.v,face);Hs(K,x,y,0,S,z,h=h,ph=d*3.6/S,w=m,**k);return x,y,h
import props5 as p5
from props5 import *
def Be(K,x,y,z,S=.9,tol=.5,**k):t=K.t;K.X(x,y,z,lambda c:bee(c,S,t,**k),tol=tol,sh=.5,ext=(-.8,.8,-.7,.9))
def La(K,x,y,z,S=.2,tol=.3,sh=1,**k):t=K.t;K.X(x,y,z,lambda c:larva(c,S,t,**k),tol=tol,sh=sh,ext=(-.4,.4,-.3,.4))
def Hn(K,x,y,deg,S=.5,z=0,sh=1.,tol=.10,h=None,**k):t=K.t;h=R_D(deg) if h is None else h;K.L.append(It(x,y,lambda c,pr:hen(c,pr,x,y,z,h,S,t=t,**k),z=z,ext=(-.8,.8,-.1,1.),p3=True,tol=tol,sh=sh))
def Hngo(K,way,S=.5,face=None,z=0,cad=12.,**k):x,y,h,d,m=gait(way,K.v,face);Hn(K,x,y,0,S,z,h=h,ph=d*cad*.5/S,w=m,**k);return x,y,h
def Pf(K,x,y,z=0,S=.5,tol=.3,sh=1,**k):t=K.t;K.X(x,y,z,lambda c:puffin(c,S,t,**k),tol=tol,sh=sh,ext=(-.6,.6,-.1,1.))
from props6 import *
import props6 as p6
def Bakri(K,x,y,deg,S=1,z=0,sh=1.,tol=.12,**k):t=K.t;K.L.append(It(x,y,lambda c,pr:sheep(c,pr,x,y,z,R_D(deg),S,t=t,**k),z=z,ext=(-.9,.9,-.1,1.4),p3=True,tol=tol,sh=sh))
