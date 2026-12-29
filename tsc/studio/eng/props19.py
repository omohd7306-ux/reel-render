# island riches: sea bird, droppings, money, faced rock, aeroplane, sports car, podium, piggy bank, tomato plant
import math,random,skia
from chars import Cv,INK,col
from props9 import _face
from props3 import eye
LIP=lambda t:(0,0)
def pakshi(c,S=.5,t=0,seed=0,fly=1,expr='happy',talk=0,face=1,flap=9,ang=0,cap='#2f3f5a',squat=0):
    """white sea bird, about 1.6*S wide in flight, feet at 0 when standing"""
    k=Cv(c);c.save();c.rotate(ang);c.scale(S*face,S);u=math.sin(t*flap+seed*2.1)
    if fly:
        k.path([(.05,.10),(.42,.62+.55*u),(.92,.72+.95*u),(.55,.20+.40*u),(.20,-.06)],'#e3ebf2',.055)
    else:
        for q in(-.06,.14):k.line([(q,.30),(q,.02)],.065);k.line([(q,.30),(q,.02)],.030,'#ff9a2e');k.line([(q-.06,.01),(q+.12,.01)],.05,'#ff9a2e')
        c.translate(0,.56-.12*squat)
    k.path([(-.42,.02),(-.98,.16),(-.86,-.02),(-1.0,-.14),(-.40,-.16)],'#dbe5ee',.052,True,False)
    b=k.path([(-.50,.02),(-.20,.26),(.18,.28),(.46,.06),(.30,-.26),(-.20,-.30)],'#ffffff',.058);k.shade(b,0,.07,34)
    if fly:k.path([(-.02,.10),(-.34,.60+.55*u),(-.86,.74+.95*u),(-.52,.18+.40*u),(-.26,-.06)],'#ffffff',.055)
    else:k.path([(-.02,.14),(-.40,.10),(-.66,-.08),(-.18,-.16)],'#e3ebf2',.045)
    k.oval(.44,.34,.31,.30,'#ffffff',.058);c.save();p=skia.Path();p.addOval(skia.Rect.MakeLTRB(.13,.04,.75,.64));c.clipPath(p,True);k.path([(.05,.46),(.85,.50),(.85,.8),(.05,.8)],cap,0,True,False);c.restore();k.oval(.44,.34,.31,.30,None,.058)
    o=LIP(t)[0] if talk else 0;k.path([(.68,.36),(1.06,.29+.03),(.68,.24)],'#ffb52e',.042,True,False)
    if o>.05 or expr=='joy':k.path([(.66,.24),(.96,.16-.12*max(o,.4)),(.64,.14)],'#e8922a',.036,True,False)
    bk=(t+seed*.7)%2.7<.1
    for ex in(.36,.58):eye(k,ex,.35,.085*(1.25 if expr=='shock' else 1),.3,0,.42 if expr=='smug' else 0,bk,expr=='joy',.03)
    c.restore()
def drop(c,s=.1):k=Cv(c);k.path([(0,1.5*s),(.55*s,.1*s),(.42*s,-.62*s),(0,-.85*s),(-.42*s,-.62*s),(-.55*s,.1*s)],'#ffffff',.30*s);k.oval(.12*s,-.30*s,.14*s,.18*s,'#cfe0ea',0)
def pile(c,s=1,t=0,face=0,expr='smug',talk=0,tiers=3):
    """soft white swirl heap, base at 0, about 1.2*s wide"""
    k=Cv(c);c.save();c.scale(s,s);W=[(.60,.17),(.45,.16),(.29,.15),(.14,.13)][:tiers+1];z=0
    for i,(w,h) in enumerate(W):
        j=.012*math.sin(t*3+i);p=k.path([(-w+j,z+.02),(-w*1.02+j,z+h*.62),(-w*.72+j,z+h*1.18),(w*.72+j,z+h*1.18),(w*1.02+j,z+h*.62),(w+j,z+.02)],'#fbfaf2',.045);k.shade(p,-.05,.05,30);z+=h
    k.path([(-.07,z),(.02,z+.20),(.10,z)],'#fbfaf2',.040)
    if face:_face(k,0,.24,.80,t,1,expr,talk)
    [k.oval(a,b,.035,.024,'#8f9a86',0) for a,b in((-.34,.10),(.40,.12),(.20,.30),(-.16,.42))] if not face else None
    c.restore()
