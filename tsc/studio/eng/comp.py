import numpy as np,cv2,OpenEXR,skia,json,math,os,sys,random
import numba as nb
from functools import lru_cache
sys.path.insert(0,os.getcwd())
from shots import *
import cast as ch, rig, props
from props import *
from rig import person,Walker,Pr,Sh,watch
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates,gaussian_filter,distance_transform_edt
cv2.setNumThreads(1)
E_=os.path.dirname(os.path.abspath(__file__));D=os.getcwd();OW,OH=1080,1920;K=OH/H
def fixsq(s):
    # black square where two coplanar window bars cross: fill from its white surround
    n,lb,st,_=cv2.connectedComponentsWithStats((s.max(-1)<.12).astype(np.uint8),connectivity=4)
    for i in range(1,n):
        x,y,w,h,ar=st[i]
        eg=x==0 or y==0 or x+w>=s.shape[1] or y+h>=s.shape[0]
        if ar<(8 if eg else 25) or ar>6000 or (not eg and not .6<w/h<1.6) or ar<.75*w*h:continue
        x0,y0,x1,y1=max(x-5,0),max(y-5,0),x+w+5,y+h+5;m=cv2.dilate((lb[y0:y1,x0:x1]==i).astype(np.uint8),np.ones((5,5)));p=s[y0:y1,x0:x1];r=p[m==0]
        if len(r)<20 or np.median(r.min(-1))<.72:continue
        p[m>0]=np.median(r,0)
    return s
FIXSQ=os.path.exists(f'{D}/FIXSQ')
@lru_cache(maxsize=6)
def load(i,f):
    c={k:v for p in OpenEXR.File(f'{D}/keys/{i}_{f:05d}.exr').parts for k,v in p.channels.items()}
    rgb=z=None
    for k,v in c.items():
        if 'Combined' in k:rgb=v.pixels
        elif 'Depth' in k or k.endswith('.Z') or '.Z.' in k:z=v.pixels
    rgb=np.asarray(rgb,np.float32);z=np.asarray(z,np.float32).squeeze()
    if z.ndim==3:z=z[...,0]
    a=np.clip(rgb[...,3],0,1);c3=np.clip(rgb[...,:3],0,None)/np.maximum(a,.5)[...,None]
    s=np.where(c3<=.0031308,c3*12.92,1.055*np.power(np.maximum(c3,1e-6),1/2.4)-.055)
    s=np.clip(s,0,1);s=fixsq(s.copy()) if FIXSQ else s;z=np.where((a<.5)|(z>2500),3000,z).astype(np.float32)
    sk_=z>2500;a=np.where(sk_,0,np.clip(a*1.15,0,1))
    ed=sk_&(cv2.dilate((~sk_).astype(np.uint8),np.ones((3,3)))>0);bl=cv2.blur((s*(~sk_)[...,None]).astype(np.float32),(3,3))/np.maximum(cv2.blur((~sk_).astype(np.float32),(3,3)),.05)[...,None];s=np.where(ed[...,None],bl,s)
    return np.dstack([s,a]).astype(np.float32),z
@nb.njit(fastmath=True,cache=True)
def splat(z,out,Ck,Rk,Ct,Rt,fk,ft,W,H):
    # Rk,Rt rows: right,up,fwd ; fk ft focal px ; z is planar depth
    for y in range(H):
        for x in range(W):
            d=z[y,x]
            a=(x+.5-W/2)/fk*d;b=-(y+.5-H/2)/fk*d
            px=Ck[0]+Rk[0,0]*a+Rk[1,0]*b+Rk[2,0]*d-Ct[0];py=Ck[1]+Rk[0,1]*a+Rk[1,1]*b+Rk[2,1]*d-Ct[1];pz=Ck[2]+Rk[0,2]*a+Rk[1,2]*b+Rk[2,2]*d-Ct[2]
            dt=Rt[2,0]*px+Rt[2,1]*py+Rt[2,2]*pz
            if dt<.08:continue
            u=(Rt[0,0]*px+Rt[0,1]*py+Rt[0,2]*pz)/dt*ft+W/2;v=H/2-(Rt[1,0]*px+Rt[1,1]*py+Rt[1,2]*pz)/dt*ft
            r=.5*d/dt*ft/fk+.15
            if r>3:r=3.
            x0=int(math.floor(u-r));x1=int(math.floor(u+r));y0=int(math.floor(v-r));y1=int(math.floor(v+r))
            for j in range(max(0,y0),min(H-1,y1)+1):
                for i in range(max(0,x0),min(W-1,x1)+1):
                    if dt<out[j,i]:out[j,i]=dt
