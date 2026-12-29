# seventh batch: things inside the body - gum, acid drops, food, villi, crew, stomach
from props6 import *
def gumc(c,S=.5,t=0,seed=0,expr='happy',talk=0,arms=None,shade_=0,ang=0,sq=0,legs=1,w=0,ph=0,cc='#ff86bb',look=0,ring=0,jag=0):
    """chewed gum fellow; origin at the feet, about 1.0 S tall"""
    k=Cv(c);c.save();c.translate(0,.50*S);c.rotate(ang);c.scale(S*(1+sq),S*(1-sq));lt='#ffc2dd' if cc=='#ff86bb' else '#ffffff'
    if legs:
        for sd in(-1,1):q=math.sin(ph+(0 if sd>0 else math.pi))*w;L=[(sd*.14,-.26),(sd*.17+.05*q,-.40),(sd*.17+.13*q,-.48+max(0,math.cos(ph+(0 if sd>0 else math.pi)))*.08*w),(sd*.17+.13*q+.09,-.48+max(0,math.cos(ph+(0 if sd>0 else math.pi)))*.08*w)];k.line(L,.080);k.line(L,.036,'#e8629f')
    r_=random.Random(seed+4);n=13;P=[]
    for i in range(n):a=2*math.pi*i/n;r=.40*(1+.10*math.sin(a*3+seed)+.05*r_.uniform(-1,1))+.012*math.sin(t*4+i*1.7);P.append((r*1.08*math.cos(a),r*.92*math.sin(a)))
    p=k.path(P,cc,.050);k.shade(p,.05,.07,40)
    k.line([(-.27,.17),(-.18,.26),(-.06,.29)],.050,lt);k.line([(.20,-.24),(.28,-.16)],.022,'#d9558f');k.line([(-.30,-.10),(-.24,-.18)],.022,'#d9558f')
    if ring:k.path([(-.52,-.12),(.52,-.12),(.60,-.24),(.46,-.36),(-.46,-.36),(-.60,-.24)],'#ffd23f',.045);[k.path([(x-.05,-.13),(x+.05,-.13),(x+.06,-.35),(x-.06,-.35)],'#ffffff',.02,True,False) for x in(-.34,0,.34)]
    o,rd=LIP(t) if talk else (0,0);bk=(t+seed*.7)%2.7<.10
    for sd in(-1,1):
        eye(k,sd*.135+look*.05,.09,.105*(1.22 if expr=='shock' else 1),look,0,.42 if expr=='smug' else 0,bk and expr!='shock',expr=='joy',.026)
        if expr in('angry','sad','shock','smug'):b=.24 if expr=='shock' else .22;q={'angry':-.05,'sad':.05,'shock':0,'smug':-.02}[expr];k.line([(sd*.23+look*.05,b-q),(sd*.06+look*.05,b+q)],.034)
    if shade_:c.save();c.translate(look*.05,.09);k.path([(-.27,.07),(.27,.07),(.22,-.09),(.05,-.09),(0,.0),(-.05,-.09),(-.22,-.09)],'#20242c',.03,True,False);k.line([(-.20,.03),(-.12,-.04)],.022,'#8fa0b5');k.line([(.08,.03),(.16,-.04)],.022,'#8fa0b5');c.restore()
    if expr=='shock' and not talk:k.oval(look*.05,-.12,.06,.085,'#5a1f22',.024)
    else:mouth(k,look*.05,-.09,.13,.22,o*talk,rd,.026,.8 if expr not in('sad','angry') else -.5)
    ar=arms or {}
    for nm,sd in(('l',-1),('r',1)):h=ar.get(nm,(.52,-.10+.03*math.sin(t*5+sd)));L=[(sd*.36,.0),(sd*(.30+h[0]*.5),(h[1])*.5-.04),(sd*h[0],h[1])];k.line(L,.075);k.line(L,.034,'#e8629f');k.oval(sd*h[0],h[1],.055,.055,'#ffa9cf',.024)
    c.restore()
