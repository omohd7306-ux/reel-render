# props for the five ready stories: king penguin, pigeon + camera, spaghetti tree, 60s car and signs, radar tube, first microwave
import math,random,skia
from chars import Cv,INK,col
from props9 import _face
from props3 import eye
LIP=lambda t:(0,0)
def penguin(c,S=.5,t=0,seed=0,d=0,expr='happy',talk=0,ph=0,w=0,medals=0,band=0,hat=None,arms=0,ang=0,jump=0,salute=0):
    """king penguin, front view turned by d (-1..1); feet at 0, about 1.75*S high. ph/w waddle, medals 0..4, band: badge on the flipper, hat None|'cap'|'crown', arms 0..1 flippers out, salute 0..1"""
    k=Cv(c);c.save();c.translate(0,jump);c.rotate(ang+7*math.sin(ph)*w);c.scale(S,S);A='#2b3348';o=LIP(t)[0] if talk else 0
    for sd in(-1,1):
        u=max(0,math.sin(ph+(0 if sd<0 else math.pi)))*.12*w;k.path([(sd*.04,.0+u),(sd*.18,.11+u),(sd*.36,.0+u),(sd*.20,-.04+u)],'#ff9a2e',.040,True,False)
    k.path([(-.10,.10),(0,-.03),(.10,.10)],A,.036,True,False)
    p=k.path([(-.27,1.05),(-.40,.62),(-.30,.10),(.30,.10),(.40,.62),(.27,1.05)],A,.050);k.path([(-.20,.98),(-.30,.58),(-.21,.14),(.21,.14),(.30,.58),(.20,.98),(0,1.04)],'#ffffff',0);k.path([(-.19,1.0),(-.22,.84),(0,.76),(.22,.84),(.19,1.0),(0,1.08)],'#ffd23f',0);k.shade(p,-.04,.05,28)
    for sd in(-1,1):
        q=arms*(.34+.10*math.sin(t*10+seed+sd))
        if salute and sd>0:q0=[(.28,.98),(.62,1.06),(.42,1.42),(.30,1.40),(.44,1.10),(.26,.82)];k.path([(a*salute+(.34)*(1-salute),b*salute+.55*(1-salute)) for a,b in q0],A,.044);continue
        k.path([(sd*.27,.98),(sd*(.46+.42*arms),.68+q*1.2),(sd*(.44+.50*arms),.34+q*1.6),(sd*(.33+.25*arms),.40+q),(sd*.28,.70)],A,.044)
        if band and sd<0:x=sd*(.40+.30*arms);y=.70+q*.9;k.path([(x-.10,y-.09),(x+.10,y-.09),(x+.10,y+.09),(x-.10,y+.09)],'#e8432f',.026,True,False);k.path([(x-.06,y-.03),(x,y+.05),(x+.06,y-.03)],None,.030,False,False,col('#ffd23f'))
    hx,hy=d*.05,1.34;k.oval(hx,hy,.30,.29,A,.050)
    for sd in(-1,1):k.path([(hx+sd*.29,hy+.06),(hx+sd*.17,hy-.02),(hx+sd*.19,hy-.22),(hx+sd*.27,hy-.12)],'#ffb52e',0)
    bk=(t+seed*.83)%2.9<.1
    for sd in(-1,1):x=hx+sd*.125+d*.06;k.oval(x,hy+.05,.105,.115,'#ffffff',0);eye(k,x,hy+.05,.080*(1.25 if expr=='shock' else 1),d,0,.45 if expr=='smug' else 0,bk and expr!='shock',expr=='joy',.024);expr in('sad','angry') and k.line([(x-.08,hy+.19+.035*sd*(1 if expr=='sad' else -1)),(x+.08,hy+.19-.035*sd*(1 if expr=='sad' else -1))],.032,'#ffffff')
    bx=hx+d*.14;op=.12*o+(.07 if expr in('shock','joy') else 0);k.path([(bx-.08,hy-.08),(bx+.08,hy-.08),(bx+d*.10,hy-.20-op)],'#d8662a',.028);k.path([(bx-.10,hy-.03),(bx,hy+.02),(bx+.10,hy-.03),(bx+d*.16,hy-.17)],'#ff9a2e',.032)
    for j in range(int(medals)):x=.03+.075*(j%2)+.0;x=-.16+.11*j;k.line([(x,.80),(x,.70)],.055,('#e8432f','#3f7fd8','#4fae5a','#b06ad0')[j%4]);k.oval(x,.655,.046,.046,'#ffd23f',.020)
    if hat=='cap':k.path([(hx-.29,hy+.20),(hx-.33,hy+.36),(hx,hy+.46),(hx+.33,hy+.36),(hx+.29,hy+.20)],'#23407a',.044);k.path([(hx-.31,hy+.20),(hx,hy+.12),(hx+.31,hy+.20),(hx,hy+.25)],'#17120f',.030);k.oval(hx,hy+.33,.055,.055,'#ffd23f',.022)
    if hat=='crown':z=hy+.24;k.path([(hx-.20,z),(hx+.20,z),(hx+.25,z+.24),(hx+.10,z+.12),(hx,z+.30),(hx-.10,z+.12),(hx-.25,z+.24)],'#ffd23f',.040,True,False)
    c.restore()
