import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H0,'..','eng'))
from wl import *
from wsets import *
WP=('#efc95a','#e2b548','#d8c058','#f5d873','#c9b84e')
SP_=('#a9c653','#93b845','#c3cf5c','#d9d468','#84ad3e')
CX,CY,CR=0,6.4,3.7
def far_(e=4.5,c=(1,.94,.82)):sun(e,c,(.60,.74,1),1.2)
def wheat(seed,n=30,rad=.26,h=(.72,.98),w=.0065,ear=1.):
    r=random.Random(seed);V=[];F=[];C=[];N=[]
    def tri(P,c,top=None):
        b=len(V);V.extend(P);F.append(tuple(range(b,b+len(P))));C.extend([(*q,1) for q in c]);N.extend([(0,-.25,.97)]*len(P))
    for i in range(n):
        x,y,a=r.gauss(0,rad*.6),r.gauss(0,rad*.6),r.uniform(-.9,.9);H=r.uniform(*h);dx,dy=math.cos(a),math.sin(a);lx,ly=r.gauss(0,.10),r.gauss(0,.08);c=np.array(lin(r.choice(SP_)));g=np.array(lin('#6fa038'))
        lo=c*.35+g*.25
        tri([np.array([x-w*dx,y-w*dy,0]),np.array([x+w*dx,y+w*dy,0]),np.array([x+w*dx+lx*.6,y+w*dy+ly*.6,H*.8]),np.array([x-w*dx+lx*.6,y-w*dy+ly*.6,H*.8])],[lo,lo,c*.9,c*.9])
        ex,ey,ez=lx*.6+x,ly*.6+y,H*.78;L=r.uniform(.13,.18)*ear;W_=.021*ear;q=np.array([lx*.5,ly*.5,L])
        for (ux,uy) in((dx,dy),(-dy,dx)):
            o=np.array([ex,ey,ez]);u=np.array([ux,uy,0])*W_
            tri([o,o+q*.25+u,o+q*.75+u*.8,o+q*1.05,o+q*.75-u*.8,o+q*.25-u],[c*.8,c*1.0,np.minimum(c*1.25,1),np.minimum(c*1.4,1),np.minimum(c*1.25,1),c])
        if r.random()<.5:
            b=r.uniform(0,6.28);k=r.uniform(.12,.22);z0=H*r.uniform(.25,.5);p=np.array([x+lx*.2,y+ly*.2,z0]);d=np.array([math.cos(b)*k,math.sin(b)*k,.10]);s=np.array([-math.sin(b),math.cos(b),0])*.010
            tri([p-s,p+s,p+d+s*.6,p+d*1.5+np.array([0,0,-.10]),p+d-s*.6],[g*.8,g*.8,g,c,g])
    return mesh('wheat%d'%seed,V,F,[mat('wheat','#ffffff',vcol=True,rand=.12,trans=.25)],None,C,N,True)
def lying(seed,n=34,rad=.34,L=(.55,.85)):
    """flattened stalks along +x"""
    r=random.Random(seed);V=[];F=[];C=[];N=[]
    for i in range(n):
        x,y=r.uniform(-rad,rad),r.gauss(0,rad*.55);a=r.gauss(0,.12);l=r.uniform(*L);z=.02+.05*r.random();c=np.array(lin(r.choice(WP)))*r.uniform(1.2,1.6)*np.array([1.,1.,.8]);w=.010;d=np.array([math.cos(a),math.sin(a),.02]);s=np.array([-math.sin(a),math.cos(a),0]);o=np.array([x-.4,y,z])
        b=len(V);V+=[o-s*w,o+s*w,o+d*l+s*w,o+d*l-s*w];F.append((b,b+1,b+2,b+3));C+=[(*c*.85,1)]*2+[(*c,1)]*2;N+=[(-.36,-.44,.82)]*4
        b=len(V);e=o+d*l;V+=[e,e+d*.05+s*.022,e+d*.15,e+d*.05-s*.022];F.append((b,b+1,b+2,b+3));C+=[(*np.minimum(c*1.3,1),1)]*4;N+=[(-.36,-.44,.82)]*4
    return mesh('ly%d'%seed,V,F,[mat('wheat','#ffffff',vcol=True,rand=.12,trans=.25)],None,C,N,True)