def coin(c,s=.1,a=0):
    k=Cv(c);c.save();c.scale(max(.18,abs(math.cos(a))),1);k.oval(0,0,s,s,'#ffd23f',s*.26);k.oval(0,0,s*.66,s*.66,'#ffe98a',s*.10);c.restore()
def cash(k,u,v,s=1,a=0):
    c=k.c;c.save();c.translate(u,v);c.rotate(a);c.scale(s,s)
    for j in(1,0):k.path([(-.21+.02*j,-.11+.03*j),(.21+.02*j,-.11+.03*j),(.21+.02*j,.11+.03*j),(-.21+.02*j,.11+.03*j)],'#6cc46a' if j==0 else '#4fa850',.030,True,False)
    k.oval(0,0,.065,.075,'#d8f5c8',.016);c.restore()
def mbag(k,u,v,s=1,cc='#e0b46a'):
    c=k.c;c.save();c.translate(u,v);c.scale(s,s);p=k.path([(-.08,.16),(-.22,-.02),(-.24,-.22),(0,-.30),(.24,-.22),(.22,-.02),(.08,.16)],cc,.042);k.shade(p,-.05,.04,34);k.path([(-.13,.28),(-.05,.17),(.05,.17),(.13,.28),(0,.24)],cc,.034,True,False);k.line([(-.09,.165),(.09,.165)],.055,'#a8553a');k.oval(0,-.07,.095,.095,'#ffd23f',.026);c.restore()
def rockf(c,s=1,t=0,expr='happy',talk=0,look=0,crown_=0,seed=0,face=1,web=0):
    """the famous lump, base at 0, about .62*s wide"""
    k=Cv(c);c.save();c.scale(s,s);p=k.path([(-.31,.03),(-.36,.24),(-.22,.46),(.02,.54),(.24,.44),(.36,.22),(.29,.02),(0,-.02)],'#e2d3ae',.046);k.shade(p,-.06,.06,44)
    k.line([(-.20,.40),(-.12,.35),(-.10,.42)],.024,'#b8a478');k.line([(.20,.36),(.27,.30)],.024,'#b8a478');[k.oval(a,b,.026,.020,'#c0ac80',0) for a,b in((-.26,.14),(.26,.13),(.10,.46),(.02,.05))]
    if face:_face(k,0,.22,.86,t,seed,expr,talk,look)
    if crown_:c.save();c.translate(0,.50);c.scale(crown_,crown_);k.path([(-.17,.0),(.17,.0),(.21,.20),(.08,.10),(0,.25),(-.08,.10),(-.21,.20)],'#ffd23f',.036,True,False);c.restore()
    if web:
        o=(-.30,.44);E=[(-.62,.62),(-.66,.38),(-.52,.12)];[k.line([o,e],.014,'#ffffff') for e in E]
        for q in(.35,.65,.95):k.line([(o[0]+(e[0]-o[0])*q,o[1]+(e[1]-o[1])*q) for e in E],.012,'#ffffff')
    c.restore()