def sword(k,u,v,a=90,s=1):
    c=k.c;c.save();c.translate(u,v);c.rotate(a);c.scale(s,s);k.path([(.08,-.030),(.95,-.022),(1.05,0),(.95,.022),(.08,.030)],'#e6edf2',.030,True,False);k.line([(.08,-.11),(.08,.11)],.075);k.line([(.08,-.11),(.08,.11)],.040,'#ffd23f');k.line([(-.12,0),(.06,0)],.075);k.line([(-.12,0),(.06,0)],.042,'#8a4b25');c.restore()
def pigeon(c,S=.5,t=0,seed=0,fly=1,expr='happy',talk=0,face=1,flap=11,ang=0,cam=0,bag=0,fat=0,flash=0,cc='#9fb0c8'):
    """pigeon, side view, looks to +x (face=1); about 1.6*S wide in flight, feet at 0 when standing. cam: chest camera, bag: tiny medicine bag, fat 0..1, flash 0..1"""
    k=Cv(c);c.save();c.rotate(ang);c.scale(S*face,S);u=math.sin(t*flap+seed*2.1);D='#6f83a6'
    if fly:k.path([(.05,.10),(.40,.60+.55*u),(.86,.70+.90*u),(.52,.20+.40*u),(.20,-.06)],D,.055)
    else:
        for q in(-.06,.14):k.line([(q,.30),(q,.02)],.065);k.line([(q,.30),(q,.02)],.030,'#ff6f6f');k.line([(q-.06,.01),(q+.12,.01)],.05,'#ff6f6f')
        c.translate(0,.56)
    k.path([(-.42,.02),(-.98,.12),(-1.0,-.12),(-.40,-.18)],D,.052,True,False);f=fat*.16
    b=k.path([(-.50-f,.02),(-.20,.26),(.18,.28),(.46+f*.6,.04),(.30+f*.5,-.26-f),(-.20,-.30-f)],cc,.058);k.shade(b,0,.07,34);k.path([(.18,.28),(.46+f*.6,.04),(.38,-.12),(.20,.05)],'#7fc8a0',0)
    if fly:k.path([(-.02,.10),(-.34,.58+.55*u),(-.84,.70+.90*u),(-.52,.18+.40*u),(-.26,-.06)],cc,.055);k.line([(-.36,.40+.42*u),(-.60,.38+.60*u)],.050,'#4a5a7a')
    else:k.path([(-.02,.14),(-.40,.10),(-.66,-.08),(-.18,-.16)],D,.045)
    k.oval(.44,.34,.29,.28,cc,.056);k.path([(.68,.36),(.98,.27),(.68,.22)],'#f2b24a',.040,True,False);k.oval(.70,.37,.05,.045,'#ffffff',.020);o=LIP(t)[0] if talk else 0
    if o>.05 or expr=='joy':k.path([(.66,.22),(.90,.13-.10*max(o,.4)),(.62,.13)],'#d8922a',.034,True,False)
    bk=(t+seed*.7)%2.7<.1
    for ex in(.36,.58):eye(k,ex,.37,.082*(1.3 if expr=='shock' else 1),.3,0,.42 if expr=='smug' else 0,bk,expr=='joy',.03)
    if cam:
        k.line([(-.10,.24),(.16,-.22)],.045,'#8a5a34');k.line([(.30,.22),(.16,-.22)],.045,'#8a5a34');c.save();c.translate(.20,-.36);k.path([(-.21,-.13),(.17,-.13),(.17,.13),(-.21,.13)],'#b5743a',.042,True,False);k.path([(.17,-.08),(.30,-.11),(.30,.11),(.17,.08)],'#3a3f4a',.034,True,False);k.oval(.31,0,.045,.10,'#8fd4f0',.026);k.oval(-.10,.0,.045,.045,'#ffd23f',.020);c.restore()
        if flash>.02:[k.line([(.56+.10*math.cos(a),-.36+.10*math.sin(a)),(.56+.34*flash*math.cos(a),-.36+.34*flash*math.sin(a))],.050,'#fff6b0') for a in[q*.785 for q in range(8)]]
    if bag:k.line([(.10,.10),(.12,-.24)],.035);k.path([(-.04,-.24),(.28,-.24),(.30,-.50),(-.06,-.50)],'#ffffff',.040,True,False);k.path([(.12,-.29),(.12,-.45)],None,.055,False,False,col('#3f9a56'));k.path([(.04,-.37),(.20,-.37)],None,.055,False,False,col('#3f9a56'))
    c.restore()