def bmp(x,y):return .03*noise.noise(Vector((x*.3,y*.3,2)))+(1.5*noise.noise(Vector((x*.045,y*.045,4)))+.075*(y-22))*min(1,max(0,(y-22)/10))
def khet(night=False):
    b=bmp;inside=lambda x,y,p=0:(x-CX)**2+(y-CY)**2<(CR+p)**2;verge=lambda x,y:y<3.1+.25*math.sin(x*1.3)
    ground(170,170,-85,-40,85,85,b,mat('gg','#e6cb74','#d6b85c',.4))
    # green flowery verge near the camera
    g=[grass(i,54,.32,(.08,.22),GP,.012) for i in range(5)];gl=[grass(20+i,34,.24,(.22,.42),GP,.012) for i in range(3)];k=0
    put(mesh('vg',[(x,y,b(x,y)+.012) for y in(-14,3.0) for x in np.linspace(-16,16,30)],[(i,i+1,31+i,30+i) for i in range(29)],[mat('vgm','#4fae40','#6cc452',.4)]))
    while k<5200:
        x,y=R.gauss(0,4.2),R.uniform(-6,3.3);k+=1
        if verge(x,y):put(R.choice(g if R.random()>.12 else gl),(x,y,b(x,y)),R.uniform(0,6),R.uniform(.7,1.25))
    fs=[flower(i+1,q,.34) for i,q in enumerate(('#e8382e','#e8382e','#ffffff','#5f7fe8'))]
    for _ in range(330):
        x,y=R.gauss(0,4.4),R.uniform(-3,3.2);put(R.choice(fs),(x,y,b(x,y)),R.uniform(0,6),R.uniform(.7,1.2))
    # flattened swirl
    ly=[lying(300+i) for i in range(5)]
    for _ in range(1500):
        r=CR*math.sqrt(R.random());a=R.uniform(0,6.283);x,y=CX+r*math.cos(a),CY+r*math.sin(a)
        put(R.choice(ly),(x,y,b(x,y)+R.uniform(0,.03)),a+math.pi/2+.25,R.uniform(.8,1.2))
    ws_=[wheat(i) for i in range(7)];wf=[wheat(50+i,44,.5,(.72,.98),.012,1.6) for i in range(4)]
    for _ in range(9000):
        y=3.0+17*R.random()**1.35;x=R.gauss(0,3.2+.42*y)
        if inside(x,y,.10) or verge(x,y):continue
        put(R.choice(ws_),(x,y,b(x,y)),R.uniform(-.8,.8),R.uniform(.82,1.12))
    for _ in range(4200):
        y=R.uniform(18,34);x=R.uniform(-.75*y,.75*y);put(R.choice(wf),(x,y,b(x,y)),R.uniform(-.8,.8),R.uniform(.85,1.15))
    # poppies between the stalks
    for _ in range(120):
        a=R.uniform(0,6.283);r=CR+R.uniform(.15,1.6);x,y=CX+r*math.cos(a),CY+r*math.sin(a)
        if y>3.4:put(fs[0],(x,y,b(x,y)+.42),R.uniform(0,6),1.1)
    trees([(-10,31),(-14,34),(11,32),(15,35),(3.5,37),(-3,39)],b,46,TP,(6,8));bushes([(q,33.5+R.uniform(-.4,.4)) for q in np.arange(-24,25,1.7)],1.6,.8)
    # patchwork hills
    hills(82,22,mat('ph1','#7cc455','#5fae48',.035),2,400,70);hills(130,40,mat('ph2','#d9c25a','#8fc45a',.018),5,500,90);hills(215,60,mat('ph3','#7fb09a','#a0c8a8',.02),4,600)
    if not night:far_(4.7,(1,.93,.78))
    else:sun(1.5,(.55,.70,1),(.17,.24,.50),1.1);lamp(.4,5.2,1.7,24,(1,.72,.34),.12);lamp(-2.2,8.6,2.2,30,(.55,.72,1),.4)
