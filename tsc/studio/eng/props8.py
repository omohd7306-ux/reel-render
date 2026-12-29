# eighth batch: Matabele ants, termites, tiny hospital things
from props7 import *
import props2 as _p2
_b=_p2._s
def _mk(name,A1,A2,BL,legc,hd,eyeb=None,jaw=0):
    s=_b.replace('def _ant(','def %s('%name).replace("A1,A2,BL='#c4532e','#8a321c','#e08a55';legc='#5a2418'","A1,A2,BL='%s','%s','%s';legc='%s'"%(A1,A2,BL,legc)).replace("'#cf5f36'","'%s'"%hd).replace("'#7a2c18'","'%s'"%legc)
    s=s.replace("    def arm(sd,up):\n","    def arm(sd,up):\n        if (sd,up) in MISS:\n            q0=P(sd*.18,.08,.62 if up else .42);q1=P(sd*.30,.10,.60 if up else .38);k.line([q0[:2],q1[:2]],.115*S);k.line([q0[:2],q1[:2]],.075*S,'#ffffff');k.oval(q1[0],q1[1],.050*S,.050*S,'#ffffff',.018*S);k.oval(q1[0],q1[1],.018*S,.018*S,'#ff8f9f',0);return\n")
    if jaw:
        i=s.index('        def snout():');j=s.index('        front=math.cos(yaw)>-.15')
        s=s[:i]+'''        def snout():
            for sd in(-1,1):
                a,m,b=fp(sd*26,-34,1.0),fp(sd*(30+22*JAW),-30,1.55),fp(sd*(4+20*JAW),-32,2.05)
                if a[2]>-.2:k.line([a[:2],m[:2],b[:2]],.115*S,INK);k.line([a[:2],m[:2],b[:2]],.066*S,'#5a2a1c')
'''+s[j:]
    return s
MISS=set();JAW=0.
for a in(('_mant','#7a463c','#54302a','#c99a84','#3a2220','#8a5044'),('_tworker','#f6e6c4','#d2bd90','#fff6e2','#a98a56','#fbeccd'),('_tsold','#f2ddb0','#c9ac74','#fff2d6','#a07c46','#e08a35',None,1)):exec(_mk(*a))
def _w(fn,tag):
    def f(c,pr,x,y,z,h,S=.9,miss=(),jaw=0,**k):
        global JAW
        k=rig.ease_pose((tag,k.get('seed',0),round(S,2)),x,y,k,lambda n:(.36,.12,.46))
        if k is None:return
        MISS.clear();MISS.update(miss);JAW=jaw;fn(c,pr,x,y,z,h,S,**k);MISS.clear()
    return f
mant=_w(_mant,'mant');tworker=_w(_tworker,'tw');tsold=_w(_tsold,'ts')
def siren(c,s=1,t=0):
    k=Cv(c);c.save();c.scale(s,s);on=math.sin(t*16)>0;cc='#ff3a3a' if on else '#3a7dff'
    c.drawCircle(0,.10,.34,skia.Paint(Color=skia.Color(*((255,70,70) if on else (70,130,255)),70),AntiAlias=True))
    k.path([(-.16,.02),(.16,.02),(.16,-.05),(-.16,-.05)],'#4a5058',.034,True,False);k.path([(-.12,.02),(-.12,.14),(-.06,.21),(.06,.21),(.12,.14),(.12,.02)],cc,.036);k.oval(-.04,.13,.03,.05,'#ffffff',0)
    for a in(30,90,150):q=math.radians(a);k.line([(.24*math.cos(q),.10+.24*math.sin(q)),(.34*math.cos(q),.10+.34*math.sin(q))],.034,cc)
    c.restore()
def plus(c,s=1,cc='#2fae5a',bg=1):
    k=Cv(c);c.save();c.scale(s,s)
    if bg:k.oval(0,0,.42,.42,'#ffffff',.05)
    k.path([(-.09,.28),(.09,.28),(.09,.09),(.28,.09),(.28,-.09),(.09,-.09),(.09,-.28),(-.09,-.28),(-.09,-.09),(-.28,-.09),(-.28,.09),(-.09,.09)],cc,.03,True,False);c.restore()
def germ(c,s=.1,t=0,seed=0,expr='evil'):
    k=Cv(c);c.save();c.scale(s,s);c.rotate(12*math.sin(t*7+seed));[k.line([(.7*math.cos(a),.7*math.sin(a)),(1.15*math.cos(a),1.15*math.sin(a))],.17,'#17120f') for a in np.linspace(0,6.283,9)[:-1]];k.oval(0,0,.8,.8,'#8fd83a',.16)
    for sd in(-1,1):eye(k,sd*.28,.12,.22,0,0,.35 if expr=='evil' else 0,False,False,.08)
    k.line([(-.25,-.32),(0,-.42 if expr=='evil' else -.25),(.25,-.32)],.12);c.restore()
def gloop(c,s=.12,t=0):k=Cv(c);c.save();c.scale(s,s);c.drawCircle(0,0,1.7,skia.Paint(Color=skia.Color(120,230,255,70),AntiAlias=True));k.path([(0,1.1),(.5,.3),(.62,-.25),(.35,-.72),(-.35,-.72),(-.62,-.25),(-.5,.3)],'#6fe0ff',.17);k.oval(-.2,-.1,.14,.24,'#ffffff',0);c.restore()
def rupee(c,s=1):
    k=Cv(c);c.save();c.scale(s,s);k.path([(-.24,.34),(.24,.34),(.24,-.34),(.14,-.27),(.05,-.35),(-.05,-.27),(-.15,-.35),(-.24,-.27)],'#fffaf0',.04,True,False);[k.line([(-.14,.22-.12*j),(.14 if j%2 else .06,.22-.12*j)],.026,'#7a746a') for j in range(4)];k.oval(.08,-.19,.07,.07,'#ffd23f',.022);c.restore()
