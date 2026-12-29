# ninth batch: grass fellows, scent clouds, big-eyed bug, tobacco flower, crows, face masks
from props8 import *
import props7 as _p7
import rig as _rig
sh7=_p7.shd_
def _face(k,x,y,s,t,seed,expr,talk,look=0,ew=.12,lw=.03):
    """eyes + brows + mouth, s = scale"""
    o,rd=LIP(t) if talk else (0,0);bk=(t+seed*.61)%2.6<.1
    for sd in(-1,1):
        ex=x+(sd*ew*1.08+look*.05)*s;eye(k,ex,y+.10*s,ew*.86*s*(1.22 if expr=='shock' else 1),look,0,.42 if expr=='smug' else .5 if expr=='sleepy' else 0,bk and expr!='shock',expr=='joy',lw*.85*s)
        if expr in('angry','sad','shock'):
            q={'angry':-.045,'sad':.045,'shock':0}[expr];b=y+(.27 if expr=='shock' else .25)*s;k.line([(ex+sd*.09*s,b-q*s),(ex-sd*.08*s,b+q*s)],lw*1.1*s)
    if expr=='shock' and not talk:k.oval(x+look*.05*s,y-.14*s,.065*s,.10*s,'#5a1f22',lw*.8*s)
    else:mouth(k,x+look*.05*s,y-.08*s,.13*s,.24*s,o,rd,lw*.85*s,.8 if expr not in('sad','angry') else -.6)
def bladec(c,S=1,t=0,seed=0,expr='happy',talk=0,arm=None,bend=0,cut=0,cc='#6cc63a',look=0,item=None,h=1.5,ooze=1):
    """grass blade fellow; origin at the root; cut=1: top sliced off"""
    k=Cv(c);c.save();c.scale(S,S);b=bend+.07*math.sin(t*2.3+seed);w=.21;D=sh7(cc,.74);LT=sh7(cc,1.28)
    f=lambda u:b*u*u*1.2
    if cut:P=[(-w*.8,0),(-w+f(.35),.45),(-w*1.02+f(.65),.86),(-w*.98+f(.8),1.10),(w*.98+f(.8),1.19),(w*1.02+f(.65),.86),(w+f(.35),.45),(w*.8,0)];p=k.path(P,cc,.048,True,False)
    else:P=[(-w*.8,0),(-w+f(.35),.45),(-w*1.02+f(.65),.88),(-w*.72+f(.85),1.22),(f(1.05),h),(w*.72+f(.85),1.22),(w*1.02+f(.65),.88),(w+f(.35),.45),(w*.8,0)];p=k.path(P,cc,.048)
    c.save();c.clipPath(p,True);k.path([(0+f(.2),0),(w*1.3+f(.35),.4),(w*1.3+f(.8),1.2),(f(1.05),h),(.05+f(.7),.9)],D,0);k.line([(-.11+f(.3),.12),(-.12+f(.5),.42)],.032,LT);k.line([(.0,.0),(f(.3),.34)],.022,D);c.restore();k.path(P,None,.048,True,not cut)
    if cut:
        k.path([(-w*.98+f(.8),1.10),(w*.98+f(.8),1.19),(w*.6+f(.8),1.215),(-w*.6+f(.8),1.15)],'#d8f5a2',.03,True,False)
        if ooze:[k.path([(x+f(.8),1.15+.09*x),(x+.035+f(.8),1.09),(x+f(.8),1.02-.03*math.sin(t*5+x*9)),(x-.035+f(.8),1.09)],'#e9ffc0',.018) for x in(-.13,.04)]
    _face(k,f(.68),.74,.78,t,seed,expr,talk,look,.115,.034)
    ar=arm or {}
    for nm,sd in(('l',-1),('r',1)):
        q=ar.get(nm,(.40,.36+.04*math.sin(t*4+seed+sd)));L=[(sd*w*.95+f(.45),.50),(sd*(.12+q[0]*.62)+f(.4),(.50+q[1])/2-.04),(sd*q[0]+f(.4),q[1])];k.line(L,.080);k.line(L,.040,cc);k.oval(sd*q[0]+f(.4),q[1],.046,.046,LT,.022)
        if item and nm in item:c.save();c.translate(sd*q[0]+f(.4),q[1]);item[nm](c);c.restore()
    c.restore()