@nb.njit(fastmath=True,cache=True)
def gather(zt,cA,zA,cB,zB,CA,RA,CB,RB,Ct,Rt,fA,fB,ft,w,W,H,out):
    for y in range(H):
        for x in range(W):
            d=zt[y,x];a=(x+.5-W/2)/ft*d;b=-(y+.5-H/2)/ft*d
            X=Ct[0]+Rt[0,0]*a+Rt[1,0]*b+Rt[2,0]*d;Y=Ct[1]+Rt[0,1]*a+Rt[1,1]*b+Rt[2,1]*d;Z=Ct[2]+Rt[0,2]*a+Rt[1,2]*b+Rt[2,2]*d
            tot=0.;r0=r1=r2=r3=0.;best=1e9;f0=f1=f2=f3=0.
            for q in range(2):
                C=CA if q==0 else CB;R=RA if q==0 else RB;f=fA if q==0 else fB;c=cA if q==0 else cB;zz=zA if q==0 else zB;ww=(1-w) if q==0 else w
                px=X-C[0];py=Y-C[1];pz=Z-C[2];dk=R[2,0]*px+R[2,1]*py+R[2,2]*pz
                if dk<.05:continue
                u=(R[0,0]*px+R[0,1]*py+R[0,2]*pz)/dk*f+W/2-.5;v=H/2-(R[1,0]*px+R[1,1]*py+R[1,2]*pz)/dk*f-.5
                pen=0.
                if u<0:pen+=-u;u=0.
                if v<0:pen+=-v;v=0.
                if u>W-1.001:pen+=u-W+1;u=W-1.001
                if v>H-1.001:pen+=v-H+1;v=H-1.001
                i=int(u);j=int(v);fu=u-i;fv=v-j
                e=min(abs(zz[j,i]-dk),abs(zz[j,i+1]-dk),abs(zz[j+1,i]-dk),abs(zz[j+1,i+1]-dk))/dk
                g=math.exp(-(e/.012)**2)*math.exp(-pen*.5)*(ww+.02)
                s=(1-fu)*(1-fv);t=fu*(1-fv);m=(1-fu)*fv;n=fu*fv
                v0=c[j,i,0]*s+c[j,i+1,0]*t+c[j+1,i,0]*m+c[j+1,i+1,0]*n
                v1=c[j,i,1]*s+c[j,i+1,1]*t+c[j+1,i,1]*m+c[j+1,i+1,1]*n
                v2=c[j,i,2]*s+c[j,i+1,2]*t+c[j+1,i,2]*m+c[j+1,i+1,2]*n
                v3=c[j,i,3]*s+c[j,i+1,3]*t+c[j+1,i,3]*m+c[j+1,i+1,3]*n
                tot+=g;r0+=v0*g;r1+=v1*g;r2+=v2*g;r3+=v3*g
                sc=e+pen*.01+.02*(1-ww)
                if sc<best:best=sc;f0=v0;f1=v1;f2=v2;f3=v3
            if tot>.004:out[y,x,0]=r0/tot;out[y,x,1]=r1/tot;out[y,x,2]=r2/tot;out[y,x,3]=r3/tot
            else:out[y,x,0]=f0;out[y,x,1]=f1;out[y,x,2]=f2;out[y,x,3]=f3
