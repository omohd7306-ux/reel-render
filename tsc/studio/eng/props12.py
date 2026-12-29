# twelfth batch: sheep with a camera, street view car, kayak, wheelbarrow, bike, phone picture
from props11 import *
import props as _pp,inspect as _in
def cam360(c,s=.3,t=0,on=1,solar=1):
    """round camera on a little pole with a solar panel; origin at the foot"""
    k=Cv(c);c.save();c.scale(s,s);k.line([(0,0),(0,.55)],.15);k.line([(0,0),(0,.55)],.07,'#c4ccd4')
    if solar:k.path([(-.62,.02),(.30,.02),(.46,.26),(-.46,.26)],'#2f5fa8',.055,True,False);[k.line([(-.62+.23*i+.0,.03),(-.46+.23*i,.25)],.020,'#9fd0ff') for i in range(1,4)];k.line([(-.54,.14),(.38,.14)],.020,'#9fd0ff')
    p=k.path([(.40*math.cos(q),.88+.38*math.sin(q)) for q in np.linspace(0,6.283,14)[:-1]],'#fff6e0',.070);k.shade(p,.05,.03,34)
    for q in(-.22,.0,.22):x=q;k.oval(x,.90,.10*(1 if q==0 else .72),.115,'#2a3440',.034);k.oval(x-.02,.94,.03,.03,'#bfe6ff',0)
    k.oval(0,1.26,.07,.06,'#ff4f3a' if on and wob(t*8)>0 else '#7a2a24',.030);c.restore()
wob=math.sin
def bcam(S,t,**k):
    def h(kk,P,s):q=P(0,-.16,.93);c=kk.c;c.save();c.translate(q[0],q[1]);cam360(c,.40*S,t,**k);c.restore();a,b=P(-.20,-.10,.62),P(.20,-.10,.62);kk.line([(q[0]-.10*S,q[1]),(a[0],a[1])],.030*S,'#e8432f');kk.line([(q[0]+.10*S,q[1]),(b[0],b[1])],.030*S,'#e8432f')
    return h
_ss=_in.getsource(_pp.sheep).replace('def sheep(','def _woolly(')
_x="    if P(*hc)[2]<P(0,0,.6)[2]:wool();headf()\n    else:headf();wool()\n    if hold:hold(k,P,S)";assert _x in _ss
_ss=_ss.replace(_x,"    if P(*hc)[2]<P(0,0,.6)[2]:wool();hold and hold(k,P,S);headf()\n    else:headf();wool();hold and hold(k,P,S)")
_nw=dict(_pp.__dict__);exec(_ss,_nw)
def woolly(c,pr,x,y,z,h,S=1,t=0,cam=0,**k):_nw['LIP']=_pp.LIP;_nw['_woolly'](c,pr,x,y,z,h,S,t=t,hold=bcam(S,t) if cam else k.pop('hold',None),**k)
def svcar(s,f,t,spin=0,cam=1,col1='#ffffff'):
    """camera car on a Solid s, frame f (origin on the ground, forward = +f)"""
def kayak(c,s=1,t=0,pad=1):
    k=Cv(c);c.save();c.scale(s,s);c.rotate(3*wob(t*2.2));p=k.path([(-1.25,.20),(-.85,.02),(.85,.02),(1.25,.20),(.80,.24),(-.80,.24)],'#ff7f2e',.050);k.shade(p,0,.05,36);k.line([(-.95,.13),(.95,.13)],.030,'#ffe28a');k.oval(0,.235,.26,.055,'#5a2c14',.030);c.restore()