def cloudc(c,s=1,t=0,seed=0,cc='#9be04a',expr=None,talk=0,al=1.,look=0,arms=0,point=0):
    """puff of smell; centre origin, about 1.1 s wide; expr=None: no face"""
    k=Cv(c);c.save();c.scale(s,s);al<1 and c.saveLayerAlpha(None,int(255*max(0,al)));r_=random.Random(seed);n=9;L=[(.40*math.cos(2*math.pi*i/n),.27*math.sin(2*math.pi*i/n),.19+.05*r_.random()+.014*math.sin(t*5+i*2)) for i in range(n)]
    if arms:
        for sd in(-1,1):
            tg=(sd*.82,.16+.10*math.sin(t*11+sd)) if not(point and sd==(1 if point>0 else -1)) else (sd*.92,-.42+.05*math.sin(t*14));k.line([(sd*.42,-.02),(sd*.66,-.10 if not point else .0),tg],.10);k.line([(sd*.42,-.02),(sd*.66,-.10 if not point else .0),tg],.052,cc);k.oval(tg[0],tg[1],.06,.06,cc,.03)
    for x,y,r in L:k.oval(x,y,r+.034,r+.034,'#17120f',0)
    k.oval(0,0,.42,.30,cc,0);[k.oval(x,y,r,r,cc,0) for x,y,r in L];lt=sh7(cc,1.22);[k.oval(x-.03,y+.05,r*.62,r*.55,lt,0) for x,y,r in L if y>-.02]
    if expr:_face(k,0,-.02,1.0,t,seed,expr,talk,look,.125,.034)
    al<1 and c.restore();c.restore()
