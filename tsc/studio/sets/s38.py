import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H0,'..','eng'))
from wl import *
from wsets import *
def far_(e=4.6,c=(1,.93,.78)):sun(e,c,(.60,.74,1),1.2)
def roll(y0,a=1.6):return lambda x,y:.03*noise.noise(Vector((x*.3,y*.3,2)))+(a*noise.noise(Vector((x*.05,y*.05,4)))+.05*(y-y0))*min(1,max(0,(y-y0)/10))
def far3():hills(110,24,mat('ph1','#8fd05c','#6cbc4c',.035),2,400,60);hills(160,42,mat('ph2','#b8cc72','#8fbf68',.018),5,500,90);hills(230,66,mat('ph3','#8fb0b8','#b0c8d0',.02),4,600)
def cypress(P,b):
    ts=[]
    for i in range(3):
        r=random.Random(i+50);V=[];F=[];C=[];N=[];tube(V,F,[(0,0,-.1),(0,0,.5),(0,0,1.0)],[.13,.10,.08],7);nb=len(F);C=[(1,1,1,1)]*len(V);N=[(0,-1,.2)]*len(V)
        for _ in range(1500):
            z=.45+6.0*r.random();q=(z-.45)/6.0;R0=.72*math.sin(min(1,q*3.2+.25)*math.pi/2)*(1-q)**.62+.03;a=r.uniform(0,6.283);p=np.array([R0*math.cos(a),R0*math.sin(a),z]);o=(math.cos(a)*.8,math.sin(a)*.8,.45);leaf(V,F,C,N,r,p,o,r.uniform(.15,.26),['#2f7a34','#256a2c','#3f9040','#4fa348'],np.array([0,0,z-.4]))
        ts.append(mesh('cyp%d'%i,V,F,[mat('bark','#8a5a3a','#5d3a2a',2.2,(3,3,.35)),mat('leaf','#ffffff',vcol=True,rand=.22,trans=.3)],[0]*nb+[1]*(len(F)-nb),C,N,True))
    for i,(x,y,s) in enumerate(P):put(ts[i%3],(x,y,b(x,y)-.05),i*1.3,s)
def arch(x,y,z,w,h,m,rz=0):
    """flat round-topped panel facing -y"""
    n=9;V=[(x-w/2,y,z),(x-w/2,y,z+h-w/2)]+[(x-w/2*math.cos(a),y,z+h-w/2+w/2*math.sin(a)) for a in np.linspace(0,math.pi,n)[1:-1]]+[(x+w/2,y,z+h-w/2),(x+w/2,y,z)];put(mesh('ar',V,[tuple(range(len(V)))[::-1]],[m],smooth=False))
def duomo(x,y,rz,s=1):
    """white marble church front at -y"""
    with grab() as g:
        mw=mat('mar','#fff6e6','#f3e6cc',2);ms=mat('mstr','#c9d0d0','#b5bebe',2);sh=mat('msh','#c2a67c','#ad9069',2);rf=mat('mrf','#b8a890','#a08f76',4);go=mat('gold','#e8b83a');dr=mat('mdr','#7a5232','#5e3c22',3)
        box(9,14,5.4,mw,(0,7,2.7));box(5.2,14,9.2,mw,(0,7,4.6))
        for z in np.arange(.5,5.3,.8):box(9.05,.06,.14,ms,(0,-.02,z))
        put(mesh('dg',[(-2.6,0,9.2),(2.6,0,9.2),(0,0,10.9),(-2.6,14,9.2),(2.6,14,9.2),(0,14,10.9)],[(0,1,2),(0,2,5,3),(1,4,5,2)],[mw]))
        for sd in(-1,1):put(mesh('sr',[(sd*4.7,-.2,5.4),(sd*4.7,14,5.4),(sd*2.6,14,7.0),(sd*2.6,-.2,7.0)],[(0,1,2,3)],[rf]));put(mesh('sf',[(sd*4.5,-.0,5.4),(sd*2.6,-.0,5.4),(sd*2.6,-.0,6.95)],[(0,1,2)],[mw]));put(mesh('nr',[(sd*2.9,-.3,9.1),(sd*2.9,14.2,9.1),(0,14.2,11.1),(0,-.3,11.1)],[(0,1,2,3)],[rf]))
        for q in np.arange(-3.9,4.0,1.3):arch(q,-.06,.25,1.02,3.9,sh if abs(q)>.1 and abs(abs(q)-2.6)>.1 else dr);
        for q in np.linspace(-4.4,4.4,8):cyl(q,-.12,0,.10,4.2,mw,10)
        box(9.3,.5,.22,mw,(0,-.05,4.6))
        for z,L in((5.6,2.3),(7.2,2.3),(8.7,1.3)):
            box(2*L+.5,.4,.14,mw,(0,-.05,z-.12))
            for q in np.arange(-L,L+.01,.58):arch(q,-.05,z,.40,1.05,sh);cyl(q+.29,-.14,z,.05,.9,mw,8)
        cyl(0,8,9.0,2.2,1.4,mw,20);[arch(q,5.75,9.2,.36,.9,sh) for q in(-1.2,-.6,0,.6,1.2)]
        V=[];F=[];n,m_=20,7
        for j in range(m_+1):
            a=j/m_*math.pi/2
            for i in range(n):b=i*2*math.pi/n;V.append((2.4*math.cos(a)*math.cos(b),8+2.4*math.cos(a)*math.sin(b),10.4+2.7*math.sin(a)))
        for j in range(m_):F+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
        put(mesh('dome',V,F,[rf],smooth=True));ball(0,8,13.3,.28,go)
    place(g.objs,x,y,rz,s)
