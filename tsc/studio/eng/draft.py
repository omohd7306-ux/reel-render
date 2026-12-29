import sys,cv2,comp
from comp import *
_bg=comp.bg;GZ=float(([a[3:] for a in sys.argv if a.startswith('-z=')] or [0])[0])
def dbg(s,f):
    ks=keys(s)
    if all(os.path.exists(f'{D}/keys/{s.id}_{k:05d}.exr') for k in ks) and '-g' not in sys.argv:return _bg(s,f)
    C,R,ft=basis(s,f);xx=(np.arange(W)+.5-W/2)/ft;yy=-(np.arange(H)+.5-H/2)/ft;d=xx[None,:,None]*R[0]+yy[:,None,None]*R[1]+R[2]
    z=np.where(d[...,2]<-1e-3,(GZ-C[2])/np.minimum(d[...,2],-1e-3),3000)
    z=z.astype(np.float32);P=C+d*z[...,None];c=np.zeros((H,W,4),np.float32);c[...,3]=z<2500;ch_=((np.floor(P[...,0]*2)+np.floor(P[...,1]*2))%2)*.07;c[...,:3]=(np.array([.70,.66,.56] if s.set not in GREEN else [.40,.62,.30])+ch_[...,None])
    return c,z,C,R,ft
comp.bg=dbg
ims=[cv2.resize(comp.final(int(f)),(300,533),interpolation=cv2.INTER_AREA) for f in sys.argv[2:] if f[0]!='-']
n=8;r=[np.hstack(ims[i:i+n]+[np.zeros_like(ims[0])]*(n-len(ims[i:i+n]))) for i in range(0,len(ims),n)];cv2.imwrite(sys.argv[1],np.vstack(r)[...,::-1])
