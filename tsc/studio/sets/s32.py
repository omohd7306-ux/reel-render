import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H0,'..','eng'))
from wl import *
from wsets import *
ISL=[(-9.5,16,3.4,2.6),(-4.6,11,2.6,2.0),(-1.0,17,4.2,3.4),(4.6,14,3.2,2.6),(9.6,18,3.0,3.0),(12.5,25,2.6,2.8),(6.6,24,3.6,3.2),(1.0,27,3.6,3.0),(-6.6,24,3.8,3.2),(-12.6,25,2.8,2.6),(-10,34,3.0,2.8),(-3.2,35,3.2,3.2),(4.0,35,3.0,2.8),(10.4,35,3.2,3.0),(0,6.5,2.0,1.4),(7.6,8.2,1.9,1.5),(-10,8.2,1.8,1.4),(1.2,43,3.2,3.0)]
ISL=[(x*.74,y,r*.80,h) for x,y,r,h in ISL]
def far_(e=4.5,c=(1,.94,.82)):sun(e,c,(.60,.74,1),1.2)
def lump(x0,y0,R_,H,seed,z0=0,nu=90,nv=44,sq=.8,tilt=.35):
    """steep island: green top, dark layered cliffs, tilted like the real ones"""
    V=[];F=[];C=[];g1,g2=np.array(lin('#7fd04a')),np.array(lin('#4fa83a'));r1,r2=np.array(lin('#8a7462')),np.array(lin('#5a4c44'));wt=np.array(lin('#ffffff'))
    for j in range(nv+1):
        q=j/nv
        for i in range(nu):
            a=2*math.pi*i/nu;d=(math.cos(a),math.sin(a));n=noise.noise(Vector((d[0]*1.3+seed*3.1,d[1]*1.3,seed)))+.45*noise.noise(Vector((d[0]*3.4+seed,d[1]*3.4,seed*2)));Rr=R_*(1+.42*n)
            u=1-q;x=x0+Rr*u*d[0]*(1.0 if u<.985 else 1.03);y=y0+Rr*u*d[1]*sq;ed=min(1,q/.13);top=.42+.58*(1-u**1.5)+.30*noise.noise(Vector((x*.55/R_*3,y*.55/R_*3,seed)));top*=1+tilt*(d[0]*.6+d[1]*.4)*u
            h=H*top*ed**.55;V.append((x,y,z0-.25+h));cl=1-min(1,max(0,(q-.085)/.03));bn=.5+.5*math.sin(h*9/H*2+n*2);gn=.5+.5*noise.noise(Vector((x*1.3,y*1.3,3)));c=(g1*gn+g2*(1-gn))*(1-cl)+(r1*bn+r2*(1-bn))*cl
            if q<.012:c=wt*.95
            C.append((*c,1))
    for j in range(nv):
        for i in range(nu):a=j*nu+i;b=j*nu+(i+1)%nu;F.append((a,b,b+nu,a+nu))
    put(mesh('isl%d'%seed,V,F,[mat('islm','#ffffff',vcol=True)],None,C,None,True))
