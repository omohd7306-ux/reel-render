import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
GP=('#46a83a','#349432','#66c04a','#2a8030','#84cc58');MP=('#5cba48','#70ca58','#4eac40')
def track(y0,y1,gap=None):
    st=mat('steel','#6d767c','#5a6268',4);wo=mat('slp','#8a6240','#6f4c30',3)
    y=y0
    while y<=y1:
        if not(gap and gap[0]<y<gap[1]):
            for s in(-1,1):box(.07,.07,1.10,st,(s*.24,y,.50),0,0,s*-.42)
            box(.62,.05,.05,st,(0,y,.42));box(1.15,.18,.08,wo,(0,y,.03))
        y+=1.0
    segs=[(y0,y1)] if not gap else [(y0,gap[0]),(gap[1],y1)]
    for a,b in segs:
        box(.09,b-a,.12,st,(0,(a+b)/2,1.0))
        for s in(-1,1):box(.05,b-a,.07,st,(s*.27,(a+b)/2,.40))
def wall_(x0,y0,x1,y1,h=.8):
    ms=[mat('dst%d'%i,c,d,2) for i,(c,d) in enumerate((('#b9b6ab','#9c988c'),('#a8a598','#8b887c'),('#cbc7ba','#aeaa9c')))];L=math.hypot(x1-x0,y1-y0);a=math.atan2(y1-y0,x1-x0)
    for r_ in range(4):
        d=-R.random()*.3
        while d<L:w=R.uniform(.28,.6);q=(d+w/2)/L;box(w*.96,.36,h/4*.95,R.choice(ms),(x0+(x1-x0)*q,y0+(y1-y0)*q,h/4*(r_+.5)),a+R.uniform(-.03,.03));d+=w
def thatch(x,y,rz=0,s=1,door='#c8402f'):
    n0=[];wh=mat('lime','#fbf7ea','#efe8d4',2);th=mat('thatch','#d9b45c','#b98f3c',4,(1,1,5));n0+=[box(7,4,2.5,wh,(0,0,1.25))]
    V=[(-3.8,-2.5,2.35),(3.8,-2.5,2.35),(3.8,2.5,2.35),(-3.8,2.5,2.35),(-3.4,0,4.5),(3.4,0,4.5)];n0.append(put(mesh('thr',V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],[th])))
    gl=mat('glass','#4f6a78','#6d8894',.6);tr=mat('trm','#3f7fb5');n0+=[box(1,.2,1.95,mat('dr'+door,door),(0,-2.0,.98))]
    for q in(-2.1,2.1):n0+=[box(1.05,.14,1.0,tr,(q,-2.0,1.35)),box(.82,.2,.78,gl,(q,-2.0,1.35)),box(.05,.24,.78,tr,(q,-2.0,1.35)),box(.82,.24,.05,tr,(q,-2.0,1.35))]
    n0+=[box(.7,.7,1.3,wh,(-2.9,0,4.7)),box(.7,.7,1.3,wh,(2.9,0,4.7))];M=Matrix.Translation((x,y,0))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(s,4);bpy.context.view_layer.update()
    for o in n0:o.matrix_world=M@o.matrix_world
