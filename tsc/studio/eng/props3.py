# third batch: pig, bat (animal), mosquito, sparrow, tools held in the hand
from props2 import *
import props2 as _q
from rig import person
def pig(c,pr,x,y,z,h,S=1,t=0,ph=0,w=0,expr='happy',talk=0,head=0,nod=0,seed=0,jump=0,cola='#d98a4e',colb='#b5662f',run=0,wild=0,tusk=0,munch=0,shade_=0,glass=0,wet=0,lie=0,roll=0,bow=0):
    k=Cv(c);F,Lf=fr(h);O=np.array([x,y,z],float);bob=(.03*math.cos(2*ph)*w)*(2.2 if run else 1);ptc=.16*math.sin(ph)*w*run
    def P(l,f,u):
        u2=u+f*math.sin(ptc);return pr(O+Lf*l*S+F*f*S+np.array([0,0,(u2+bob-lie*.26)*S+jump]))
    amp=.17 if not run else .30
    def leg(l,f,q):
        s_=math.sin(ph+q)*w;up=max(0,math.cos(ph+q))*(.08 if not run else .16)*w;a=P(l,f,.42);b=P(l,f+amp*s_,.06+up-bob+(lie*.26));kn=((a[0]+b[0])/2,(a[1]+b[1])/2);L=[a[:2],kn,b[:2]];k.line(L,.185*S);k.line(L,.130*S,colb);e=(b[0],b[1]-.03*S);k.line([b[:2],e],.185*S);k.line([b[:2],e],.13*S,'#5a3a2c')
    pq=(0,math.pi,math.pi,0) if not run else (0,.5,2.7,3.2)
    LG=[(-.19,-.42,pq[2]),(.19,-.42,pq[3]),(-.19,.40,pq[0]),(.19,.40,pq[1])];LG.sort(key=lambda q:-P(q[0],q[1],.2)[2])
    if lie<.6:[leg(*q) for q in LG]
    def body():
        pts=[]
        for f,u,r in((-.46,.62,.33),(-.05,.62,.37),(.36,.66,.34)):q=P(0,f,u);pts+=[(q[0]+r*S*math.cos(a),q[1]+r*S*math.sin(a)) for a in np.linspace(0,6.283,18,endpoint=False)]
        hu=cv2.convexHull(np.array(pts,np.float32))[:,0];hu=hu[::max(1,len(hu)//14)];p=k.path([tuple(map(float,q)) for q in hu],cola,.036*S);c.save();c.clipPath(p,True)
        if wet:
            for i in range(9):q=P(.36*(1 if i%2 else -1),-.6+.15*i,.45+.10*((i*3)%5));k.line([(q[0],q[1]+.05*S),(q[0]-.015*S,q[1]-.05*S)],.022*S,'#d6f0ff')
        if wild:
            for f in np.linspace(-.6,.5,9):q=P(0,f,.80);k.oval(q[0],q[1],.10*S,.05*S,'#7d4a26',0)
        c.restore();k.shade(p,.02*S,.09*S,42)
        if wild:
            for f in np.linspace(-.55,.55,12):q=P(0,f,.955);e=P(0,f-.10,1.09+.02*math.sin(t*6+f*9));k.line([q[:2],e[:2]],.050*S);k.line([q[:2],e[:2]],.026*S,'#5a3218')
    def tail():
        a=P(0,-.80,.78);L=[(a[0]+.05*S*math.cos(q*5+t*4)*(.4+q*.15),a[1]+.035*S*math.sin(q*5+t*4)+.03*S*q) for q in np.linspace(0,2.6,14)];k.line(L,.062*S);k.line(L,.030*S,cola)
    hc=(0,.70,.86)
    def headf():
        hh=h+math.radians(head);yaw=math.atan2(math.sin(hh-pr.va),-math.cos(hh-pr.va));cx,cy,_=P(*hc);cy+=.02*S*abs(math.sin(t*9+seed))*munch;fx,fz=math.sin(yaw),math.cos(yaw);R=.30*S;nd=math.radians(nod)
        def fp(l,f,u):f,u=f*math.cos(nd)-u*math.sin(nd),f*math.sin(nd)+u*math.cos(nd);return (cx+R*(l*fz+f*fx),cy+R*u,-l*fx+f*fz)
        def ear(sd):
            fl=.16*math.sin(t*(14 if run else 3)+sd+seed)*(1 if run else .4);dr=.5 if expr=='sad' else 0;q=[fp(sd*.30,.05,.80),fp(sd*.86,-.05,.55),fp(sd*(1.02+fl),.28,1.22-dr+fl)];p=k.path([v[:2] for v in q],colb,.034*S);m=[(v[0]*.7+(q[0][0]+q[1][0]+q[2][0])/3*.3,v[1]*.7+(q[0][1]+q[1][1]+q[2][1])/3*.3) for v in q];fz>-.2 and k.path(m,'#eeb08a',0)
        [ear(sd) for sd in(-1,1)] if fz<0 else None
        p=k.path([(cx+R*a*1.02,cy+R*b) for a,b in((-.95,.1),(-.72,.72),(0,.96),(.72,.72),(.95,.1),(.70,-.62),(0,-.86),(-.70,-.62))],cola,.034*S);k.shade(p,.05*S,0,32)
        [ear(sd) for sd in(-1,1)] if fz>=0 else None
        o,rd=LIP(t) if talk else (0,0);bk=(t+seed*1.7)%3.1<.1
        if fz>-.25:
            sn=fp(0,1.22,-.16);ro=fp(0,.7,-.14);k.line([ro[:2],sn[:2]],.36*S);k.line([ro[:2],sn[:2]],.295*S,cola)
            jm=fp(0,.86,-.62)
            if munch:mouth(k,jm[0],jm[1],R*.30,R*.5,.2+.45*abs(math.sin(t*9)),.3,.02*S,.6)
            elif talk or expr!='shock':mouth(k,jm[0],jm[1]-.01*S,R*.42,R*.62,o*talk,rd,.020*S,.8 if expr in('happy','joy','smug') else -.5 if expr in('sad','angry') else .1)
            else:k.oval(jm[0],jm[1]-R*.08,R*.17,R*.24,'#5a1f22',.020*S)
            if tusk:
                for sd in(-1,1):q=[fp(sd*.42,.95,-.50),fp(sd*.60,1.02,-.40),fp(sd*.66,1.0,-.40+.52*tusk)];k.path([v[:2] for v in q],'#fff6dc',.022*S)
            k.oval(sn[0],sn[1],R*.50*max(.45,abs(fz)*.6+.4),R*.40,'#eea57a',.034*S)
            for sd in(-1,1):n=fp(sd*.19,1.27,-.16);k.oval(n[0],n[1],R*.075,R*.13,'#6b3322',0)
            for sd in(-1,1):e=fp(sd*.72,.6,-.18);e[2]>.1 and k.oval(e[0],e[1],R*.13,R*.09,'#ff9a86',0)
        for sd in(-1,1):
            e=fp(sd*.43,.78,.30)
            if e[2]>-.05:
                fs=max(.5,min(1,e[2]+.3));rr=.070*S*(1.32 if expr=='shock' else 1.08)
                if glass==2:continue
                eye(k,e[0],e[1],rr,fx*.6,.1 if expr=='shock' else 0,.45 if expr=='smug' else 0,bk and expr!='shock',expr=='joy',.018*S,fs)
                if expr in('sad','angry','shock'):d_=(.035 if expr!='angry' else -.045)*sd*S*fz;k.line([(e[0]-.07*S,e[1]+.12*S+(d_ if expr!='shock' else 0)),(e[0]+.07*S,e[1]+.12*S-(d_ if expr!='shock' else 0))],.028*S)
                if glass==1:k.oval(e[0],e[1],.105*S*fs,.105*S,None,.020*S)
        if bow and fz>-.6:
            a=fp(.42,.15,.98);[k.path([(a[0],a[1]),(a[0]+sd*.13*S,a[1]+.08*S),(a[0]+sd*.13*S,a[1]-.08*S)],'#ff5f8f',.024*S,True,False) for sd in(-1,1)];k.oval(a[0],a[1],.035*S,.035*S,'#ff8fb0',.020*S)
        if glass==1:a,b=fp(-.14,.9,.30),fp(.14,.9,.30);k.line([a[:2],b[:2]],.018*S)
        if glass==2 and fz>-.1:a=fp(0,.85,.28);shades(k,a[0],a[1],.105*S)
    if P(*hc)[2]<P(0,0,.7)[2]:tail();body();headf()
    else:headf();body();tail()
# ---------------- bat, drawn in place, facing the viewer. up=1 flying, hang=1 upside-down at rest, sit=1 standing upright
def bat(c,S=.5,t=0,seed=0,mode='fly',expr='happy',talk=0,look=0,item=None,al=1.,flap=11,col_='#6b4f7a',ears=1):
    k=Cv(c);c.save();c.scale(S,S);A=col_;B=_q.shd(A,.72);LT=_q.shd(A,1.45);f=t*flap+seed*1.9;fl=math.sin(f)
    if mode=='hang':c.rotate(180)
    def wing(sd):
        if mode=='fly':
            u=.55*fl;P=[(.16,.12),(.55,.42+u*.6),(1.15,.35+u),(1.05,.02+u*.9),(.86,-.12+u*.6),(.70,.0+u*.5),(.55,-.20+u*.35),(.40,-.05+u*.2),(.20,-.22)]
        elif mode=='wrap':P=[(.05,.10),(.34,.14),(.40,-.10),(.34,-.42),(.06,-.55),(-.02,-.20)]
        elif mode=='ears':P=[(.18,.0),(.50,.10),(.62,.42),(.38,.66),(.26,.62),(.40,.36),(.30,.02),(.20,-.20)]
        elif mode=='shrug':q=.06*math.sin(t*5);P=[(.16,.05),(.50,-.02),(.88,.30+q),(.80,.05+q),(.62,-.06),(.46,-.26),(.20,-.24)]
        else:P=[(.16,.08),(.42,.12),(.52,-.18),(.44,-.46),(.32,-.34),(.18,-.30)]
        p=k.path([(sd*a,b) for a,b in P],B,.040,mode!='fly' and mode!='shrug')
        if mode=='fly':[k.line([(sd*.55,.42+u*.6),(sd*a,b)],.022,INK) for a,b in((1.05,.02+u*.9),(.70,.0+u*.5))]
    if mode!='wrap' and mode!='ears':[wing(sd) for sd in(-1,1)]
    for sd in(-1,1):k.line([(sd*.08,-.36),(sd*.09,-.50)],.05);k.oval(sd*.09,-.51,.05,.03,'#3a2a3a',.018)
    p=k.path([(-.19,.05),(-.23,-.16),(-.13,-.38),(.13,-.38),(.23,-.16),(.19,.05)],A,.036);k.shade(p,.05,0,40);k.oval(0,-.16,.12,.16,LT,0)
    if mode in('wrap',):[wing(sd) for sd in(-1,1)]
    hx=.05*look
    if ears:
        for sd in(-1,1):tw=.04*math.sin(t*4+sd+seed);k.path([(hx+sd*.06,.36),(hx+sd*(.30+tw),.74),(hx+sd*.29,.28)],A,.034,True,False);k.path([(hx+sd*.12,.38),(hx+sd*(.27+tw),.62),(hx+sd*.24,.32)],'#e8a0ae',0)
    p=k.oval(hx,.20,.285,.255,A,.036)
    k.oval(hx+look*.05,.10,.17,.12,LT,0)
    o,rd=LIP(t) if talk else (0,0);bk=(t*1.0+seed*.77)%2.7<.1;hp=expr=='joy'
    for sd in(-1,1):
        x_=hx+sd*.115+look*.05
        eye(k,x_,.25,.080*(1.25 if expr=='shock' else 1),look*.8,0,.5 if expr in('smug','sleep') else 0,(bk and expr!='shock') or expr=='sleep',hp,.022)
        if expr in('angry','sad'):d=.045*sd*(1 if expr=='angry' else -1);k.line([(x_-.075,.365-d),(x_+.075,.365+d)],.034)
    k.oval(hx+look*.07,.155,.035,.026,'#2a1a26',0)
    mx,my=hx+look*.06,.085
    if expr=='shock' and not talk:k.oval(mx,my-.02,.04,.055,'#5a1f22',.018)
    else:
        mouth(k,mx,my,.085,.15,o*talk,rd,.018,.8 if expr not in('angry','sad') else -.4)
        for sd in(-1,1):k.path([(mx+sd*.035-.015,my-.012),(mx+sd*.035+.015,my-.012),(mx+sd*.035,my-.055)],'#ffffff',.008,True,False)
    if mode=='ears':[wing(sd) for sd in(-1,1)]
    if item:item(k)
    c.restore()
def suitcase(k,x=0,y=-.62,cc='#b5533a'):k.path([(x-.16,y+.10),(x+.16,y+.10),(x+.16,y-.12),(x-.16,y-.12)],cc,.03,True,False);k.line([(x-.05,y+.10),(x-.05,y+.16),(x+.05,y+.16),(x+.05,y+.10)],.03);[k.line([(x+q,y+.10),(x+q,y-.12)],.02,'#f0c95a') for q in(-.09,.09)]
def farbat(c,s,t,seed):# tiny silhouette for big swarms
    f=math.sin(t*17+seed*2.3);k=Cv(c);k.path([(0,.03),(s*.5,(.25+.35*f)*s),(s,(.05+.6*f)*s),(s*.5,(-.12+.2*f)*s),(0,-.22*s),(-s*.5,(-.12+.2*f)*s),(-s,(.05+.6*f)*s),(-s*.5,(.25+.35*f)*s)],'#2b2036',0)
def mosq(c,s=.12,t=0,seed=0,expr='smug',ang=0):
    k=Cv(c);c.save();c.rotate(ang);c.scale(s,s);f=math.sin(t*60+seed)
    for sd in(-1,1):c.save();c.rotate(sd*(26+22*f));k.oval(sd*.55,.42,.55,.17,'#e6f3ff',.05);c.restore()
    for q in(-.3,0,.3):k.line([(q,-.2),(q-.18,-.62),(q-.05,-.95)],.06)
    p=k.oval(-.35,-.05,.60,.24,'#8a8f9c',.07);[k.line([(-.75+.25*i,-.22),(-.75+.25*i,.12)],.06) for i in range(4)];k.oval(.30,.10,.30,.28,'#6d7280',.07);k.line([(.52,.02),(1.15,-.32)],.10);k.line([(.52,.02),(1.15,-.32)],.04,'#d8343a')
    eye(k,.36,.20,.13,.5,-.3,.4,0,0,.04);c.restore()
def sparrow(c,S=.3,t=0,seed=0,face=1,cool=0,talk=0):
    k=Cv(c);c.save();c.scale(S*face,S);h=.05*abs(math.sin(t*6+seed));c.translate(0,h)
    for q in(-.08,.10):k.line([(q,-.42),(q,-.62)],.05)
    k.path([(-.40,-.05),(-.95,.12),(-.90,-.10),(-.35,-.28)],'#6b4526',.05,True,False);p=k.path([(-.50,-.05),(-.30,.30),(.10,.38),(.42,.10),(.30,-.36),(-.20,-.44)],'#a8713f',.055);k.shade(p,.06,0,40);k.oval(.12,-.16,.24,.22,'#f0dcb8',0);k.path([(-.45,.02),(-.10,.16),(.02,-.10),(-.40,-.22)],'#7d5230',.04)
    k.oval(.30,.42,.30,.28,'#a8713f',.055);k.oval(.38,.33,.17,.13,'#f5ead2',0);b=.12*abs(math.sin(t*11+seed));k.path([(.55,.46+b*.3),(.86,.38+b),(.55,.34)],'#f0b23a',.04,True,False);k.path([(.55,.36),(.80,.32-b),(.55,.26)],'#d9952a',.035,True,False) if b>.03 else None
    if cool:shades(k,.36,.47,.11)
    else:eye(k,.36,.48,.085,.3,0,0,(t+seed)%2.4<.1,0,.03)
    c.restore()
def ham(c,s=.2,sw=0):
    k=Cv(c);c.save();c.rotate(sw);k.line([(0,s*1.7),(0,s*.6)],.022,'#d9c9a0');c.scale(s,s);k.path([(-.62,.55),(.5,.62),(.72,.0),(.40,-.72),(-.30,-.78),(-.72,-.1)],'#f3c9b8',.10);k.path([(-.48,.42),(.40,.48),(.56,.0),(.30,-.56),(-.24,-.60),(-.56,-.08)],'#e8737a',0);k.oval(.10,.05,.13,.13,'#fff3e0',.06);[k.line([(-.35,.2),(-.2,-.3)],.05,'#f3a9a8'),k.line([(.3,-.1),(.15,-.42)],.05,'#f3a9a8')];c.restore()
def mic(k,u,v,S,a=25,L=.55):k.c.save();k.c.translate(u,v);k.c.rotate(a);k.line([(0,-.06),(0,L)],.062);k.line([(0,-.06),(0,L)],.030,'#3a3f4a');k.oval(0,L+.07,.10,.13,'#4f5a6e',.030);k.path([(-.09,L-.04),(.09,L-.04),(.09,L-.17),(-.09,L-.17)],'#d8343a',.026,True,False);k.c.restore()
def tvcam(k,u,v,S,d=1):
    k.path([(u-.20,v+.20),(u+.20,v+.20),(u+.20,v-.08),(u-.20,v-.08)],'#3a3f4a',.034,True,False);k.oval(u,v+.06,.105,.105,'#22262e',.026);k.oval(u,v+.06,.065,.065,'#7fc3e8',.014);k.oval(u-.02,v+.09,.02,.02,'#ffffff',0);k.oval(u+.15,v+.16,.024,.024,'#ff3a3a',0);k.path([(u-.15,v+.20),(u+.02,v+.20),(u+.02,v+.27),(u-.15,v+.27)],'#5a6070',.026,True,False)
def photo(k,u,v,S):k.path([(u-.13,v+.13),(u+.13,v+.13),(u+.13,v-.05),(u-.13,v-.05)],'#2f343e',.030,True,False);k.oval(u,v+.04,.07,.07,'#8fc3d6',.024)
def paper(k,u,v,S,pic=None,w=.30,h=.40):
    k.path([(u-w,v+h),(u+w,v+h),(u+w,v-h),(u-w,v-h)],'#f6f1e2',.032,True,False);k.line([(u-w*.8,v+h*.78),(u+w*.8,v+h*.78)],.06,'#2b2b33')
    for i in range(5):k.line([(u-w*.8,v-h*(.30+.13*i)),(u-.03,v-h*(.30+.13*i))],.016,'#8a8a92');k.line([(u+.03,v-h*(.30+.13*i)),(u+w*.8,v-h*(.30+.13*i))],.016,'#8a8a92')
    k.path([(u-w*.8,v+h*.6),(u+w*.8,v+h*.6),(u+w*.8,v-h*.12),(u-w*.8,v-h*.12)],'#cfe3c4',.016,True,False)
    if pic:pic(k,u,v+h*.22)
def pigface(k,x,y,r,cc='#d98a4e'):
    for sd in(-1,1):k.path([(x+sd*r*.3,y+r*.75),(x+sd*r*1.1,y+r*1.25),(x+sd*r*.9,y+r*.35)],'#b5662f',r*.14,True,False)
    k.oval(x,y,r,r*.92,cc,r*.14);k.oval(x,y-r*.22,r*.45,r*.33,'#eea57a',r*.10);[k.oval(x+sd*r*.16,y-r*.22,r*.07,r*.11,'#6b3322',0) or k.oval(x+sd*r*.42,y+r*.28,r*.13,r*.15,'#17120f',0) for sd in(-1,1)]
def dart(c,s=1,ang=0):k=Cv(c);c.save();c.rotate(ang);c.scale(s,s);k.line([(-.02,0),(.24,0)],.03,'#9aa3ad');k.path([(-.22,.035),(0,.035),(0,-.035),(-.22,-.035)],'#cfe9f7',.022,True,False);[k.path([(-.22,0),(-.38,q),(-.32,q*.3)],'#ff4f6a',.018,True,False) for q in(-.09,0.0,.09)];c.restore()
def sweat(c,t,seed=0,s=1):
    k=Cv(c)
    for i in range(3):q=(t*1.3+i/3+seed)%1;k.path([(s*(.10+.12*i),s*(.02-.3*q)),(s*(.14+.12*i),s*(-.06-.3*q)),(s*(.10+.12*i),s*(-.10-.3*q)),(s*(.06+.12*i),s*(-.06-.3*q))],'#8fd6ff',.016*s)
def splash(c,q,r=1,n=16,seed=0):
    k=Cv(c);R_=random.Random(seed)
    for i in range(n):
        a=R_.uniform(.35,2.8);sp=R_.uniform(.7,1.7)*r;x=math.cos(a)*sp*q*1.1;y=math.sin(a)*sp*q*1.9-2.2*r*q*q
        if y>-.1:k.oval(x,y,.06*r*(1.2-q),.075*r*(1.2-q),'#e2f6ff',.014)
    for e in(.0,.25):q2=q-e;q2>0 and k.oval(0,0,r*(.3+1.4*q2),r*(.07+.28*q2),None,.035*(1-min(1,q2)),col('#ffffff'))
def ripple(c,t,r=1,seed=0,n=2):
    k=Cv(c)
    for i in range(n):q=(t*.7+i/n+seed*.37)%1;k.oval(0,0,r*(.25+.9*q),r*(.05+.18*q),None,.030*(1-q)+.004,skia.Color(235,250,255,int(200*(1-q))))
def gramo(c,s=1,t=0,on=1):
    k=Cv(c);c.save();c.scale(s,s);b=.03*math.sin(t*22)*on;k.path([(-.42,.34),(.42,.34),(.46,0),(-.46,0)],'#8a4f2c',.045,True,False);k.path([(-.34,.27),(.34,.27),(.36,.08),(-.36,.08)],'#a8683c',.02,True,False);k.oval(0,.37,.36,.075,'#22262e',.035);a=t*6*on;k.oval(.18*math.cos(a),.37+.035*math.sin(a),.05,.02,'#d8343a',0)
    k.line([(.34,.36),(.42,.62),(.20,.78)],.09);k.line([(.34,.36),(.42,.62),(.20,.78)],.045,'#d9a63a');m=1+b*2
    k.path([(.26,.70),(.18,.86),(-.30-.1*m,1.42*m),(-.62*m,1.02),(-.52*m,.62)],'#e0ad35',.045);k.oval(-.50*m,1.02,.30*m,.44*m,'#f2cf6a',.045);k.oval(-.50*m,1.02,.16*m,.26*m,'#7a4a1e',0);c.restore()
def axe(k,u,v,S,a=0):c=k.c;c.save();c.translate(u,v);c.rotate(a);k.line([(0,-.18),(0,.72)],.075);k.line([(0,-.18),(0,.72)],.04,'#b98548');k.path([(.02,.74),(.30,.84),(.34,.50),(.02,.56)],'#b8c0c8',.034,True,False);c.restore()
def plank(c,L=.6,a=0):k=Cv(c);c.save();c.rotate(a);k.path([(-L/2,.06),(L/2,.06),(L/2,-.06),(-L/2,-.06)],'#9a6a42',.03,True,False);k.line([(-L*.4,0),(L*.35,.01)],.012,'#6b4526');c.restore()
def hangp(c,pr,look,x,y,z,h,t,s=1,**k):
    """a person hanging head-down from height z"""
    class Q:
        va=pr.va;pitch=pr.pitch
        def __call__(q,p):p=np.asarray(p,float);u,v,d=pr((p[0],p[1],z-(p[2]-0)));return u,v,d
    class M:# mirror vertical so that the usual upright drawing appears upside down
        va=pr.va;pitch=-pr.pitch
        def __call__(q,p):u,v,d=pr(p);return -u,v,d
    if c is None:return person(None,pr,look,x,y,h,t=t,scale=s,**k)
    a=pr(np.array([x,y,z]));c.save();c.translate(a[0],a[1]);c.rotate(180);c.translate(-pr(np.array([x,y,0]))[0],-pr(np.array([x,y,0]))[1]);person(c,pr,look,x,y,h,t=t,scale=s,**k);c.restore()
rig.LK.update({
'camp':{'top':'#4a5a78','top2':'#36435c','leg':'#4a4f63','hair':'#b8b4ac','shoe':'#201713','hat':'bowler','must':1.05,'vest':'#d9b06a','glass':1},
'cop':{'top':'#2f4a7a','top2':'#22365c','leg':'#22365c','hair':'#3a2419','shoe':'#17120f','hat':'safari','must':.8,'vest':'#2f4a7a'},
'tour3':{'top':'#4aa86a','top2':'#3a8a55','leg':'#d9c7a8','hair':'#2a1d17','shoe':'#f1f1ea','hat':None,'must':0,'glass':1},
'butch':{'top':'#f4f1ea','top2':'#c9c5ba','leg':'#4a4f63','hair':'#3a2419','shoe':'#201713','hat':None,'must':1.0,'apron':'#c8433a','fat':1.35},
'owner':{'top':'#5d7a4a','top2':'#486039','leg':'#5a5348','hair':'#8a8a92','shoe':'#2b1d18','hat':'cap','must':.9,'vest':'#e8a23a','fat':1.15},
'rep1':{'top':'#3f5f9f','top2':'#2f487a','leg':'#4a4f63','hair':'#5a351f','shoe':'#201713','hat':None,'must':0,'vest':'#e8dcc0'},
'rep2':{'top':'#c8433a','top2':'#9f332c','skirt':'#4a4f63','hair':'#2a1d17','shoe':'#201713','hat':None,'female':1},
'rep3':{'top':'#e0a83a','top2':'#b5822a','leg':'#3f4a5a','hair':'#17120f','shoe':'#201713','hat':'cap','must':0,'glass':1},
'edit':{'top':'#3a3f4a','top2':'#7a2430','leg':'#3a3f4a','hair':'#4a2f1e','shoe':'#17120f','hat':'bowler','must':.6,'vest':'#c8433a','fat':1.2},
'vet':{'top':'#f1f1ea','top2':'#d2d2c8','skirt':'#4f8f7a','hair':'#c4752e','shoe':'#2b1d18','hat':None,'female':1,'glass':1},
'kid':{'top':'#ff9f3a','top2':'#d97f22','leg':'#3f6fa5','hair':'#5a351f','shoe':'#f1f1ea','hat':'cap','must':0},
'girl':{'top':'#ff7f9a','top2':'#d9607a','skirt':'#ff7f9a','hair':'#c4752e','shoe':'#f1f1ea','hat':None,'female':1}})
