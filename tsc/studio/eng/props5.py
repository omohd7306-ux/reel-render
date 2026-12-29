# fifth batch: bee, beetle larva, blister beetle, hen, puffin
from props4 import *
import props2 as _q
def larva(c,S=.2,t=0,seed=0,ang=0,expr='happy',talk=0,look=0,wave=0,col1='#f2933c',item=None,w=1):
    """a tiny long-legged orange larva seen from the front/above, upright"""
    k=Cv(c);c.save();c.rotate(ang);c.scale(S,S);B='#c96a20'
    for i in range(3):
        for sd in(-1,1):
            q=.14*math.sin(t*12+i*2+(1.6 if sd>0 else 0)+seed)*w;y=.02-.26*i;e=(sd*(.52+.04*i),y-.12+q);
            if wave and i==0:e=(sd*.46,.46+.12*math.sin(t*11+seed+sd))
            k.line([(sd*.16,y),(sd*.36,y+.10+q*.5),e],.085);k.line([(sd*.16,y),(sd*.36,y+.10+q*.5),e],.036,B)
    for i in(3,2,1,0):r=.235-.022*i;k.oval(0,-.02-.22*i,r+.035,r*.86+.03,'#17120f',0);k.oval(0,-.02-.22*i,r,r*.84,col1 if i%2==0 else '#ffb566',0)
    k.oval(0,.27,.30,.27,col1,.042);k.oval(-.10,.38,.09,.05,'#ffd09a',0)
    o,rd=LIP(t) if talk else (0,0);bk=(t+seed*.61)%2.6<.1
    for sd in(-1,1):eye(k,sd*.125+look*.05,.30,.095*(1.25 if expr=='shock' else 1),look,0,.45 if expr=='smug' else 0,bk and expr!='shock',expr=='joy',.026)
    if expr=='shock' and not talk:k.oval(look*.05,.12,.05,.07,'#5a1f22',.02)
    else:mouth(k,look*.05,.15,.10,.18,o*talk if talk else (.5+.4*math.sin(t*14+seed) if expr=='hungry' else 0),rd,.022,.8 if expr not in('sad','angry') else -.5)
    if item:item(k)
    c.restore()
def ball(c,S=1,t=0,seed=3,eyes=1,n=46,bow=0,wig=1,smile=0):
    """hundreds of larvae squeezed into one bee-sized ball"""
    k=Cv(c);r_=random.Random(seed);c.save();c.scale(S,S);P=[]
    for i in range(n):a=i*2.39996;q=math.sqrt((i+.5)/n);P.append((.50*q*math.cos(a),.43*q*math.sin(a),q,i))
    for x,y,q,i in sorted(P,key=lambda v:-v[2]):
        j=.018*math.sin(t*15+i*1.7)*wig;x+=j;y+=.018*math.cos(t*13+i)*wig;a=math.degrees(math.atan2(y,x))-90+14*math.sin(t*9+i)*wig;c.save();c.translate(x,y);c.rotate(a)
        for sd in(-1,1):k.line([(sd*.04,.0),(sd*.12,.06+.02*math.sin(t*14+i))],.020)
        k.oval(0,-.06,.075,.11,'#17120f',0);k.oval(0,-.06,.052,.088,['#d9782a','#f2933c','#b55f1e','#ffb566'][i%4],0);k.oval(0,.05,.085,.08,'#17120f',0);k.oval(0,.05,.062,.058,['#f2933c','#ffa850'][i%2],0)
        if eyes and (i%2==0):
            op=max(0,min(1,eyes*1.6-(i%7)*.1))
            for sd in(-1,1):k.oval(sd*.028,.06,.024,.024*op+.002,'#ffffff',.007);op>.3 and k.oval(sd*.028,.06,.011,.013,'#17120f',0)
        c.restore()
    if bow:
        for sd in(-1,1):k.path([(0,.50),(sd*.20,.62),(sd*.20,.40)],'#ff5f8f',.03,True,False)
        k.oval(0,.50,.05,.05,'#ff8fb0',.022)
        for sd in(-1,1):k.oval(sd*.17,.08,.10,.11,'#ffffff',.028);k.oval(sd*.17,.07,.05,.06,'#17120f',0);[k.line([(sd*(.17+.05*q),.17),(sd*(.19+.10*q),.26)],.022) for q in(-.6,.2,1.)]
        k.path([(-.10,-.16),(-.04,-.12),(0,-.14),(.04,-.12),(.10,-.16),(0,-.24)],'#e8325a',.022)
    c.restore()