def turfhouse(x,y,z,rz,wall='#2f2a2a',s=1.):
    with grab() as g:
        w=mat('th'+wall,wall,None,3,(1,1,5));tr=mat('thw','#ffffff');st=mat('ths','#a8a398','#8c877c',3);L,Wd,h,rh=4.2,2.8,1.7,1.25
        box(L+.1,Wd+.1,.5,st,(0,0,.2));box(L,Wd,h,w,(0,0,.4+h/2));put(mesh('gab',[(-L/2,-Wd/2,h+.4),(-L/2,Wd/2,h+.4),(-L/2,0,h+.4+rh),(L/2,-Wd/2,h+.4),(L/2,Wd/2,h+.4),(L/2,0,h+.4+rh)],[(0,1,2),(3,5,4)],[w]))
        gr=mat('thg','#6cc048','#4f9f36',1.2);a,b=L/2+.22,Wd/2+.28;zz=h+.4-.12
        for sd in(-1,1):put(mesh('rf',[(-a,sd*b,zz+.16),(a,sd*b,zz+.16),(a,0,h+.4+rh+.20),(-a,0,h+.4+rh+.20),(-a,sd*b,zz-.02),(a,sd*b,zz-.02)],[(0,1,2,3),(0,4,5,1)],[gr]))
        gt=[grass(60+i,40,.26,(.10,.26),('#7cd04f','#5fb83f','#9ae066'),.012) for i in range(3)]
        for _ in range(170):
            u,v_=R.uniform(-a,a),R.uniform(-1,1);put(R.choice(gt),(u,v_*b,zz+.16+(h+.4+rh+.04-zz)*(1-abs(v_))),R.uniform(0,6),R.uniform(.7,1.1))
        for q in(-1.2,1.2):box(.72,.08,.62,tr,(q,-Wd/2-.02,1.35));box(.56,.12,.46,mat('thgl','#7fb0c8','#9fcadf',.6),(q,-Wd/2-.02,1.35));box(.05,.16,.46,tr,(q,-Wd/2-.02,1.35))
        box(.72,.10,1.35,mat('thd','#ffffff'),(0,-Wd/2-.02,1.0));box(.35,.35,.7,mat('thc','#8a8f98'),(1.1,0,h+.4+rh+.2))
    place(g.objs,x,y,rz,s,z)
def church(x,y,z,rz):
    with grab() as g:
        w=mat('cw','#ffffff','#eef0f4',3,(1,1,5));rf=mat('crf','#3a4a5c');box(4.4,2.6,2.2,w,(0,0,1.1));put(mesh('cg',[(-2.2,-1.3,2.2),(-2.2,1.3,2.2),(-2.2,0,3.6),(2.2,-1.3,2.2),(2.2,1.3,2.2),(2.2,0,3.6)],[(0,1,2),(3,5,4)],[w]));[put(mesh('cr',[(-2.4,sd*1.5,2.05),(2.4,sd*1.5,2.05),(2.4,0,3.72),(-2.4,0,3.72)],[(0,1,2,3)],[rf])) for sd in(-1,1)]
        box(1.3,1.3,3.6,w,(-2.2,0,1.8));put(mesh('sp',[(-2.95,-.75,3.6),(-1.45,-.75,3.6),(-1.45,.75,3.6),(-2.95,.75,3.6),(-2.2,0,6.0)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[rf]));gl=mat('cgl','#5f8fae');[box(.42,.08,.95,gl,(q,-1.31,1.25)) for q in(-.7,.4,1.5)];box(.6,.08,1.2,mat('cd','#3f7fb5'),(-2.2,-.66,.6))
    place(g.objs,x,y,rz,1,z)
def sea(z,y0=-400,c=('#2f86b8','#4aa4cf')):put(mesh('sea',[(-900,y0,z),(900,y0,z),(900,1200,z),(-900,1200,z)],[(0,1,2,3)],[mat('seam',c[0],c[1],.05,(1,2.6,1))]))
def isle():
    ZS=-7.5
    def f(x,y):
        e=min(1,max(0,(y-11)/14));base=.04*noise.noise(Vector((x*.3,y*.3,2)))+1.1*noise.noise(Vector((x*.06,y*.06,4)))*e
        side=max(0,(abs(x)-9)/16)**1.4*7.5*(1 if x<0 else .75);drop=max(0,(y-30-3*noise.noise(Vector((x*.1,1,1))))/7)**1.5*7;return base+side-drop
    ground(110,90,-55,-30,220,180,lambda x,y:max(ZS-1,f(x,y)),mat('gg','#58b844','#74cc58',.25))
    road=lambda x,y:8.9<y+.0<10.7 and abs(x)<30
    rm=mat('road','#7a8088','#6a7078',1.5);path_([(x,9.8+.12*math.sin(x*.4)) for x in np.linspace(-26,26,60)],1.55,rm,.055);wl_=mat('rln','#ffffff');[path_([(x,9.8+.12*math.sin(x*.4)),(x+.55,9.8+.12*math.sin((x+.55)*.4))],.07,wl_,.062) for x in np.arange(-24,24,1.3)]
    g=[grass(i,54,.32,(.08,.21),('#55b53c','#43a035','#74cc4a','#3a9030','#96de5c'),.012) for i in range(5)];gl=[grass(20+i,34,.24,(.24,.46),('#55b53c','#43a035','#74cc4a','#96de5c'),.012) for i in range(3)];k=0
    while k<13500:
        y=-7+36*R.random()**1.3;x=R.gauss(0,5.6);k+=1
        if 8.98<y<10.62:continue
        if abs(x)<1.8 and 5.6<y<7.5 and R.random()<.45:continue
        put(R.choice(g if R.random()>.09 else gl),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.7,1.3))
    fs=[flower(i+1,q,.28) for i,q in enumerate(('#ffffff','#ffe23f','#ffd23f'))]
    for _ in range(560):
        x,y=R.gauss(0,5.6),R.uniform(-5,28)
        if not 8.9<y<10.7:put(R.choice(fs),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.7,1.2))
    for x,y,rz,c in((-4.4,15.6,.25,'#2f2a2a'),(3.9,18.0,-.18,'#c8432f'),(-8.4,19.4,.4,'#3f6f8a'),(8.6,16.6,-.4,'#2f2a2a'),(6.6,24,-.2,'#f2ead8'),(-11.5,24,.35,'#d8a23a')):turfhouse(x,y,f(x,y)-.1,rz,c)
    church(10.2,22.5,f(10.2,22.5)-.1,-.45);fence(-13,12.6,-1.6,12.6,.85,mat('ff','#c9b08a','#a88c62',3,(1,1,5)),'rail')
    rk=[rock(i,'#9a958c','#7a756c') for i in range(3)];[put(R.choice(rk),(R.choice([-1,1])*R.uniform(3,9),R.uniform(3,14),0),R.uniform(0,6),R.uniform(.10,.32)) for _ in range(22)]
    sea(ZS)
    for i,(x,y,r,h) in enumerate(((-46,120,34,34),(22,150,40,44),(78,130,30,30),(-100,170,42,40),(-6,240,60,52),(130,230,60,50))):lump(x,y,r,h,40+i,ZS,110,46)
    far_(4.5,(1,.95,.85))