def plane(c,s=1,t=0,face=1,who=(),prop=1,sad=0,col1='#3f8fe0',pil=None,tail=1,sq=0):
    """side view airliner, nose at +x when face=1, length ~4.2*s, wheels at 0. who: {window index: bust kwargs}"""
    from props15 import bust
    k=Cv(c);c.save();c.scale(s*face,s);[ (k.line([(q,.42),(q,.16)],.09),k.oval(q,.14,.14,.14,'#3a3f4a',.05),k.oval(q,.14,.05,.05,'#cfd6da',.02)) for q in(-.45,-.15,1.35)]
    k.path([(-1.75,1.05),(-2.25,2.02),(-1.78,2.02),(-1.10,1.16)],col1,.065,True,False);k.path([(-1.55,.86),(-2.25,1.10),(-2.05,1.20),(-1.30,1.02)],'#dfe6ec',.05,True,False)
    p=k.path([(-2.02,1.08),(-1.1,1.24),(.9,1.24),(1.62,1.08),(2.02,.78),(1.66,.50),(.8,.38),(-.9,.40),(-1.7,.72)],'#ffffff',.070);c.save();c.clipPath(p,True);k.path([(-2.3,.40),(2.3,.40),(2.3,.58),(-2.3,.58)],col1,0,True,False);k.path([(-2.3,.60),(2.3,.60),(2.3,.64),(-2.3,.64)],'#ffd23f',0,True,False);c.restore();k.shade(p,0,.07,30);k.path([(-2.02,1.08),(-1.1,1.24),(.9,1.24),(1.62,1.08),(2.02,.78),(1.66,.50),(.8,.38),(-.9,.40),(-1.7,.72)],None,.070)
    k.path([(1.28,1.10),(1.58,1.02),(1.74,.86),(1.30,.84)],'#8fd4f0',.045,True,False)
    for i in range(6):
        x=-1.12+.40*i;q=skia.Path();q.addRoundRect(skia.Rect.MakeLTRB(x-.155,.70,x+.155,1.09),.12,.12);c.drawPath(q,skia.Paint(AntiAlias=True,Color=col('#8fd4f0')))
        if i in who:
            w=dict(who[i]);c.save();c.clipPath(q,True);c.translate(x,.70+w.pop('dy',0));c.scale(face,1);bust(c,.44,t,**w);c.restore()
        c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.045,Color=INK))
    k.path([(.42,.60),(-.62,.16),(-.98,.18),(-.30,.62)],'#e8eef3',.060,True,False);k.path([(.10,.36),(.42,.36),(.46,.10),(.06,.10)],col1,.050,True,False)
    if prop:
        r=.30*abs(math.sin(t*37));k.oval(.50,.23,.045,.06+r,'#cfd6da',.022)
    if sad:k.oval(1.52,.95,.05,.05,'#17120f',0)
    c.restore()
def scar(c,s=1,t=0,face=1,roll=0,cc='#f0392b',bow=0,sq=0):
    """low red sports car, length ~2.9*s, wheels at 0"""
    k=Cv(c);c.save();c.scale(s*face,s*(1-sq))
    k.path([(-.55,.60),(-.28,.93),(.28,.95),(.72,.62)],'#8fd4f0',.055,True,False);k.line([(.02,.94),(.06,.62)],.055)
    p=k.path([(-1.42,.24),(-1.45,.58),(-1.05,.70),(-.55,.64),(.72,.62),(1.18,.52),(1.46,.36),(1.44,.20)],cc,.060);k.shade(p,0,.07,44);k.line([(-.50,.46),(.55,.46)],.030,'#ffffff');k.line([(.12,.62),(.10,.28)],.026);k.line([(-.20,.53),(-.04,.53)],.045)
    k.path([(-1.50,.86),(-1.06,.90),(-1.06,.82),(-1.50,.78)],cc,.045,True,False);k.line([(-1.22,.80),(-1.18,.68)],.05);k.path([(1.10,.50),(1.32,.42),(1.16,.40)],'#fff6c8',.030,True,False);k.path([(-1.44,.50),(-1.34,.50),(-1.34,.40),(-1.44,.40)],'#ffb0a0',.024,True,False)
    for q in(-.92,.94):
        k.oval(q,.24,.27,.27,'#2f3440',.055);k.oval(q,.24,.15,.15,'#dfe6ec',.030);[k.line([(q,.24),(q+.14*math.cos(a+roll),.24+.14*math.sin(a+roll))],.028) for a in(0,2.09,4.19)]
    if bow:k.path([(0,1.02),(-.34,1.20),(-.34,.94)],'#ffd23f',.045);k.path([(0,1.02),(.34,1.20),(.34,.94)],'#ffd23f',.045);k.oval(0,1.03,.09,.09,'#ffd23f',.040)
    c.restore()
