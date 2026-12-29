import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
import types
_w27=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'s27.py')).read()
exec(_w27[_w27.index('def blade('):_w27.index('def sav()')])
def far_(e=4.5,c=(1,.94,.82)):sun(e,c,(.60,.74,1),1.2)
def lawn():
    b=lambda x,y:.03*noise.noise(Vector((x*.3,y*.3,2)))+(1.2*noise.noise(Vector((x*.05,y*.05,4)))+.05*(y-20))*min(1,max(0,(y-20)/10))
    cutm=lambda x,y:abs(x)<.42 and y>5.4
    meadow(lambda x,y:(abs(x)<1.5 and 5.6<y<7.5 and R.random()<.5) or cutm(x,y) or (abs(x)<1.1 and 3.6<y<5.2 and R.random()<.75) or (abs(x)<3.4 and 14.2<y<19),b,12000,420,size=.80,tall=.10,sx=4.6)
    g=[grass(40+i,50,.30,(.03,.07),('#8fd858','#7cc848','#a5e46a'),.012) for i in range(3)]
    for _ in range(900):x,y=R.uniform(-.45,.45),R.uniform(5.4,14);put(R.choice(g),(x,y,b(x,y)),R.uniform(0,6),R.uniform(.8,1.2))
    place(gable(6.4,4.2,2.9,1.9,mat('hw','#ffe9b8','#f2d59a',2),mat('hr','#d8583f','#b8432e',4),mat('ht','#ffffff'),chim=1.6,door='#3f8f8a',win=(-2.0,2.0),porch=1.2),.6,17.0,0,1.1)
    fence(-12,13.6,-3.6,13.6,1.0,mat('wf','#fdf8ee','#ece4d0',3));fence(4.8,13.6,13,13.6,1.0,mat('wf','#fdf8ee','#ece4d0',3))
    path_([(1.9+.2*math.sin(y*.6),y) for y in np.linspace(3,14.4,20)][10:],1.0,mat('pth','#ead9b0','#d4bd8a',2),.05)
    bushes([(-3.2,14.6),(4.6,14.4),(-4.6,14.8),(-7.4,12.6),(7.6,12.4)],1.1);fl=[flower(80+i,q,.6) for i,q in enumerate(('#ff6f91','#ffd23f','#ffffff','#b98af0'))]
    for _ in range(150):x=R.choice([-1,1])*R.uniform(3.4,8.5);y=R.uniform(12.2,13.3);put(R.choice(fl),(x,y,b(x,y)),R.uniform(0,6),R.uniform(.8,1.3))
    trees([(-7.5,18),(8.5,19),(-12,22),(13,24),(-3,30),(6,31)],b,44,TP,(6,8));horizon();far_()
