from gfx import *
import json
sec=lambda x:int(round(x*FPS))
V={0:.25,1:5.15,2:6.55,3:11.75,4:17.08,5:20.3,6:22.35,7:26.5,8:29.5,9:31.7,10:39.5,11:42.9,12:45.85,13:50.1,14:52.45,15:53.25,16:55.9}
FRAMES=1440
LIPS={i:json.load(open(f'audio/lips{i:02d}.json')) for i in [1,4,5,6,7,10,13,14,15]}
def vis(i,f):
    g=f-sec(V[i]); g-=g%2
    v=LIPS[i]
    return v[g] if 0<=g<len(v) else 'rest'
# captions
CAPS=[]
for i in sorted(V): CAPS+=line_chunks(i,V[i])
def caption(im,f):
    tt=f/FPS
    for k,(a,b,txt) in enumerate(CAPS):
        nxt=CAPS[k+1][0] if k+1<len(CAPS) else 99
        if a-0.04<=tt<min(b+0.25,nxt-0.02):
            c=caption_img(txt); return place(im,c,W/2,652)
    return im
def breathe(im,f,amp=.006,beat=46,at=(640,720)):
    return aff(im,0,0,0,1,1+amp*np.sin(2*np.pi*f/beat),at=at)
def enter(i):
    """pose-entry overshoot (i = frames since new drawing): stretch, squash, settle -> (sx,sy)"""
    if i<0 or i>10: return 1,1
    sy=float(np.interp(i,[0,2,4,6,8,10],[1.05,.965,1.02,.992,1.004,1]))
    return 2-sy,sy
def windup(k,n=4):
    """k frames before the change (k=n..1): sink"""
    if k<=0 or k>n: return 1,1,0
    p=(n-k+1)/n; return 1+.02*p, 1-.035*p, 0
def char(name, f, start, mouth='rest', at=(640,720), dx=0, dy=0, s=1.0, change=None, blink=None, amp=.006):
    im=talk(name,mouth) if mouth!='rest' else D(name)
    if blink is not None: im=blink(im)
    i=f-start; sx,sy=enter(i)
    if change is not None:
        k=change-f; wx,wy,_=windup(k); sx*=wx; sy*=wy
    sy*=1+amp*np.sin(2*np.pi*f/46)
    return aff(im,dx,dy,0,sx*s,sy*s,at=at)
EYES={'R_deadpan':[(727,222,22,17),(788,220,22,17)],'R_read':[(725,230,18,19),(787,222,19,19)],'R_up':[(725,225,19,15),(787,222,19,15)],'R_smirk':[(727,222,21,14),(790,218,21,14)],'M_wag':[(508,210,21,13),(590,210,21,13)]}
def blinker(name,f,starts):
    for s0 in starts:
        k=f-s0
        if 0<=k<6:
            half = k in (0,1,4,5)
            return lambda im: t.blink(im,EYES[name],width=4,skin=skin_of(name) if name in MOUTH else SKIN,half=half)
    return None
def bgcam(name,cx,cy,z,f=0,drift=(0,0),tint=None):
    b=BG(name)
    if tint: b=t.tint(b,tint[0],tint[1])
    return cam(b,cx+drift[0]*f,cy+drift[1]*f,z)
def shake(im,f,f0,size=10):
    n=f-f0
    if 0<=n<10:
        k=size*np.exp(-n/3)*np.cos(n*1.7); return cam(im,W/2,H/2-k,1+abs(k)/H*2.5)
    return im