def raat():khet(True)
# ---- from the air ----
FY=26
def rings(x,y):
    r=math.hypot(x,y-FY)
    if r<4.6:return True
    if 6.6<r<8.2:return True
    for i in range(6):
        a=math.pi/6+i*math.pi/3;d=math.hypot(x-10.9*math.cos(a),y-FY-10.9*math.sin(a))
        if d<1.75:return True
    for i in range(3):
        a=math.pi/2+i*2*math.pi/3;u=x*math.cos(a)+(y-FY)*math.sin(a);v=-x*math.sin(a)+(y-FY)*math.cos(a)
        if 4.4<u<6.8 and abs(v)<.55:return True
    return False
def heart(x,y):
    q=lambda s:((x/s)**2+((y-FY)/s+.05)**2-1)**3-(x/s)**2*((y-FY)/s+.05)**3
    return q(8.6)<0 and not q(6.6)<0 or q(4.2)<0
def hawa(fn=rings):
    b=lambda x,y:0 if (abs(x)<20 and 7<y<46) else .8*noise.noise(Vector((x*.04,y*.04,1)))*min(1,max(abs(x)-20,y-46,7-y,0)/8)
    ground(190,190,-95,-40,95,95,b,mat('gg','#5fb548','#7ccc58',.10))
    put(mesh('soil',[(-18.4,8.6,.03),(18.4,8.6,.03),(18.4,44.4,.03),(-18.4,44.4,.03)],[(0,1,2,3)],[mat('soilw','#efd88a','#e2c670',1.2)]))
    ws_=[wheat(i,46,.44,(.75,1.0),.020,2.3) for i in range(5)];ly=[lying(300+i,40,.55,(.6,.95)) for i in range(5)]
    st=.40
    for x in np.arange(-18,18.1,st):
        tram=abs((x+18)%9-4.5)<.22
        for y in np.arange(9,44.1,st):
            X,Y=x+R.uniform(-.12,.12),y+R.uniform(-.12,.12)
            if fn(X,Y):
                a=math.atan2(Y-FY,X);put(R.choice(ly),(X,Y,.05+R.uniform(0,.04)),a+math.pi/2+.2,1.15)
            elif not tram:put(R.choice(ws_),(X,Y,0),R.uniform(-.8,.8),R.uniform(.9,1.15))
    pale=mat('pale','#f7e39a','#efd47c',2)
    g=[grass(i,60,.42,(.12,.30),GP,.018) for i in range(5)]
    for _ in range(4200):
        x,y=R.uniform(-26,26),R.uniform(-4,8.4) if R.random()<.7 else R.uniform(45,60);put(R.choice(g),(x,y,b(x,y)),R.uniform(0,6),R.uniform(.9,1.5))
    fs=[flower(i+1,q,.5) for i,q in enumerate(('#ffffff','#ffd23f','#e8382e'))]
    for _ in range(420):x,y=R.uniform(-14,14),R.uniform(-3,8);put(R.choice(fs),(x,y,b(x,y)),R.uniform(0,6),1.2)
    bushes([(q,8.2+R.uniform(-.2,.2)) for q in np.arange(-19,19.5,1.25) if abs(q)>1.6]+[(q,45.2) for q in np.arange(-19,19.5,1.25)]+[(sd*19.2,q) for sd in(-1,1) for q in np.arange(9,45,1.25)],1.2,.72)
    trees([(-19.5,12),(19.6,16),(-19.8,30),(19.4,36),(-14,47),(8,47.5),(16,48),(-21,40),(-12,5),(13,4.5)],b,60,TP,(5,7),(50,110))
    dt=mat('lane','#dcc48c','#c9ad74',1);path_([(-30,2.0),(-12,1.4),(0,2.2),(12,1.6),(30,2.4)],2.0,dt,.10)
    place(gable(7,4.6,2.8,2.0,mat('cw','#fff1d0','#f0ddb2',2),mat('cr','#b8683a','#9a522c',4),mat('ct','#ffffff'),chim=1.8),-24,52,.4,1.3);place(gable(8,5,3,2.2,mat('bw','#c8543a','#a8402b',3),mat('br','#6b7482','#565f6c',4),mat('ct','#ffffff')),24,54,-.4,1.3)
    hills(78,14,mat('ph1','#8fd05c','#6cbc4c',.035),2,400,60);hills(125,30,mat('ph2','#e0c860','#9acb60',.018),5,500,90);hills(215,56,mat('ph3','#7fb09a','#a0c8a8',.02),4,600)
    far_(4.6,(1,.93,.78))