def basis(s,f):
    C,r,u,fw,foc,_=cam(s,f);return np.ascontiguousarray(C),np.array([r,u,fw]),foc*H
def bg(s,f):
    r=bg1(s,f,s.id)
    if getattr(s,'cut',None):
        q=bg1(s,f,s.id+'c');c,z,C,R,ft=r
        xx=(np.arange(W)+.5-W/2)/ft;yy=-(np.arange(H)+.5-H/2)/ft;d=xx[None,:,None]*R[0]+yy[:,None,None]*R[1]+R[2];P=C+d*z[...,None];m=(~s.tall(f/FPS*SP,P[...,0],P[...,1],P[...,2])).astype(np.float32)[...,None]
        nr=getattr(s,'near',None)
        if nr:m=np.maximum(m,(z<nr(f-s.f0)).astype(np.float32)[...,None])
        return c*(1-m)+q[0]*m,np.where(m[...,0]>.5,q[1],z).astype(np.float32),C,R,ft
    return r
def bg1(s,f,sid):
    ks=keys(s);i=max(0,min(len(ks)-2,np.searchsorted(ks,f,side='right')-1));a,b=ks[i],ks[i+1];w=(f-a)/(b-a)
    Ct,Rt,ft=basis(s,f)
    if w<=0 or w>=1:
        c,z=load(sid,a if w<=0 else b);c=c.copy();m=cv2.morphologyEx((z<2500).astype(np.float32),cv2.MORPH_OPEN,np.ones((2,2)));c[...,3]=cv2.GaussianBlur(m,(0,0),.6);return c,z.copy(),Ct,Rt,ft
    cA,zA=load(sid,a);cB,zB=load(sid,b);CA,RA,fA=basis(s,a);CB,RB,fB=basis(s,b)
    o1=np.full((H,W),1e9,np.float32);o2=o1.copy();splat(zA,o1,CA,RA,Ct,Rt,fA,ft,W,H);splat(zB,o2,CB,RB,Ct,Rt,fB,ft,W,H)
    zt=np.where((o1<1e8)&(o2<1e8),np.where(np.abs(o1-o2)<.02*o1,(o1*(1-w)+o2*w),np.maximum(o1,o2)),np.minimum(o1,o2))
    hole=zt>1e8
    if hole.any():
        ix=distance_transform_edt(hole,return_distances=False,return_indices=True);zt=zt[ix[0],ix[1]]
    zt=zt.astype(np.float32);out=np.zeros((H,W,4),np.float32);gather(zt,cA,zA,cB,zB,CA,RA,CB,RB,Ct,Rt,fA,fB,ft,w,W,H,out)
    m=(zt<2500).astype(np.float32);m=np.where(out[...,3]*m>.35,1,0).astype(np.float32);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2)));out[...,3]=cv2.GaussianBlur(m,(0,0),.6)
    return out,zt,Ct,Rt,ft
# ---------- sky ----------
MOOD={'space':((8,9,30),(10,12,36),(20,20,50),(10,10,30)),'night':((14,20,58),(58,66,128),(70,80,140),(40,46,96)),'dark':((26,16,14),(34,20,16),(40,30,30),(30,20,20)),'day':((38,110,222),(150,205,250),(255,255,255),(176,176,226)),'hot':((58,140,226),(214,232,240),(255,252,240),(222,205,200)),
 'sunset':((74,62,150),(255,160,88),(255,205,160),(190,98,130)),'dusk':((36,44,112),(196,128,170),(226,176,204),(104,84,150)),'golden':((70,96,190),(255,190,120),(255,226,190),(214,150,160)),'gold':((52,122,214),(255,226,176),(255,246,226),(214,178,196))}