def bapt(x,y,s=1):
    with grab() as g:
        mw=mat('mar','#fff6e6','#f3e6cc',2);sh=mat('msh','#c2a67c','#ad9069',2);rf=mat('brfd','#c87050','#b05a3c',4);go=mat('gold','#e8b83a')
        cyl(0,0,0,3.2,3.6,mw,32);cyl(0,0,3.6,3.4,.22,mw,32);cyl(0,0,3.8,2.95,2.2,mw,32);cyl(0,0,6.0,3.1,.2,mw,32)
        for z,r,h,n in((.3,3.24,2.7,20),(4.1,3.0,1.4,28)):
            for i in range(n):
                a=i*2*math.pi/n;w=2*math.pi*r/n*.68;m=8;c_,s_=math.cos(a),math.sin(a);P=[(-w/2,z),(-w/2,z+h-w/2)]+[(-w/2*math.cos(b),z+h-w/2+w/2*math.sin(b)) for b in np.linspace(0,math.pi,m)[1:-1]]+[(w/2,z+h-w/2),(w/2,z)];V=[(c_*r-s_*u,s_*r+c_*u,v) for u,v in P];put(mesh('ba',V,[tuple(range(len(V)))],[sh],smooth=False))
        V=[];F=[];n,m_=32,9
        for j in range(m_+1):
            a=j/m_*math.pi/2;r=2.95*math.cos(a)**.9
            for i in range(n):b=i*2*math.pi/n;V.append((r*math.cos(b),r*math.sin(b),6.1+3.6*math.sin(a)))
        for j in range(m_):F+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
        put(mesh('bd',V,F,[rf],smooth=True));cyl(0,0,9.6,.35,.5,mw,12);ball(0,0,10.3,.25,go)
    place(g.objs,x,y,0,s)
def citywall(y,x0,x1,h=2.4):
    bk=bw('cwb','#d8a070','#c48a5a','#ecd2ac','xz',.62,.24,.02);tp=mat('cwt','#d8a070','#c48a5a',3);box(x1-x0,.6,h,bk,((x0+x1)/2,y,h/2));[box(.62,.62,.55,tp,(q,y,h+.27)) for q in np.arange(x0+.4,x1,1.15)]
def lawn(rej,b,n=15000,sx=5.4,fl=260,size=.66,cut=True):
    meadow(rej,b,n,fl,size=size,tall=.05,sx=sx,c=('#55bb42','#74d055'))