def wide():
    sea(0,-200,('#2478b0','#3f9acb'))
    for i,(x,y,r,h) in enumerate(ISL):lump(x,y,r,h,i+1,0,96,46)
    hw=[mat('hw%d'%i,c) for i,c in enumerate(('#c8432f','#ffffff','#2f2a2a','#e8c23a'))];wv=mat('wv','#ffffff')
    for _ in range(420):x,y=R.uniform(-26,26),R.uniform(-14,60);L=R.uniform(.25,.8);put(mesh('wv',[(-L/2,0,.0),(L/2,0,.0),(L*.3,.05,.0),(-L*.3,.05,.0)],[(0,1,2,3)],[wv]),(x,y,.03),R.uniform(-.15,.15))
    far_(4.5,(1,.95,.85))
def fjord():
    sea(0,-60,('#2f8fc0','#54b4da'));lump(-15,26,11,15,3,0,120,60,1.6);lump(16,30,12,17,8,0,120,60,1.6);lump(2,75,22,26,5,0);lump(-30,110,24,24,6,0);wv=mat('wv','#dff4ff')
    for _ in range(520):y=R.uniform(-2,60);x=R.uniform(-1,1)*(3+y*.5);L=R.uniform(.12,.5);put(mesh('wv',[(-L/2,0,.0),(L/2,0,.0),(L*.3,.03,.0),(-L*.3,.03,.0)],[(0,1,2,3)],[wv]),(x,y,.02),R.uniform(-.2,.2))
    far_(4.5,(1,.95,.85))
SETS={'isle':isle,'wide':wide,'fjord':fjord}