def dropc(c,S=.3,t=0,seed=0,expr='happy',cc='#9fd83a',talk=0,arms=None,bite=0,flip=1):
    """acid drop fellow, origin at the bottom"""
    k=Cv(c);c.save();c.scale(S*flip,S);c.translate(0,.42);w_=.02*math.sin(t*7+seed)
    p=k.path([(0,.62+w_),(.14,.34),(.34,.06),(.36,-.18),(.18,-.38),(-.18,-.38),(-.36,-.18),(-.34,.06),(-.14,.34)],cc,.055);k.shade(p,.06,.05,38);k.line([(-.22,-.02),(-.20,.10),(-.13,.20)],.045,'#e2f7a8')
    for sd in(-1,1):eye(k,sd*.125,.02,.105,.3,0,.30 if expr=='evil' else 0,(t+seed*.6)%2.5<.1,expr=='joy',.028);k.line([(sd*.22,.17+(.05 if expr=='evil' else 0)),(sd*.05,.17-(.03 if expr=='evil' else 0))],.032)
    o,rd=LIP(t) if talk else ((.5+.5*math.sin(t*16+seed))*bite,0);mouth(k,0,-.14,.15,.20,o,rd,.026,.8 if expr!='sad' else -.6)
    ar=arms or {}
    for nm,sd in(('l',-1),('r',1)):h=ar.get(nm,(.50,-.12+.05*math.sin(t*8+sd+seed)));L=[(sd*.31,-.06),(sd*h[0],h[1])];k.line(L,.075);k.line(L,.034,shd_(cc,.8))
    c.restore()
def shd_(cc,m):v=cc.lstrip('#');return '#%02x%02x%02x'%tuple(max(0,min(255,int(int(v[i:i+2],16)*m))) for i in(0,2,4))
def burger(c,s=1,m=0,t=0,face=1):
    """m 0..1 melted; origin centre bottom"""
    k=Cv(c);c.save();c.scale(s,s);d=m;c.scale(1+.45*d,1-.62*d);dr=lambda x,y,L:k.path([(x-.05,y),(x+.05,y),(x+.04,y-L*.7),(x,y-L),(x-.04,y-L*.7)],None,0)
    k.path([(-.46,.12),(.46,.12),(.42,.0),(-.42,.0)],'#e0a050',.045)
    k.path([(-.50,.27),(.50,.27),(.50,.13),(-.50,.13)],'#7a4326',.045)
    k.path([(-.52,.30),(.52,.30),(.40,.24),(.30,.17-.15*d),(.18,.25),(-.05,.24),(-.18,.15-.2*d),(-.30,.25)],'#ffd23f',.034)
    k.path([(-.54,.36),(-.36,.42),(-.18,.35),(0,.42),(.18,.35),(.36,.42),(.54,.36),(.40,.30),(-.40,.30)],'#6fc24a',.034)
    p=k.path([(-.48,.40),(-.44,.62),(-.24,.76),(0,.80),(.24,.76),(.44,.62),(.48,.40)],'#e8a850',.048);k.shade(p,.05,.05,36);[k.oval(x,y,.030,.018,'#fff2cf',.010) for x,y in((-.22,.66),(-.05,.72),(.14,.68),(.28,.60),(.02,.60))]
    if face:
        for sd in(-1,1):eye(k,sd*.13,.52,.075,0,.2,0,False,False,.022)
        k.oval(0,.435,.04,.03+.03*d,'#5a1f22',.016)
    c.restore()
def fries(c,s=1,m=0,t=0):
    k=Cv(c);c.save();c.scale(s*(1+.3*m),s*(1-.55*m))
    for j in range(7):x=-.21+.07*j;h=.62+.10*math.sin(j*2.3);b=m*.22*math.sin(j*1.9);k.path([(x-.035,.2),(x+.035,.2),(x+.035+b,h),(x-.035+b,h)],'#ffd86a',.026,True,False)
    k.path([(-.27,.42),(-.12,.36),(.12,.36),(.27,.42),(.21,.0),(-.21,.0)],'#e0303a',.042,True,False)
    for sd in(-1,1):eye(k,sd*.08,.22,.055,0,.2,0,False,False,.018)
    k.oval(0,.12,.03,.03+.02*m,'#5a1f22',.014);c.restore()
def cube(c,s=.12,cc='#ffffff',sm=0):
    k=Cv(c);c.save();c.scale(s,s);k.path([(-.7,.5),(.5,.5),(.5,-.7),(-.7,-.7)],cc,.16,True,False);k.path([(-.7,.5),(-.4,.85),(.8,.85),(.5,.5)],shd_(cc,1.),.16,True,False);k.path([(.5,.5),(.8,.85),(.8,-.35),(.5,-.7)],shd_(cc,.82),.16,True,False)
    if sm:[k.oval(x,-.02,.08,.11,'#17120f',0) for x in(-.35,.12)];k.line([(-.28,-.28),(-.1,-.38),(.08,-.28)],.09)
    c.restore()
