# creatures and moving props, all placed from 3D points so they turn with the camera
import math,random,skia,numpy as np
import cast as ch
from chars import Cv,INK,col
import rig
from rig import Path,sm
LIP=lambda t:(0,0)
def fr(h):return np.array([math.sin(h),math.cos(h),0.]),np.array([-math.cos(h),math.sin(h),0.])
def pop(a,v,d=.18):
    q=(v-a)/d
    return 0 if q<=0 else (1+.35*math.sin(min(q,1)*math.pi)*(1-min(q,1)*.3) if q<1 else 1)*min(1,q*1.6)
def slam(a,v):q=(v-a)/.16;return 0 if q<0 else 1+max(0,1-q)*1.6
def mouth(k,x,y,w,h,o,rd,lw=.016,smile=.3,tongue=True):
    """lip-synced mouth: o open 0..1, rd round 0..1"""
    w=w*(1-.42*rd*min(1,o*2))
    if o<.09:k.line([(x-w,y+smile*w*.5),(x,y-smile*w*.45),(x+w,y+smile*w*.5)],lw*1.25);return
    H=h*(.18+o);p=k.path([(x-w,y+.12*h),(x,y+.05*h+.10*h*rd),(x+w,y+.12*h),(x+w*.72,y-H*.72),(x,y-H),(x-w*.72,y-H*.72)],'#5a1f22',lw)
    k.c.save();k.c.clipPath(p,True)
    if tongue:k.oval(x,y-H*1.02,w*.62,H*.42,'#e0707a',0)
    if rd<.6:k.path([(x-w*.62,y+.12*h),(x+w*.62,y+.12*h),(x+w*.5,y-.05*h),(x-w*.5,y-.05*h)],'#ffffff',0)
    k.c.restore()
def eye(k,x,y,r,gx=0,gy=0,lid=0,bk=False,happy=False,lw=.016,fs=1):
    if happy or bk:
        s=1 if happy else -.5;k.line([(x-r*fs,y-r*.35*s),(x,y+r*.5*s),(x+r*fs,y-r*.35*s)],lw*1.5);return
    k.oval(x,y,r*fs,r*1.12,'#ffffff',lw);k.oval(x+gx*r*.35,y+gy*r*.35,r*.50*fs,r*.58,'#17120f',0);k.oval(x+gx*r*.35+r*.14,y+gy*r*.35+r*.2,r*.15,r*.15,'#ffffff',0)
    if lid:
        k.c.save();q=skia.Path();q.addOval(skia.Rect.MakeLTRB(x-r*fs,y-r*1.12,x+r*fs,y+r*1.12));k.c.clipPath(q,True);k.path([(x-r*1.2,y+r*1.3),(x+r*1.2,y+r*1.3),(x+r*1.2,y+r*1.12-r*2.2*lid),(x-r*1.2,y+r*1.12-r*2.2*lid)],'#6b2f1c',lw,True,False);k.c.restore();k.oval(x,y,r*fs,r*1.12,None,lw)