def piazza():
    b=roll(44,1.0);px=lambda y:3.6+.0*y;rej=lambda x,y:(2.75<x<4.35) or (17.6<y<19.2) or (x*x+(y-12.6)**2<1.15**2)
    lawn(rej,b,16500,5.8,420,.70);pv=mat('pvm','#efe2c8','#dccba8',1.6);path_([(3.55,y) for y in np.linspace(-10,40,40)],1.55,pv,.05);path_([(x,18.4) for x in np.linspace(-40,40,40)],1.5,pv,.055)
    # stone ring at the foot of the tower
    st=mat('ring','#e6d6b4','#d2bf98',3)
    n=36;V=[]
    for i in range(n):a=i*2*math.pi/n;V+=[(1.55*math.cos(a),12.6+1.35*math.sin(a),.07),(1.05*math.cos(a),12.6+.9*math.sin(a),.07)]
    put(mesh('rg',V,[(2*i,(2*i+2)%(2*n),(2*i+3)%(2*n),2*i+1) for i in range(n)],[st]))
    # flower beds
    fl=[flower(90+i,q,.40) for i,q in enumerate(('#ff5f6f','#ffd23f','#ffffff','#ff9ac0'))]
    for _ in range(520):a=R.uniform(0,6.283);r=R.uniform(1.7,2.25);put(R.choice(fl),(r*math.cos(a),12.6+r*.92*math.sin(a),0),R.uniform(0,6),R.uniform(.8,1.3))
    duomo(9.6,25,-.30,1.0);bapt(-10.5,30,1.05);citywall(43,-60,60)
    cypress([(-4.6,24,1.),(-6.2,25.2,.9),(3.0,36,1.1),(1.6,37,1.),(-15.5,22,1.15),(16.5,20,1.1),(-3.2,38,1.05),(-19,30,1.1)],b)
    trees([(-14,48),(-6,50),(4,49),(12,51),(20,48),(-24,50)],b,40,TP,(6,8),(56,110));bushes([(-5.4,17.0),(-7.0,17.1),(6.4,17.0),(-8.6,17.0)],.8,.5);far3();far_()
def purana():
    b=roll(24,1.4);rej=lambda x,y:(x*x+((y-9.6)*.9)**2<1.25**2) or (abs(x+2.6-.12*(y-8))<.5 and y>7.5)
    lawn(rej,b,15500,5.4,620,.82);so=mat('soil1','#c79a68','#b08452',1.5);n=30;put(mesh('sp',[(1.35*math.cos(a)*(1+.08*math.sin(5*a)),9.6+1.35*math.sin(a),.035) for a in np.linspace(0,6.283,n,endpoint=False)],[tuple(range(n))],[so]));path_([(-2.6+.12*(y-8),y) for y in np.linspace(7.6,40,40)],.95,so,.04)
    wd=mat('wdk','#c48f55','#a06f3a',4,(1,1,5));mw=mat('mar','#fff6e6','#f3e6cc',2)
    # treadwheel crane
    x,y=2.9,11.6;[box(.16,.16,4.6,wd,(x+q,y,2.3),0,0,-q*.10) for q in(-.7,.7)];box(1.8,.14,.14,wd,(x,y,1.7));box(3.4,.16,.18,wd,(x-1.05,y,4.65),0,0,.10)
    for i in range(16):a=i*math.pi/8;box(.44,.40,.07,wd,(x+.95*math.cos(a),y+.35,1.7+.95*math.sin(a)),0,0,math.pi/2-a)
    for i in range(4):box(1.85,.06,.06,wd,(x,y+.15,1.7),0,0,i*math.pi/4)
    rp=mat('rope','#e8d6aa');box(.035,.035,2.4,rp,(x-2.55,y,3.55)) if False else None
    # marble blocks and carts
    for q in((-1.75,8.2,.0),(-2.15,8.8,.4),(-1.85,8.45,.45),(1.9,8.3,.2),(2.35,8.9,-.2),(3.4,9.4,.5)):box(.62,.44,.40,mw,(q[0],q[1],.20 if q[2]!=.45 else .60),q[2])
    [cyl(-3.6+.42*j,10.4,0,.15,1.5,mw,14) for j in range(3)]
    # huts and village
    th=mat('thatch','#dcb45e','#bf9340',7,(1,1,5));pl=mat('plas','#f6e4c0','#e6cf9f',2)
    place(gable(5,3.6,2.1,1.9,pl,th,wd,over=.5,door='#7a4a2c',win=(-1.6,1.6)),-7.6,19,.35);place(gable(4.4,3.4,2.0,1.8,pl,th,wd,over=.5,door='#7a4a2c',win=(1.4,)),8.2,20.5,-.4);place(gable(4.2,3.2,2.0,1.8,pl,th,wd,over=.5,door='#7a4a2c',win=(-1.4,)),-1.5,27,.1)
    fence(-6,14.2,-3.0,14.2,.9,wd,'rail');fence(4.2,14.4,10,14.4,.9,wd,'rail')
    cypress([(-4.9,21,1.),(5.0,23,1.1),(12,24,1.1),(-11.5,24,1.05),(3.2,31,1.)],b);trees([(-10,16),(10.5,17),(-14,26),(15,28),(5.5,34)],b,44,TP,(6,8));bushes([(-4.6,14.8),(6.0,15.2)],.9);far3();far_()