def spagtree(c,s=1,t=0,g=1.,n=34,seed=0,pick=0,face=0,expr='happy',talk=0):
    """spaghetti tree, base at 0, about 2.5*s high and 2.3*s wide; g 0..1 pasta length, pick 0..1 share already picked"""
    k=Cv(c);c.save();c.scale(s,s);r=random.Random(seed+5);sw=lambda x:.03*math.sin(t*1.7+x*3)
    P=[(-.16,0),(-.10,.55),(-.46,1.15),(-.36,1.20),(-.02,.80),(.10,1.35),(.18,1.33),(.10,.78),(.48,1.18),(.56,1.10),(.13,.55),(.18,0)];p=k.path(P,'#a8703f',.050,True,False);k.shade(p,-.05,0,40)
    for a,b,q in((-.62,1.52,.46),(.64,1.50,.46),(0,1.42,.52),(-.32,1.92,.46),(.36,1.92,.46),(0,2.14,.40)):k.oval(a+sw(b),b,q,q*.78,'#4fa83a',.050)
    for a,b,q in((-.60,1.54,.40),(.62,1.52,.40),(0,1.46,.48),(-.32,1.92,.40),(.36,1.92,.40),(0,2.12,.34)):k.oval(a+sw(b),b+.02,q,q*.76,'#6cc24a',0)
    for j in range(n):
        x=-1.0+2.0*(j+.5)/n+r.uniform(-.03,.03);y0=1.62-.50*abs(x)**1.6+r.uniform(-.22,.42);L=r.uniform(.42,.80)*g
        if r.random()<pick or L<.03:continue
        w=.05*math.sin(t*2+j);Q=[(x,y0),(x+.02+w*.4,y0-L*.5),(x+w,y0-L)];k.line(Q,.052,'#b8862a');k.line(Q,.034,'#ffe98a')
    if face:_face(k,0,.40,.55,t,seed,expr,talk)
    c.restore()
def spag(k,u,v,s=1,t=0,n=7,L=.62):
    """a handful of long spaghetti hanging from the hand"""
    for j in range(n):x=(j-(n-1)/2)*.040*s;w=.05*math.sin(t*3+j)*s;Q=[(u+x*.5,v+.05*s),(u+x,v-L*.5*s),(u+x+w,v-L*s)];k.line(Q,.034*s,'#b8862a');k.line(Q,.021*s,'#ffe98a')