def leafm(c,s=.2,cc='#5cc26a'):k=Cv(c);c.save();c.scale(s,s);k.path([(0,-.8),(.5,-.2),(.4,.5),(0,.9),(-.4,.5),(-.5,-.2)],cc,.14);k.line([(0,-.9),(0,.6)],.08);c.restore()
def pill(c,s=.16,cc='#ffa02e',sm=1):
    k=Cv(c);c.save();c.scale(s,s);k.oval(0,0,.8,.8,cc,.16);k.oval(0,0,.55,.55,'#ffc266',.07)
    if sm:[k.oval(sd*.22,.10,.08,.12,'#17120f',0) for sd in(-1,1)];k.line([(-.22,-.18),(0,-.30),(.22,-.18)],.09)
    c.restore()
def villus(c,S=1,t=0,seed=0,expr='happy',talk=0,item=None,arm=None,cc='#ff8fa8',bend=0,look=0):
    """a soft finger with a face; origin at the root"""
    k=Cv(c);c.save();c.scale(S,S);b=bend+.06*math.sin(t*2.6+seed);P=[(-.19,0),(-.17+b*.35,.45),(-.17+b*.8,.82),(-.10+b,1.02),(b,1.09),(.10+b,1.02),(.17+b*.8,.82),(.17+b*.35,.45),(.19,0)]
    p=k.path(P,cc,.050);k.shade(p,.05,.03,40);k.line([(-.09+b*.7,.72),(-.08+b,.92)],.045,'#ffc6d2')
    x=b*.85+look*.04;o,rd=LIP(t) if talk else (0,0);bk=(t+seed*.61)%2.6<.1
    for sd in(-1,1):
        eye(k,x+sd*.078,.84,.062*(1.2 if expr=='shock' else 1),look,0,.42 if expr=='smug' else .30 if expr=='yuck' else 0,bk,expr=='joy',.018)
        if expr in('yuck','angry'):k.line([(x+sd*.13,.955),(x+sd*.03,.925)],.026)
    if expr=='yuck' and not talk:k.line([(x-.07,.69),(x-.03,.72),(x+.02,.68),(x+.07,.71)],.030);k.oval(x+.03,.66,.03,.045,'#ff5f7f',.014)
    else:mouth(k,x,.72,.08,.14,o,rd,.018,.8 if expr not in('yuck','sad') else -.6)
    for nm,sd in(('l',-1),('r',1)):
        h=(arm or {}).get(nm,(.30,.42+.04*math.sin(t*5+seed+sd)));L=[(sd*.15+b*.5,.56),(sd*(.10+h[0]*.6),(.56+h[1])/2-.02),(sd*h[0],h[1])];k.line(L,.075);k.line(L,.036,cc)
        if item and nm in item:c.save();c.translate(sd*h[0],h[1]);item[nm](c);c.restore()
    c.restore()
def crewc(c,S=.6,t=0,seed=0,expr='happy',talk=0,broom=1,swing=0,flip=1,point=0):
    """round blue cleaner with a hard hat and a broom; origin at the feet"""
    k=Cv(c);c.save();c.scale(S*flip,S);ph=t*9+seed
    for sd in(-1,1):q=.06*math.sin(ph+sd*1.57)*swing;k.line([(sd*.13,.22),(sd*.14+q,.05),(sd*.14+q+.08,.05)],.085);k.line([(sd*.13,.22),(sd*.14+q,.06)],.038,'#3f6fb5')
    if broom:
        a=18*math.sin(t*8+seed)*swing;c.save();c.translate(.36,.46);c.rotate(-14+a);k.line([(0,.42),(0,-.34)],.060);k.line([(0,.42),(0,-.34)],.028,'#c98f52');k.path([(-.09,-.30),(.09,-.30),(.17,-.52),(-.17,-.52)],'#ffd86a',.036,True,False);[k.line([(x*.6,-.34),(x,-.50)],.014,'#b98a2e') for x in(-.10,-.03,.04,.11)];c.restore()
    p=k.path([(.36*math.cos(a),.50+.33*math.sin(a)) for a in np.linspace(0,6.283,12,endpoint=False)],'#6fb3ee',.050);k.shade(p,.05,.05,40);k.path([(-.33,.42),(.33,.42),(.28,.30),(-.28,.30)],'#ff9a3a',.028)
    o,rd=LIP(t) if talk else (0,0)
    for sd in(-1,1):eye(k,sd*.115+.03,.60,.085,.3,0,.25 if expr=='angry' else 0,(t+seed*.6)%2.6<.1,expr=='joy',.024)
    mouth(k,.03,.475,.10,.17,o,rd,.022,.8 if expr!='angry' else -.3)
    k.path([(-.30,.72),(-.24,.92),(0,1.0),(.24,.92),(.30,.72)],'#ffd23f',.044);k.line([(-.38,.72),(.40,.72)],.085);k.line([(-.37,.72),(.39,.72)],.045,'#ffd23f')
    h=(-.52,.86) if point else (-.44,.40);k.line([(-.33,.48),h],.080);k.line([(-.33,.48),h],.038,'#6fb3ee')
    if broom:k.line([(.33,.48),(.37,.50)],.080)
    c.restore()