def geo(c,S=.9,t=0,seed=0,expr='happy',talk=0,arms=None,w=0,ph=0,look=0,ang=0,item=None,bib=0,shade_=0,jump=0,cc='#8c98a8',flip=1,feel=1):
    """big-eyed bug standing up; origin at the feet"""
    k=Cv(c);c.save();c.translate(0,jump);c.rotate(ang);c.scale(S*flip,S);D=sh7(cc,.70);lg='#c98f3f'
    for sd in(-1,1):
        q=math.sin(ph+(0 if sd>0 else math.pi))*w;up=max(0,math.cos(ph+(0 if sd>0 else math.pi)))*.10*w;L=[(sd*.10,.24),(sd*.15+.06*q,.12+up),(sd*.13+.15*q,.02+up),(sd*.13+.15*q+(.09 if look>=0 else -.09),.02+up)];k.line(L,.085);k.line(L,.040,lg)
    ar=arms or {}
    def arm(sd,nm,y0):
        h=ar.get(nm) if nm else None
        if h is None:h=(.40,(.44 if nm else .30)+.03*math.sin(t*5+sd+y0*9))
        L=[(sd*.20,y0),(sd*(.14+h[0]*.6),(y0+h[1])/2-.05),(sd*h[0],h[1])];k.line(L,.080);k.line(L,.038,lg);k.oval(sd*h[0],h[1],.045,.045,lg,.022)
        if nm and item and nm in item:c.save();c.translate(sd*h[0],h[1]);item[nm](c);c.restore()
    for sd in(-1,1):arm(sd,None,.36)
    p=k.path([(-.18,.62),(-.27,.40),(-.20,.18),(0,.12),(.20,.18),(.27,.40),(.18,.62)],cc,.046);k.shade(p,.06,0,40);k.path([(-.12,.58),(0,.62),(.12,.58),(.09,.30),(0,.20),(-.09,.30)],'#d9dfe8',.022)
    [k.line([(-.075,.50-.09*i),(.075,.50-.09*i)],.018,D) for i in range(3)]
    if not arms:[arm(sd,nm,.52) for nm,sd in(('l',-1),('r',1))]
    if bib:k.path([(-.17,.62),(.17,.62),(.14,.36),(0,.27),(-.14,.36)],'#ffffff',.034);k.path([(-.05,.45),(.05,.45),(.05,.41),(-.05,.41)],'#e8483a',0)
    if arms:[arm(sd,nm,.52) for nm,sd in(('l',-1),('r',1))]
    for sd in(-1,1):
        a=.04*math.sin(t*(9 if feel else 3)+sd);Q=[(sd*.12,1.12),(sd*(.20+a),1.30),(sd*(.34+a),1.40+a)];k.line(Q,.052);k.line(Q,.022,lg);k.oval(Q[-1][0],Q[-1][1],.035,.035,lg,.018)
    p=k.path([(-.26,.98),(-.18,1.13),(0,1.18),(.18,1.13),(.26,.98),(.20,.72),(0,.64),(-.20,.72)],cc,.046);k.shade(p,.05,.03,34)
    bk=(t+seed*.6)%2.6<.1
    for sd in(-1,1):
        ex=sd*.27+look*.03;r=.185*(1.10 if expr=='shock' else 1);eye(k,ex,.98,r,look if look else -sd*.25,0,.40 if expr=='smug' else 0,bk and expr!='shock',expr=='joy',.036)
        if expr in('angry','smug','shock','sad'):q={'angry':-.05,'smug':-.03,'shock':0,'sad':.05}[expr];b=1.24;k.line([(ex+sd*.14,b-q),(ex-sd*.12,b+q)],.042)
    if shade_:
        for sd in(-1,1):k.path([(sd*.27-.20,1.10),(sd*.27+.20,1.10),(sd*.27+.15,.84),(sd*.27-.15,.84)],'#20242c',.03,True,False);k.line([(sd*.27-.12,1.05),(sd*.27-.04,.92)],.026,'#8fa0b5')
        k.line([(-.10,1.05),(.10,1.05)],.045)
    o,rd=LIP(t) if talk else (0,0)
    if expr=='shock' and not talk:k.oval(look*.03,.76,.05,.065,'#5a1f22',.024)
    else:mouth(k,look*.03,.79,.11,.19,o,rd,.028,.9 if expr not in('sad','angry') else -.6)
    c.restore()
def flo(c,S=1,t=0,seed=0,expr='happy',talk=0,arms=None,look=0,ang=0,stem=.9,item=None,hat=None):
    """tobacco plant boss: white star flower face on a green stem with leaf arms; origin at the stem foot"""
    k=Cv(c);c.save();c.rotate(ang);c.scale(S,S);b=.04*math.sin(t*1.9+seed);hx,hy=b,stem+.36
    L=[(0,-.05),(b*.3,stem*.5),(hx,stem+.10)];k.line(L,.17);k.line(L,.105,'#6fb84a');k.line([(q[0]-.02,q[1]) for q in L],.026,'#a5dc78')
    ar=arms or {}
    for nm,sd in(('l',-1),('r',1)):
        h=ar.get(nm,(.62,stem*.55+.05*math.sin(t*3+sd)));x0,y0=b*.4,stem*.56;dx,dy=sd*h[0]-x0,h[1]-y0;d=math.hypot(dx,dy)+1e-6;nx,ny=-dy/d,dx/d;wd=.15
        P=[(x0,y0),(x0+dx*.25+nx*wd*.7,y0+dy*.25+ny*wd*.7),(x0+dx*.6+nx*wd,y0+dy*.6+ny*wd),(x0+dx,y0+dy),(x0+dx*.6-nx*wd,y0+dy*.6-ny*wd),(x0+dx*.25-nx*wd*.7,y0+dy*.25-ny*wd*.7)];p=k.path(P,'#5fb040',.045);k.shade(p,.03,.04,36);k.line([(x0,y0),(x0+dx*.85,y0+dy*.85)],.026,'#a5dc78')
        if item and nm in item:c.save();c.translate(x0+dx,y0+dy);item[nm](c);c.restore()
    k.path([(hx-.13,stem+.02),(hx-.17,stem+.20),(hx+.17,stem+.20),(hx+.13,stem+.02)],'#7cc255',.040)
    P=[]
    for i in range(10):a=math.pi/2+i*math.pi/5+.03*math.sin(t*2);r=.56 if i%2==0 else .33;P.append((hx+r*math.cos(a),hy+r*math.sin(a)))
    p=k.path(P,'#fffdf2',.050);k.shade(p,.05,.04,24);[k.line([(hx+.36*math.cos(math.pi/2+i*2*math.pi/5),hy+.36*math.sin(math.pi/2+i*2*math.pi/5)),(hx+.49*math.cos(math.pi/2+i*2*math.pi/5),hy+.49*math.sin(math.pi/2+i*2*math.pi/5))],.020,'#e3dcb8') for i in range(5)]
    k.oval(hx,hy,.31,.30,'#fff3b8',.0);_face(k,hx,hy-.01,.94,t,seed,expr,talk,look,.125,.034);c.restore()
