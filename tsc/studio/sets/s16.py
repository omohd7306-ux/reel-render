import sys,os,re;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
import wsets as ws
_h=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'s10.py')).read()
_h=_h[_h.index("SEA="):_h.index("def vill")].replace("while k<58:","while k<12:").replace("scot(x,y,r_,d,.62)","scot(x,y,r_,d,.62,'#e4dccb')").replace("(-14,4,.5,'#3f7fa5'),(12,4,-.4,'#d8432f'),(-1,3,0,'#8a4fa5')","").replace("lighthouse(21,8,b(21,8),.55)","lighthouse(16,10,b(16,10),1.05)").replace("fm=mat('fm','#e2c25a'","fm=mat('fm','#86b84f'").replace(",'#c9a83e',1,(1,8,1))",",'#6fa53f',1,(1,8,1))")
exec(_h)
def cliff():
    ed=lambda x:9.9+1.0*math.sin(x*.42+.8)+.7*math.sin(x*1.1+1)+max(0,abs(x)-7)*.55
    b=lambda x,y:.05*noise.noise(Vector((x*.3,y*.3,2)))-(12*min(1,max(0,(y-ed(x))/2.0))**.7 if y>ed(x) else 0)
    ground(150,150,-60,-30,240,240,b,mat('gg','#5aa845','#78c25c',.30));nogr(lambda:meadow(lambda x,y:y>ed(x)-.1 or (abs(x)<1.5 and 5.7<y<7.6 and R.random()<.72),b,8800,560,y1=14,size=.66,tall=.05,flc=('#ff8fb8','#ff7fa8','#ffb0cc','#ffffff'),sx=5))
    rk=[rock(i,'#a39c92','#7d766c') for i in range(5)]
    for _ in range(120):x=R.uniform(-24,24);put(R.choice(rk),(x,ed(x)+R.uniform(.1,1.2),b(x,ed(x))-R.uniform(.2,6)),R.uniform(0,6),R.uniform(.5,1.5))
    for x,y,s in((-2.3,8.9,.42),(-1.9,9.2,.30),(2.2,8.7,.46),(2.8,9.3,.6),(-3.6,8.6,.55)):put(R.choice(rk),(x,y,.05),R.uniform(0,6),s)
    sea(-12)
    # headland across the bay with a lighthouse, stacks, white water
    hm=mat('hl','#5aa845','#6fb552',.1)
    for x,y,w,d,h in((58,150,34,24,6),(-74,170,40,26,9)):
        n=30;V=[(x+w*math.cos(a)*(1+.14*math.sin(a*4+x)),y+d*math.sin(a),h) for a in np.linspace(0,6.283,n,endpoint=False)];W=[(p[0]*1.0+(p[0]-x)*.10,p[1]+(p[1]-y)*.1,-13) for p in V];put(mesh('hl%d'%x,V,[tuple(range(n))],[hm]));put(mesh('hc%d'%x,V+W,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[mat('hcl','#a39c92','#7d766c',.25,(1,1,.4))]))
    lighthouse(38,146,6,2.0)
    for x,y,s in((-9,44,1),(-14,52,.7),(9,60,.9)):put(rk[0],(x,y,-12),R.uniform(0,6),7*s);put(rk[2],(x+3*s,y+2,-12),R.uniform(0,6),5*s);A=np.linspace(0,6.283,26,endpoint=False);put(mesh('fo%d'%x,[(x+1.2*s+9.6*s*math.cos(a)*(1+.1*math.sin(5*a)),y+7*s*math.sin(a),-11.93) for a in A],[tuple(range(26))],[mat('foam','#eaf6fb','#bfe2ee',.7)]))
    # red pillar box
    r=mat('pbx','#d8232f','#c01d28',4);cyl(1.55,7.35,0,.24,1.12,r,22);cyl(1.55,7.35,1.12,.28,.08,r,22);cyl(1.55,7.35,1.20,.27,.10,r,22,.10);cyl(1.55,7.35,0,.27,.10,mat('blk','#1f2226'),22);box(.24,.03,.04,mat('blk','#1f2226'),(1.55,7.11,.93));box(.17,.02,.20,mat('trim','#f5ecd6'),(1.55,7.115,.66))
    far_(4.5)
def room(wall,wain,floor=('#8f6238','#7a5230')):
    wl=mat('pl',*wall,2);wd=mat('flr',*floor,4,(1,6,1));tr=mat('ltr','#7a5434','#64432a',4);wn=mat('wn',*wain,3);box(8,9,.1,wd,(0,1,-.05));box(8,.12,4.2,wl,(0,5.6,2.1));[box(.12,9,4.2,wl,(sx*3.6,1,2.1)) for sx in(-1,1)];box(8,.16,1.1,wn,(0,5.52,.55));box(8,.2,.09,tr,(0,5.48,1.12));[box(.16,9,1.1,wn,(sx*3.54,1,.55)) for sx in(-1,1)];box(8,10,.1,wl,(0,1,4.22));return wl,wd,tr,wn