def dil():hawa(heart)
def car(x,y,rz,s=1):
    """little round 1960s car, nose at -x"""
    with grab() as g:
        bd=mat('cbd','#e8573f','#d8452f',1);gl=mat('cgl','#bfe6f2','#8fc3d6',.5);ck=mat('cck','#e6e8ec','#c4c8d0',4);tr=mat('ctr','#2b2d33');wh=mat('cwh','#fff6e0')
        def loft(prof,wd,m,inset=.10,rnd=.12):
            n=len(prof);V=[];F=[]
            for yy,q in((-wd/2,inset),(-wd/2+rnd,0),(wd/2-rnd,0),(wd/2,inset)):
                cx=sum(p[0] for p in prof)/n;cz=sum(p[1] for p in prof)/n;V+=[(cx+(p[0]-cx)*(1-q),yy,cz+(p[1]-cz)*(1-q)) for p in prof]
            for j in range(3):F+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
            F+=[tuple(range(n)),tuple(range(3*n,4*n))[::-1]];put(mesh('cl',V,F,[m],smooth=False))
        loft([(-1.45,.30),(-1.52,.55),(-1.42,.78),(-.80,.90),(.95,.92),(1.45,.82),(1.52,.52),(1.45,.30)],1.42,bd)
        loft([(-.85,.88),(-.42,1.42),(.55,1.45),(.98,.90)],1.22,wh,.06,.10)
        for sd in(-1,1):
            put(mesh('w1',[(-.66,sd*.625,.95),(-.36,sd*.615,1.33),(.02,sd*.615,1.35),(.02,sd*.625,.95)],[(0,1,2,3)],[gl]));put(mesh('w2',[(.10,sd*.625,.95),(.10,sd*.615,1.35),(.48,sd*.615,1.35),(.78,sd*.625,.95)],[(0,1,2,3)],[gl]))
            box(.16,.04,.05,ck,(.0,sd*.73,.74))
            for q in(-.92,.95):
                for r_,m_,w_ in((.33,tr,.20),(.19,ck,.24)):
                    V=[];n=20
                    for i in range(n):a=i*2*math.pi/n;V+=[(q+r_*math.cos(a),sd*.62-w_/2,.33+r_*math.sin(a)),(q+r_*math.cos(a),sd*.62+w_/2,.33+r_*math.sin(a))]
                    put(mesh('wl',V,[(2*i,(2*i+2)%(2*n),(2*i+3)%(2*n),2*i+1) for i in range(n)]+[tuple(range(0,2*n,2)),tuple(range(1,2*n,2))],[m_]))
            ball(-1.47,sd*.46,.66,.13,mat('chl','#fffbe0'),1);ball(1.47,sd*.50,.66,.08,mat('ctl','#ff5a4a'),1)
        put(mesh('ws',[(-.80,-.52,.97),(-.80,.52,.97),(-.47,.48,1.37),(-.47,-.48,1.37)],[(0,1,2,3)],[gl]))
        box(.10,1.44,.10,ck,(-1.54,0,.38));box(.10,1.44,.10,ck,(1.54,0,.38));[box(.04,.60,.03,ck,(-1.50,0,q)) for q in(.52,.60,.68)]
    place(g.objs,x,y,rz,s)