def egg(c,s=.1,shine=1):k=Cv(c);k.oval(0,0,s,s*.86,'#cfeee0',s*.26);shine and k.oval(-s*.3,s*.28,s*.26,s*.2,'#ffffff',0)
def crow(c,S=.6,t=0,seed=0,face=1,mode='stand',expr='happy',talk=0,caw=0,ring=0,wing=0,peck=0,w=0,ph=0,flap=9,ang=0,item=None,hat=None,young=0,al=1.,look=.3):
    """crow, side view, looks to +x (face=1). mode stand/fly/net. wing 0..1 raised wing used as a hand"""
    k=Cv(c);c.save();c.scale(S*face,S);c.rotate(ang);A='#2b2f3d' if not young else '#4a5062';B='#1d202b' if not young else '#373c4b';LT='#5a6484';BK='#4a4238' if not young else '#e58a6a'
    ca=(.5+.5*math.sin(t*15+seed*2)) if caw else 0;o,rd=LIP(t) if talk else (0,0);op=max(ca,o);bob=.025*abs(math.sin(ph))*w+.012*math.sin(t*3+seed)
    if mode=='fly':
        u=math.sin(t*flap+seed*1.7);c.rotate(4*u);c.translate(0,-.06*u)
        def wg(sx,col_):
            tp=.95*u+.12;P=[(.16,.10),(.02+sx,.34+tp*.55),(-.20+sx*1.5,.30+tp*1.05),(-.42+sx*1.5,.16+tp*.95),(-.40+sx,.05+tp*.62),(-.55+sx,-.02+tp*.5),(-.44+sx*.6,-.08+tp*.25),(-.30,-.06)];k.path(P,col_,.045,True,False)
            for i in(2,3,5):k.line([(.0+sx*.6,.10+tp*.25),(P[i][0]*.9,P[i][1]*.9)],.018,LT)
        wg(.14,B);k.path([(-.42,.02),(-.98,.10),(-1.04,-.03),(-.98,-.16),(-.40,-.18)],B,.045,True,False)
        p=k.path([(-.50,-.04),(-.20,.16),(.20,.18),(.40,.04),(.24,-.18),(-.16,-.24)],A,.05);k.shade(p,.05,.04,40);[k.line([(-.18+q,-.20),(-.34+q,-.30)],.040,'#6a5a48') for q in(0,.10)];wg(0,A);hx,hy=.46,.16
    else:
        c.translate(0,.44)
        for i,q in enumerate((-.06,.12)):
            s_=math.sin(ph+(0 if i else math.pi))*w;up=max(0,math.cos(ph+(0 if i else math.pi)))*.09*w;L=[(q,-.16),(q+.09*s_-.03,-.30+up*.6),(q+.15*s_,-.42+up)];k.line(L,.062);k.line(L,.026,'#8a765c');[k.line([(q+.15*s_,-.42+up),(q+.15*s_+d,-.43+up)],.045) for d in(-.08,.05,.13)]
            if ring and i:k.line([(q+.03*s_-.055,-.31+up*.5),(q+.03*s_+.055,-.31+up*.5)],.10);k.line([(q+.03*s_-.045,-.31+up*.5),(q+.03*s_+.045,-.31+up*.5)],.060,'#ff4f3a' if ring==1 else '#ffd23f')
        c.translate(0,bob);c.rotate(-34*peck);k.path([(-.30,.02),(-.86,-.20),(-.92,-.34),(-.76,-.36),(-.26,-.22)],B,.045,True,False)
        p=k.path([(-.46,-.08),(-.28,.22),(.06,.34),(.36,.24),(.40,-.02),(.18,-.24),(-.18,-.28)],A,.05);k.shade(p,.06,.05,44)
        if not wing:p=k.path([(-.02,.18),(-.26,.14),(-.62,-.16),(-.40,-.18),(-.06,-.14),(.10,.02)],B,.040);k.line([(-.10,.06),(-.44,-.12)],.020,LT);k.line([(-.02,-.02),(-.28,-.14)],.020,LT)
        hx,hy=.32,.48
    if young:[k.line([(hx-.05+q,hy+.26),(hx-.10+q*2,hy+.38)],.035) for q in(-.06,0,.06)]
    p=k.oval(hx,hy,.27,.255,A,.050);k.oval(hx-.07,hy+.12,.10,.06,LT,0)
    bx=hx+.20;a=.30*op
    if op>.08:
        k.path([(bx,hy+.02),(bx+.06,hy-.03),(bx+.22,hy-.10-a*.3)],'#a83a3a',.03,True,False)
        k.path([(bx-.03,hy-.06),(bx+.30,hy-.10-a*.75),(bx+.02,hy-.16)],sh7(BK,.82),.038,True,False)
    k.path([(bx-.05,hy+.13),(bx+.18,hy+.10+a*.30),(bx+.44,hy-.04+a*.35),(bx+.18,hy-.03+a*.12),(bx-.05,hy-.06)],BK,.042,True,False)
    ex=.10;er=.098*(1.25 if expr=='shock' else 1)
    if expr=='joy' or ((t+seed*.73)%2.7<.1 and expr!='shock'):g_=1 if expr=='joy' else -.5;k.line([(hx+ex-.10,hy+.06-.03*g_),(hx+ex,hy+.07+.05*g_),(hx+ex+.10,hy+.06-.03*g_)],.048,'#f4f6ff')
    else:eye(k,hx+ex,hy+.07,er,look,0,.42 if expr=='smug' else 0,False,False,.028)
    if expr=='angry':k.path([(hx+ex-.15,hy+.19),(hx+ex-.10,hy+.27),(hx+ex+.10,hy+.22),(hx+ex+.14,hy+.08)],A,0,True,False);k.line([(hx+ex-.13,hy+.185),(hx+ex+.13,hy+.085)],.050,'#17120f');k.line([(hx+ex-.13,hy+.215),(hx+ex+.12,hy+.12)],.026,LT)
    if expr=='sad':k.line([(hx+ex-.12,hy+.15),(hx+ex+.10,hy+.24)],.040,LT)
    if expr=='shock':k.line([(hx+ex-.10,hy+.25),(hx+ex+.09,hy+.27)],.040)
    if hat:c.save();c.translate(hx-.03,hy+.22);hat(c);c.restore()
    if item:c.save();c.translate(bx+.36,hy-.06);item(c);c.restore()
    if wing and mode!='fly':
        g=wing;tx,ty=.05+.66*g,.02+.10*g+.05*math.sin(t*9);P=[(-.20,.14),(.04,.18),(tx-.06,ty+.14),(tx+.06,ty+.08),(tx+.12,ty-.02),(tx+.05,ty-.10),(.10,-.10),(-.18,-.10)];p=k.path(P,B,.042);k.line([(-.06,.04),(tx-.04,ty+.02)],.020,LT)
    c.restore()