def amb(c,e):ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=e
def shop():
    wl,wd,tr,wn=room(('#efe3c8','#e2d3b2'),('#4f8f8a','#437d78'))
    box(3.6,.75,.86,mat('ctr','#a9743a','#8a5a2c',3,(1,1,6)),(0,3.0,.43));box(3.8,.88,.08,mat('ct2','#c98f52','#b07a40',3,(6,1,1)),(0,3.0,.90))
    cs=[mat('g%d'%i,a) for i,a in enumerate(('#d8432f','#3f7fa5','#d9a23a','#4f9a5a','#c56a8a','#efe6d0'))]
    for z in(1.45,2.05,2.65):
        box(3.0,.34,.06,tr,(-1.6,5.32,z));x=-2.95
        while x<-.25:
            w=R.uniform(.13,.24);h=R.uniform(.22,.42);m=R.choice(cs)
            (cyl(x+w/2,5.28,z+.03,w/2,h,m,14) if R.random()<.5 else box(w*.95,.2,h,m,(x+w/2,5.28,z+.03+h/2)));x+=w+.03
    # window to the sea
    box(1.7,.1,1.5,tr,(1.6,5.52,2.1));box(1.5,.14,.62,emit('sk','#bfe4ff',1.5),(1.6,5.50,2.48));box(1.5,.15,.42,emit('se','#4fa9d0',1.1),(1.6,5.50,1.98));box(1.5,.16,.32,emit('gr','#6fb84f',1.0),(1.6,5.50,1.62));box(.05,.2,1.4,tr,(1.6,5.47,2.1));box(1.5,.2,.05,tr,(1.6,5.47,2.2))
    for sx in(-1,1):
        for z in range(5):box(.10,.12,1.7,mat('crt','#f0e2c0'),(1.6+sx*(.78+.05*z),5.42-.02*(z%2),2.1))
    cyl(-2.6,3.6,0,.34,.7,mat('brl','#9a6a42','#7a4f2e',3,(1,1,5)),18,.30);ball(-2.6,3.6,.75,.26,mat('ap','#d8432f'),.5)
    lamp(-.3,.4,3.4,230,(1,.90,.74),.5);lamp(1.6,4.6,2.6,60,(.8,.92,1),.4);lamp(0,2.2,3.6,90,(1,.9,.75),.4);amb((.75,.78,.9),.6)
def court():
    wl,wd,tr,wn=room(('#d8c9ac','#c9b896'),('#7a4a2c','#643a22'),('#7a5230','#66431f'));dk=mat('dkw','#8a5230','#6f3f24',3,(1,1,5));lt=mat('dk2','#a5683c','#8a5230',3,(6,1,1))
    box(3.4,1.0,1.42,dk,(.1,4.7,.71));box(3.6,1.1,.10,lt,(.1,4.66,1.46));[box(.72,.06,.85,lt,(.1+q,4.18,.70)) for q in(-1.2,-.4,.4,1.2)];[box(.56,.08,.69,dk,(.1+q,4.17,.70)) for q in(-1.2,-.4,.4,1.2)]
    box(1.5,.2,2.2,mat('velv','#8f2432','#7a1d2a'),(.1,5.42,2.6));box(1.7,.16,2.4,lt,(.1,5.47,2.6))
    # the dock rail on the left, a table on the right
    for x in np.linspace(-1.30,-.10,7):cyl(x,2.62,0,.035,.86,lt,8)
    box(1.35,.12,.08,lt,(-.70,2.62,.90));box(1.35,.12,.10,lt,(-.70,2.62,.10))
    box(1.2,.7,.08,lt,(1.25,3.0,.80));[box(.08,.08,.78,dk,(1.25+sx*.52,3.0+sy*.28,.39)) for sx in(-1,1) for sy in(-1,1)]
    for sx in(-1,1):box(.95,.1,1.9,tr,(sx*2.35,5.52,2.5));box(.80,.14,1.75,emit('win','#dcefff',1.4),(sx*2.35,5.50,2.5));box(.05,.18,1.75,tr,(sx*2.35,5.47,2.5));[box(.8,.18,.05,tr,(sx*2.35,5.47,2.5+q)) for q in(-.3,.3)]
    for sx in(-1,1):box(.9,1.6,.08,lt,(sx*2.6,2.0,.48));box(.12,1.6,.9,dk,(sx*3.0,2.0,.5))
    gd=mat('gd','#ffd23f','#e0b030',4);ball(.1,5.28,2.75,.34,gd,1.);[box(.05,.05,.95,gd,(.1+.0,5.26,2.75),0,0,a) for a in np.linspace(0,math.pi,9)[:-1]]
    lamp(0,.2,3.6,250,(1,.88,.70),.5);lamp(.1,3.6,3.7,110,(1,.88,.7),.4);lamp(-2,3.2,3.2,50,(.85,.92,1),.4);amb((.72,.72,.86),.6)
SETS={'cliff':cliff,'isle':isle,'shop':shop,'court':court}