def bee(c,S=.9,t=0,seed=0,d=0,expr='happy',talk=0,fem=0,riders=0,fly=1,arms=None,ang=0,item=None,look=None,munch=0):
    """fuzzy digger bee, facing the viewer, turned by d (-1 left .. 1 right)"""
    k=Cv(c);c.save();c.rotate(ang);c.scale(S,S);look=d if look is None else look;A='#f0b838';D='#4a3524';W_='#fff3d6'
    f=math.sin(t*70+seed)
    for sd in(-1,1):
        for u,(wx,wy,ln,wd) in enumerate(((.30,.38,.46,.19),(.28,.16,.32,.14))):c.save();c.translate(sd*.14-d*.16,.12);c.rotate(sd*(-28-26*u+(20*f if fly else -30)));p=skia.Paint(Color=skia.Color(226,244,255,190),AntiAlias=True);c.drawOval(skia.Rect.MakeLTRB(sd*.05 if sd>0 else -.05-ln*1.7,.0,.05+ln*1.7 if sd>0 else -.05,wd*2),p);k.oval(sd*(.05+ln*.85),wd,ln*.85,wd,None,.030);c.restore()
    bx=-d*.34;by=-.14-.05*abs(d)
    def fuzz(x,y,rx,ry,cc,n=22,sp=.055):k.path([(x+(rx+(sp if i%2 else 0))*math.cos(i*math.pi/n),y+(ry+(sp if i%2 else 0))*math.sin(i*math.pi/n)) for i in range(2*n)],cc,.034,True,False)
    fuzz(bx*1.1,by-.12,.31+.10*abs(d),.33,A,18,.03);c.save();q=skia.Path();q.addOval(skia.Rect.MakeLTRB(bx*1.1-.31-.10*abs(d),by-.45,bx*1.1+.31+.10*abs(d),by+.21));c.clipPath(q,True)
    [k.line([(bx*1.1-.6,by-.12+e),(bx*1.1,by-.17+e),(bx*1.1+.6,by-.12+e)],.085,D) for e in(-.16,.03)];c.restore()
    fuzz(bx*.35,.06,.30,.27,W_ if not fem else '#ffe3a0')
    for i in range(3):
        for sd in(-1,1):
            e=(sd*(.34+.03*i)+bx*.4,-.30-.05*i+.03*math.sin(t*9+i+sd))
            if arms and i==0:e=(arms['l'] if sd>0 else arms['r'])
            k.line([(sd*.18+bx*.4,-.02-.06*i),(sd*.32+bx*.4,-.12-.05*i) if not(arms and i==0) else ((sd*.18+bx*.4+e[0])/2+sd*.05,(-.02+e[1])/2),e],.075);k.line([(sd*.18+bx*.4,-.02-.06*i),(sd*.32+bx*.4,-.12-.05*i) if not(arms and i==0) else ((sd*.18+bx*.4+e[0])/2+sd*.05,(-.02+e[1])/2),e],.034,'#6b4a30')
    for i in range(riders):
        a=i*2.4+seed;q=math.sqrt((i+.6)/max(1,riders));x,y=bx*.8+.46*q*math.cos(a),-.06+.40*q*math.sin(a);c.save();c.translate(x,y);larva(c,.17,t,i,20*math.sin(i*3+t*4),'joy' if i%3 else 'happy',w=.6);c.restore()
    hx,hy=d*.12,.40
    for sd in(-1,1):tw=.03*math.sin(t*5+sd);L=[(hx+sd*.09,hy+.20),(hx+sd*.17,hy+.40),(hx+sd*(.30+tw),hy+.46)];k.line(L,.060);k.line(L,.022,'#6b4a30');k.oval(*L[2],.045,.045,'#4a3524',.016)
    k.oval(hx,hy,.30,.265,A if not fem else '#ffc850',.036);k.oval(hx,hy-.10,.19,.11,W_,0)
    o,rd=LIP(t) if talk else (0,0);bk=(t+seed*.77)%2.8<.1
    for sd in(-1,1):
        x=hx+sd*.125+look*.045;eye(k,x,hy+.045,.092*(1.25 if expr=='shock' else 1),look*.9,0,.45 if expr in('smug','love') else 0,bk and expr!='shock',expr=='joy',.024)
        if fem:[k.line([(x+sd*(.03+.03*q),hy+.13),(x+sd*(.06+.055*q),hy+.21)],.020) for q in(0,1)]
        if expr in('sad','shock'):e=.03*sd*(1 if expr=='sad' else 0);k.line([(x-.07,hy+.20+e),(x+.07,hy+.20-e)],.03)
        k.oval(hx+sd*.20+look*.03,hy-.07,.045,.028,'#ff9aa8',0)
    mx,my=hx+look*.05,hy-.11
    if expr=='shock' and not talk:k.oval(mx,my-.02,.045,.06,'#5a1f22',.02)
    else:mouth(k,mx,my,.085,.15,(o*talk) if talk else (.2+.4*abs(math.sin(t*9)))*munch,rd,.02,.8 if expr not in('sad','angry') else -.5)
    if fem:[k.path([(hx+.18,hy+.24),(hx+.18+sd*.12,hy+.32),(hx+.18+sd*.12,hy+.17)],'#ff5f8f',.022,True,False) for sd in(-1,1)];k.oval(hx+.18,hy+.24,.035,.035,'#ffb0c8',.016)
    if item:item(k)
    c.restore()