def stuck(c,t,s=1):
    """seat and kicking legs poking out of a car window"""
    k=Cv(c);c.save();c.scale(s,s)
    for j,sd in enumerate((-1,1)):
        a=.45*math.sin(t*13+j*2.6);x1,y1=sd*.20+.34*math.sin(a+sd*.5),.16+.36*math.cos(a*.7);k.line([(sd*.13,.05),(x1,y1)],.23);k.line([(sd*.13,.05),(x1,y1)],.15,'#2f4a8a');k.oval(x1+.05*sd,y1+.09,.12,.085,'#2b2f3a',.03)
    k.oval(0,-.02,.36,.27,'#3a5aa6',.055);k.line([(0,.20),(0,-.10)],.028);k.line([(-.34,-.12),(0,-.20),(.34,-.12)],.075);k.line([(-.34,-.12),(0,-.20),(.34,-.12)],.036,'#8a5a34');c.restore()
def podium(c,s=1):
    k=Cv(c);c.save();c.scale(s,s)
    for x,h,cc,n in((-.80,.42,'#c9d6e2',2),(.80,.30,'#e0a870',3),(.0,.66,'#ffd23f',1)):
        k.path([(x-.40,0),(x+.40,0),(x+.40,h),(x-.40,h)],cc,.055,True,False);k.path([(x-.40,h-.09),(x+.40,h-.09),(x+.40,h),(x-.40,h)],'#ffffff',.040,True,False)
        for j in range(n):k.oval(x+(j-(n-1)/2)*.17,h*.40,.052,.052,'#ffffff',.028)
    c.restore()
def odrum(c,s=1):
    k=Cv(c);c.save();c.scale(s,s);p=k.path([(-.24,0),(.24,0),(.24,.66),(-.24,.66)],'#3a4a5a',.050,True,False);k.oval(0,.66,.24,.07,'#4f6274',.045);[k.line([(-.24,q),(.24,q)],.040) for q in(.22,.44)];drop_=[(0,.44),(.075,.30),(0,.245),(-.075,.30)];k.path(drop_,'#ffb52e',.026);c.restore()
def piggy(c,s=1,t=0,expr='happy',ph=0,jump=0,slot=0):
    k=Cv(c);c.save();c.translate(0,jump);c.scale(s,s)
    for q in(-.26,-.12,.14,.28):k.line([(q,.18),(q,.04)],.15);k.line([(q,.18),(q,.04)],.085,'#f08aa8')
    k.path([(-.44,.40),(-.58,.48),(-.52,.36),(-.62,.34)],None,.045,False);p=k.oval(0,.40,.46,.34,'#ff9dba',.055);k.oval(-.08,.55,.20,.06,'#ffc4d6',0);k.line([(-.10,.725),(.12,.725)],.05);k.path([(.18,.66),(.16,.86),(.34,.72)],'#f08aa8',.042,True,False)
    eye(k,.20,.48,.055,.2,0,0,(t%2.9)<.1,expr=='joy',.022);eye(k,.36,.48,.05,.2,0,0,(t%2.9)<.1,expr=='joy',.022);k.oval(.44,.36,.10,.085,'#f47fa2',.036);[k.oval(q,.36,.016,.024,'#7a2f45',0) for q in(.41,.47)];k.line([(.24,.26),(.32,.23),(.38,.26)],.026);c.restore()
def tplant(c,g=1,t=0,seed=0,n=6):
    """tomato plant, g 0..1 grows from seedling to giant"""
    k=Cv(c);h=.22+1.45*g;w=.05*math.sin(t*2.2+seed);X=lambda q:w*q*q*2+.05*math.sin(q*5+seed);P=[(X(q),h*q) for q in [i/8 for i in range(9)]];k.line(P,.045+.075*g);k.line(P,.022+.048*g,'#4fa83a')
    r=random.Random(seed)
    for i in range(n):
        q=.22+.76*i/(n-1);sd=(-1)**i;L=(.13+.40*g)*(1.05-.55*q);x,y=X(q),h*q;k.path([(x,y),(x+sd*L*.5,y+L*.42),(x+sd*L*1.15,y+L*.20),(x+sd*L*.62,y-L*.14)],('#5cc048','#7ad85c')[i%2],.012+.024*g)
    if g>.45:
        f=min(1,(g-.45)/.4)
        for i in range(5):q=.30+.15*i;sd=(-1)**(i+1);k.oval(X(q)+sd*(.13+.12*(1-q)),h*q-.05,.115*f,.108*f,'#f0412e',.034);k.oval(X(q)+sd*(.13+.12*(1-q))-.03*f,h*q-.02,.026*f,.030*f,'#ffb0a0',0)