SW,SHH=3600,900 # 360deg x 90deg
@lru_cache(maxsize=2)
def sky(m):
    top,hor,cl,sh=[np.array(x)/255. for x in MOOD[m]]
    if m=='space':
        r=random.Random(9);img=np.ones((SHH,SW,3),np.float32)*(np.array(top,np.float32));
        for _ in range(9):cv2.ellipse(img,(r.randrange(SW),r.randrange(SHH)),(r.randrange(200,520),r.randrange(60,150)),r.uniform(-30,30),0,360,r.choice([(.10,.07,.20),(.05,.10,.22),(.14,.06,.18)]),-1)
        img=cv2.GaussianBlur(img,(0,0),90)
        for _ in range(1500):cv2.circle(img,(r.randrange(SW),r.randrange(SHH)),r.choice([1,1,1,2,2,3]),tuple([r.uniform(.45,1)]*2+[1.]) if r.random()<.5 else (1.,.95,r.uniform(.6,1)),-1,cv2.LINE_AA)
        return img.astype(np.float32)
    e=np.linspace(1,0,SHH)[:,None];g=(1-e)**2.2;img=(top*(1-g)[...,None]+hor*g[...,None])*np.ones((SHH,SW,1));r=random.Random(5)
    s=skia.Surface(SW,SHH);c=s.getCanvas();c.clear(0)
    def P(cc,a,bl=0):
        q=skia.Paint(AntiAlias=True,Color=skia.Color(*[int(v*255) for v in cc],int(a)))
        if bl:q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl))
        return q
    for i in range(46):
        x,y=r.uniform(0,SW),r.uniform(120,560);ang=r.uniform(-.28,-.05);L=r.uniform(120,330)
        for j in range(16):
            px=x+r.gauss(0,L*.35);py=y+(px-x)*ang+r.gauss(0,12);c.save();c.translate(px,py);c.rotate(math.degrees(ang));c.drawOval(skia.Rect.MakeXYWH(-L*.25,-3,L*.5,r.uniform(3,9)),P(cl,60,3));c.restore()
    for i in range(15):
        x=i*SW/15+r.uniform(-50,50);b=SHH-r.uniform(20,130);S=r.uniform(.7,1.5);pf=[]
        for j in range(46):
            u=r.gauss(0,.42);hh=max(0,1-abs(u)*1.05);pf.append((x+u*185*S,b-r.uniform(0,1)**1.3*hh*78*S,(13+21*hh*r.uniform(.45,1.15))*S))
        for dx,dy,cc in((0,6,sh),(-2,-3,sh*.45+cl*.55),(-6,-9,cl)):
            for px,py,q in pf:
                rr=q*(1 if dy==6 else .9 if dy==-3 else .72)
                for o in(-SW,0,SW):c.drawCircle(px+dx*S+o,py+dy*S,rr,P(cc,255))
    if m=='night':
        for i in range(500):c.drawCircle(r.uniform(0,SW),r.uniform(0,760),r.uniform(.8,2.4),P((1,1,.9),r.uniform(90,240)))
        c.drawCircle(1890,430,75,P((1,.96,.8),60,30));c.drawCircle(1890,430,48,P((1,.97,.85),255))
    a=s.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)/255;A=cv2.GaussianBlur(a[...,3:],(0,0),1.1)[...,None];A=a[...,3:]
    return (img*(1-A)+a[...,:3]*A).astype(np.float32)
def skyimg(m,R,ft,t):
    xx,yy=np.meshgrid((np.arange(W)+.5-W/2)/ft,-(np.arange(H)+.5-H/2)/ft);d=xx[...,None]*R[0]+yy[...,None]*R[1]+R[2]
    az=np.arctan2(d[...,0],d[...,1]);el=np.arctan2(d[...,2],np.hypot(d[...,0],d[...,1]))
    u=((az/(2*np.pi)+.5)*SW*1.6+t*7)%SW;v=np.clip((1-el/(np.pi/2)*1.25)*SHH,0,SHH-1)
    o=cv2.remap(sky(m),u.astype(np.float32),v.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);k=np.clip((el+.005)/.06,0,1);k=(k*k*(3-2*k))[...,None].astype(np.float32);return o*k+(np.array(MOOD[m][1],np.float32)/255.)*(1-k)