def base(cross=False):
    bump=lambda x,y:0 if abs(x)<7 else .05*(abs(x)-7)+1.1*noise.noise(Vector((x*.03,y*.03,1)))*min(1,(abs(x)-7)/9)
    ground(170,170,-85,-40,85,85,bump,mat('gg','#4fae40','#6cc452',.30))
    g=[grass(i,54,.32,(.10,.26),GP,.012) for i in range(5)];gl=[grass(20+i,34,.24,(.28,.55),GP,.012) for i in range(3)];n=0
    def bad(x,y):return (abs(x)<.62) or (cross and abs(y-9)<1.5) or (not cross and 1.25<x<3.6 and 4.6<y<14.4)
    while n<8800:
        y=-8+38*R.random()**1.25;x=R.gauss(0,4.6)
        if bad(x,y):continue
        put(R.choice(g if R.random()<.82 else gl),(x,y,bump(x,y)),R.uniform(0,6),R.uniform(.7,1.3));n+=1
    fl=[flower(1,'#ffffff',.30),flower(2,'#ffd23f',.28),flower(3,'#ff7f9a',.32),flower(4,'#b98af0',.30)]
    for _ in range(620):
        x,y=R.gauss(0,5),R.uniform(-6,30)
        if not bad(x,y):put(R.choice(fl),(x,y,bump(x,y)),R.uniform(0,6),R.uniform(.7,1.2))
    put(mesh('bal',[(-.62,-30,.012),(.62,-30,.012),(.62,90,.012),(-.62,90,.012)],[(0,1,2,3)],[mat('ballast','#b5a68c','#998a70',5)]))
    pb=[rock(i,'#c2b6a0','#a2967f') for i in range(3)]
    for _ in range(420):put(R.choice(pb),(R.uniform(-.62,.62),R.uniform(-4,24),0),R.uniform(0,6),R.uniform(.03,.07))
    track(-28,80,(7.5,10.5) if cross else None)
    for x0,y0,x1,y1 in((-7.5,3,-7.5,30),(-26,17,-7.6,17),(9,20,30,22),(9,2,9,40),(-30,33,-7.6,34)):wall_(x0,y0,x1,y1)
    ts=[tree(i,R.uniform(7,9),.32,.33,14,115,1.45,.42,['#3f9a34','#2f8228','#5cb048','#2a7030','#7cc452']) for i in range(4)]
    for x,y in((-10.5,23),(12.5,26),(-16,12),(15,13),(-13,38),(14,41),(-22,26),(24,31),(7.2,33),(-5.6,45)):put(R.choice(ts),(x,y,bump(x,y)-.1),R.uniform(0,6),R.uniform(.8,1.15))
    for _ in range(44):x,y=R.choice([-1,1])*R.uniform(10,70),R.uniform(50,110);put(R.choice(ts),(x,y,bump(x,y)),R.uniform(0,6),R.uniform(.9,1.3))
    thatch(-13.5,27.5,.35);thatch(17.5,33,-.4,1.,'#3f7a5a')
    hills(125,30,mat('farhill','#5fb052','#7fc468',.05),2,400);hills(215,62,mat('farhill2','#6fa39f','#88b7b4',.02),4,600);sun(4.6,(1,.94,.80),(.60,.74,1),1.2)
def glen():
    base();st=mat('plat','#cfc6b2','#b5ab96',2);tr=mat('trim','#f5ecd6');gr=mat('sgreen','#3f7a5a','#34684c',2);wd=mat('wd','#a9743a','#8a5a2c',3,(1,6,1))
    # low platform beside the line, a green station hut, bench, lamps, crates
    box(2.3,9.6,.34,st,(2.42,9.5,.17));box(.16,9.6,.06,tr,(1.34,9.5,.36))
    box(2.4,3.4,2.5,mat('lime2','#fbf3dc','#efe4c4',2),(5.1,10.8,1.25));box(.12,1.0,1.9,gr,(3.88,10.1,1.2));box(.12,1.1,1.0,tr,(3.88,11.6,1.6));box(.16,.9,.8,mat('glass','#4f6a78','#6d8894',.6),(3.86,11.6,1.6))
    V=[(3.3,8.8,2.45),(6.6,8.8,2.45),(6.6,12.8,2.45),(3.3,12.8,2.45),(4.95,8.8,3.7),(4.95,12.8,3.7)];put(mesh('rfs',V,[(0,4,5,3),(1,2,5,4),(0,1,4),(2,3,5)],[mat('slate','#66707c','#4f5863',1.4,(1,8,1))]))
    for i in range(12):box(.06,.05,.30,tr,(3.32,8.95+i*.34,2.36))
    for y in(5.4,13.6):cyl(3.2,y,.34,.045,2.3,gr,8);box(.26,.26,.36,tr,(3.2,y,2.78));ball(3.2,y,2.78,.11,emit('lamp','#ffe9a0',2.))
    box(.42,1.5,.07,wd,(3.2,12.4,.80));[box(.36,.07,.45,gr,(3.2,12.4+q,.56)) for q in(-.6,.6)];box(.06,1.5,.42,wd,(3.42,12.4,1.05))
    for x,y,s in((3.1,7.0,.55),(3.2,7.6,.45),(3.1,7.05,.0)):s and box(s,s,s,mat('crate','#b98548','#9a6b36',2,(1,7,1)),(x,y,.34+s/2),.2)