def stomc(c,S=1,t=0,expr='happy',talk=0,arms=None):
    """the stomach himself; origin centre"""
    k=Cv(c);c.save();c.scale(S,S);p=k.path([(-.16,.62),(.02,.60),(.05,.34),(.30,.42),(.48,.18),(.44,-.16),(.16,-.42),(-.20,-.42),(-.46,-.30),(-.62,-.40),(-.70,-.26),(-.50,-.10),(-.26,-.08),(-.16,.16)],'#ff8f9f',.055);k.shade(p,.06,.06,40);k.line([(.32,.28),(.38,.12),(.36,-.02)],.05,'#ffc6d0')
    o,rd=LIP(t) if talk else (0,0)
    for sd in(-1,1):eye(k,.10+sd*.12,.10,.095,0,0,.40 if expr=='smug' else 0,(t%2.7)<.1,expr=='joy',.026)
    mouth(k,.10,-.10,.13,.20,o,rd,.026,.8)
    for nm,sd in(('l',-1),('r',1)):h=(arms or {}).get(nm,(sd*.62+.05,-.02));L=[(.10+sd*.34,.0),(h[0],h[1])];k.line(L,.075);k.line(L,.036,'#ff8f9f');k.oval(h[0],h[1],.055,.055,'#ffb6c0',.024)
    c.restore()
def calp(c,s=1,cc='#e0403a',x=0):
    k=Cv(c);c.save();c.scale(s,s);k.path([(-.30,.36),(.30,.36),(.30,-.36),(-.30,-.36)],'#fffaf0',.07,True,False);k.path([(-.30,.36),(.30,.36),(.30,.12),(-.30,.12)],cc,.06,True,False);[k.oval(q,-.08-.14*j,.03,.03,'#9a948a',0) for q in(-.16,0,.16) for j in range(2)];x and cross(c,.9);c.restore()
def clockc(c,r=.4,a=0,b=0):k=Cv(c);k.oval(0,0,r,r,'#fffaf0',r*.16);[k.line([(r*.74*math.sin(q),r*.74*math.cos(q)),(r*.88*math.sin(q),r*.88*math.cos(q))],r*.07) for q in np.linspace(0,6.283,13)[:-1]];k.line([(0,0),(r*.45*math.sin(a),r*.45*math.cos(a))],r*.13);k.line([(0,0),(r*.68*math.sin(b),r*.68*math.cos(b))],r*.09,'#e0303a')
def scis(c,s=1,o=20):
    k=Cv(c);c.save();c.scale(s,s)
    for sd in(-1,1):c.save();c.rotate(sd*o);k.path([(-.03,0),(.045,0),(.0,.62)],'#c4ccd4',.030,True,False);k.line([(0,0),(sd*.03,-.22)],.06);k.oval(sd*.05,-.32,.10,.12,None,.075);k.oval(sd*.05,-.32,.10,.12,None,.035,col('#e0403a'));c.restore()
    k.oval(0,0,.03,.03,'#5a6570',.014);c.restore()
def tlight(c,s=1,on=0):k=Cv(c);c.save();c.scale(s,s);k.line([(0,0),(0,1.)],.10);k.path([(-.19,1.0),(.19,1.0),(.19,1.86),(-.19,1.86)],'#3a4048',.05);[k.oval(0,1.68-.26*j,.10,.10,(['#ff4030','#ffc62e','#4fd84a'] if j==on else ['#5a2a28','#5a4a24','#2a4a2a'])[j] if j==on else ['#5a2a28','#5a4a24','#2a4a2a'][j],.024) for j in range(3)];c.restore()