# ---------------- shots ----------------
def shotA(f):  # 0-2.5 Papa sips, notice slams, shock
    LAND=sec(.33)
    b=bgcam('home',560,420,1.55,f,(0.25,0))
    if f<LAND+1: name='P_sip'; st=0
    elif f<LAND+6: name='P_flinch'; st=LAND+1
    else: name='P_shock'; st=LAND+6
    c=char(name,f,st,at=(500,720),dx=-60 if name!='P_shock' else -10,dy=10 if name=='P_shock' else 0)
    if name=='P_shock' and f-st>12: c=aff(c,*fx.shiver((f-st)//2,2))
    im=over(b,c)
    # notice flying in from top right onto the table edge (bottom)
    if f<LAND:
        p=f/LAND; x=1150-260*p; y=-120+ (700+120)*p**2; im=place(im,envelope(),x,y,1.3,-40+30*p)
    else:
        im=place(im,envelope(),890,700,1.3*float(np.interp(f-LAND,[0,2,4],[1.15,.95,1])),-10)
    im=fx.marks(im,890,680,90,(f-LAND)//2)
    # 29% card
    c0=sec(.8)
    if f>=c0:
        cd=card((("SONA ~29% ↓",'anton',64,(200,30,40)),("₹1.81L → ₹1.29L /10g",'mont',26,(30,30,40))))
        im=place(im,cd,1010,170,pop_scale(f-c0),4)
    return shake(im,f,LAND,12)

def shotB(f0,f):  # 2.5-5.05 Mummy wrist -> gasp
    n=f-f0; CH=sec(3.86)-f0
    b=bgcam('home',900,330,1.7,n,(-.2,0))
    if n<CH:
        c=char('M_wrist',n,-99,at=(760,720),dx=60,change=CH)
        c=t.bend(c,[(800,200,(170,170),-6*ease(n/30),4*ease(n/30)),(560,430,(120,90),0,-8*np.sin(n/7))])
    else: c=char('M_gasp',n,CH,at=(760,720),dx=40)
    if n>=CH+8: c=aff(c,*fx.shiver((n-CH)//2,1.6))
    im=over(b,c)
    if n>=CH: im=fx.marks(im,900,160,140,(n-CH)//2,col='#000000')
    return im

def shotC(f0,f):  # 5.05-6.45 Papa 'ye kya ho raha hai'
    n=f-f0
    z=1.0+0.08*ease(n/6)+0.08*ease((n-12)/5)
    b=bgcam('home',500,300,1.9,n,(.3,0))
    m=vis(1,f); m='rest' if m in ('ah','oh','eh') else m
    c=char('P_grab2',f,f0,mouth=m,at=(640,720))
    c=aff(c,*fx.shiver(n//2,2.0))
    im=over(b,c)
    im=fx.sweat(im,640,120,n//2,12)
    im=cam(im,640,330,z)
    return im

PAPER=(431,68,849,619)
@lru_cache(maxsize=2)
def letter_base():
    im=t.load('art/ag_prop_letter.png')
    x0,y0,x1,y1=PAPER; cx=(x0+x1)/2
    im=place(im,card((("GOLD LOAN NOTICE",'mont',30,(20,20,28)),),bg=(255,235,160),outline=4,pad=12),cx,135)
    for k,s in enumerate(["Sona ki keemat",'gir gayi hai.','Loan ka kuch hissa','turant jama karein,','warna...']):
        im=place(im,text_img(s,'montb',28,(30,30,40)),cx,228+k*50)
    tag=text_img("EXAMPLE",'montb',16,(120,120,140))
    im=place(im,tag,x1-60,y1-25)
    return im
def shotD(f0,f):
    n=f-f0; ST=sec(8.45)-f0
    im=letter_base()
    if n>=ST:
        s=float(np.interp(n-ST,[0,2,4,6],[1.8,.92,1.04,1])); im=place(im,stamp_img(),640,520,s,-8)
        im=fx.marks(im,640,520,200,(n-ST)//2)
    dx,dy=fx.shiver(n//2,2.2 if n<ST else 3.5)
    im=cam(im,640+dx,380+dy,1.05+0.03*ease(n/60))
    return shake(im,f,f0+ST,14)

@lru_cache(maxsize=2)
def props():
    im=D('prop_bangles_gavel'); a=im[...,3]
    # split halves
    L=im.copy(); L[:,640:]=0; R=im.copy(); R[:,:640]=0
    def crop(x):
        ys,xs=np.where(x[...,3]>.05); return x[ys.min():ys.max()+1, xs.min():xs.max()+1].copy()
    return crop(L),crop(R)
def spotlight(b):
    Y,X=np.mgrid[0:H,0:W]; d=np.sqrt(((X-640)/420)**2+((Y-470)/300)**2); k=np.clip(d-0.6,0,1)[...,None]*.55
    o=b.copy(); o[...,:3]*=1-k; return o
@lru_cache(maxsize=1)
def bank_spot(): return spotlight(bgcam('bank',700,430,1.35))
def gavel_scene(n, ang, shake_amt=0):
    bang,gav=props()
    im=bank_spot()
    im=place(im,bang,640,500,0.62)
    # gavel rotates about its handle end (lower right)
    h,w=gav.shape[:2]; pivot=(w*0.92,h*0.95)
    M=cv2.getRotationMatrix2D(pivot,ang,0.62); M[:,2]+=[880-pivot[0],700-pivot[1]]
    dx,dy=fx.shiver(n//2,shake_amt) if shake_amt else (0,0); M[:,2]+=[dx,dy]
    im=t.over(im,cv2.warpAffine(gav,M,(W,H),flags=cv2.INTER_LINEAR))
    return im
def shotE(f0,f):
    n=f-f0; up=ease((n-14)/22)
    ang=-35 -30*up + 6*np.exp(-max(n-36,0)/6)*np.sin(max(n-36,0)*.9)*(n>36)
    im=gavel_scene(n,ang,1.5 if n>40 else 0)
    if n>sec(10.6)-f0:
        q=card((("?",'anton',90,(200,30,40)),),outline=5,pad=10); im=place(im,q,400,220,pop_scale(n-(sec(10.6)-f0)),-8)
    return cam(im,640,400,1.0+0.05*ease(n/56))

def shotF(f0,f):  # flashback shop
    n=f-f0; CH=sec(14.2)-f0
    b=bgcam('shop',620,420,1.4,n,(.25,0),tint=('#F4DDA6',.32))
    if n<CH:
        c=char('P_proud',n,-99,at=(420,720),dx=40,change=CH)
        puff=track(n,[(0,0),(20,0),(30,1),(44,1),(54,0),(60,0)])
        c=aff(c,0,-6*puff,2.0*np.sin(n/9)*0.6,1+0.02*puff,1+0.02*puff,at=(460,720))
    else:
        c=char('P_joy',n,CH,at=(420,720),dx=40)
        k=n-CH-14
        if k>0 and k<20: c=aff(c,0,0,0,1,1+.03*np.sin(k*np.pi/5),at=(420,720))  # pump
    im=over(b,c)
    c0=sec(13.6)-f0
    if n>=c0:
        cd=card((("JAN 2026 · 24K",'mont',26,(30,30,40)),("₹1.81 lakh",'anton',72,(170,120,20)),("per 10 gram",'montb',22,(30,30,40))),bg=(255,246,214))
        im=place(im,cd,930,250+ -20*ease((n-c0)/40),pop_scale(n-c0),3)
    tag=card((("FLASHBACK",'montb',22,(255,255,255)),),bg=(80,70,110),outline=3,pad=8); im=place(im,tag,120,50)
    return im

def shotG(f0,f):
    n=f-f0
    b=bgcam('bank',560,400,1.5,n,(.2,0))
    c=char('P_box',n,0,mouth=vis(4,f),at=(600,720),dx=-40)
    return over(b,c)

def shotH(f0,f):
    n=f-f0; CH=sec(20.28)-f0
    b=bgcam('home',330,360,1.6,n,(.2,0))
    if n<CH: c=char('M_fold',n,-99,at=(500,720),change=CH)
    else:
        bl=blinker('M_wag',f,[sec(21.4)])
        c=char('M_wag',n,CH,mouth=vis(5,f),at=(500,720),blink=bl)
        k=n-CH
        if 8<k: c=aff(c,0,0,3*np.sin(k*.8)*(k<30),1,1,at=(820,400))  # finger wag: tiny rock
    return over(b,c)

def shotI(f0,f):
    n=f-f0; CH=sec(25.15)-f0
    b=bgcam('home',700,470,1.5,n,(-.2,0))
    if n<CH: c=char('P_paper',n,0,mouth=vis(6,f),at=(600,720),change=CH)
    else: c=char('P_wink',n,CH,at=(600,720))
    im=over(b,c)
    if n>=CH+2:
        cd=card((("KAAGAZ FREE!",'anton',44,(30,120,60)),),bg=(225,255,225)); im=place(im,cd,1010,180,pop_scale(n-CH-2),-6)
    return im

def shotJ(f0,f):
    n=f-f0
    b=bgcam('home',1000,380,1.6,n,(-.2,0))
    bl=blinker('R_deadpan',f,[f0+30])
    c=char('R_deadpan',n,0,mouth=vis(7,f),at=(800,720),dx=-60,blink=bl)
    return over(b,c)

def shotK(f0,f):
    n=f-f0
    b=bgcam('home',640,360,1.8,n,(0,-.2))
    c=char('P_pen',n,0,at=(640,720))
    c=t.bend(c,[(990,290,60,3*np.sin(n*.7),0)]) if n<20 else c
    im=over(b,c)
    im=fx.sweat_bead(im,700,120,n*.6,12,60)
    return cam(im,640,330,1.0+0.04*ease(n/24))

CH_P1=(210,200); CH_P2=(1040,520)
def chart_base(progress):
    im=t.flat('#E1E0E9')
    for y in range(120,640,80): im=t.stroke(im,[(120,y),(1180,y)],2,'#C4C4D8')
    im=t.stroke(im,[(120,110),(120,620)],5,'#50547C'); im=t.stroke(im,[(120,620),(1180,620)],5,'#50547C')
    if progress>0:
        p=np.array(CH_P1)+(np.array(CH_P2)-np.array(CH_P1))*progress
        im=t.stroke(im,[CH_P1,tuple(p)],16,'#000000'); im=t.stroke(im,[CH_P1,tuple(p)],9,'#E2B13C')
    return im
def shotL(f0,f):
    n=f-f0; FALL0=sec(30.2)-f0; FALL1=sec(31.6)-f0
    pr=np.clip((n-FALL0)/(FALL1-FALL0),0,1)**1.8
    im=chart_base(pr)
    c1=card((("JAN 2026",'mont',22,(30,30,40)),("₹1.81 lakh",'anton',44,(170,120,20))),bg=(255,246,214))
    im=place(im,c1,CH_P1[0]+110,CH_P1[1]-70,min(1,pop_scale(n)*1.0),0)
    bang,_=props()
    p=np.array(CH_P1)+(np.array(CH_P2)-np.array(CH_P1))*pr
    if n>=FALL0: rot=-(pr*540)
    else: rot=0
    im=place(im,bang,p[0]+30*(1-pr),p[1]-10+20*(1-pr),0.32,rot)
    if n>=FALL1: im=fx.puff(im,CH_P2[0],CH_P2[1]-10,(n-FALL1)//2,40)
    c2=sec(32.35)-f0
    if n>=c2:
        cd=card((("24 DEC 2026",'mont',22,(30,30,40)),("₹1.29 lakh",'anton',52,(200,30,40))),bg=(255,232,232))
        im=place(im,cd,CH_P2[0]-40,CH_P2[1]+20-150,pop_scale(n-c2),-3)
    c3=sec(34.5)-f0
    if n>=c3:
        cd=card((("2013 ke baad SABSE BADI",'anton',40,(255,255,255)),("saalana girawat ki or · CNBC, 30 Dec 2026",'montb',18,(235,235,245))),bg=(80,70,110))
        im=place(im,cd,700,110,pop_scale(n-c3),0)
    im=place(im,text_img("24K / 10g · Source: CNBC TV18",'montb',16,(90,90,110)),1080,690)
    # Papa peeks bottom-left, reacts at the fall
    pk='P_shock' if n>=FALL0+4 else 'P_sip'
    c=D(pk); c=aff(c,-420,170,0,.5,.5,at=(640,720))
    if pk=='P_shock': c=aff(c,*fx.shiver(n//2,2))
    im=over(im,c)
    if n<10: im=cam(im,640,360,1+0.02*np.sin(n*1.3)*(10-n)/10,rot=1.5*np.sin(n*1.5)*(10-n)/10)  # scratch wobble
    else: im=cam(im,640+40*ease((n-60)/130),360+30*ease((n-60)/130),1+0.07*ease((n-60)/130))
    return im

@lru_cache(maxsize=3)
def rays(col1,col2):
    Y,X=np.mgrid[0:H,0:W]; a=np.arctan2(Y-360,X-640); m=(np.floor((a+np.pi)/(2*np.pi)*24)%2)[...,None]
    c1=np.array([int(col1[i:i+2],16) for i in (1,3,5)])/255; c2=np.array([int(col2[i:i+2],16) for i in (1,3,5)])/255
    o=np.ones((H,W,4),np.float32); o[...,:3]=c1*(1-m)+c2*m; return o
def shotM(f0,f):
    n=f-f0
    beats=[(0,'M_gasp',(650,280),1.0,('#C9204F','#E0457A')),(10,'M_gasp',(650,280),1.4,('#8A1FB0','#B04BD6')),(20,'M_gasp',(650,270),1.95,('#C9204F','#F06A2A')),
           (30,'P_shock',(560,250),1.7,('#1F4FB0','#3E78DA')),(38,'R_shock',(640,330),1.25,('#1F8F7F','#35B8A2'))]
    st,name,(cx,cy),z,cols=[b for b in beats if b[0]<=n][-1]
    k=n-st
    zz=z*float(np.interp(k,[0,1,2,4],[0.86,1.06,0.98,1.0]))
    im=over(rays(*cols),D(name))
    return cam(im,cx,cy,zz)

def shotN(f0,f):
    n=f-f0
    b=bgcam('home',1000,380,1.6,n,(-.2,0))
    bl=blinker('R_smirk',f,[f0+40])
    c=char('R_smirk',n,0,mouth=vis(10,f),at=(800,720),dx=-40,blink=bl)
    return over(b,c)
def shotN2(f0,f):
    n=f-f0
    b=bgcam('home',330,360,1.6,n,(.2,0))
    c=char('M_chappal',n,0,at=(520,720))
    c=aff(c,0,0,4*np.sin(n*1.1)*(n>6),1,1,at=(900,520))
    im=over(b,c)
    im=fx.marks(im,980,140,90,(n-2)//2)
    return im

def shotO(f0,f):
    n=f-f0
    b=bgcam('home',900,420,1.6,n,(-.15,0))
    c=char('P_phone',n,0,at=(640,720))
    if n<14: c=aff(c,*fx.shiver(n,3))
    im=over(b,c)
    im=fx.sweat(im,560,120,(n-20)//2,10)
    b0=sec(44.0)-f0
    if n>=b0:
        cd=card((("BANK:",'mont',22,(200,30,40)),("Thoda loan abhi chukao!",'anton',40,(20,20,28))),bg=(255,255,255))
        im=place(im,cd,1020,170,pop_scale(n-b0),4)
        im=t.stroke(im,[(900,240),(840,270),(800,300)],5)
    return im

DOORS=[(235,470),(500,430),(715,405),(885,390),(1010,380),(1110,372),(1190,366)]
def shotP(f0,f):
    n=f-f0
    im=bgcam('street2',640+n*.5,360,1.08)
    env=envelope()
    for k,(dx,dy) in enumerate(DOORS):
        s0=6+k*9; p=(n-s0)/12
        if 0<=p<1:
            x=60+(dx-60)*p; y=-60+(dy-(-60))*p - 160*np.sin(np.pi*p)
            im=place(im,env,x,y,0.85*(1-.45*p),360*p)
        elif p>=1:
            im=fx.puff(im,dx,dy,int((p-1)*12)//2,26,col='#FFFFFF',ink=2)
    c0=sec(47.0)-f0
    if n>=c0:
        cd=card((("INDIA KE GOLD LOAN",'mont',24,(30,30,40)),("₹21 lakh crore+",'anton',64,(170,120,20)),("Sept 2026 ke end tak",'montb',18,(60,60,80))),bg=(255,246,214))
        im=place(im,cd,640,200,pop_scale(n-c0),-2)
    c1=sec(48.4)-f0
    if n>=c1:
        cd=card((("NEELAAMI NOTICE ↑",'anton',38,(255,255,255)),),bg=(200,30,40))
        im=place(im,cd,930,400,pop_scale(n-c1),5)
    return im

def shotQ(f0,f):
    n=f-f0
    b=bgcam('home',400,380,1.6,n,(.2,0))
    bl=blinker('R_read',f,[f0+36])
    c=char('R_read',n,0,mouth=vis(13,f),at=(700,720),dx=-80,blink=bl)
    return over(b,c)
def shotR(f0,f):
    n=f-f0
    b=bgcam('home',900,420,1.6)
    c=char('P_phone',n,0,mouth=vis(14,f),at=(640,720))
    im=over(b,c)
    return cam(im,690,300,1.45+0.05*ease(n/18))
def shotS(f0,f):
    n=f-f0
    b=bgcam('home',400,380,1.6)
    c=char('R_up',n,0,mouth=vis(15,f),at=(700,720),dx=-80,amp=0)
    im=over(b,c)
    return cam(im,660,330,1.0+0.12*ease(n/26))
def shotS2(f0,f):
    n=f-f0; F0=4; FN=14
    b=bgcam('home',640,360,1.0)
    c=D('P_plank'); c=aff(c,360,-10,0,.72,.72,at=(640,690))
    if n<F0: ang=0
    elif n<F0+FN: ang=-90*((n-F0)/FN)**2
    else:
        k=n-F0-FN; ang=-90+8*np.exp(-k/3)*abs(np.sin(k*.9))
    # feet at about (640,690); rotate around them
    c=aff(c,0,0,ang,1,1,at=(1012,675))
    im=over(b,c)
    if n>=F0+FN:
        im=fx.puff(im,520,700,(n-F0-FN)//2,36,side=-1); im=fx.puff(im,1060,700,(n-F0-FN)//2,36,side=1)
        k=n-F0-FN
        if k>6:
            for j in range(3):
                a=k*.25+j*2.09; im=fx.disc(im,600+60*np.cos(a),630+15*np.sin(a),8,8,'#F2CF7C',3)
    return shake(im,f,f0+F0+FN,16)

def shotT(f0,f):
    n=f-f0; UP=(sec(56.0)-f0, sec(56.9)-f0); SW=sec(57.28)-f0; STOP=sec(57.5)-f0
    if n<UP[0]: ang=-35
    elif n<SW: ang=-35-30*ease((n-UP[0])/(UP[1]-UP[0]))
    elif n<STOP: ang=-65+32*((n-SW)/(STOP-SW))**2
    else: k=n-STOP; ang=-33-5*np.exp(-k/2)*np.cos(k*1.4)
    im=gavel_scene(n,ang,1.8 if (UP[1]<n<SW) else 0)
    if n>=STOP:
        cd=card((("RUKO!",'anton',70,(255,255,255)),),bg=(200,30,40)); im=place(im,cd,640,170,pop_scale(n-STOP),-5)
    return cam(im,640,420,1.0+0.08*ease(n/50))
def shotT2(f0,f):
    n=f-f0
    b=bgcam('home',640,360,1.5,n,(0,-.15))
    c=char('R_idea',n,0,at=(780,720),dx=-140)
    im=over(b,c)
    im=fx.marks(im,500,170,70,(n-2)//2,angles=(-160,-120,-80,-40,0))
    cd=card((("EK RAASTA HAI...",'anton',50,(30,30,40)),),bg=(255,246,214))
    if n>=10: im=place(im,cd,930,200,pop_scale(n-10),3)
    return cam(im,640,360,1.0+0.05*ease(n/40))

CUTS=[(0,lambda f:shotA(f)),(sec(2.5),shotB),(sec(5.05),shotC),(sec(6.45),shotD),(sec(9.25),shotE),(sec(11.62),shotF),(sec(16.95),shotG),
      (sec(20.0),shotH),(sec(22.25),shotI),(sec(26.35),shotJ),(sec(28.45),shotK),(sec(29.45),shotL),(sec(37.55),shotM),(sec(39.45),shotN),
      (sec(42.0),shotN2),(sec(42.9),shotO),(sec(45.75),shotP),(sec(50.0),shotQ),(sec(52.35),shotR),(sec(53.1),shotS),(sec(54.2),shotS2),
      (sec(55.75),shotT),(sec(58.35),shotT2)]
def film(f):
    st,fn=[c for c in CUTS if c[0]<=f][-1]
    im=fn(f) if st==0 else fn(st,f)
    return caption(im,f)