def gmac(n=5200,hero=430,bad=lambda x,y:False,y0=-3,flw=1,cpt=2.2):
    f=lambda x,y:.03*noise.noise(Vector((x*.7,y*.7,0)))+.35*noise.noise(Vector((x*.13,y*.13,4)))*min(1,max(0,(abs(x)-2.2)/4))
    ground(170,170,-60,-22,170,170,f,mat('soil','#4f9a34','#3f8428',.8))
    g1=[grass(i,16,.34,(.12,.34),('#4fae35','#3c9628','#74c844','#9ad455'),.030) for i in range(6)];g2=[grass(20+i,12,.36,(.5,1.1),('#4aa632','#378c26','#6cc040','#a6d85a'),.045) for i in range(6)]
    for _ in range(n):
        x,y=R.gauss(0,5.2),R.uniform(y0,26)
        if bad(x,y):
            put(R.choice(g1),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.30,.6));continue
        put(R.choice(g1 if R.random()<.55 else g2),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.7,1.25))
    G_=[blade(arc(0,0,R.uniform(2.0,5.6),R.gauss(0,.9),R.gauss(0,.5)),R.uniform(.07,.15),PG[i%4]) for i in range(16)];k=0
    while k<hero:
        x,y=R.gauss(0,6.5),R.uniform(1.5,30)
        if bad(x,y) or (abs(x)<3.2 and y<5.2) or (abs(x)<2.0 and y<8.4):continue
        for _ in range(R.randint(2,5)):put(R.choice(G_),(x+R.gauss(0,.16),y+R.gauss(0,.16),f(x,y)-.05),R.uniform(0,6),R.uniform(.7,1.15))
        k+=1
    if flw:
        pt=[mat('pt%d'%i,a,b,3) for i,(a,b) in enumerate((('#ffffff','#e8e8f4'),('#ffd23f','#f0b42a'),('#ff9fb5','#f57f9a')))];ct=mat('ctr','#ffcf3f','#e0a020',20);st=mat('stm','#6fb045','#549232',3)
        for x,y,h,r,mi in((-3.0,8.6,3.0,.60,0),(3.2,9.4,3.5,.62,2),(-1.6,13,4.4,.7,1),(5.2,11,3.8,.66,0),(-5.4,10.4,3.4,.62,2),(2.0,16,5.2,.8,0)):
            z=f(x,y);V=[];F=[];tx,ty=x+R.uniform(-.3,.3),y+R.uniform(-.2,.1);tube(V,F,[(x,y,z),((x+tx)/2+.05,(y+ty)/2,z+h*.55),(tx,ty,z+h)],[.05,.04,.035],8);put(mesh('fs',V,F,[st],smooth=True));n_=11
            for i in range(n_):
                a=i*2*math.pi/n_;d=np.array([math.cos(a),-.45,math.sin(a)]);d/=np.linalg.norm(d);s=np.array([-math.sin(a),0,math.cos(a)]);o=np.array([tx,ty,z+h]);put(mesh('pe',[o+d*r*.12,o+d*r*.55+s*r*.20,o+d*r*.95+s*r*.14,o+d*r*1.04,o+d*r*.95-s*r*.14,o+d*r*.55-s*r*.20],[(0,1,2,3,4,5)],[pt[mi]]))
            ball(tx,ty-.06,z+h,r*.28,ct,.7)
    return f
def blad():
    gmac(6400,520,lambda x,y:abs(x)<2.0 and 0<y<7.6);trees([(-14,34),(12,38),(0,52),(24,46),(-26,48)],lambda x,y:0,30,TP,(9,12));horizon();far_(4.7,(1,.93,.78))
def tleaf(L,Wd,nu=40,nv=14,droop=.25,cup=.10,wav=.05,seed=0,pal=('#6cc048','#4fa234','#bfe68a'),flat=0,holes=0):
    """broad tobacco leaf along +x from the stem, smooth, veins painted per vertex"""
    V=[];F=[];C=[];c0,c1,cv=[np.array(lin(q)) for q in pal];wf=lambda u:max(0,math.sin(math.pi*min(1,u**.72)))**.8*(1-.15*u)
    for i in range(nu+1):
        u=i/nu
        for j in range(nv+1):
            v=2*j/nv-1;w=Wd/2*wf(u)+.012*L;y=v*w*(1+.03*math.sin(u*40+seed));zz=-droop*L*u*u*(1-flat)+cup*Wd*abs(v)**1.6*(1-flat*.6)+wav*Wd*math.sin(u*17+seed+(1 if v>0 else 2.1))*abs(v)**2.2
            vein=min(abs(((u*9-abs(v)*1.6)%1)-.5)*2,1);mid=abs(v)*w/(Wd*.5);V.append((L*u,y,zz-.006*Wd*max(0,1-vein*3)**2+.012*Wd*max(0,1-(mid/.05)**2)));q=max(0,1-vein*5)*.55 if abs(v)<.93 else 0;q=max(q,max(0,1-mid/.045));n=.5+.5*noise.noise(Vector((u*4+seed,v*2,0)));c=c0*n+c1*(1-n);c=c*(1-q)+cv*q;C.append((*c,1))
    for i in range(nu):
        for j in range(nv):a=i*(nv+1)+j;F.append((a,a+nv+1,a+nv+2,a+1))
    return mesh('tl%d'%seed,V,F,[mat('tleafm','#ffffff',vcol=True,trans=.22)],None,C,None,True)