def saucetin(c,s=1,t=0,sprig=1):
    """tin of tomato sauce with a sprig of spaghetti planted in it"""
    k=Cv(c);c.save();c.scale(s,s)
    if sprig:[k.line([(q*.05,.50),(q*.10,.90),(q*.20+.03*math.sin(t*3+q),1.22-.05*abs(q))],.050,'#b8862a') or k.line([(q*.05,.50),(q*.10,.90),(q*.20+.03*math.sin(t*3+q),1.22-.05*abs(q))],.032,'#ffe98a') for q in(-2,-1,0,1,2)]
    k.path([(-.32,0),(.32,0),(.32,.52),(-.32,.52)],'#cfd8de',.048,True,False);k.path([(-.32,.08),(.32,.08),(.32,.44),(-.32,.44)],'#e8432f',.030,True,False);k.oval(0,.52,.32,.075,'#c8302a',.040);k.oval(0,.26,.12,.115,'#ff7a5a',.030);k.path([(-.08,.35),(0,.41),(.08,.35),(0,.34)],'#4fae40',.020);c.restore()
def car60(c,s=1,t=0,face=1,roll=0,cc='#ffd23f',who=None,expr=None,sq=0,talk=0):
    """rounded 1960s car, side view, about 2.7*s long, wheels at 0; who(c) is drawn in the window; expr gives the front a face"""
    k=Cv(c);c.save();c.translate(0,.012*math.sin(t*23)*s);c.scale(s*face,s*(1-sq))
    k.path([(-.80,.62),(-.62,1.08),(-.10,1.18),(.32,1.06),(.66,.64)],cc,.058);k.path([(-.62,.66),(-.50,1.00),(-.10,1.07),(-.08,.66)],'#8fd4f0',.040,True,False);k.path([(.02,.66),(.02,1.07),(.26,.98),(.50,.66)],'#8fd4f0',.040,True,False)
    if who:c.save();c.clipRect(skia.Rect.MakeLTRB(-.6,.66,.5,1.10));who(c);c.restore()
    p=k.path([(-1.30,.26),(-1.32,.56),(-.90,.68),(.70,.68),(1.18,.58),(1.34,.40),(1.30,.22)],cc,.060);k.shade(p,0,.07,40);k.line([(-1.20,.42),(1.20,.42)],.034,'#ffffff');k.line([(-.03,.64),(-.05,.30)],.028);k.line([(-.30,.54),(-.16,.54)],.045);k.line([(-1.36,.24),(-1.18,.24)],.075,'#cfd6da');k.line([(1.20,.24),(1.40,.24)],.075,'#cfd6da');k.oval(1.20,.48,.085,.095,'#fff6c8',.034)
    if expr:_face(k,.90,.52,.62,t,1,expr,talk)
    for q in(-.80,.82):k.oval(q,.17,.21,.21,'#2f333d',.045);k.oval(q,.17,.10,.10,'#e6edf2',.026);k.line([(q-.09*math.cos(roll),.17+.09*math.sin(roll)),(q+.09*math.cos(roll),.17-.09*math.sin(roll))],.030)
    c.restore()