def paddle(k,u,v,a,s=1):c=k.c;c.save();c.translate(u,v);c.rotate(a);c.scale(s,s);k.line([(-.75,0),(.75,0)],.060);k.line([(-.75,0),(.75,0)],.028,'#e0b070');[k.path([(sd*.70,.07),(sd*1.02,.09),(sd*1.06,0),(sd*1.02,-.09),(sd*.70,-.07)],'#ffd23f',.034) for sd in(-1,1)];c.restore()
def barrow(c,s=1,roll=0):
    """wheelbarrow side view, moves to +x; origin under the wheel axle"""
    k=Cv(c);c.save();c.scale(s,s);k.line([(-1.25,.62),(-.55,.40),(.0,.17)],.090);k.line([(-1.25,.62),(-.55,.40),(.0,.17)],.046,'#c98a4a');k.line([(-.62,.40),(-.66,.03)],.085);k.line([(-.62,.40),(-.66,.03)],.042,'#7a8894');p=k.path([(-.86,.84),(.34,.84),(.10,.38),(-.62,.38)],'#4fae6a',.052,True,False);k.shade(p,0,.05,36);k.oval(0,.17,.17,.17,'#3a4048',.050);k.oval(0,.17,.07,.07,'#dfe6ee',.024);[k.line([(.03*math.cos(roll+q),.17+.03*math.sin(roll+q)),(.14*math.cos(roll+q),.17+.14*math.sin(roll+q))],.018,'#dfe6ee') for q in(0,2.1,4.2)];c.restore()
def bikep(c,s=1,roll=0):
    """bicycle side view to +x; origin on the ground at the middle"""
    k=Cv(c);c.save();c.scale(s,s)
    for x in(-.50,.50):
        k.oval(x,.31,.30,.30,None,.080);k.oval(x,.31,.30,.30,None,.032,col('#8fa0ac'));[k.line([(x,.31),(x+.28*math.cos(roll+q),.31+.28*math.sin(roll+q))],.012) for q in np.linspace(0,6.283,9)[:-1]]
    F=[[(-.50,.31),(-.16,.72),(.34,.74),(-.02,.30),(-.50,.31)],[(-.16,.72),(-.02,.30)],[(.50,.31),(.32,.90)]]
    for L in F:k.line(L,.080)
    for L in F:k.line(L,.038,'#e8432f')
    k.line([(.24,.96),(.38,.92)],.070);k.line([(-.30,.80),(-.06,.80)],.090);k.oval(-.02,.30,.07,.07,'#ffd23f',.028);a=roll;k.line([(-.02,.30),(-.02+.13*math.cos(a),.30+.13*math.sin(a))],.040);c.restore()
def handset(c,s=1,fn=None):
    """a phone / screen frame with a picture inside, centre origin"""
    k=Cv(c);c.save();c.scale(s,s);k.path([(-.62,.46),(.62,.46),(.62,-.46),(-.62,-.46)],'#2a3040',.060,False if 0 else True,False);r=skia.Path();r.addRoundRect(skia.Rect.MakeLTRB(-.55,-.38,.55,.38),.05,.05);c.save();c.clipPath(r,True);c.drawRect(skia.Rect.MakeLTRB(-.6,-.4,.6,.4),skia.Paint(Color=skia.Color(160,214,250)));fn and fn(c);c.restore();c.restore()
def grasspic(c,t,mode=0):
    k=Cv(c);k.path([(-.7,-.02),(-.3,.10),(.1,.02),(.45,.12),(.7,.04),(.7,-.5),(-.7,-.5)],'#5fbf48',.03);[k.path([(q-.03,-.40),(q+.02*wob(t*3+q*9),-.14+.05*wob(q*40)),(q+.03,-.40)],'#3f9a34',.0,True,False) for q in np.linspace(-.55,.55,14)]
    if mode==1:k.oval(.30,.24,.09,.09,'#ffe23f',.02)
def pin(c,s=1,cc='#e8432f'):k=Cv(c);p=k.path([(0,0),(-.20*s,.34*s),(-.24*s,.52*s),(-.15*s,.70*s),(0,.76*s),(.15*s,.70*s),(.24*s,.52*s),(.20*s,.34*s)],cc,.045*s);k.oval(0,.51*s,.095*s,.095*s,'#ffffff',.026*s)