def kata():
    b=roll(30,1.2);YF=6.55
    ground(170,130,-85,YF,85,65,b,mat('gg','#55bb42','#74d055',.30));g=[grass(i,54,.32,(.09,.22),GP,.012) for i in range(5)];n=0
    while n<8200:
        x,y=R.gauss(0,5.6),YF+.1+17*R.random()**1.5
        if abs(x)<1.0 and y<7.9:continue
        n+=1;put(R.choice(g),(x,y,b(x,y)),R.uniform(0,6),R.uniform(.7,1.3))
    fl=[flower(90+i,q,.32) for i,q in enumerate(('#ffffff','#ffd23f','#ff7f9a','#b98af0'))]
    for _ in range(420):
        x,y=R.gauss(0,5.6),R.uniform(YF+.2,22)
        if abs(x)>1.1 or y>8:put(R.choice(fl),(x,y,b(x,y)),R.uniform(0,6),R.uniform(.8,1.3))
    # vertical cut: wavy layers
    LY=[(0,-.34,'#6b4630','#5a3825'),(-.34,-1.02,'#a87848','#936536'),(-1.02,-2.55,'#c49a72','#b48a62'),(-2.55,-3.6,'#d9bc84','#c8a868'),(-3.6,-6.5,'#8f7a66','#7d6954')];xs=np.linspace(-9,9,80)
    f=lambda x,z:z+(0 if z==0 else .07*math.sin(x*1.3+z*2)+.04*math.sin(x*3.1+z))
    for i,(a,c,c1,c2) in enumerate(LY):
        V=[];yy=YF-.0-.03*i
        for x in xs:V+=[(x,yy,f(x,a)),(x,yy,f(x,c)-.02)]
        put(mesh('ly%d'%i,V,[(2*j,2*j+2,2*j+3,2*j+1) for j in range(len(xs)-1)],[mat('lay%d'%i,c1,c2,2.2)]))
    rk=[rock(i,'#a89a86','#8a7c69') for i in range(3)]
    for _ in range(90):
        x,z=R.uniform(-5,5),R.choice([R.uniform(-.95,-.45),R.uniform(-5,-2.7)])
        if abs(x)<.8 and z>-1.2:continue
        put(R.choice(rk),(x,YF-.05,z),R.uniform(0,6),R.uniform(.05,.13))
    # grass lip hanging over the edge
    g=[grass(i,54,.24,(.10,.26),GP,.012) for i in range(5)]
    for x in np.arange(-8,8,.10):
        if abs(x)<.62:continue
        put(R.choice(g),(x,YF+R.uniform(.0,.12),R.uniform(-.03,.01)),R.uniform(0,6),R.uniform(.8,1.25),R.uniform(.0,.35))
    duomo(9.0,26,-.32,1.0);bapt(-9.4,30,1.0);citywall(43,-60,60);cypress([(-4.4,22,1.),(-5.8,23.4,.9),(2.6,34,1.1),(-13,22,1.1),(14,21,1.1)],b);trees([(-14,48),(-6,50),(4,49),(12,51),(20,48),(-24,50)],b,40,TP,(6,8),(56,110));bushes([(-4.2,14),(4.4,14.4)],.8,.5);far3();sun(4.6,(1,.93,.78),(.60,.74,1),1.35)
SETS={'piazza':piazza,'purana':purana,'kata':kata}