def bus60(c,s=1,t=0,face=1,cc='#e8583a',roll=0,door=0):
    """city bus side view, 3.6*s long; door 0..1 draws a second door being added"""
    k=Cv(c);c.save();c.translate(0,.012*math.sin(t*21)*s);c.scale(s*face,s);p=k.path([(-1.75,.24),(-1.75,1.54),(-1.62,1.66),(1.62,1.66),(1.78,1.50),(1.80,.24)],cc,.060,True,False);k.shade(p,0,.08,40);k.path([(-1.70,.70),(1.74,.70),(1.74,.80),(-1.70,.80)],'#fff3da',0,True,False)
    for j in range(5):x=-1.38+.62*j;k.path([(x-.24,.90),(x+.24,.90),(x+.24,1.44),(x-.24,1.44)],'#8fd4f0',.040,True,False)
    k.path([(1.30,.30),(1.62,.30),(1.62,1.44),(1.30,1.44)],'#b8e4f4',.040,True,False)
    if door>0:c.save();c.translate(-.45,0);c.scale(door,1);k.path([(-.22,.30),(.22,.30),(.22,1.44),(-.22,1.44)],'#ffd23f',.046,True,False);k.line([(0,.32),(0,1.42)],.034);c.restore()
    for q in(-1.10,.95):k.oval(q,.20,.24,.24,'#2f333d',.045);k.oval(q,.20,.11,.11,'#e6edf2',.026);k.line([(q-.1*math.cos(roll),.20+.1*math.sin(roll)),(q+.1*math.cos(roll),.20-.1*math.sin(roll))],.030)
    c.restore()
def rsign(c,s=1,kind='right',a=0,H=1.35,bag=0):
    """road sign on a post, base at 0. kind: right|left|swap|H (sixties style switch emblem). bag 0..1: covered with a black sack"""
    k=Cv(c);c.save();c.scale(s,s);k.line([(0,0),(0,H)],.10);k.line([(0,0),(0,H)],.055,'#cfd6da');c.translate(0,H+.24);c.rotate(a);k.oval(0,0,.40,.40,'#3f7fd8' if kind!='H' else '#ffd23f',.052)
    if kind in('right','left'):q=1 if kind=='right' else -1;k.path([(-.22*q,.07),(.03*q,.07),(.03*q,.19),(.27*q,0),(.03*q,-.19),(.03*q,-.07),(-.22*q,-.07)],'#ffffff',.024,True,False)
    elif kind=='swap':
        for q in(1,-1):k.path([(-.20*q,.02*q+.10*q),(.06*q,.12*q),(.06*q,.22*q),(.26*q,.09*q),(.06*q,-.03*q),(.06*q,.05*q),(-.20*q,.05*q)],'#ffffff',.022,True,False)
    else:k.line([(-.15,-.20),(-.15,.20)],.12);k.line([(.15,-.20),(.15,.20)],.12);k.line([(-.15,0),(.15,0)],.12)
    if bag>0:c.save();c.translate(0,.5*(1-bag));p=k.path([(-.46,-.44),(-.50,.10),(-.30,.44),(.30,.44),(.50,.10),(.46,-.44)],'#3a3f4a',.046);k.shade(p,.06,.05,60);c.restore()
    c.restore()
def carton60(c,s=1,t=0,expr=None,talk=0):
    """milk carton with the switch emblem"""
    k=Cv(c);c.save();c.scale(s,s);k.path([(-.24,0),(.24,0),(.24,.62),(-.24,.62)],'#ffffff',.044,True,False);k.path([(-.24,.62),(-.12,.82),(.12,.82),(.24,.62)],'#8fd4f0',.044,True,False);k.path([(-.12,.82),(.12,.82),(.12,.92),(-.12,.92)],'#ffffff',.036,True,False);k.path([(-.24,0),(.24,0),(.24,.14),(-.24,.14)],'#8fd4f0',.030,True,False)
    if expr:_face(k,0,.40,.55,t,2,expr,talk)
    else:k.oval(0,.38,.16,.16,'#ffd23f',.030);k.line([(-.065,.29),(-.065,.47)],.045);k.line([(.065,.29),(.065,.47)],.045);k.line([(-.065,.38),(.065,.38)],.045)
    c.restore()
def briefs(c,s=1):
    """underpants with the emblem (hanging or held), origin at the waistband middle"""
    k=Cv(c);c.save();c.scale(s,s);k.path([(-.36,0),(.36,0),(.38,-.26),(.10,-.44),(-.10,-.44),(-.38,-.26)],'#ffffff',.044,True,False);k.path([(-.36,0),(.36,0),(.36,-.09),(-.36,-.09)],'#3f7fd8',.034,True,False);k.oval(0,-.24,.12,.12,'#ffd23f',.026);k.line([(-.05,-.30),(-.05,-.18)],.034);k.line([(.05,-.30),(.05,-.18)],.034);k.line([(-.05,-.24),(.05,-.24)],.034);c.restore()