def tflower(s,m,ct):
    V=[];F=[];n=10
    for i in range(n):a=i*2*math.pi/n;r=.5 if i%2==0 else .26;V.append((r*math.cos(a)*s,-.42*s,r*math.sin(a)*s))
    V.append((0,-.36*s,0));F=[(i,(i+1)%n,n) for i in range(n)];b=len(V);k=8
    for q,(y,r) in enumerate(((-.36,.14),(.0,.07),(.45,.05))):
        for i in range(k):a=i*2*math.pi/k;V.append((r*s*math.cos(a),y*s,r*s*math.sin(a)))
    for q in range(2):
        for i in range(k):F.append((b+q*k+i,b+q*k+(i+1)%k,b+(q+1)*k+(i+1)%k,b+(q+1)*k+i))
    return mesh('tfl',V,F,[m])
def tplant(seed,h=1.5,nl=9,ll=.62,nu=16,nv=6,up=.45,dr=.32):
    """a whole plant, base at the origin; returns objects"""
    with grab() as g:
        r=random.Random(seed);st=mat('tst','#7cc255','#5fa43c',4);V=[];F=[];tube(V,F,[(0,0,0),(.02,0,h*.5),(.0,.02,h)],[.05*h/1.5,.04*h/1.5,.02*h/1.5],8);put(mesh('ts',V,F,[st],smooth=True));fm=mat('tfm','#fffdf4','#f2ecd8',6)
        for i in range(nl):
            q=i/(nl-1);L=ll*(1.15-.75*q)*r.uniform(.9,1.1);me=tleaf(L,L*.52,nu,nv,dr,.12,.05,seed*20+i);put(me,(0,0,.06*h+h*.72*q),i*2.4+r.uniform(-.2,.2),1,0,-(up+.25*q))
        for i in range(8):a=r.uniform(0,6.28);s=.16*h/1.5;put(tflower(s,fm,None),(.13*h*math.cos(a)*r.random(),.13*h*math.sin(a)*r.random()-.02,h*(.92+.16*r.random())),a+0,1,r.uniform(-.5,.1))
    return g.objs
