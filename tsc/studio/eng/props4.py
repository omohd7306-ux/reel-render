# fourth batch: cat, dog, horse, tractor, rifle, posters
from props3 import *
import props2 as _q
CATC={'tabby':('#e8a055','#b8702c'),'grey':('#8f97a6','#646c7c'),'black':('#4a4652','#2f2c38'),'white':('#f7f3ea','#d9cfbe'),'calico':('#f6ead4','#d9853a'),'brown':('#a8754a','#7a4f2e')}
def pet(c,pr,x,y,z,h,S=.5,t=0,kind='cat',look='tabby',ph=0,w=0,run=0,sit=0,lie=0,expr='happy',talk=0,head=0,nod=0,seed=0,jump=0,hat=None,bag=0,munch=0,ear=0,paw=0,hold=None,sad=0,low=0):
    """cat or dog, scale S: about 1.05*S tall at the head standing. sit: upright on the haunches"""
    k=Cv(c);F,Lf=fr(h);O=np.array([x,y,z],float);bob=.03*math.cos(2*ph)*w*(2.4 if run else 1);ptc=(.20*math.sin(ph)*w*run);dog=kind=='dog';A,B=CATC.get(look,CATC['tabby'])
    if look=='dog1':A,B='#d9a566','#a8703a'
    if look=='dog2':A,B='#f1ece0','#8a5a38'
    if look=='turn':A,B='#c89058','#8a5a34'
    LG_=(.62 if low else 1.)
    def P(l,f,u):u2=u*(LG_ if u<.45 else 1)-(.45*(1-LG_) if u>=.45 else 0)+f*math.sin(ptc);return pr(O+Lf*l*S+F*f*S+np.array([0,0,(u2+bob)*S+jump]))
    amp=.20 if not run else .40
    st=sit
    def leg(l,f,q,front):
        s_=math.sin(ph+q)*w;up=max(0,math.cos(ph+q))*(.10 if not run else .20)*w
        if st:a,b=P(l,f*.55+.05,.55 if front else .30),P(l*(1 if front else 1.5),f*.55+(.10 if front else .28),.05)
        else:a,b=P(l,f,.46),P(l,f+amp*s_,.05+up-bob)
        if front and paw and l*paw>0:b=P(l*1.2,.78,.74+.10*math.sin(t*9));
        L=[a[:2],((a[0]+b[0])/2,(a[1]+b[1])/2),b[:2]];k.line(L,.165*S);k.line(L,.110*S,A);k.oval(b[0],b[1],.085*S,.065*S,'#ffffff' if look in('tabby','grey','black','dog2') else A,.028*S)
    pq=(0,math.pi,math.pi,0) if not run else (0,.6,2.9,3.4);LG=[(-.15,-.36,pq[2],0),(.15,-.36,pq[3],0),(-.14,.34,pq[0],1),(.14,.34,pq[1],1)];LG.sort(key=lambda q:-P(q[0],q[1],.2)[2])
    def body():
        pts=[]
        CC=((-.34,.56,.24),(0,.55,.25),(.32,.60,.24)) if not st and not lie else ((-.16,.30,.30),(.0,.52,.24),(.10,.70,.20)) if st else ((-.36,.24,.24),(0,.24,.25),(.34,.26,.23))
        for f,u,r in CC:q=P(0,f,u);pts+=[(q[0]+r*S*math.cos(a),q[1]+r*S*math.sin(a)) for a in np.linspace(0,6.283,18,endpoint=False)]
        hu=cv2.convexHull(np.array(pts,np.float32))[:,0];hu=hu[::max(1,len(hu)//14)];p=k.path([tuple(map(float,q)) for q in hu],A,.036*S);c.save();c.clipPath(p,True)
        if not dog and look in('tabby','grey','brown'):
            for f in(-.42,-.22,-.02,.18):a,b=P(-.3,f,.85),P(.3,f+.02,.85);m=P(0,f+.04,.62);k.line([(a[0],a[1]),(m[0]+.05*S,m[1]),(b[0],b[1])],.05*S,B)
        if look in('calico','dog2'):
            for l,f,u,r in((.24,-.25,.66,.17),(-.24,.05,.60,.18),(.2,.3,.5,.12)):q=P(l,f,u);k.oval(q[0],q[1],r*S,r*S,B,0)
        c.restore();k.shade(p,.02*S,.07*S,40)
        if st:q=P(0,.34,.50);n=math.cos(h-pr.va)<-.3;n and k.oval(q[0],q[1],.13*S,.20*S,'#ffffff' if look!='white' else '#fffaf0',0)
    def tail():
        a=P(0,-.50 if not st else -.36,.62 if not st and not lie else .16)
        if dog:w_=.22*math.sin(t*14+seed);L=[a[:2],(a[0]+w_*.5*S,a[1]+.16*S),(a[0]+w_*S,a[1]+.30*S)]
        else:
            sw=.10*math.sin(t*2.6+seed);b_=P(0,-.80,.62 if not st else .14);dx=(b_[0]-a[0]);L=[a[:2],(a[0]+dx*.8+sw*.3*S,a[1]+(.10 if not st else .0)*S),(a[0]+dx*1.0+sw*S,a[1]+(.42 if not lie else .10)*S),(a[0]+dx*.7+sw*2.0*S,a[1]+(.62 if not lie else .16)*S)]
        k.line(L,.125*S);k.line(L,.075*S,B if not dog else A)
    hc=(0,.52,.86) if not st and not lie else (0,.20,1.06) if st else (0,.52,.40)
    def headf():
        hh=h+math.radians(head);yaw=math.atan2(math.sin(hh-pr.va),-math.cos(hh-pr.va));cx,cy,_=P(*hc);cy+=.02*S*abs(math.sin(t*9+seed))*munch;fx,fz=math.sin(yaw),math.cos(yaw);R=.29*S;nd=math.radians(nod)
        def fp(l,f,u):f,u=f*math.cos(nd)-u*math.sin(nd),f*math.sin(nd)+u*math.cos(nd);return (cx+R*(l*fz+f*fx),cy+R*u,-l*fx+f*fz)
        def ears():
            for sd in(-1,1):
                tw=.05*math.sin(t*3+sd+seed);fl=(-.35 if expr in('angry',) else 0)
                if not dog:
                    q=[fp(sd*.18,.05,.86),fp(sd*.92,-.05,.40),fp(sd*(.86+tw-fl*.6),.05,1.42+fl)];k.path([v[:2] for v in q],A if look!='calico' else B,.034*S,True,False);m=[(v[0]*.62+(q[0][0]+q[1][0]+q[2][0])/3*.38,v[1]*.62+(q[0][1]+q[1][1]+q[2][1])/3*.38) for v in q];fz>-.2 and k.path(m,'#f2a9b0',0,True,False)
                else:
                    a,b=fp(sd*.70,-.05,.62),fp(sd*(1.12+tw*2+ear*.3),-.05,-.10+ear*.9);k.line([a[:2],((a[0]+b[0])/2+sd*.03*S,(a[1]+b[1])/2+.05*S),b[:2]],.185*S);k.line([a[:2],((a[0]+b[0])/2+sd*.03*S,(a[1]+b[1])/2+.05*S),b[:2]],.125*S,B)
        if not dog or fz<0:ears()
        p=k.path([(cx+R*a,cy+R*b) for a,b in((-1.04,.0),(-.80,.66),(0,.90),(.80,.66),(1.04,.0),(.74,-.62),(0,-.82),(-.74,-.62))],A,.034*S);c.save();c.clipPath(p,True)
        if not dog and look in('tabby','grey','brown') and fz>-.2:
            for q_ in(-.26,0,.26):a,b=fp(q_,.6,.95),fp(q_*.8,.78,.55);k.line([a[:2],b[:2]],.040*S,B)
        if look in('calico','dog2'):q=fp(.62,.4,.45);k.oval(q[0],q[1],.55*R,.62*R,B,0)
        if fz>-.1:q=fp(0,.95,-.42);k.oval(q[0],q[1],.58*R,.42*R,'#ffffff' if look!='white' else '#fffaf2',0)
        c.restore();k.shade(p,.05*S,0,30)
        if dog and fz>=0:ears()
        o,rd=LIP(t) if talk else (0,0);bk=(t+seed*1.7)%3.1<.1
        if fz>-.25:
            if dog:sn=fp(0,1.10,-.30);k.oval(sn[0],sn[1],.40*R+.16*R*abs(fx),.33*R,'#ffffff' if look=='dog2' else '#f0d2a0',.028*S);n=fp(0,1.42,-.12);k.oval(n[0],n[1],.15*R,.12*R,'#2a1a1a',0);jm=fp(0,1.15,-.55)
            else:n=fp(0,1.04,-.16);k.path([(n[0]-.10*R,n[1]+.07*R),(n[0]+.10*R,n[1]+.07*R),(n[0],n[1]-.07*R)],'#e8788a',.014*S);jm=fp(0,.98,-.38)
            if munch:mouth(k,jm[0],jm[1],R*.24,R*.45,.2+.45*abs(math.sin(t*9)),.3,.02*S,.6)
            elif expr=='shock' and not talk:k.oval(jm[0],jm[1]-R*.08,R*.15,R*.22,'#5a1f22',.020*S)
            else:mouth(k,jm[0],jm[1],R*.32,R*.55,o*talk,rd,.018*S,.9 if expr in('happy','joy') else .5 if expr=='smug' else -.7 if expr in('sad','angry') else .1)
            if dog and expr in('happy','joy') and not talk:q=(jm[0]+.06*R,jm[1]-.12*R);k.path([(q[0]-.10*R,q[1]),(q[0]+.10*R,q[1]),(q[0]+.09*R,q[1]-.30*R-.05*R*math.sin(t*12)),(q[0]-.07*R,q[1]-.30*R-.05*R*math.sin(t*12))],'#ff8a9a',.016*S)
            if not dog:
                for sd in(-1,1):
                    for q_ in(-.10,.06):a,b=fp(sd*.42,.80,-.28+q_),fp(sd*1.28,.60,-.24+q_*2.4+.05*math.sin(t*3));k.line([a[:2],b[:2]],.014*S)
        for sd in(-1,1):
            e=fp(sd*.42,.82,.18)
            if e[2]>-.05:
                fs=max(.5,min(1,e[2]+.3));rr=.082*S*(1.28 if expr=='shock' else 1.05);xc=dict(happy=expr=='joy')
                if not dog and expr!='joy' and not(bk and expr!='shock') and expr!='sleep':
                    k.oval(e[0],e[1],rr*fs,rr*1.1,'#c8e66a' if look!='white' else '#8fd0f0',.018*S);k.oval(e[0]+fx*rr*.3,e[1],rr*(.22 if expr!='shock' else .55)*fs,rr*.80,'#17120f',0);k.oval(e[0]+rr*.2,e[1]+rr*.35,rr*.16,rr*.16,'#ffffff',0)
                    if expr=='smug' or expr=='angry':d_=(0 if expr=='smug' else .05*S*sd*fz);k.path([(e[0]-rr*1.2,e[1]+rr*1.3),(e[0]+rr*1.2,e[1]+rr*1.3),(e[0]+rr*1.2,e[1]+rr*.2+(d_ if sd>0 else d_)),(e[0]-rr*1.2,e[1]+rr*.2-(d_ if sd>0 else d_))],A,0,True,False);k.line([(e[0]-rr*1.1,e[1]+rr*.2-d_),(e[0]+rr*1.1,e[1]+rr*.2+d_)],.022*S)
                else:eye(k,e[0],e[1],rr,fx*.6,0,.45 if expr=='smug' else 0,(bk and expr!='shock') or expr=='sleep',expr=='joy',.018*S,fs)
                if expr in('sad','shock'):d_=.035*sd*S*fz*(1 if expr=='sad' else 0);k.line([(e[0]-.07*S,e[1]+.14*S+d_),(e[0]+.07*S,e[1]+.14*S-d_)],.026*S)
        if hat=='post':
            q=fp(0,.0,.72);k.path([(q[0]-.62*R,q[1]),(q[0]-.70*R,q[1]+.40*R),(q[0]+.70*R,q[1]+.40*R),(q[0]+.62*R,q[1])],'#2f4a7a',.030*S);k.line([(q[0]-.62*R,q[1]+.05*R),(q[0]+.62*R,q[1]+.05*R)],.05*S,'#d8343a');v_=fp(0,.75,.70);fz>-.2 and k.path([(q[0]-.50*R,q[1]),(q[0]+.50*R,q[1]),(v_[0]+.45*R,v_[1]-.10*R),(v_[0]-.45*R,v_[1]-.10*R)],'#1c2436',.024*S);b=fp(0,.55,.92);fz>0 and k.oval(b[0],b[1],.09*R,.09*R,'#ffd23f',.016*S)
        if hat=='gog':
            for sd in(-1,1):e=fp(sd*.42,.90,.62);k.oval(e[0],e[1],.24*R,.21*R,'#8fd0f0',.030*S)
            a,b=fp(-1.0,.0,.62),fp(1.0,.0,.62);k.line([a[:2],fp(-.7,.7,.62)[:2]],.04*S,'#5a3a24');k.line([b[:2],fp(.7,.7,.62)[:2]],.04*S,'#5a3a24')
        if hat=='chef':q=fp(0,0,.78);[k.oval(q[0]+d*R,q[1]+.52*R,.36*R,.34*R,'#ffffff',.026*S) for d in(-.36,.36,0)];k.path([(q[0]-.52*R,q[1]),(q[0]+.52*R,q[1]),(q[0]+.52*R,q[1]+.42*R),(q[0]-.52*R,q[1]+.42*R)],'#ffffff',.026*S,True,False)
        if hold:m=fp(0,1.15,-.52);hold(k,m[0],m[1],S)
    def bag_():
        if bag:
            q=P(.0,.40 if not st else .32,.42 if not st else .55);a=P(0,.42,.74);k.line([(a[0]-.13*S,a[1]),q[:2],(a[0]+.13*S,a[1])],.035*S,'#7a4a26');k.path([(q[0]-.15*S,q[1]+.10*S),(q[0]+.15*S,q[1]+.10*S),(q[0]+.13*S,q[1]-.14*S),(q[0]-.13*S,q[1]-.14*S)],'#c8703a',.026*S);bag>1 and k.path([(q[0]-.10*S,q[1]+.10*S),(q[0]+.10*S,q[1]+.10*S),(q[0]+.10*S,q[1]+.22*S),(q[0]-.10*S,q[1]+.22*S)],'#fffaf0',.020*S,True,False);k.line([(q[0]-.14*S,q[1]+.03*S),(q[0],q[1]-.03*S),(q[0]+.14*S,q[1]+.03*S)],.018*S)
    fr_=P(*hc)[2]<P(0,0,.5)[2]
    if fr_:
        tail();not lie and [leg(*q) for q in LG if not q[3]];body() if not st else None
        if st:body()
        not lie and [leg(*q) for q in LG if q[3]];bag_();headf()
    else:headf();not lie and [leg(*q) for q in LG if q[3]];body();not lie and [leg(*q) for q in LG if not q[3]];tail()
def horse(c,pr,x,y,z,h,S=1,t=0,ph=0,w=0,expr='calm',talk=0,head=0,nod=0,seed=0,jump=0,cola='#b5713a',mane='#3a2418',tap=0,munch=0,harness=0,sock='#f4ead8',hat=None,down=0):
    k=Cv(c);F,Lf=fr(h);O=np.array([x,y,z],float);bob=.02*math.cos(2*ph)*w
    P=lambda l,f,u:pr(O+Lf*l*S+F*f*S+np.array([0,0,(u+bob)*S+jump]))
    def leg(l,f,q,fr1):
        s_=math.sin(ph+q)*w;up=max(0,math.cos(ph+q))*.14*w;a=P(l,f,.95);kn=P(l,f+.15*s_,.50+up*.6);b=P(l,f+.26*s_,.06+up-bob)
        if tap and fr1 and l>0:u_=tap;kn=P(l,f+.22*u_,.62+.06*u_);b=P(l,f+.20*u_,.06+.30*u_)
        L=[a[:2],kn[:2],b[:2]];k.line(L,.175*S);k.line(L,.120*S,cola);m=((kn[0]+b[0]*2)/3,(kn[1]+b[1]*2)/3);k.line([m,b[:2]],.115*S,sock);e=(b[0],b[1]-.03*S);k.line([b[:2],e],.185*S);k.line([b[:2],e],.13*S,'#2f2420')
    LG=[(-.18,-.50,0,0),(.18,-.50,math.pi,0),(-.18,.48,math.pi,1),(.18,.48,0,1)];LG.sort(key=lambda q:-P(q[0],q[1],.2)[2]);[leg(*q) for q in LG]
    def body():
        pts=[]
        for f,u,r in((-.52,1.18,.33),(0,1.14,.32),(.48,1.18,.32)):q=P(0,f,u);pts+=[(q[0]+r*S*math.cos(a),q[1]+r*S*math.sin(a)) for a in np.linspace(0,6.283,18,endpoint=False)]
        hu=cv2.convexHull(np.array(pts,np.float32))[:,0];hu=hu[::max(1,len(hu)//14)];p=k.path([tuple(map(float,q)) for q in hu],cola,.036*S);k.shade(p,.02*S,.09*S,42)
        if harness:c.save();c.clipPath(p,True);[k.line([P(-.36,f,1.5)[:2],P(0,f,1.12)[:2],P(.36,f,1.5)[:2]],.06*S,'#4a2f1e') for f in(.30,)];c.restore()
    def tail():a=P(0,-.80,1.32);sw=.10*math.sin(t*2.4+seed);b=P(0,-1.02,1.0);d=P(0,-1.0,.55);L=[a[:2],(b[0]+sw*.5*S,b[1]),(d[0]+sw*S,d[1])];k.line(L,.20*S);k.line(L,.145*S,mane)
    g=sm(down);nk=[(0,.58,1.30),(0,.86,1.62-.55*g),(0,1.0+.1*g,1.95-1.15*g)]
    def headn():
        L=[P(*q)[:2] for q in nk];k.line(L,.40*S);k.line(L,.33*S,cola)
        M=[P(0,.46,1.55-.25*g)[:2],P(0,.68,1.84-.6*g)[:2],P(0,.84,2.16-1.2*g)[:2]];k.line(M,.17*S);k.line(M,.115*S,mane)
        hh=h+math.radians(head);yaw=math.atan2(math.sin(hh-pr.va),-math.cos(hh-pr.va));fx,fz=math.sin(yaw),math.cos(yaw);cx,cy,_=P(*nk[2]);cy+=.06*S+.02*S*abs(math.sin(t*8))*munch;R=.22*S;nd=math.radians(nod-14)
        def fp(l,f,u):f,u=f*math.cos(nd)-u*math.sin(nd),f*math.sin(nd)+u*math.cos(nd);return (cx+R*(l*fz+f*fx),cy+R*u,-l*fx+f*fz)
        for sd in(-1,1):tw=.08*math.sin(t*3+sd+seed);q=[fp(sd*.20,-.1,.80),fp(sd*.78,-.1,.60),fp(sd*(.62+tw),-.05,1.65)];k.path([v[:2] for v in q],cola,.034*S,True,False)
        m=fp(0,1.75,-.75);o_=fp(0,.2,.05);k.line([o_[:2],m[:2]],.50*S);k.line([o_[:2],m[:2]],.43*S,cola);k.line([o_[:2],((o_[0]+m[0])/2,(o_[1]+m[1])/2)],.10*S,sock) if fz>.3 else None
        k.oval(m[0],m[1]-.02*S,.235*S,.17*S,'#e2bfa0',.030*S)
        [k.oval(n[0],n[1],.032*S,.042*S,'#5a3226',0) for n in(fp(-.38,2.30,-.62),fp(.38,2.30,-.62)) if n[2]>-.3]
        o,rd=LIP(t) if talk else (0,0);jm=(m[0],m[1]-.085*S);mouth(k,jm[0],jm[1],.12*S,.17*S,(o if talk else .25+.4*abs(math.sin(t*8)) if munch else 0),rd,.018*S,.7 if expr in('happy','joy','smug') else -.4 if expr in('sad','angry') else .1)
        fk=[fp(-.35,.25,.95),fp(.35,.25,.95),fp(.18,.75,.35),fp(-.12,.8,.25)];k.path([v[:2] for v in fk],mane,.022*S)
        for sd in(-1,1):
            e=fp(sd*.78,.55,.18)
            if e[2]>-.1:eye(k,e[0],e[1],.075*S*(1.25 if expr=='shock' else 1),fx*.6,0,.45 if expr=='smug' else 0,(t+seed)%2.8<.1 and expr!='shock',expr=='joy',.018*S,max(.55,min(1,e[2]+.45)))
        if harness:a,b=fp(-.95,.9,-.25),fp(.95,.9,-.25);k.line([a[:2],b[:2]],.035*S,'#4a2f1e')
        if hat:hat(k,cx,cy+R*1.0,S)
    if P(*nk[2])[2]<P(0,0,1.2)[2]:tail();body();headn()
    else:headn();body();tail()
def tractor(c,pr,x,y,h,t,spin=0,col1='#d8432f'):
    s=_q.Solid(c,pr,_q.Fr(x,y,h));k=s.k
    def wh(l,f,r,wd,n=8):
        for sd in(-1,1):
            def d(sd=sd):
                for off,cc in((0,'#26292f'),(sd*wd,'#33373f')):
                    k.path([s.P(sd*l+off,f+r*math.cos(a),r+r*math.sin(a))[:2] for a in np.linspace(0,6.283,20)[:-1]],cc,.04)
                k.path([s.P(sd*(l+wd*1.02),f+r*.5*math.cos(a),r+r*.5*math.sin(a))[:2] for a in np.linspace(0,6.283,16)[:-1]],'#f0c23a',.03);[k.line([s.P(sd*(l+wd*1.03),f,r)[:2],s.P(sd*(l+wd*1.03),f+r*.46*math.cos(a+spin/r),r+r*.46*math.sin(a+spin/r))[:2]],.03) for a in np.linspace(0,6.283,6)[:-1]]
            s.q.append((s.P(sd*(l+wd*.5),f,r)[2]-.05,d))
    s.box(-.30,.30,-.1,1.15,.55,1.10,col1);s.box(-.45,.45,-1.0,-.1,.55,.95,col1);s.box(-.30,.30,-1.0,-.86,.95,1.45,'#2b3036');s.pipe(.16,.75,1.10,1.75,.045,'#2b3036');s.pipe(0,-.05,1.0,1.38,.03,'#2b3036');wh(.42,-.62,.62,.24);wh(.34,.85,.36,.16)
    def gr():q=[s.P(a,1.16,b) for a,b in((-.22,.64),(.22,.64),(.22,1.02),(-.22,1.02))];k.path([v[:2] for v in q],'#2b3036',.024,True,False);[k.oval(*s.P(sd*.24,1.18,1.0)[:2],.06,.06,'#fff2a8',.022) for sd in(-1,1)]
    s.P(0,1.2,.8)[2]<s.P(0,-.5,.8)[2] and s.q.append((s.P(0,1.16,.8)[2]-.05,gr));s.draw()
def rifle(k,u,v,a=0,s=1,mag=1):
    c=k.c;c.save();c.translate(u,v);c.rotate(a);c.scale(s,s);k.path([(-.62,.03),(-.34,.06),(-.20,.05),(-.20,-.05),(-.36,-.07),(-.60,-.15)],'#9a6236',.032,True,False);k.path([(-.22,.07),(.30,.07),(.30,-.04),(-.22,-.05)],'#5a6470',.032,True,False);k.path([(.02,.055),(.34,.055),(.34,-.035),(.02,-.035)],'#9a6236',.026,True,False);k.line([(.30,.03),(.74,.03)],.060);k.line([(.30,.03),(.74,.03)],.026,'#8a95a0');k.line([(-.14,-.05),(-.20,-.20)],.07);k.line([(-.14,-.05),(-.20,-.20)],.035,'#9a6236')
    if mag:magz(k,.02,-.14,12)
    c.restore()
def magz(k,u,v,a=0,s=1):c=k.c;c.save();c.translate(u,v);c.rotate(a);c.scale(s,s);k.path([(-.055,.10),(.055,.10),(.075,-.12),(-.035,-.14)],'#6b7682',.028,True,False);c.restore()
def crown(k,u,v,s=1):k.path([(u-.20*s,v),(u+.20*s,v),(u+.25*s,v+.22*s),(u+.10*s,v+.11*s),(u,v+.27*s),(u-.10*s,v+.11*s),(u-.25*s,v+.22*s)],'#ffd23f',.032*s,True,False);[k.oval(u+q*s,v+.06*s,.025*s,.025*s,c_,.010) for q,c_ in((-.11,'#d8343a'),(0,'#3f7fd8'),(.11,'#d8343a'))]
def clockf(k,u,v,r,hh,mm):k.oval(u,v,r,r,'#fffaf0',r*.16);[k.line([(u+r*.74*math.sin(a),v+r*.74*math.cos(a)),(u+r*.88*math.sin(a),v+r*.88*math.cos(a))],r*.06) for a in np.linspace(0,6.283,13)[:-1]];a=(hh%12+mm/60)*math.pi/6;b=mm*math.pi/30;k.line([(u,v),(u+r*.45*math.sin(a),v+r*.45*math.cos(a))],r*.13);k.line([(u,v),(u+r*.68*math.sin(b),v+r*.68*math.cos(b))],r*.09,'#d8343a')
def poster(k,u,v,s=1,face=None):
    """no words: his crowned face over the island, a noon clock"""
    k.path([(u-.36*s,v+.50*s),(u+.36*s,v+.50*s),(u+.36*s,v-.50*s),(u-.36*s,v-.50*s)],'#f8efd6',.030*s,True,False);k.path([(u-.29*s,v-.30*s),(u-.12*s,v-.20*s),(u+.14*s,v-.18*s),(u+.29*s,v-.30*s)],'#5cb048',.02*s);k.line([(u-.32*s,v-.33*s),(u+.32*s,v-.33*s)],.05*s,'#5fa8d8')
    if face is None:
        k.oval(u,v+.10*s,.16*s,.16*s,'#ffffff',.022*s);[k.line([(u+q*.07*s-.03*s,v+(.17-.012*q)*s),(u+q*.07*s+.03*s,v+(.17+.012*q)*s)],.018*s) or k.oval(u+q*.06*s,v+.12*s,.014*s,.018*s,'#17120f',0) for q in(-1,1)];k.path([(u-.10*s,v+.05*s),(u,v+.075*s),(u+.10*s,v+.05*s),(u,v+.04*s)],'#2a1d17',.01*s)
    crown(k,u,v+.25*s,.62*s);clockf(k,u+.22*s,v-.12*s,.10*s,12,0);k.oval(u,v+.46*s,.018*s,.018*s,'#d8343a',.008*s)
rig.LK.update({
'inv':{'top':'#5d7244','top2':'#3f5230','leg':'#5d7244','hair':'#2a1d17','shoe':'#201713','hat':'cap','must':.85},
'const':{'top':'#2f4a7a','top2':'#1f3358','leg':'#2b3450','hair':'#c4752e','shoe':'#17120f','hat':'cap','must':1.05,'fat':1.15},
'isl1':{'top':'#e0a83a','top2':'#b5822a','leg':'#4f6a8f','hair':'#8a4b25','shoe':'#3a5a3a','hat':'straw','must':0},
'isl2':{'top':'#4f9f9a','top2':'#3a7f7a','skirt':'#4f9f9a','hair':'#d8b45a','shoe':'#3a5a3a','hat':None,'female':1},
'isl3':{'top':'#c8543a','top2':'#9f3f2a','leg':'#5a5348','hair':'#b8b4ac','shoe':'#3a5a3a','hat':'cap','must':1.1,'fat':1.2},
'belg':{'top':'#6b4a7a','top2':'#4f355c','leg':'#4a4f63','hair':'#8a4b25','shoe':'#201713','hat':'top','must':1.1,'vest':'#e0b85a'}})
def kite(c,s=1,t=0,seed=0,col1='#e8432f',col2='#ffd23f',face=1,tail=1):
    k=Cv(c);c.save();c.scale(s,s)
    if tail:
        T=[(.12*math.sin(q*7-t*6+seed)*q,-.62-1.05*q) for q in np.linspace(0,1,14)];k.line(T,.045);k.line(T,.020,'#ffffff')
        for i in(3,6,9,12):x,y=T[i];[k.path([(x,y),(x+d*.13,y+.06),(x+d*.13,y-.06)],col2 if i%2 else '#3f7fd8',.022,True,False) for d in(-1,1)]
    k.path([(0,.62),(.44,.10),(0,-.62),(-.44,.10)],col1,.05,True,False);k.path([(0,.62),(.44,.10),(0,.10)],col2,0,True,False);k.path([(0,-.62),(-.44,.10),(0,.10)],col2,0,True,False);k.line([(0,.60),(0,-.60)],.024);k.line([(-.42,.10),(.42,.10)],.024)
    if face:[k.oval(d*.11,.16,.05,.062,'#ffffff',.018) or k.oval(d*.11,.15,.022,.030,'#17120f',0) for d in(-1,1)];k.line([(-.10,.0),(0,-.05),(.10,.0)],.026)
    c.restore()
def strain(c,pr,x,y,h,t,z=0,spin=0,smk=1):
    """small old steam engine with a tender, front at local f=+1.4"""
    s=_q.Solid(c,pr,_q.Fr(x,y,h,0,z));k=s.k
    s.box(-.48,.48,-1.3,1.25,.42,.58,'#2b3036');s.cyl(0,-.35,1.2,1.0,.38,'#3f7f5a');s.box(-.52,.52,-1.3,-.35,.58,1.35,'#a8323a');s.box(-.60,.60,-1.42,-.25,1.95,2.06,'#2b3036');[s.pipe(a,b,1.35,1.98,.04,'#d9a63a') for a in(-.46,.46) for b in(-1.22,-.42)];s.pipe(0,.95,1.34,1.95,.13,'#2b3036','#4a5258');s.pipe(0,.35,1.34,1.62,.15,'#d9a63a','#f0c95a');s.box(-.44,.44,1.25,1.5,.20,.46,'#a8323a')
    def wl(sd,f,r):
        def d():k.path([s.P(sd*.54,f+r*math.cos(a),r+.02+r*math.sin(a))[:2] for a in np.linspace(0,6.283,18)[:-1]],'#33373f',.034);[k.line([s.P(sd*.55,f,r+.02)[:2],s.P(sd*.55,f+r*.85*math.cos(a+spin/r),r+.02+r*.85*math.sin(a+spin/r))[:2]],.026,'#f0c23a') for a in np.linspace(0,6.283,7)[:-1]]
        s.q.append((s.P(sd*.56,f,r)[2]-.03,d))
    [wl(sd,f,r) for sd in(-1,1) for f,r in((-.9,.36),(-.1,.36),(.72,.27))]
    s.box(-.46,.46,-2.75,-1.55,.42,1.10,'#a8323a');s.box(-.40,.40,-2.68,-1.62,1.10,1.22,'#2b2620');[wl(sd,f,.27) for sd in(-1,1) for f in(-2.45,-1.85)];s.draw()
def rcar(c,pr,x,y,h,col1='#7a2f3a',z=0,L=2.6):
    s=_q.Solid(c,pr,_q.Fr(x,y,h,0,z));k=s.k;s.box(-.50,.50,-L/2,L/2,.40,1.22,col1);s.box(-.50,.50,-L/2,L/2,1.22,1.92,'#f3e6c4');s.box(-.58,.58,-L/2-.06,L/2+.06,1.92,2.05,'#4a5258')
    def w():
        for sd in(-1,1):
            if s.P(sd*.5,0,1.5)[2]<s.P(0,0,1.5)[2]:[k.path([s.P(sd*.505,a+b,u)[:2] for b,u in((-.26,1.32),(.26,1.32),(.26,1.80),(-.26,1.80))],'#8fc3d6',.026,True,False) for a in np.linspace(-L/2+.45,L/2-.45,3)]
    s.q.append((min(s.P(q,0,1.5)[2] for q in(-.5,.5))-.4,w))
    for sd in(-1,1):
        for f in(-L*.3,L*.3):s.q.append((s.P(sd*.56,f,.27)[2]-.03,lambda sd=sd,f=f:k.path([s.P(sd*.54,f+.27*math.cos(a),.29+.27*math.sin(a))[:2] for a in np.linspace(0,6.283,16)[:-1]],'#33373f',.034)))
    s.draw()
def buggy(c,pr,x,y,h,spin=0,col1='#7a2f3a'):
    s=_q.Solid(c,pr,_q.Fr(x,y,h));k=s.k;s.box(-.46,.46,-.75,.45,.62,.86,col1);s.box(-.46,.46,-.75,-.60,.86,1.32,col1);s.box(-.44,.44,-.60,-.12,.86,.96,'#3a2a20');s.box(-.50,.50,.45,.52,.62,1.10,col1);[s.pipe(a,.55,.60,.66,.03,'#4a2f1e') for a in(-.3,.3)]
    for sd in(-1,1):
        for f,r in((-.45,.52),(.40,.42)):
            def d(sd=sd,f=f,r=r):P=[s.P(sd*.60,f+r*math.cos(a),r+r*math.sin(a))[:2] for a in np.linspace(0,6.283,22)];k.line(P,.085);k.line(P,.045,'#d9a63a');[k.line([s.P(sd*.60,f,r)[:2],s.P(sd*.60,f+r*.95*math.cos(a+spin/r),r+r*.95*math.sin(a+spin/r))[:2]],.030,'#8a5a34') for a in np.linspace(0,6.283,9)[:-1]];q=s.P(sd*.60,f,r);k.oval(q[0],q[1],.06,.06,'#d9a63a',.02)
            s.q.append((s.P(sd*.60,f,r)[2]-.05,d))
        s.q.append((s.P(sd*.26,1.4,.8)[2],lambda sd=sd:(k.line([s.P(sd*.24,.5,.72)[:2],s.P(sd*.24,2.3,.98)[:2]],.06),k.line([s.P(sd*.24,.5,.72)[:2],s.P(sd*.24,2.3,.98)[:2]],.028,'#b98548'))))
    s.draw()
rig.LK.update({'ellet':{'top':'#2f5f7a','top2':'#234a60','leg':'#4a4f63','hair':'#6e3b22','shoe':'#201713','hat':'top','must':.9,'vest':'#e0b85a'},
'homan':{'top':'#e8a23a','top2':'#b5532f','leg':'#5a5348','hair':'#7a4524','shoe':'#2b1d18','hat':'cap','must':0,'vest':'#f3e6c4'},
'kidA':{'top':'#4fa58a','top2':'#3a7f6a','leg':'#5a4a3c','hair':'#2a1d17','shoe':'#2b1d18','hat':'cap','must':0},
'kidB':{'top':'#c8543a','top2':'#9f3f2a','leg':'#4a4f63','hair':'#c4752e','shoe':'#2b1d18','hat':'straw','must':0}})