def magnetron(c,s=1,t=0,on=1,expr='happy',talk=0,arms=None):
    """radar tube fellow on a stand, base at 0, about 1.45*s high; on: waves come out to the left"""
    k=Cv(c);c.save();c.scale(s,s);k.path([(-.42,0),(.42,0),(.34,.16),(-.34,.16)],'#6a7486',.046,True,False);k.path([(-.12,.16),(.12,.16),(.12,.34),(-.12,.34)],'#8a95a8',.040,True,False);[k.path([(-.46,.36+.17*j),(.46,.36+.17*j),(.46,.47+.17*j),(-.46,.47+.17*j)],'#c8d2dc',.034,True,False) for j in range(5)];p=k.path([(-.36,.34),(.36,.34),(.36,1.24),(-.36,1.24)],'#d8743a',.050,True,False);k.shade(p,-.06,.04,40);k.oval(0,1.24,.36,.10,'#ffb07a',.044);k.line([(0,1.26),(0,1.46)],.10);k.line([(0,1.26),(0,1.46)],.055,'#ffd23f');_face(k,0,.76,.95,t,1,expr,talk)
    if on:
        for j in range(3):
            q=(t*1.3+j/3)%1;r=.42+.95*q;P=[(r*math.cos(a)*-1,.80+r*math.sin(a)) for a in(-.45,-.22,0,.22,.45)];k.line(P,.075*(1-q)+.012,'#fff2a0')
    c.restore()
def chocbar(k,u,v,s=1,m=0,t=0):
    """chocolate bar in a torn wrapper; m 0..1 melted"""
    c=k.c;c.save();c.translate(u,v);c.scale(s,s);k.path([(-.13,.02),(.13,.02),(.13-.0,.26*(1-.55*m)),(.05,.28*(1-.6*m)),(-.13,.25*(1-.5*m))],'#7a4326',.034,m<.3,m>=.3)
    if m<.5:k.line([(0,.03),(0,.24*(1-m))],.018,'#4a2614');k.line([(-.11,.14*(1-m)),(.11,.14*(1-m))],.018,'#4a2614')
    k.path([(-.15,-.24),(.15,-.24),(.15,.04),(.09,.10),(.03,.04),(-.03,.10),(-.09,.04),(-.15,.09)],'#e8432f',.034,True,False);k.path([(-.15,-.16),(.15,-.16),(.15,-.05),(-.15,-.05)],'#ffd23f',.018,True,False)
    if m>0:
        for j,x in enumerate((-.10,.02,.11)):L=m*(.16+.10*(j%2)+.02*math.sin(t*3+j));k.path([(x-.040,.06),(x+.040,.06),(x+.036,.06-L),(x,.02-L),(x-.036,.06-L)],'#7a4326',.024)
    c.restore()
def popc(c,s=.1,seed=0,a=0):
    """one popped corn"""
    k=Cv(c);c.save();c.rotate(a);[k.oval(s*.55*math.cos(q*1.57+seed),s*.5*math.sin(q*1.57+seed),s*.62,s*.58,'#fff8e2',s*.28) for q in range(4)];[k.oval(s*.5*math.cos(q*1.57+seed),s*.45*math.sin(q*1.57+seed),s*.52,s*.48,'#fffdf4',0) for q in range(4)];k.oval(0,-.1*s,s*.26,s*.22,'#f2b24a',0);c.restore()