def spade(k,u,v,a=0,s=1):
    c=k.c;c.save();c.translate(u,v);c.rotate(a);c.scale(s,s);k.line([(0,.42),(0,-.42)],.075);k.line([(0,.42),(0,-.42)],.038,'#c98f52');k.line([(-.10,.44),(.10,.44)],.085);k.line([(-.10,.44),(.10,.44)],.045,'#c98f52');k.path([(-.13,-.38),(.13,-.38),(.12,-.62),(0,-.76),(-.12,-.62)],'#b9c4cf',.036,True,False);c.restore()
def barrel(c,s=1):
    k=Cv(c);c.save();c.scale(s,s);[k.line([(sd*.16,1.30),(sd*.24,.98)],.060) or k.line([(sd*.16,1.30),(sd*.24,.98)],.028,'#8a5a34') for sd in(-1,1)];p=k.path([(-.32,.36),(-.38,.68),(-.32,1.0),(.32,1.0),(.38,.68),(.32,.36)],'#c98f52',.050);k.shade(p,-.06,.0,40);[k.line([(q,.38),(q*1.16,.68),(q,.98)],.020,'#8a5a34') for q in(-.18,0,.18)];[k.line([(-.35*w,y),(0,y-.03),(.35*w,y)],.070) or k.line([(-.35*w,y),(0,y-.03),(.35*w,y)],.036,'#8a93a0') for y,w in((.48,1.0),(.88,1.02))];c.restore()
def moth(c,s=.1,t=0,seed=0):
    k=Cv(c);u=.35+.65*abs(math.sin(t*14+seed));[k.path([(0,0),(sd*1.2*s*u,.9*s),(sd*1.3*s*u,-.2*s),(sd*.5*s*u,-.7*s)],'#cbb89a',.20*s) for sd in(-1,1)];k.oval(0,0,.18*s,.5*s,'#8a745a',.16*s)
def flysk(c,s=1):
    """easel with a flying machine sketch"""
    k=Cv(c);c.save();c.scale(s,s);[k.line([(a,0),(b,1.45)],.08) or k.line([(a,0),(b,1.45)],.040,'#b98350') for a,b in((-.42,-.06),(.42,.06))];k.path([(-.46,.52),(.46,.52),(.46,1.22),(-.46,1.22)],'#fff3d0',.050,True,False);k.path([(0,.86),(-.36,1.08),(-.30,.84),(-.16,.90),(-.10,.80)],None,.030,True,False);k.path([(0,.86),(.36,1.08),(.30,.84),(.16,.90),(.10,.80)],None,.030,True,False);k.oval(0,.90,.05,.05,None,.028);k.line([(0,.85),(0,.68),(-.07,.60)],.028);k.line([(0,.68),(.07,.60)],.028);c.restore()
def drape(c,W,H,sd,t):
    """one theatre curtain panel from the side, sd=-1 left"""
    if W<.05:return
    k=Cv(c);n=7;x0=sd*2.9;x1=x0-sd*W;P=[(x0+(x1-x0)*i/n,H) for i in range(n+1)]+[(x0+(x1-x0)*i/n+.03*math.sin(t*4+i),.04+.05*(i%2)) for i in range(n,-1,-1)];k.path(P,'#c8203a',.055,True,False);[k.line([(x0+(x1-x0)*i/n,H-.1),(x0+(x1-x0)*i/n+.03*math.sin(t*4+i),.12)],.030,'#8f1428') for i in range(1,n)];k.line([(x0,.14),(x1,.14)],.09);k.line([(x0,.14),(x1,.14)],.05,'#ffd23f')