def cross():
    base(True);rd=mat('road','#cdb48a','#b59a6e',.8);put(mesh('road',[(-40,7.6,.016),(40,7.6,.016),(40,10.4,.016),(-40,10.4,.016)],[(0,1,2,3)],[rd]))
    pb=[rock(i,'#d8c7a8','#b8a486') for i in range(3)]
    for _ in range(150):put(R.choice(pb),(R.uniform(-12,12),R.uniform(7.7,10.3),0),R.uniform(0,6),R.uniform(.03,.08))
    w=mat('trim','#f5ecd6');rr=mat('red','#d8343a')
    for x in(-2.2,2.2):
        for y in(7.2,10.8):cyl(x,y,0,.09,2.7,w,10);ball(x,y,2.78,.14,rr);[cyl(x,y,.5+q,.095,.25,rr,10) for q in(0,.6,1.2,1.8)]
def sand():
    f=lambda x,y:(.0 if abs(x)<4 and y<13 else .9*max(0,min(1,(math.hypot(x,max(0,y-9))-4)/10))*(1+noise.noise(Vector((x*.07,y*.07,3)))))+.03*math.sin(y*5+x*1.2+3*noise.noise(Vector((x*.3,y*.3,0))))
    ground(120,110,-60,-14,170,150,f,mat('sand','#ecc883','#dfb56a',.4))
    rk=[rock(i,'#c99a62','#a87a48') for i in range(4)]
    for _ in range(60):x,y=R.gauss(0,12),R.uniform(2,40);abs(x)>2.2 and put(R.choice(rk),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.06,.5))
    tf=[grass(i,40,.22,(.25,.6),('#a8a04a','#c2b45a','#8a8a3c'),.012) for i in range(3)]
    for _ in range(90):x,y=R.gauss(0,8),R.uniform(3,30);put(R.choice(tf),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.7,1.3))
    def palm(seed,h):
        r=random.Random(seed);V=[];F=[];lean=r.uniform(-.9,.9);P=[(lean*(q**2),.2*q,h*q) for q in np.linspace(0,1,9)];tube(V,F,P,list(np.linspace(.20,.11,9)),9);nb=len(F);C=[(1,1,1,1)]*len(V);N=[(math.cos(i),math.sin(i),.2) for i in range(len(V))];top=np.array(P[-1])
        for i in range(15):
            a=i*2.4;u=r.uniform(.1,.7);d=np.array([math.cos(a),math.sin(a),0]);s=np.array([-d[1],d[0],0])
            for q in np.linspace(.08,1,17):
                p=top+d*2.6*q+np.array([0,0,1.5*u*q-1.9*q*q]);w=.62*math.sin(math.pi*min(1,q*.9+.08))
                for sd in(-1,1):b=len(V);e=p+s*sd*w+d*.22+np.array([0,0,-.26]);V+=[p,p+d*.13,e];F.append((b,b+1,b+2));C+=[leafcol(r,['#4f9a3a','#6ab54a','#3f8432'])]*3;N+=[(d[0]*.2,d[1]*.2,1)]*3
        return mesh('plm%d'%seed,V,F,[mat('ptr','#a87a4a','#8a5f36',3,(1,1,7)),mat('leaf','#ffffff',vcol=True,rand=.2,trans=.3)],[0]*nb+[1]*(len(F)-nb),C,N,True)
    pm=[palm(i,4.6+i*.5) for i in range(4)]
    for x,y in((-4.8,15),(-3.6,16.5),(5.2,16),(6.6,18),(-8,22),(9,25),(3.4,21)):put(R.choice(pm),(x,y,f(x,y)-.1),R.uniform(0,6),R.uniform(.85,1.15))
    # low white town far away
    wh=mat('adobe','#f6ead0','#e6d6b2',1.5);dk=mat('dk2','#5a4632')
    for i in range(16):x=-22+i*3+R.uniform(-.8,.8);h=R.uniform(2,4.6);y=R.uniform(44,50);z=f(x,y);box(3,3,h,wh,(x,y,z+h/2));box(.6,.1,.9,dk,(x+R.uniform(-.8,.8),y-1.52,z+h*.6))
    for x in(-8,10):h=8;cyl(x,47,f(x,47),.7,h,wh,12);ball(x,47,f(x,47)+h,.8,wh,1.1)
    hills(90,13,mat('dune','#e2ba72','#d3a65c',.04),6,300,60);sun(3.9,(1,.90,.70),(.66,.72,.95),1.0)
SETS={'glen':glen,'cross':cross,'sand':sand}