def mwave(c,s=1,t=0,big=0,on=0,item=None,expr=None,talk=0,ding=0):
    """microwave oven, base at 0. big=0: kitchen box 1.3*s wide; big=1: the first one, fridge sized, 1.75*s high. item(c): thing on the plate, origin at the plate"""
    k=Cv(c);c.save();c.scale(s,s)
    if big:
        p=k.path([(-.52,0),(.52,0),(.52,1.75),(-.52,1.75)],'#cfd8de',.056,True,False);k.shade(p,-.06,.05,36);[k.line([(-.40,.12+.09*j),(.40,.12+.09*j)],.026,'#7f8a98') for j in range(5)];k.line([(-.52,.66),(.52,.66)],.034);y0,y1,x0,x1=.86,1.42,-.40,.40;[k.oval(-.30+.20*j,1.58,.055,.055,('#e8432f','#ffd23f','#4fae5a','#3f7fd8')[j],.026) for j in range(4)]
        if expr:_face(k,0,.32,.95,t,1,expr,talk)
    else:
        p=k.path([(-.66,.04),(.66,.04),(.66,.80),(-.66,.80)],'#f4f1ea',.052,True,False);k.shade(p,-.05,.05,34);y0,y1,x0,x1=.14,.70,-.58,.30;[k.oval(.48,.62-.16*j,.055,.055,('#e8432f','#ffd23f','#4fae5a')[j],.026) for j in range(3)];[k.line([(q-.06,.02),(q+.06,.02)],.06) for q in(-.45,.45)]
    k.path([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],'#ffe28a' if on else '#4a5468',.044,True,False);c.save();c.clipRect(skia.Rect.MakeLTRB(x0,y0,x1,y1));k.oval((x0+x1)/2,y0+.06,.27,.045,'#ffffff',.026)
    if item:c.save();c.translate((x0+x1)/2,y0+.07);item(c);c.restore()
    if on:[k.line([(x0,y0+.12+.14*j+.03*math.sin(t*9+j)),((x0+x1)/2,y0+.16+.14*j+.03*math.sin(t*9+j+2)),(x1,y0+.12+.14*j+.03*math.sin(t*9+j+4))],.020,'#ffffff') for j in range(4)]
    c.restore()
    if ding>0:[k.line([(q*.80,(1.75 if big else .80)+.10),(q*(.80+.16*ding),(1.75 if big else .80)+.10+.16*ding)],.045,'#ffd23f') for q in(-1,1)]
    c.restore()
def kettle(c,s=1,t=0,shake=0,egg_=1,lid=0):
    """kettle with a hole in its side and an egg inside"""
    k=Cv(c);c.save();c.translate(.02*math.sin(t*47)*shake,0);c.scale(s,s);k.path([(.30,.30),(.62,.52),(.56,.58),(.28,.46)],'#8fa6b8',.040,True,False);k.line([(-.30,.55),(-.34,.92),(.34,.92),(.30,.55)],.075);k.line([(-.30,.55),(-.34,.92),(.34,.92),(.30,.55)],.036,'#8a4b25');p=k.path([(-.34,0),(-.42,.26),(-.28,.56),(.28,.56),(.42,.26),(.34,0)],'#a8bccb',.048);k.shade(p,-.05,.05,36);k.oval(-.04,.27,.20,.19,'#3a4456',.034)
    if egg_:k.oval(-.04,.24,.10,.135,'#fff3da',.030)
    k.path([(-.20,.56+lid),(.20,.56+lid),(.12,.66+lid),(-.12,.66+lid)],'#8fa6b8',.036,True,False);k.oval(0,.69+lid,.045,.040,'#e8432f',.022);c.restore()
def eggblast(c,q,s=1,seed=0,cc=('#ffd23f','#fff8e2','#ffb52e')):
    """egg explosion, q 0..1"""
    k=Cv(c);r=random.Random(seed);e=1-(1-min(1,q))**3
    for j in range(16):a=j*.393+r.uniform(-.2,.2);d=s*(.25+r.uniform(.3,.9)*e);z=s*r.uniform(.05,.13)*(1-.5*q);k.oval(d*math.cos(a),d*math.sin(a)-.5*q*q*s,z,z*.85,cc[j%3],.026)
    if q<.35:P=[((.55 if j%2 else .95)*s*(.5+q*1.6)*math.cos(j*.393),(.55 if j%2 else .95)*s*(.5+q*1.6)*math.sin(j*.393)) for j in range(16)];k.path(P,'#fff6b0',.040,True,False)