def bbeetle(c,S=1,t=0,seed=0,d=0,expr='happy',talk=0,walk=0,wave=0,up=0):
    """big soft-bodied blue-black blister beetle, front three-quarter view"""
    k=Cv(c);c.save();c.scale(S,S);A='#33406b';B='#4a5a94';ph=t*9
    for i in range(3):
        for sd in(-1,1):
            q=.06*math.sin(ph+i*2+(1.6 if sd>0 else 0))*walk;y=.36-.13*i;e=(sd*(.52+.07*i)-d*.15*i,.0+max(0,q))
            if wave and i==0 and sd>0:e=(.55,.85+.10*math.sin(t*11))
            L=[(sd*.16-d*.10*i,y),(sd*(.42+.05*i)-d*.12*i,y+.10),e];k.line(L,.10);k.line(L,.05,A)
    ax=-d*.42;k.oval(ax,.30,.40+.12*abs(d),.34,A,.045);[k.line([(ax-.34-.1*abs(d),.30+e),(ax,.24+e),(ax+.34+.1*abs(d),.30+e)],.028,'#26304f') for e in(-.14,.0,.14)];k.oval(ax-.12,.46,.14,.08,'#6f80bd',0)
    for sd in(-1,1):k.path([(ax*.6+sd*.02,.60),(ax*.6+sd*.30,.56),(ax*.6+sd*.26,.30),(ax*.6+sd*.06,.36)],B,.034)
    k.oval(-d*.10,.52,.21,.17,A,.038);hx,hy=d*.10,.74
    for sd in(-1,1):tw=.04*math.sin(t*4+sd);L=[(hx+sd*.10,hy+.18),(hx+sd*.22,hy+.38),(hx+sd*(.40+tw),hy+.44),(hx+sd*(.50+tw),hy+.36)];k.line(L,.080);k.line(L,.036,B)
    k.oval(hx,hy,.27,.24,B,.040);k.oval(hx-.09,hy+.11,.09,.05,'#8a9ad4',0);o,rd=LIP(t) if talk else (0,0);bk=(t+seed)%2.8<.1
    for sd in(-1,1):eye(k,hx+sd*.11+d*.04,hy+.04,.085,d,0,.5 if expr=='smug' else 0,bk,expr=='joy',.024)
    mouth(k,hx+d*.04,hy-.10,.09,.15,o*talk,rd,.022,.8);c.restore()