_r=np.random.RandomState(3).randn(1024,1024).astype(np.float32);TEX=sum(k*gaussian_filter(_r,q,mode="wrap")*q for q,k in((1.2,1.2),(4,1.2),(12,1.2)));TEX=np.clip(TEX/TEX.std(),-2.2,2.2)
# ---------- staging ----------
B=lambda v:v/SP  # voice -> video sec
def ease(a,b,x):x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
class It:
    def __init__(s,x,y,fn,z=None,ext=(-.5,.6,-.05,1.85),tol=.1,sh=1.,p3=False,big=1.):s.big=big;s.x,s.y,s.fn,s.z,s.ext,s.tol,s.sh,s.p3=x,y,fn,z,ext,tol,sh,p3
_own={k:globals()[k] for k in('load','splat','gather','basis','bg','bg1','sky','skyimg','ease','It','B','P','fixsq','cam','keys','SH','W','H','K','D','E_','OW','OH','TEX','MOOD') if k in globals()}
exec(open(D+'/stage.py').read())
_cl=[k for k in _own if globals()[k] is not _own[k] and k not in('P','K')]
if _cl:raise SystemExit('stage.py or a prop file reuses engine names, rename them: '+', '.join(_cl))
NV=np.array([SUN[0],SUN[1],0]);NV/=np.linalg.norm(NV);SIDE=np.array([-NV[1],NV[0],0]);SIDE=SIDE if SIDE[0]>0 else -SIDE
_hc={}
def hist(s,f,C,R,ft):
    out=[]
    for g in range(max(s.f0,f-5),f):
        if (s.id,g) not in _hc:
            rig.REC=[]
            for it in stage(s,g):
                if it.p3:
                    try:it.fn(None,Pr(C,R,ft,(it.x,it.y,it.z or 0.)))
                    except Exception:pass
            _hc[(s.id,g)]=rig.REC;rig.REC=None
        out.append(_hc[(s.id,g)])
    for q in [q for q in _hc if q[0]!=s.id or q[1]<f-8]:
        if len(_hc)>40:_hc.pop(q)
    return out