# ------------------------------------------------------------------ weevil
def weevil(c,pr,x,y,z,h,S=.5,t=0,ph=0,w=0,expr='happy',talk=0,fly=0,pollen=0,arms=None,head=0,nod=0,jump=0,seed=0,hold=None,lean=0,feet=True):
    k=Cv(c);F,Lf=fr(h);O=np.array([x,y,z],float);rl=h-pr.va;fx=math.sin(rl);fz=-math.cos(rl);vis=fz
    bob=(.03*abs(math.sin(ph))*w+.012*math.sin(t*4+seed))
    W=lambda l,f,u:O+Lf*l*S+F*(f+math.sin(lean)*u)*S+np.array([0,0,(u+bob)*S+jump]);P=lambda l,f,u:pr(W(l,f,u))
    A1,A2,BL='#a8502c','#7c341d','#f0c98a';legc='#3a2119'
    # wings behind/in front depending on view
    def wings():
        for sd in(-1,1):
            f_=math.sin(t*95+sd*.2);a=P(sd*.06,-.14,.62)[:2];b=P(sd*(.72),-.42-.1*f_,.80+.38*f_)[:2];m=P(sd*.34,-.36,1.0+.28*f_)[:2];n=P(sd*.52,-.30,.50+.22*f_)[:2]
            p=skia.Path();p.moveTo(*a);p.quadTo(*m,*b);p.quadTo(*n,*a);p.close();c.drawPath(p,skia.Paint(Color=0xAADDF3FF,AntiAlias=True));c.drawPath(p,skia.Paint(Color=0xCC3A4A5A,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.018*S))
    def body():
        b=P(0,-.02,.46)[:2];sw=.265*S;p=k.path([(b[0],b[1]+.34*S),(b[0]+sw*.85,b[1]+.20*S),(b[0]+sw,b[1]-.05*S),(b[0]+sw*.62,b[1]-.30*S),(b[0],b[1]-.36*S),(b[0]-sw*.62,b[1]-.30*S),(b[0]-sw,b[1]-.05*S),(b[0]-sw*.85,b[1]+.20*S)],A1,.034*S)
        c.save();c.clipPath(p,True)
        if vis>-.3:
            q=P(0,.24,.46)[:2];rx=.20*S*max(.25,(vis+.35)/1.35);k.oval(q[0],q[1],rx,.27*S,BL,.018*S)
            for u in(.60,.50,.40,.30):r_=P(0,.24,u)[:2];k.line([(r_[0]-rx,r_[1]+.02*S),(r_[0],r_[1]-.02*S),(r_[0]+rx,r_[1]+.02*S)],.014*S,'#c08a4a')
        if vis<.45:
            for sd in(-1,0,1):
                a_,b_=P(sd*.13,-.27,.76),P(sd*.17,-.27,.16);k.line([a_[:2],b_[:2]],(.022 if sd==0 else .014)*S,A2 if sd else INK)
            for i in range(10):q=P(-.18+.09*(i%5),-.26,.28+.22*(i//5));k.oval(q[0],q[1],.012*S,.012*S,A2,0)
        c.restore();k.shade(p,.06*S,0,46)
    def leg(sd,i):
        hipu,u0=.20,.0;s_=math.sin(ph+(0 if sd>0 else math.pi)) if w else 0;ff=.16*s_*w;up=max(0,math.cos(ph+(0 if sd>0 else math.pi)))*.10*w
        if not fly:a=P(sd*.10,0,hipu);kn=P(sd*.19,.08+ff*.5,.12+up);f_=P(sd*.15,.04+ff,.0+up-bob);t_=P(sd*.17,.14+ff,.0+up-bob)
        else:q=.03*math.sin(t*17+sd);a=P(sd*.10,0,hipu);kn=P(sd*.20,.06,.02+q);f_=P(sd*.14,-.06,-.14+q);t_=P(sd*.15,.0,-.18+q)
        k.line([a[:2],kn[:2],f_[:2],t_[:2]],.052*S,INK);k.line([a[:2],kn[:2],f_[:2],t_[:2]],.022*S,legc)
    def arm(sd,up):
        nm='l' if sd>0 else 'r';sh=P(sd*.20,.08,.62 if up else .42);tg=(arms or {}).get(nm) if up else None
        if tg is None:tg=(.36,.12+.05*math.sin(t*5+sd),.46+.03*math.sin(t*6+sd*2)) if up else (.33,.14,.24+.02*math.sin(t*7+sd))
        hd=P(tg[0]*sd,tg[1],tg[2]);el=P((tg[0]*.5+.22)*sd,tg[1]*.4,tg[2]*.45+(.62 if up else .42)*.55-.14)
        if up and hold and nm in hold and hold[nm][0]=='under':hold[nm][1](k,hd[0],hd[1],S)
        k.line([sh[:2],el[:2],hd[:2]],.052*S,INK);k.line([sh[:2],el[:2],hd[:2]],.022*S,legc);k.oval(hd[0],hd[1],.036*S,.036*S,'#5a3224',.014*S)
        if up and hold and nm in hold and hold[nm][0]!='under':hold[nm][1](k,hd[0],hd[1],S)
    def headf():
        R=.255*S;hh=h+math.radians(head);yaw=math.atan2(math.sin(hh-pr.va),-math.cos(hh-pr.va));cc=P(0,.05,.98)[:2];cx,cy=cc[0],cc[1]+.008*S*math.sin(2*ph)*w;nr=math.radians(nod)
        def fp(az,el,rr=1.):
            a=math.radians(az);e=math.radians(el);X=math.sin(a)*math.cos(e);Y=math.cos(a)*math.cos(e);Z=math.sin(e);Y,Z=Y*math.cos(nr)-Z*math.sin(nr),Y*math.sin(nr)+Z*math.cos(nr)
            return cx+R*rr*(X*math.cos(yaw)+Y*math.sin(yaw)),cy+R*rr*Z,-X*math.sin(yaw)+Y*math.cos(yaw)
        def ant():
            for sd in(-1,1):
                a,b,d=fp(sd*26,58,.95),fp(sd*36,52,1.55),fp(sd*(44+5*math.sin(t*5+sd)),42+4*math.sin(t*4+sd),1.95);k.line([a[:2],b[:2],d[:2]],.040*S,INK);k.line([a[:2],b[:2],d[:2]],.014*S,'#7a4a30');k.oval(d[0],d[1],.040*S,.040*S,'#d98a3a',.014*S)
        def snout():
            a,b,d,e=fp(0,-1,.92),fp(0,5,1.35),fp(0,2,1.68),fp(0,-9,1.82);L=[q[:2] for q in(a,b,d,e)]
            k.line(L,.150*S,INK);k.line(L,.100*S,'#8a3d22');k.line([(x_-.012*S,y_+.018*S) for x_,y_ in L[:3]],.022*S,'#c8703f');k.oval(e[0],e[1],.062*S,.054*S,'#5a2616',.018*S)
        front=math.cos(yaw)>-.15
        if not front:snout()
        ant();p=k.path([(cx+R*1.04*math.cos(i*math.pi/5),cy+R*.98*math.sin(i*math.pi/5)) for i in range(10)],'#b85c33',.034*S);k.shade(p,.06*S,.02*S,42)
        o,rd=LIP(t) if talk else (0,0);bk=((t+seed*1.3)%2.7)<.10
        m=fp(0,-50,.97)
        if m[2]>.1:
            mf=max(.35,m[2]);mm=o*talk
            if expr=='shock' and not talk:k.oval(m[0],m[1],.040*S*mf,.055*S,'#5a1f22',.016*S)
            elif expr=='munch':q=abs(math.sin(t*11+seed));mouth(k,m[0],m[1],.075*S*mf,.09*S,.15+.55*q,.3,.016*S)
            else:mouth(k,m[0],m[1],.105*S*mf,.15*S,mm,rd,.017*S,.5 if expr!='sad' else -.4)
        for sd in(-1,1):
            e=fp(sd*33,17,1.0)
            if e[2]<-.12:continue
            fs=max(.45,min(1,e[2]+.25));eye(k,e[0],e[1],.098*S*(1.15 if expr=='shock' else 1),math.sin(yaw)*.6,-.1,.42 if expr in('smug',) else 0,bk,expr=='joy',.018*S,fs)
            b_=fp(sd*33,48 if expr=='shock' else 42,1.02);d_=(.03 if (expr=='smug' and sd<0) else 0)
            if e[2]>.1 and expr!='joy':k.line([(b_[0]-.075*S*fs,b_[1]+(d_+(.02 if expr=='sad' and sd>0 else 0))*S),(b_[0]+.075*S*fs,b_[1]+(d_+(.02 if expr=='sad' and sd<0 else 0))*S)],.030*S,'#3a1c12')
        if front:snout()
        if pollen:
            r=random.Random(5)
            for i in range(int(26*pollen)):a=r.uniform(-90,90);e_=r.uniform(20,80);q=fp(a,e_,.96);(q[2]>0) and k.oval(q[0],q[1],.024*S,.024*S,'#ffd84a',.007*S)
    order=vis>0
    if fly and order:wings()
    if feet:[leg(sd,i) for i,sd in enumerate((-1,1))]
    near=1 if fx*1>0 else -1
    arm(near,0);arm(near,1)if abs(fx)>.5 else None
    if not order:headf()
    body()
    if pollen:
        r=random.Random(8)
        for i in range(int(70*pollen)):
            a=r.uniform(0,6.28);q=math.sqrt(r.random());b=P(0,0,.46);k.oval(b[0]+.23*S*q*math.cos(a),b[1]+.31*S*q*math.sin(a),.026*S,.026*S,['#ffd84a','#ffe98a','#f2b92e'][i%3],.008*S)
    if fly and not order:wings()
    if order:headf()
    arm(-near,0);arm(-near,1)
    if abs(fx)<=.5:arm(near,1)
def crawler(c,t,S=.3,ang=0,seed=0,pol=.4):
    """weevil seen from above, climbing a flower"""
    k=Cv(c);c.save();c.rotate(ang);c.scale(S,S);p=t*16+seed
    for i,x in enumerate((-.22,.05,.28)):
        for sd in(-1,1):q=.09*math.sin(p+i*2.1+(0 if sd>0 else 3.1));L=[(x,sd*.14),(x+.05+q,sd*.36),(x+.02+q*1.5,sd*.50)];k.line(L,.075);k.line(L,.03,'#4a2a1e')
    b=k.path([(-.62,0),(-.42,.27),(0,.30),(.22,.22),(.22,-.22),(0,-.30),(-.42,-.27)],'#a8502c',.05);k.shade(b,0,.09,46);k.line([(-.6,0),(.2,0)],.03)
    for y in(-.13,.13):k.line([(-.45,y),(.15,y*1.15)],.02,'#7c341d')
    k.line([(.42,0),(.72,.03*math.sin(p*.5)),(.86,.05*math.sin(p*.5))],.12);k.line([(.42,0),(.72,.03*math.sin(p*.5)),(.86,.05*math.sin(p*.5))],.06,'#8a3d22')
    for sd in(-1,1):k.line([(.62,sd*.03),(.72,sd*.20),(.90,sd*.24+.03*math.sin(p*.7+sd))],.035)
    k.oval(.36,0,.20,.21,'#b85c33',.045)
    for sd in(-1,1):k.oval(.42,sd*.13,.085,.085,'#ffffff',.03);k.oval(.45,sd*.13,.04,.045,'#17120f',0)
    r=random.Random(seed)
    for i in range(int(14*pol)):k.oval(r.uniform(-.5,.2),r.uniform(-.2,.2),.035,.035,'#ffd84a',.012)
    c.restore()
# ------------------------------------------------------------------ palm fruit bunch, faces, hearts, pollen, box
def bunch(c,s=1,ripe=1,seed=1,face=None,t=0):
    k=Cv(c);r=random.Random(seed);c.save();c.scale(s,s);k.path([(-.09,.30),(.09,.30),(.06,.56),(-.06,.56)],'#8a7a3a',.03,True,False);k.oval(0,0,.42,.38,'#5a1d16',.04);P=[]
    for j in range(7):
        n=[5,8,10,11,10,8,5][j];v=-.30+j*.10
        for i in range(n):u=(i-(n-1)/2)*.083;P.append((u+r.uniform(-.01,.01),v+r.uniform(-.012,.012)))
    P.sort(key=lambda q:-abs(q[0])*.6-abs(q[1])*.5)
    for i,(u,v) in enumerate(P):k.oval(u,v,.055,.062,['#e8482a','#f2702e','#d8341f','#f59a3a'][i%4] if ripe else ['#6b2a3a','#4a1d2c'][i%2],.014);k.oval(u-.014,v+.022,.014,.014,'#ffd9a0' if ripe else '#a06a7a',0)
    if face:
        for sd in(-1,1):eye(k,sd*.13,.06,.075,0,0,0,(t+seed)%2.5<.1,face=='joy',.018)
        mouth(k,0,-.07,.11,.14,.0 if face!='wow' else .6,.6,.02)
    c.restore()
def trunkface(c,t,mood='love',seed=0):
    k=Cv(c);bk=(t+seed)%2.3<.1
    for sd in(-1,1):eye(k,sd*.17,.12,.105,seed and -1 or 1,0,0,bk,mood=='joy',.024)
    for sd in(-1,1):k.oval(sd*.25,-.05,.055,.032,'#ff9a9a',0)
    mouth(k,0,-.10,.11,.12,0,0,.024,.7)
def heart(c,s,a=0,colr='#ff4f6a'):
    c.save();c.rotate(a);c.scale(s,s);p=skia.Path();p.moveTo(0,-.5);p.cubicTo(-.75,.0,-.5,.62,0,.26);p.cubicTo(.5,.62,.75,.0,0,-.5);p.close();c.drawPath(p,skia.Paint(Color=col(colr),AntiAlias=True));c.drawPath(p,skia.Paint(Color=INK,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.09));Cv(c).oval(-.22,.2,.08,.06,'#ffd0d8',0);c.restore()
def dust(c,q,r=1,n=26,seed=0,colr=('#ffd84a','#ffe98a','#f7c62e'),cloud=True):
    """expanding pollen puff, q 0..1"""
    if q<=0 or q>=1:return
    k=Cv(c);R=random.Random(seed);e=1-(1-q)**2.4
    if cloud:
        for i in range(9):a=i*.7+seed;c.drawCircle(math.cos(a)*r*.55*e,math.sin(a)*r*.42*e,r*.34*(.4+e),skia.Paint(Color=skia.Color(255,224,96,int(120*(1-q))),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,r*.11)))
    for i in range(n):a=R.uniform(0,6.28);d=R.uniform(.3,1)*r*e;s=.030*r**.4*(1-q*.6)*R.uniform(.7,1.4);k.oval(math.cos(a)*d,math.sin(a)*d*.85-.25*q*q*r,s,s,colr[i%3],s*.3)
def crate(c,op,t):
    k=Cv(c);k.path([(-.42,0),(.42,0),(.42,.46),(-.42,.46)],'#b98548',.03,True,False);[k.line([(-.42,y),(.42,y)],.014,'#8a5a2c') for y in(.15,.31)]
    k.path([(-.16,.13),(.16,.13),(.16,.33),(-.16,.33)],'#f4efe2',.016,True,False);c.save();c.translate(-.02,.17);crawler(c,0,.17,0);c.restore()
    c.save();c.translate(-.42,.46);c.rotate(112*op);k.path([(0,0),(.84,0),(.84,.07),(0,.07)],'#c99654',.03,True,False);c.restore()
def rice(c):
    k=Cv(c);p=k.path([(-1.35,0),(-1.05,.33),(-.2,.45),(.75,.38),(1.28,.10),(1.30,-.08),(.8,-.34),(-.2,-.43),(-1.05,-.30)],'#fbf6e6',.05);k.shade(p,0,.13,30);k.line([(-.95,.12),(-.1,.22),(.75,.15)],.03,'#e2d9bd');k.line([(-.6,-.08),(.2,-.03),(.9,-.07)],.024,'#e2d9bd')
def subs(c):
    K_=Cv(c);K_.path([(-.68,-.19),(.68,-.19),(.68,.19),(-.68,.19)],'#e8202a',.032,True,False);ch.text(c,'SUBSCRIBE',0,0,.23,'#ffffff')
def spark(c,s,colr='#fff6b0'):
    c.save();c.scale(s,s);Cv(c).path([(0,.13),(.03,.03),(.13,0),(.03,-.03),(0,-.13),(-.03,-.03),(-.13,0),(-.03,.03)],colr,.012,True,False);c.restore()
# ------------------------------------------------------------------ sheep
_WP=[]
for i in range(8):
    for j in range(7):
        a=j*2*math.pi/7+i*.45;q=-1+2*(i+.5)/8;r=math.sqrt(1-q*q*.86);_WP.append((math.sin(a)*r*.27,q*.44,.60+math.cos(a)*r*.25))
def sheep(c,pr,x,y,z,h,S=1,t=0,ph=0,w=0,expr='calm',talk=0,head=0,graze=0,munch=0,seed=0,jump=0,hat=None,hold=None):
    k=Cv(c);F,Lf=fr(h);O=np.array([x,y,z],float);bob=.018*math.cos(2*ph)*w
    P=lambda l,f,u:pr(O+Lf*l*S+F*f*S+np.array([0,0,(u+bob)*S+jump]))
    def leg(l,f,q):
        s_=math.sin(ph+q)*w;up=max(0,math.cos(ph+q))*.08*w;a=P(l,f,.40);kn=P(l,f+.10*s_,.22+up*.6);b=P(l,f+.17*s_,.03+up-bob);L=[a[:2],kn[:2],b[:2]];k.line(L,.110*S);k.line(L,.062*S,'#4a4046');k.line([b[:2],(b[0]+.001,b[1]-.012*S)],.095*S)
    LG=[(-.15,-.28,0),(.15,-.28,math.pi),(-.15,.28,math.pi),(.15,.28,0)];LG.sort(key=lambda q:-P(q[0],q[1],.2)[2])
    for q in LG:leg(*q)
    def wool():
        Q=[P(*p) for p in _WP];Q.sort(key=lambda q:-q[2]);r=.165*S
        for q in Q:k.oval(q[0],q[1],r+.024*S,r+.024*S,'#17120f',0)
        m=Q[len(Q)//2][2]
        for q in Q:k.oval(q[0],q[1],r,r,'#f7f1e4' if q[2]<m else '#ded3cf',0)
        for i,q in enumerate(Q[len(Q)//2:]):
            if i%3==0:rr=r*.62;c.drawArc(skia.Rect.MakeLTRB(q[0]-rr,q[1]-rr,q[0]+rr,q[1]+rr),20+i*50,150,False,skia.Paint(Color=col('#cdbfb8'),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.016*S,StrokeCap=skia.Paint.kRound_Cap))
    g=sm(graze);hc=(.0,.60+.10*g,.86-.62*g)
    def headf():
        hh=h+math.radians(head);yaw=math.atan2(math.sin(hh-pr.va),-math.cos(hh-pr.va));cx,cy,_=P(*hc);cy+=.02*S*abs(math.sin(t*9+seed))*munch;fx,fz=math.sin(yaw),math.cos(yaw);R=.19*S
        def fp(l,f,u):return cx+R*(l*fz+f*fx),cy+R*u,-l*fx+f*fz
        def ears():
            for sd in(-1,1):
                a=fp(sd*.75,-.1,.35);b=fp(sd*(1.55),-.2,.18+.12*math.sin(t*3+sd+seed)-(.35 if expr=='sad' else 0));k.line([a[:2],b[:2]],.120*S);k.line([a[:2],b[:2]],.072*S,'#e6b9a6')
        ears();a=fp(0,.0,.12);b=fp(0,.62,-.42);bx=.5*abs(fx)
        p=k.path([(cx-R*.95,cy+R*.45),(cx-R*.55,cy+R*1.05),(cx+R*.55,cy+R*1.05),(cx+R*.95,cy+R*.45),(b[0]+R*.80,cy-R*.45),(b[0]+R*.52,cy-R*1.12),(b[0]-R*.52,cy-R*1.12),(b[0]-R*.80,cy-R*.45)],'#f0d2bd',.028*S);k.shade(p,.05*S,0,32)
        if fz>-.2:
            o,rd=LIP(t) if talk else (0,0);bk=(t+seed*1.7)%3<.1
            m=fp(0,.80,-.62)
            if munch:q=math.sin(t*9+seed);mouth(k,m[0]+.02*S*q,m[1],.055*S,.05*S,.25+.3*abs(q),.3,.015*S)
            else:mouth(k,m[0],m[1],.085*S,.13*S,o*talk,rd,.017*S,.4 if expr not in('sad',) else -.9)
            for sd in(-1,1):
                n=fp(sd*.16,.98,-.25)
                if n[2]>0:k.oval(n[0],n[1],.016*S,.020*S,'#7a4a44',0)
                e=fp(sd*.50,.52,.38)
                if e[2]>-.1:
                    eye(k,e[0],e[1],.064*S*(1.25 if expr in('shock','sad') else 1),fx*.7,-.5 if expr=='sad' else 0,.45 if expr=='smug' else 0,bk and expr!='shock',expr=='joy',.015*S,max(.5,min(1,e[2]+.35)))
                    if expr in('sad','shock'):d_=.03*sd*S;b1=(e[0]-.06*S,e[1]+.105*S-(d_ if expr=='sad' else 0)*-1);b2=(e[0]+.06*S,e[1]+.105*S-(d_ if expr=='sad' else 0));k.line([b1,b2],.020*S)
            if expr=='sad':
                q=(t*.7)%1;e=fp(.62,.55,.15);k.oval(e[0],e[1]-.22*S*q,.022*S,.032*S,'#69c3f2',.010*S)
        # wool cap
        for dx,dy in((-.55,.95),(.55,.95),(0,1.12)):q=fp(dx,-.1,dy);k.oval(q[0],q[1],.095*S+.018*S,.095*S+.018*S,'#17120f',0)
        for dx,dy in((-.55,.95),(.55,.95),(0,1.12)):q=fp(dx,-.1,dy);k.oval(q[0],q[1],.095*S,.095*S,'#f7f1e4',0)
        if hat:hat(k,cx,cy+R*1.35,S)
    if P(*hc)[2]<P(0,0,.6)[2]:wool();headf()
    else:headf();wool()
    if hold:hold(k,P,S)
# ------------------------------------------------------------------ mowing machine; origin = rear roller contact, heading h
def mower(c,pr,x,y,z,h,roll=0,t=0,S=1,parts=None,jump=0,rot=0):
    """parts: dict(name->0..1) for the assembly shot"""
    k=Cv(c);F,Lf=fr(h);O=np.array([x,y,z],float);pt=lambda n:1 if parts is None else parts.get(n,0)
    P=lambda l,f,u:pr(O+Lf*l*S+F*f*S+np.array([0,0,u*S+jump]))
    G,G2,W_='#3f7a52','#2f5f3f','#9a6b3a'
    def tubef(f,u,r,hw,colr,helix=0,n=18,ang=0):
        a0=[P(-hw,f+r*math.cos(a),u+r*math.sin(a)) for a in np.linspace(0,2*math.pi,n,endpoint=False)];a1=[P(hw,f+r*math.cos(a),u+r*math.sin(a)) for a in np.linspace(0,2*math.pi,n,endpoint=False)]
        pts=np.array([q[:2] for q in a0+a1]);import cv2
        hu=cv2.convexHull(pts.astype(np.float32))[:,0];p=k.path([tuple(map(float,q)) for q in hu],colr,.028*S,True,False)
        c.save();c.clipPath(p,True)
        if helix:
            for i in range(helix):
                for b_ in(0,):
                    L=[];Z=[]
                    for q in np.linspace(0,1,14):
                        a=ang+i*2*math.pi/helix+q*2.2;w=P(-hw+2*hw*q,f+r*math.cos(a),u+r*math.sin(a));L.append(w[:2]);Z.append(w[2]-P(-hw+2*hw*q,f,u)[2])
                    seg=[]
                    for q,zz in zip(L,Z):
                        if zz<.01*S:seg.append(q)
                        elif len(seg)>1:k.line(seg,.060*S);k.line(seg,.034*S,'#e9f1f4');seg=[]
                        else:seg=[]
                    if len(seg)>1:k.line(seg,.060*S);k.line(seg,.034*S,'#e9f1f4')
        else:
            for i in range(3):a=ang+i*2.1;q0,q1=P(-hw,f+r*math.cos(a),u+r*math.sin(a)),P(hw,f+r*math.cos(a),u+r*math.sin(a));(q0[2]<P(-hw,f,u)[2]) and k.line([q0[:2],q1[:2]],.014*S,'#5a4030')
        c.restore();e=a0 if P(-hw,f,u)[2]<P(hw,f,u)[2] else a1;k.path([q[:2] for q in e],colr if not helix else '#b9c4c8',.024*S,True,False)
    def wheel(sd,f,u,r,n=6):
        L=[P(sd*.30,f+r*math.cos(a),u+r*math.sin(a))[:2] for a in np.linspace(0,2*math.pi,24,endpoint=False)];k.path(L,None,.075*S,True,False);k.path(L,None,.036*S,True,False,col('#c8402f'))
        m=P(sd*.30,f,u)[:2]
        for i in range(n):a=roll/r+i*2*math.pi/n;q=P(sd*.30,f+r*.95*math.cos(a),u+r*.95*math.sin(a))[:2];k.line([m,q],.034*S);k.line([m,q],.014*S,'#c8402f')
        k.oval(m[0],m[1],.035*S,.035*S,'#d9a63a',.014*S)
    def side(sd):
        L=[P(sd*.26,-.05,.12)[:2],P(sd*.26,.0,.36)[:2],P(sd*.26,.42,.30)[:2],P(sd*.26,.46,.10)[:2]];k.path(L,G,.028*S,True,False)
    def handle():
        for sd in(-1,1):L=[P(sd*.22,.05,.30)[:2],P(sd*.20,-.42,.66)[:2],P(sd*.19,-.80,.97)[:2]];k.line(L,.066*S);k.line(L,.036*S,W_)
        L=[P(-.30,-.80,.97)[:2],P(.30,-.80,.97)[:2]];k.line(L,.080*S);k.line(L,.050*S,'#c08a4a')
    def tray():
        A=[P(-.25,.56,.10),P(.25,.56,.10),P(.25,.86,.12),P(-.25,.86,.12)];B=[P(-.25,.56,.30),P(.25,.56,.30),P(.27,.90,.32),P(-.27,.90,.32)];fs=[(0,1),(1,2),(2,3),(3,0)];fs.sort(key=lambda e:-(B[e[0]][2]+B[e[1]][2]))
        k.path([q[:2] for q in B],'#6fae3a',.0,True,False)
        for a,b in fs:k.path([A[a][:2],A[b][:2],B[b][:2],B[a][:2]],'#b98548',.024*S,True,False)
    far=-1 if P(-.3,.2,.2)[2]>P(.3,.2,.2)[2] else 1;front=P(0,.8,.2)[2]<P(0,-.6,.2)[2]
    def vis(n,fn):
        q=pt(n)
        if q<=0:return
        if q<1:
            c.save();o=P(0,.25,.25)[:2];e=q*q*(3-2*q);d={'wheel':(-1.3,.9),'blade':(0,1.9),'side':(1.4,.9),'handle':(-1.1,1.6),'tray':(1.5,.3),'roller':(-1.6,.2)}[n];c.translate(d[0]*(1-e)*S,(d[1]*(1-e)+.35*math.sin(math.pi*e))*S);c.translate(*o);c.rotate(320*(1-e));c.translate(-o[0],-o[1]);fn();c.restore()
        else:fn()
    seq=[('handle',handle)] if front else [('tray',tray)]
    seq+=[('wheel',lambda:wheel(far,.0,.17,.17)),('side',lambda:side(far))]
    mid=[('roller',lambda:tubef(0,.12,.10,.24,'#a9753f',0,18,roll/.10)),('blade',lambda:tubef(.33,.16,.135,.235,'#5f6b70',5,18,-roll/.06+rot))]
    seq+=mid if front else mid[::-1]
    seq+=[('side',lambda:side(-far)),('wheel',lambda:wheel(-far,.0,.17,.17))]+([('tray',tray)] if front else [('handle',handle)])
    for n,fn in seq:vis(n,fn)
MOW_AH=.98
MOW_ARMS={'l':(.20,.24,.93),'r':(.20,.24,.93)}
def clip_(c,t,n=20,r=.7,seed=0,cc=('#7cc63a','#4f9e24','#a5dc5a')):
    k=Cv(c);R=random.Random(seed)
    for i in range(n):
        q=(t*1.7+R.random())%1;a=R.uniform(-1.1,1.1);x=math.sin(a)*r*q;y=.15+R.uniform(.35,.95)*r*1.6*q-1.7*r*q*q;b=t*9+i;L=.055;k.line([(x-L*math.cos(b),y-L*math.sin(b)),(x+L*math.cos(b),y+L*math.sin(b))],.034);k.line([(x-L*math.cos(b),y-L*math.sin(b)),(x+L*math.cos(b),y+L*math.sin(b))],.018,cc[i%3])
def scythe(swing):
    """hold function for the right hand; swing angle in rad, drawn through rig.CUR"""
    def f(k,u,v,S):
        P,W=rig.CUR['P'],rig.CUR['W'];w=lambda l,ff,z:P(W(l,ff,z,False))[:2];s_,c_=math.sin(swing),math.cos(swing)
        zb=.30+.78*max(0,abs(s_)-.18)
        a=w(-.10-.12*s_,.16,1.02);b=w(s_*1.0,c_*1.0,zb);L=[a,w(s_*.35,c_*.42,.80+.25*(zb-.3)),b];k.line(L,.062*S);k.line(L,.034*S,'#a9743a')
        B=lambda r,o,h:w(s_*1.0+r*math.sin(swing-1.15-o),c_*1.0+r*math.cos(swing-1.15-o),zb+h)
        k.path([b,B(.30,0,.07),B(.58,.18,.04),B(.80,.42,-.10),B(.52,.12,-.07),B(.22,0,-.05)],'#dfe8ec',.026*S)
    return f
def scy_arms(a):s,c=math.sin(a),math.cos(a);return {'l':(-(-.05+s*.18)*-1*1 if False else (s*-.10-.02),.30*c+.05,1.02),'r':(-(s*.20),.34*c+.05,.86)}
def tripface():pass

_weevil=weevil
def weevil(c,pr,x,y,z,h,S=.5,**k):
    t=k.get('t',0);k=rig.ease_pose(('weevil',k.get('seed',0),round(S,2)),x,y,k,lambda n:(.36,.12+.05*math.sin(t*5+(1 if n=='l' else -1)),.46+.03*math.sin(t*6+(2 if n=='l' else -2))))
    if k is not None:return _weevil(c,pr,x,y,z,h,S,**k)