def tob():
    ZG=-4.2
    f=lambda x,y:ZG+.3*noise.noise(Vector((x*.1,y*.1,4)))+max(0,(y-24)*.05)
    ground(170,170,-60,-22,110,110,f,mat('soil','#58a63c','#468c2e',.6));g2=[grass(20+i,22,.5,(.4,1.0),('#4aa632','#378c26','#6cc040','#a6d85a'),.035) for i in range(6)]
    for _ in range(3400):x,y=R.gauss(0,9),R.uniform(2,34);put(R.choice(g2),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.8,1.5))
    fl=[flower(90+i,q,1.0) for i,q in enumerate(('#ffffff','#ffd23f','#ff9fc4','#b98af0'))]
    for _ in range(330):x,y=R.gauss(0,9),R.uniform(5,32);put(R.choice(fl),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.9,1.6))
    # the stage leaf: broad, flat, runs right from the stem
    me=tleaf(6.4,4.4,300,150,.02,.05,.04,3,flat=.95);put(me,(-3.0,6.35,-.02),0)
    st=mat('tst','#7cc255','#5fa43c',2);V=[];F=[];P=[(-3.05,7.6,ZG),(-2.75,7.5,-1),(-2.55,7.5,1.5),(-2.5,7.7,4.6),(-2.3,7.9,8)];tube(V,F,P,[.42,.36,.30,.22,.12],18);put(mesh('ms',V,F,[st],smooth=True));V=[];F=[];tube(V,F,[(-2.75,7.5,-.35),(-2.9,6.9,-.12),(-2.85,6.45,-.03),(-2.2,6.35,-.02)],[.20,.17,.13,.09],10);put(mesh('pet',V,F,[st],smooth=True))
    for i,(z,rz,L,ry) in enumerate(((2.9,-.35,4.2,-.35),(4.2,2.7,4.0,-.35),(1.6,2.9,4.4,-.25),(-1.6,-.9,4.6,-.1),(-1.4,3.6,4.6,-.1),(5.4,.5,3.0,-.5),(-2.4,.8,4.8,0.))):put(tleaf(L,L*.52,44,16,.28,.12,.05,40+i),(-2.6,7.6,z),rz,1,0,ry)
    fm=mat('tfm','#fffdf4','#f2ecd8',6)
    for i in range(9):put(tflower(R.uniform(.8,1.1),fm,None),(-2.3+R.uniform(-1.0,1.4),7.9+R.uniform(-.5,.8),5.6+R.uniform(-.8,2.0)),R.uniform(-.8,.8),1,R.uniform(-.6,.1))
    # neighbours, far enough to blur
    T=[tplant(100+i,8.,9,4.4,22,10,.85,.5) for i in range(2)]
    for g_ in T:
        for o in g_:o.location.x+=1000
    def cp(gs,x,y,rz,s):
        M=Matrix.Translation((x,y,f(x,y)))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(s,4)
        for o in gs:n=o.copy();sc.collection.objects.link(n);b=o.location.copy();b.x-=1000;n.matrix_world=M@Matrix.LocRotScale(b,o.rotation_euler,o.scale)
    for i,(x,y,s) in enumerate(((3.9,13.5,.86),(-7.5,14,1.0),(8.8,18,1.05),(-3.2,20,1.0),(3.4,24,1.1),(-11,24,1.1),(13,28,1.1))):cp(T[i%2],x,y,i*1.3,s)
    trees([(-16,40),(14,44),(0,60),(28,52),(-30,56)],lambda x,y:-3,30,TP,(10,13));horizon();far_(4.7,(1,.93,.78))
def field():
    b=lambda x,y:.05*noise.noise(Vector((x*.3,y*.3,2)))+(1.6*noise.noise(Vector((x*.05,y*.05,4)))+.05*(y-18))*min(1,max(0,(y-18)/10))
    SPT=[(x*1.7+(.0 if k%2 else .85),8.6+2.1*k) for k in range(6) for x in range(-5,6)]
    meadow(lambda x,y:(abs(x)<1.7 and 5.6<y<7.4 and R.random()<.5),b,11500,520,size=.72,tall=.09,sx=5.2)
    T=[tplant(100+i,1.35+.12*i,9,.66) for i in range(4)]
    for g_ in T:
        for o in g_:o.location.x+=1000
    def cp(gs,x,y,rz,s):
        M=Matrix.Translation((x,y,b(x,y)-.03))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(s,4)
        for o in gs:n=o.copy();sc.collection.objects.link(n);q=o.location.copy();q.x-=1000;n.matrix_world=M@Matrix.LocRotScale(q,o.rotation_euler,o.scale)
    for i,(x,y) in enumerate(SPT):cp(T[i%4],x+R.uniform(-.15,.15),y+R.uniform(-.15,.15),R.uniform(0,6),R.uniform(.85,1.1))
    cp(T[1],0,6.95,.4,.80)
    for i,(x,y) in enumerate(((-3.4,5.2),(3.5,5.0),(-3.0,3.4))):cp(T[i],x,y,i,1.0)
    trees([(-12,30),(10,32),(20,28),(-22,30)],b,40,TP,(6,8));hills(150,46,mat('mt1','#b98a6a','#cfa583',.03),5,400);hills(240,80,mat('mt2','#9aa3c4','#b4bcd6',.02),6,600);far_(4.7,(1,.93,.78))
SETS={'lawn':lawn,'blad':blad,'tob':tob,'field':field}