def fcrow(c,s,t,seed):k=Cv(c);u=math.sin(t*8+seed*2.1);k.path([(-1.0*s,.55*u*s),(-.45*s,.28*s+.2*u*s),(0,0),(.45*s,.28*s+.2*u*s),(1.0*s,.55*u*s),(.45*s,.05*s+.1*u*s),(0,-.18*s),(-.45*s,.05*s+.1*u*s)],'#232734',0)
def maskh(kind='cave',side=1):
    """hold function: draws a mask that follows the head of the person drawing it. use as hold={'l':('over',maskh())}"""
    def f(k,u,v,S):
        P,W=_rig.CUR['P'],_rig.CUR['W'];q=P(W(0,.03,1.375));e=P(W(0,.26,1.375));d=P(W(.2,.03,1.375));vis=q[2]-e[2]
        if vis<-.03:return
        sq=max(.55,min(1,abs(vis)/.23));maskf(k,q[0]+(e[0]-q[0])*.35,q[1]+.01,S,kind,sq)
    return f
def maskf(k,x,y,S=1,kind='cave',sq=1.,t=0):
    c=k.c;c.save();c.translate(x,y);c.scale(S*sq,S)
    if kind=='cave':
        k.path([(-.33,.10),(-.42,.26),(-.30,.30),(-.30,.42),(-.14,.36),(-.02,.46),(.10,.36),(.26,.42),(.28,.29),(.42,.24),(.33,.08),(.36,-.10),(.24,.0),(-.24,.0),(-.36,-.10)],'#4a3a6a',.040,True,False)
        p=k.path([(-.26,.16),(-.29,-.02),(-.24,-.22),(-.10,-.33),(.10,-.33),(.24,-.22),(.29,-.02),(.26,.16),(0,.22)],'#8fbf5a',.042);k.shade(p,.04,.04,40)
        k.path([(-.27,.12),(-.10,.14),(0,.09),(.10,.14),(.27,.12),(.25,.03),(.10,.01),(0,.03),(-.10,.01),(-.25,.03)],'#4a3a6a',.030,True,False)
        for sd in(-1,1):k.oval(sd*.115,-.02,.062,.050,'#ffffff',.024);k.oval(sd*.105,-.025,.024,.028,'#17120f',0)
        k.path([(-.055,.0),(-.10,-.11),(0,-.14),(.10,-.11),(.055,.0)],'#6f9f42',.030)
        k.path([(-.17,-.18),(.17,-.18),(.13,-.28),(-.13,-.28)],'#4a1f1c',.030);[k.path([(q-.03,-.18),(q+.03,-.18),(q+.025,-.235),(q-.025,-.235)],'#fff6dc',.012,True,False) for q in(-.10,-.03,.04,.11)]
    else:
        p=k.path([(-.26,.18),(-.28,-.02),(-.22,-.22),(-.08,-.32),(.08,-.32),(.22,-.22),(.28,-.02),(.26,.18),(0,.27)],'#f3e3cf',.042);k.shade(p,.04,.04,24)
        for sd in(-1,1):k.oval(sd*.11,.03,.050,.042,'#ffffff',.022);k.oval(sd*.11,.028,.022,.026,'#17120f',0);k.line([(sd*.17,.115),(sd*.06,.125)],.028,'#8a7a6a')
        k.path([(-.03,.0),(-.05,-.09),(.05,-.09),(.03,.0)],'#e3cbb0',.020);k.line([(-.09,-.19),(0,-.215),(.09,-.19)],.028)
    c.restore()
def nut(c,s=.1):k=Cv(c);k.path([(-s*.7,.1*s),(-.4*s,.8*s),(.4*s,.8*s),(.7*s,.1*s),(.3*s,-.8*s),(-.3*s,-.8*s)],'#c98a4a',s*.22);k.line([(-s*.2,.4*s),(-s*.1,-.3*s)],s*.14,'#e8b878')
