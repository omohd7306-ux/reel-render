import numpy as np,math
from scipy.interpolate import PchipInterpolator as P
FPS=30;W,H=720,1280
class Shot: pass
def build(S,SP):
    SH=[]
    for n,(i,st,a,b,k,*o) in enumerate(S):
        s=Shot();s.id=i;s.set=st;s.f0=round(a/SP*FPS);s.f1=round(b/SP*FPS);s.v0=a;s.v1=b;s.n=n;o=o[0] if o else {};s.step=o.get('step',10);s.extra=o.get('extra',[]);s.shake=o.get('shake',1.);s.cut=o.get('cut')
        f=[x[0] for x in k];arr=np.array([list(x[1])+list(x[2])+[x[3]] for x in k],float);s.itp=P(f,arr) if len(f)>2 else None;s.arr=arr;SH.append(s)
    return SH
def _n(t,s):return .5*math.sin(t*1.13+s)+.3*math.sin(t*2.31+s*2.7)+.13*math.sin(t*4.7+s*1.9)+.05*math.sin(t*9.1+s*3.3)
def cam(s,f):
    n=max(1,s.f1-s.f0);u=np.clip((f-s.f0)/n,0,1)
    if s.itp is None:e=u*.5+.5*u*u*(3-2*u);v=s.arr[0]*(1-e)+s.arr[1]*e
    else:v=s.itp(u)
    C=v[:3].copy();T=v[3:6].copy();t=f/FPS;D=np.linalg.norm(T-C);k=s.shake
    C+=np.array([_n(t,1+s.n),_n(t,4+s.n)*.5,_n(t,7+s.n)])*.022*k;T+=np.array([_n(t,11+s.n),0,_n(t,15+s.n)])*.0075*D*k
    fw=T-C;fw=fw/np.linalg.norm(fw);r=np.cross(fw,[0,0,1]);r/=np.linalg.norm(r);up=np.cross(r,fw);a=.0055*k*_n(t,21+s.n);r,up=r*math.cos(a)+up*math.sin(a),up*math.cos(a)-r*math.sin(a)
    return C,r,up,fw,.5/np.tan(np.radians(v[6])/2),v[6]
def keys(s):
    k=list(range(s.f0,s.f1,s.step))
    if s.f1-k[-1]<s.step*.4 and len(k)>1:k.pop()
    for a,b,st in s.extra:k+=list(range(s.f0+a,min(s.f0+b,s.f1),st))
    return sorted(set(k))+[s.f1]