def frame(s,f):
    t=f/FPS;col4,z,C,R,ft=bg(s,f);cf=CFG[s.id];mood,hz,tint,lit,shs,wind=cf[:6];dof=cf[6] if len(cf)>6 else None;tint=TINT(s,t*SP,tint)
    xx=(np.arange(W)+.5-W/2)/ft;yy=-(np.arange(H)+.5-H/2)/ft
    d=xx[None,:,None]*R[0]+yy[:,None,None]*R[1]+R[2];P=C+d*z[...,None]
    a=col4[...,3:].copy();rgb=col4[...,:3]
    zc=np.where(z>2500,50000,z)
    rig.HIST=hist(s,f,C,R,ft)
    its=stage(s,f)
    # shadows
    if shs or s.id in BLOB:
        M=np.ones((H,W),np.float32);near=z<60
        for it in its:
            if it.sh<=0:continue
            gz=it.z if it.z is not None else 0.;x0,x1,y0,y1=it.ext;S=90
            tw,th=int((x1-x0)*S),int((y1-y0)*S);sf=skia.Surface(tw,th);cc=sf.getCanvas();cc.translate(-x0*S,y1*S);cc.scale(S,-S);sd=SIDE if abs(R[0][0])>.5 else -SIDE;it.fn(cc,Sh(sd,-NV,(it.x,it.y,gz))) if it.p3 else it.fn(cc);A=cv2.GaussianBlur(sf.toarray()[...,3].astype(np.float32)/255,(0,0),2.2)
            p0=np.array([it.x,it.y,gz]);reg=near&(np.abs(P[...,0]-it.x)<6)&(np.abs(P[...,1]-it.y)<6)&(P[...,2]<gz+2.2)
            iy,ix=np.nonzero(reg)
            if len(iy)==0:continue
            q=P[iy,ix];k=((p0-q)@NV)/(NV@SUN);Q=q+k[:,None]*SUN;sd=SIDE if abs(R[0][0])>.5 else -SIDE;uu=((Q-p0)@sd-x0)*S;vv=(y1-(Q[:,2]-gz))*S
            sm=map_coordinates(A,[vv,uu],order=1,mode='constant')*(k>.03)
            r2=((q[:,0]-it.x)/((x1-x0)*.36))**2+((q[:,1]-it.y)/.28)**2;blob=np.exp(-r2*1.3)*.55*(q[:,2]<gz+.5)
            M[iy,ix]=np.minimum(M[iy,ix],1-np.maximum(sm*it.sh*shs*1.35,blob*(.6 if shs else .85)))
        rgb=rgb*(M[...,None]+(1-M[...,None])*np.array([.0,.02,.10]))
    sk=skyimg(mood,R,ft,t);hor=np.array(MOOD[mood][1])/255.
    rgb=rgb*np.array(tint)
    h=(1-np.exp(-(z/hz)**1.25))[...,None]*.85;h=np.where(z[...,None]>2500,0,h);rgb=rgb*(1-h)+hor*h
    rgb=rgb*a+sk*(1-a)
    if wind:
        hh=np.clip(P[...,2],0,1.2)*(z<60)
        amp=ft/zc*.030*hh;ph=P[...,0]*1.3+P[...,1]*.9
        dx=amp*(np.sin(t*2.1+ph)+.5*np.sin(t*4.7+ph*2.7));gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
        rgb=cv2.remap(rgb.astype(np.float32),gx+dx.astype(np.float32),gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    big=cv2.resize(np.clip(rgb,0,1).astype(np.float32),(OW,OH),interpolation=cv2.INTER_CUBIC);Z=cv2.resize(z,(OW,OH),interpolation=cv2.INTER_NEAREST)
    # sun shafts / glare
    if s.set in SHAFT:
        gx,gy=np.meshgrid(np.linspace(0,1,OW//4),np.linspace(0,1,OH//4));q=gx*.9+gy*.55;sh_=np.clip(np.sin(q*17+math.sin(t*.3)*.5)*np.sin(q*7.3+1)+.0,0,1)*np.clip(1.05-gy*1.25,0,1)
        big+=cv2.resize(cv2.GaussianBlur(sh_.astype(np.float32),(0,0),5),(OW,OH))[...,None]*np.array([.20,.18,.09],np.float32)
    if dof:
        fd,st_=dof(t*SP) if callable(dof) else dof;co=np.clip(np.abs(1/np.maximum(Z,.2)-1/fd)*fd*st_-.10,0,1)
        co=cv2.GaussianBlur(co,(0,0),3)[...,None];sm_=cv2.resize(big.astype(np.float32),(OW//2,OH//2),interpolation=cv2.INTER_AREA);b1=cv2.resize(cv2.GaussianBlur(sm_,(0,0),2.6),(OW,OH));b2=cv2.resize(cv2.GaussianBlur(sm_,(0,0),7),(OW,OH))
        w1=np.clip(co*2,0,1);w2=np.clip(co*2-1,0,1);big=(big*(1-w1)+b1*w1)*(1-w2)+b2*w2
    big=np.clip(big,0,1)
    # characters far->near
    vis=[];gz_={}
    for it in its:
        gz=it.z if it.z is not None else 0.
        gz_[id(it)]=gz;p=np.array([it.x,it.y,gz])-C;dd=R[2]@p
        if dd<.3:continue
        vis.append((dd,it,(R[0]@p)/dd*ft*K+OW/2,OH/2-(R[1]@p)/dd*ft*K,ft*K/dd))
    vis.sort(key=lambda q:-q[0])
    ct=np.clip((np.array(tint)*.5+.5)*np.array(lit),0,1.1)
    for dd,it,sx,sy,sc in vis:
        e_=it.big;m=3.6*sc*e_;x0,x1,y0,y1=int(max(0,sx-m)),int(min(OW,sx+m)),int(max(0,sy-3.4*sc*e_)),int(min(OH,sy+1.0*sc*e_))
        if x1-x0<3 or y1-y0<3:continue
        sf=skia.Surface(x1-x0,y1-y0);cc=sf.getCanvas();cc.translate(sx-x0,sy-y0);cc.scale(sc,-sc);it.fn(cc,Pr(C,R,ft,(it.x,it.y,gz_[id(it)]))) if it.p3 else it.fn(cc)
        ar=sf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)/255
        if not ar[...,3].any():continue
        occ=np.clip((Z[y0:y1,x0:x1]-(dd-it.tol))/.03+.5,0,1);occ=cv2.GaussianBlur(occ.astype(np.float32),(0,0),.8);A=ar[...,3]*occ
        hzz=(1-math.exp(-(dd/hz)**1.25))*.85;cl=np.clip(ar[...,:3]*ct,0,1)*(1-hzz)+hor*hzz
        big[y0:y1,x0:x1]=big[y0:y1,x0:x1]*(1-A[...,None])+cl*A[...,None]
    for gx_,gy_,gz_,gc,gr,ga in GL:
        p=np.array([gx_,gy_,gz_])-C;dd=R[2]@p
        if dd<.3:continue
        sx=(R[0]@p)/dd*ft*K+OW/2;sy=OH/2-(R[1]@p)/dd*ft*K;rr=gr*ft*K/dd;yy_,xx_=np.mgrid[0:OH:8,0:OW:8];e=np.exp(-((xx_-sx)**2+(yy_-sy)**2)/(rr*rr*.5)).astype(np.float32)*ga*(.95+.05*math.sin(t*17));e=cv2.resize(e,(OW,OH))[...,None]
        big=big*(1+e*np.array(gc,np.float32)*1.5)+e*np.array(gc,np.float32)*.16
    # grade
    g=cv2.GaussianBlur(cv2.resize(big,(OW//4,OH//4),interpolation=cv2.INTER_AREA),(0,0),9);g=cv2.resize(np.clip(g-.72,0,1),(OW,OH));big=big+g*.35
    big=np.clip(big,0,1);l=big@np.array([.3,.59,.11],np.float32);big=l[...,None]+(big-l[...,None])*1.10
    big=np.clip(big,0,1);big=big*.72+.28*(big*big*(3-2*big));big=big+np.array([.010,.0,.022])*(1-l[...,None])**3
    return np.clip(big*VIG,0,1).astype(np.float32)
_g=np.meshgrid(np.linspace(-1,1,OW),np.linspace(-1,1,OH));VIG=(1-.16*np.clip((_g[0]**2*.6+_g[1]**2*.8)-.45,0,1))[...,None].astype(np.float32)
# ---------- captions ----------
_e=np.load(D+'/env.npy');rig.LIP=props.LIP=lambda t:(float(np.interp(t*SP*100,np.arange(len(_e)),_e[:,0])),float(np.interp(t*SP*100,np.arange(len(_e)),_e[:,1])))
for _m in list(sys.modules.values()):
    if getattr(_m,'__name__','').startswith('props'):_m.LIP=props.LIP
LIP=props.LIP
CAPW=json.load(open(D+'/words.json'))
def groups():
    G=[];cur=[]
    for w in CAPW:
        cur.append(w);tx=w['text'];n=sum(len(x['text']) for x in cur)
        if tx[-1] in '.।!,?"' or len(cur)==4 or n>=15:G.append(cur);cur=[]
    if cur:G.append(cur)
    out=[]
    for i,g in enumerate(G):
        b=G[i+1][0]['start']/SP if i+1<len(G) else g[-1]['end']/SP+.4
        ws=[(w['start']/SP,w['text'].replace('-',' ').translate({ord(c):None for c in '".।,!?'})) for w in g]
        out.append((g[0]['start']/SP,min(b,g[-1]['end']/SP+.4),ws))
    return out
GR=groups()
SZ=68
_f1=ImageFont.truetype(E_+'/baloo.ttf',SZ);_f2=ImageFont.truetype(E_+'/baloolat.ttf',SZ)
@lru_cache(maxsize=16)
def capimg(ws,act):
    P=[(w,_f2 if w.replace(' ','').isascii() else _f1) for w in ws];sp=17;W_=int(sum(f.getlength(w) for w,f in P)+sp*(len(P)-1))+90;H_=SZ*2+20
    im=Image.new('RGBA',(W_,H_),(0,0,0,0));sh=Image.new('RGBA',(W_,H_),(0,0,0,0));y=int(SZ*1.35)
    for pas in range(3):
        d=ImageDraw.Draw(sh if pas==0 else im);x=45
        for i,(w,f) in enumerate(P):
            if pas==0:d.text((x,y+7),w,font=f,fill=(0,0,0,170),anchor='ls',stroke_width=8,stroke_fill=(0,0,0,170))
            elif pas==1:d.text((x,y),w,font=f,fill=(20,12,18,255),anchor='ls',stroke_width=8,stroke_fill=(20,12,18,255))
            else:d.text((x,y),w,font=f,fill=(255,214,58,255) if i==act else (255,255,255,255),anchor='ls')
            x+=f.getlength(w)+sp
    s_=np.array(sh).astype(np.float32)/255;s_=cv2.GaussianBlur(s_,(0,0),4);m=np.array(im).astype(np.float32)/255
    A=m[...,3:]+s_[...,3:]*(1-m[...,3:]);o=np.dstack([m[...,:3]*m[...,3:]/np.maximum(A,1e-4),A])
    if o.shape[1]>OW-110:k=(OW-110)/o.shape[1];o=cv2.resize(o,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    return o
def paste(img,a,cx,cy,sc=1,op=1):
    if sc!=1:a=cv2.resize(a,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR)
    h,w=a.shape[:2];x=int(cx-w/2);y=int(cy-h/2);xa,ya=max(0,-x),max(0,-y);xb,yb=min(w,OW-x),min(h,OH-y);r=a[ya:yb,xa:xb];A=r[...,3:]*op
    img[y+ya:y+yb,x+xa:x+xb]=img[y+ya:y+yb,x+xa:x+xb]*(1-A)+r[...,:3]*A
def final(f):
    i=next(k for k,s in enumerate(SH) if f<s.f1 or k==len(SH)-1);s=SH[i];im=frame(s,f)
    if s.id in FADE and f-s.f0<5:w=(f-s.f0+1)/6;im=im*w+frame(SH[i-1],SH[i-1].f1-(5-(f-s.f0)))*(1-w)
    t=f/FPS;v=t*SP;dx=dy=0;z=1
    for a,p in SHAKE:
        q=(v-a)/SP
        if 0<=q<.4:k=math.exp(-q*9);dx+=p*k*math.sin(q*75);dy+=p*k*math.cos(q*63);z+=p*.0014*k
    if i and s.id not in FADE:
        q=(f-s.f0)/6
        if q<1:z+=.055*(1-q)**2
    if z>1 or dx or dy:
        z=max(z,1+2*max(abs(dx),abs(dy))/OW+.0);Mx=np.float32([[z,0,OW/2*(1-z)+dx],[0,z,OH/2*(1-z)+dy]]);im=cv2.warpAffine(im,Mx,(OW,OH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    for a,b,ws in GR:
        if a<=t+.02<b:
            act=max(k for k,(st,_) in enumerate(ws) if st<=t+.03);q=t+.02-a;qa=t+.03-ws[act][0]
            paste(im,capimg(tuple(w for _,w in ws),act),OW/2,OH*.826,.86+.14*min(1,q/.08)+.035*math.sin(min(1,max(0,qa)/.14)*math.pi))
    return (np.clip(im,0,1)*255+.5).astype(np.uint8)