def gaav():
    b=lambda x,y:.03*noise.noise(Vector((x*.3,y*.3,2)))+(1.4*noise.noise(Vector((x*.05,y*.05,4)))+.05*(y-24))*min(1,max(0,(y-24)/10))
    drv=lambda x,y:(2.0<x<6.4 and 7.2<y<13.6) or (-.55<x<.65 and 8.6<y<15)
    meadow(lambda x,y:(abs(x)<1.7 and 5.4<y<7.8 and R.random()<.55) or drv(x,y) or (abs(x-.4)<4.6 and 14.3<y<20),b,12500,430,size=.76,tall=.08,sx=5.0)
    path_([(.05+.06*math.sin(y),y) for y in np.linspace(8.4,15.2,14)],1.05,mat('pth','#dfc99a','#c9ae78',2),.05)
    place(gable(7.6,4.6,2.5,2.5,mat('hw','#fff3da','#f3e2bd',2),mat('thatch','#c9a052','#a8803a',7,(1,1,5)),mat('ht','#6b4526'),over=.6,chim=2.2,door='#2f7f6a',win=(-2.4,-1.2,2.0)),.3,17.2,0,1.12,0)
    # timber beams
    tb=mat('tb','#6b4526','#523318',4,(1,1,5));[box(.14,.10,2.7,tb,(q,14.58,1.35)) for q in(-3.7,-.75,1.45,4.3)];box(8.2,.10,.16,tb,(.3,14.58,2.72))
    # roses round the door
    rs=bush(77,.6,.34,('#3f9a34','#2f8228','#5cb048'),.4,.12,6,80);fl=[flower(90+i,q,.32) for i,q in enumerate(('#ff5f86','#ff9ab8','#ffffff','#ffd23f','#8f7fe8'))]
    for i in range(16):
        a=math.pi*i/15;x,z=.3-1.02*math.cos(a),1.35+1.15*math.sin(a) if 2<i<13 else .1+.42*min(i,15-i)*1.1
        put(rs,(x,14.40,z-.45),i,.62)
        for _ in range(3):put(fl[R.randint(0,1)],(x+R.uniform(-.2,.2),14.12,z+R.uniform(-.25,.1)),R.uniform(0,6),1.1)
    stonewall(-12,12.4,-1.5,12.4,.75);stonewall(7.0,12.4,14,12.4,.75)
    for _ in range(260):
        x=R.choice([R.uniform(-9,-1.7),R.uniform(7.1,11)]);y=R.uniform(11.5,12.1);put(R.choice(fl),(x,y,b(x,y)),R.uniform(0,6),R.uniform(1.0,1.7))
    bushes([(-8.6,13.4),(-6.6,13.6),(8.6,13.6),(6.6,14.8),(-4.4,14.6),(11,13.2)],1.3)
    gv=mat('gvl','#e3d7bd','#cbbd9d',6);put(mesh('drv',[(2.0,7.2,.04),(6.4,7.0,.04),(6.6,13.8,.04),(2.2,13.8,.04)],[(0,1,2,3)],[gv]));car(3.9,10.2,.30,1.12)
    # bench + table under a tree at the left
    wd=mat('bw','#c98f55','#a8713c',4,(5,1,1));tx,ty=-3.7,10.0
    box(2.2,.9,.09,wd,(tx,ty,.80));[box(2.2,.34,.08,wd,(tx,ty+q,.46)) for q in(-.85,.85)];[box(.10,1.7,.09,wd,(tx+q,ty,.42)) for q in(-.8,.8)];[box(.10,.10,.8,wd,(tx+q,ty+e,.4),0,.25*(1 if e<0 else -1)) for q in(-.8,.8) for e in(-.4,.4)]
    trees([(-7.4,17),(9.6,18.5),(-12,20),(13,22),(-5,26),(6.5,26)],b,46,TP,(6.5,8.5));hills(100,26,mat('ph1','#8fd05c','#6cbc4c',.035),2,400,60);hills(150,40,mat('ph2','#e0c860','#9acb60',.018),5,500,90);hills(220,56,mat('ph3','#7fb09a','#a0c8a8',.02),4,600);far_(4.6,(1,.93,.78))
SETS={'khet':khet,'raat':raat,'hawa':hawa,'dil':dil,'gaav':gaav}