def hen(c,pr,x,y,z,h,S=.5,t=0,ph=0,w=0,expr='happy',talk=0,head=0,peck=0,seed=0,jump=0,cola='#f7f1e4',colb='#d9c7a4',spec=0,lens='#ff4f6a',lift=0,flap=0,mark=0,rooster=0,hat=None,sit=0):
    """spec: 0 none, 1 clear glasses, 2 red glasses; lift 0..1 lenses flipped up; peck 0..1 head down"""
    k=Cv(c);F,Lf=fr(h);O=np.array([x,y,z],float);bob=.04*abs(math.sin(ph))*w
    P=lambda l,f,u:pr(O+Lf*l*S+F*f*S+np.array([0,0,(u+bob-.30*sit)*S+jump]))
    def leg(sd):
        s_=math.sin(ph+(0 if sd>0 else math.pi))*w;up=max(0,math.cos(ph+(0 if sd>0 else math.pi)))*.14*w;a,b=P(sd*.14,-.02,.42),P(sd*.15,.02+.22*s_,.05+up-bob);k.line([a[:2],b[:2]],.085*S);k.line([a[:2],b[:2]],.040*S,'#f0a52a')
        for q in(-.12,0,.12):e=P(sd*.15+q,.20+.22*s_,.03+up-bob);k.line([b[:2],e[:2]],.065*S);k.line([b[:2],e[:2]],.028*S,'#f0a52a')
    if not sit:[leg(sd) for sd in((-1,1) if P(-.14,0,.2)[2]>P(.14,0,.2)[2] else (1,-1))]
    def tail():
        for i,q in enumerate((-.12,0,.12)):a,b=P(0,-.38,.78),P(q*.7,-.66-.02*i,1.16-.10*abs(q)*4+.02*math.sin(t*4+i));k.line([a[:2],b[:2]],.24*S);k.line([a[:2],b[:2]],.17*S,colb)
    def body():
        pts=[]
        for f,u,r in((-.28,.72,.28),(.02,.62,.34),(.24,.76,.27)):q=P(0,f,u);pts+=[(q[0]+r*S*math.cos(a),q[1]+r*S*math.sin(a)) for a in np.linspace(0,6.283,18,endpoint=False)]
        hu=cv2.convexHull(np.array(pts,np.float32))[:,0];hu=hu[::max(1,len(hu)//14)];p=k.path([tuple(map(float,q)) for q in hu],cola,.036*S);k.shade(p,.02*S,.08*S,38)
        if mark:q=P(.30,-.05,.74);k.oval(q[0],q[1],.085*S,.075*S,'#e0303a',.0);k.oval(q[0]+.07*S,q[1]-.05*S,.035*S,.03*S,'#e0303a',0)
    def wing(sd):
        q=.5+.5*math.sin(t*26+sd) if flap else 0;a,b,d=P(sd*.31,.16,.80),P(sd*(.36+.42*q*flap),-.30,.62+.62*q*flap),P(sd*.33,.0,.50+.25*q*flap);k.path([a[:2],b[:2],d[:2]],colb,.034*S)
    pk=sm(peck);hc=(0,.40+.22*pk,1.22-.92*pk)
    def headf():
        a=P(0,.20,.86);b=P(0,hc[1]-.05,hc[2]-.06);k.line([a[:2],b[:2]],.36*S);k.line([a[:2],b[:2]],.29*S,cola)
        hh=h+math.radians(head);yaw=math.atan2(math.sin(hh-pr.va),-math.cos(hh-pr.va));cx,cy,_=P(*hc);fx,fz=math.sin(yaw),math.cos(yaw);R=.21*S;nd=-1.0*pk
        def fp(l,f,u):f,u=f*math.cos(nd)-u*math.sin(nd),f*math.sin(nd)+u*math.cos(nd);return (cx+R*(l*fz+f*fx),cy+R*u,-l*fx+f*fz)
        for j,q in enumerate((-.35,.05,.42)):a=fp(0,q,1.12+(.16 if j==1 else 0));k.oval(a[0],a[1],.085*S,.10*S,'#e0303a',.028*S)
        p=k.oval(cx,cy,R*1.12,R*1.06,cola,.034*S)
        o,rd=LIP(t) if talk else (0,0);op=.5*o if talk else (.35*abs(math.sin(t*10+seed)) if expr in('shock','angry') else 0)
        wt=fp(0,.98,-.78);k.oval(wt[0],wt[1]-.02*S,.05*S,.08*S,'#e0303a',.024*S)
        if fz>-.5:
            tip=fp(0,1.95,-.12);l_,r2=fp(-.32,.92,.0),fp(.32,.92,.0);tp=fp(0,.98,.22);bt=fp(0,1.55,-.30-op);k.path([l_[:2],(cx+R*(1.1*fx),cy-R*.32-R*op*.6),bt[:2],r2[:2]],'#d98a1e',.026*S,True,False) if op>.04 or 1 else None;k.path([l_[:2],tp[:2],r2[:2],tip[:2]],'#f5b030',.028*S,True,False)
        bk=(t+seed*.9)%2.7<.1;sm_=expr=='joy'
        for sd in(-1,1):
            e=fp(sd*.56,.72,.28)
            if e[2]>-.1:
                fs=max(.5,min(1,e[2]+.4));eye(k,e[0],e[1],.066*S*(1.3 if expr=='shock' else 1.08),fx*.6,0,.45 if expr=='smug' else 0,bk and expr!='shock',sm_,.018*S,fs)
                if expr=='angry':k.line([(e[0]-.08*S,e[1]+.09*S+.03*S*sd*fz),(e[0]+.08*S,e[1]+.09*S-.03*S*sd*fz)],.028*S)
        if spec:
            for sd in(-1,1):
                e=fp(sd*.56,.80,.28+1.0*lift)
                if e[2]>-.15:
                    r=.118*S;p=skia.Paint(Color=skia.Color(255,60,90,120 if spec==2 else 0) if spec==2 else skia.Color(210,240,255,80),AntiAlias=True);c.drawOval(skia.Rect.MakeLTRB(e[0]-r*max(.45,min(1,e[2]+.4)),e[1]-r*(1-.55*lift),e[0]+r*max(.45,min(1,e[2]+.4)),e[1]+r*(1-.55*lift)),p);k.oval(e[0],e[1],r*max(.45,min(1,e[2]+.4)),r*(1-.55*lift),None,.030*S,col('#c9972f'));k.line([(e[0]-r*.4,e[1]+r*.45*(1-lift)),(e[0]-r*.05,e[1]+r*.60*(1-lift))],.014*S,'#ffffff')
            a,b=fp(-.20,1.02,.30),fp(.20,1.02,.30);k.line([a[:2],b[:2]],.032*S,'#c9972f')
        if hat:q=fp(0,.1,1.0);hat(k,q[0],q[1],S)
    if P(*hc)[2]<P(0,-.2,.7)[2]:tail();[wing(sd) for sd in(-1,1) if P(sd*.4,0,.6)[2]>P(0,0,.6)[2]];body();[wing(sd) for sd in(-1,1) if P(sd*.4,0,.6)[2]<=P(0,0,.6)[2]];headf()
    else:headf();[wing(sd) for sd in(-1,1)];body();tail()
def puffin(c,S=.5,t=0,seed=0,d=0,expr='happy',talk=0,mode='stand',hat=None,item=None,arms=0,sad=0,flap=16,ang=0):
    """puffin standing, front view turned by d; mode fly spreads the wings. feet at y=0"""
    k=Cv(c);c.save();c.rotate(ang);c.scale(S,S);f=math.sin(t*flap+seed);A='#2a2d36';o,rd=LIP(t) if talk else (0,0);b=.015*math.sin(t*3+seed);c.translate(0,b)
    for sd in(-1,1):
        if mode=='fly':u=.35*f;k.path([(sd*.26,.62),(sd*.70,.86+u),(sd*1.18,.70+u*1.6),(sd*.80,.52+u),(sd*.28,.40)],A,.045)
        else:q=arms*(.30+.08*math.sin(t*10+seed+sd));k.path([(sd*.27,.66),(sd*(.44+.35*arms),.44+q*1.3),(sd*(.36+.42*arms),.20+q*1.6),(sd*.27,.28)],A,.040)
        k.line([(sd*.13,.12),(sd*.14,-.01)],.09);k.line([(sd*.13,.12),(sd*.14,0)],.045,'#f58a2a');k.path([(sd*.06,.0),(sd*.14,.06),(sd*.26,.0),(sd*.16,-.03)],'#f58a2a',.030,True,False)
    p=k.path([(-.28,.70),(-.33,.36),(-.22,.08),(.22,.08),(.33,.36),(.28,.70)],A,.045);k.path([(-.21,.62),(-.25,.34),(-.15,.11),(.15,.11),(.25,.34),(.21,.62),(0,.52)],'#ffffff',0)
    hx,hy=d*.06,.92;k.oval(hx,hy,.31,.285,A,.042);k.oval(hx+d*.05,hy-.02,.235,.215,'#f4f4f2',0);k.path([(hx-.17+d*.05,hy+.235),(hx+d*.05,hy+.10),(hx+.17+d*.05,hy+.235),(hx+d*.04,hy+.275)],A,0)
    bk=(t+seed*.83)%2.9<.1
    for sd in(-1,1):
        x=hx+sd*.135+d*.06;k.path([(x-.06,hy+.02),(x,hy+.155),(x+.06,hy+.02)],'#8a929c',0,True,False);eye(k,x,hy+.055,.070*(1.25 if expr=='shock' else 1),d,0,.45 if expr=='smug' else 0,bk and expr!='shock',expr=='joy',.022)
        if sad or expr in('sad','angry'):e=.035*sd*(1 if expr!='angry' else -1);k.line([(x-.07,hy+.185+e),(x+.07,hy+.185-e)],.030)
    bx=hx+d*.16;op=.10*o+(.05 if expr=='shock' else 0)
    k.path([(bx-.12,hy-.04),(bx+.12,hy-.04),(bx+.05+d*.10,hy-.22-op),(bx-.05+d*.10,hy-.22-op)],'#e8542a',.030);k.path([(bx-.13,hy+.05),(bx,hy+.085),(bx+.13,hy+.05),(bx+.075+d*.12,hy-.14),(bx+d*.13,hy-.19),(bx-.075+d*.12,hy-.14)],'#f56a2a',.034);k.path([(bx-.13,hy+.05),(bx,hy+.085),(bx+.13,hy+.05),(bx+.11,hy-.01),(bx-.11,hy-.01)],'#4f5f78',0,True,False);k.line([(bx-.105,hy-.015),(bx,hy+.0),(bx+.105,hy-.015)],.024,'#ffd23f')
    [k.oval(hx+sd*.20+d*.05,hy-.10,.04,.028,'#ffb04a',0) for sd in(-1,1)]
    if hat:hat(k,hx,hy+.26,1)
    if item:item(k)
    c.restore()
