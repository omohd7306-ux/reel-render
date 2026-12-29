# reusable Blender set pieces (exec via: from wl import *; from wsets import *)
from wl import *
import wl
GP=('#46a83a','#349432','#66c04a','#2a8030','#84cc58')
TP=['#3f9a34','#2f8228','#5cb048','#2a7030','#7cc452']
def bush(seed,h=1.3,r=.55,pal=TP,sp=.8,ls=.20,n=9,nl=95):return tree(seed,h,.05,.12,n,nl,r,ls,pal,sp)
def meadow(bad=lambda x,y:False,bump=lambda x,y:0,n=8000,fl=500,pal=GP,ybias=1.25,sx=4.8,y0=-8,y1=30,c=('#4fae40','#6cc452'),size=1.,flc=('#ffffff','#ffd23f','#ff7f9a','#b98af0'),tall=.18):
    ground(170,170,-85,-40,85,85,bump,mat('gg',c[0],c[1],.30))
    g=[grass(i,54,.32,(.10*size,.26*size),pal,.012) for i in range(5)];gl=[grass(20+i,34,.24,(.28*size,.55*size),pal,.012) for i in range(3)];k=0
    while k<n:
        y=y0+(y1-y0)*R.random()**ybias;x=R.gauss(0,sx);k+=1
        if bad(x,y):continue
        put(R.choice(g if R.random()>tall else gl),(x,y,bump(x,y)),R.uniform(0,6),R.uniform(.7,1.3))
    fs=[flower(i+1,q,.30) for i,q in enumerate(flc)]
    for _ in range(fl):
        x,y=R.gauss(0,sx),R.uniform(y0+2,y1)
        if not bad(x,y):put(R.choice(fs),(x,y,bump(x,y)),R.uniform(0,6),R.uniform(.7,1.2))
def trees(P,bump=lambda x,y:0,far=44,pal=TP,h=(7,9),fy=(50,110),s=(.8,1.15),pr=1.45):
    ts=[tree(i,R.uniform(*h),.32,.33,14,115,pr,.42,pal) for i in range(4)]
    for x,y in P:put(R.choice(ts),(x,y,bump(x,y)-.1),R.uniform(0,6),R.uniform(*s))
    for _ in range(far):x,y=R.choice([-1,1])*R.uniform(10,70),R.uniform(*fy);put(R.choice(ts),(x,y,bump(x,y)),R.uniform(0,6),R.uniform(.9,1.3))
def horizon(c1=('#5fb052','#7fc468'),c2=('#6fa39f','#88b7b4'),a=30,b=62):hills(125,a,mat('farhill',*c1,.05),2,400);hills(215,b,mat('farhill2',*c2,.02),4,600)
def bushes(P,h=1.3,r=.55,pal=TP,sp=.8,ls=.20,s=(.8,1.2)):
    bs=[bush(60+i,h,r,pal,sp,ls) for i in range(3)]
    for x,y in P:put(R.choice(bs),(x,y,-.05),R.uniform(0,6),R.uniform(*s))
def place(objs,x,y,rz=0,s=1,z=0):
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(s,4);bpy.context.view_layer.update()
    for o in objs:o.matrix_world=M@o.matrix_world
class grab:
    """with grab() as g: ... ; g.objs = objects made inside"""
    def __enter__(s):s.a=set(sc.collection.objects);return s
    def __exit__(s,*a):s.objs=[o for o in sc.collection.objects if o not in s.a]
def gable(L,Wd,h,rh,wall,roof,trim,over=.4,door='#8a4a2c',win=(-2.1,2.1),glass='#4f6a78',chim=None,porch=0):
    """house, front at -y; returns objects at origin"""
    with grab() as g:
        box(L,Wd,h,wall,(0,0,h/2));a,b=L/2+over,Wd/2+over
        V=[(-L/2,-Wd/2,h),(-L/2,Wd/2,h),(-L/2,0,h+rh),(L/2,-Wd/2,h),(L/2,Wd/2,h),(L/2,0,h+rh)];put(mesh('gab',V,[(0,1,2),(3,5,4)],[wall]))
        sl=rh/(Wd/2);z0=h-over*sl
        for sd in(-1,1):
            n=9
            for i in range(n):
                q0,q1=i/n,(i+1)/n;y0_,y1_=sd*b*(1-q0),sd*b*(1-q1);z_0,z_1=z0+(h+rh-z0)*q0,z0+(h+rh-z0)*q1
                V=[(-a,y0_,z_0+.13),(a,y0_,z_0+.13),(a,y1_,z_1+.05),(-a,y1_,z_1+.05),(-a,y0_,z_0+.03),(a,y0_,z_0+.03)];put(mesh('rf',V,[(0,1,2,3),(0,4,5,1)],[roof]))
        dm=mat('dr'+door,door);gl=mat('glass',glass,'#6d8894',.6);box(1.0,.16,1.95,dm,(0,-Wd/2-.03,.98));box(1.2,.10,2.1,trim,(0,-Wd/2-.0,1.05))
        for q in win:box(1.12,.10,1.12,trim,(q,-Wd/2,1.45));box(.86,.18,.86,gl,(q,-Wd/2,1.45));box(.05,.22,.86,trim,(q,-Wd/2,1.45));box(.86,.22,.05,trim,(q,-Wd/2,1.45))
        if chim is not None:box(.6,.6,1.5,mat('chim','#a8553a','#8a4230',4),(chim,0,h+rh+.25))
        if porch:
            box(L,porch,.16,trim,(0,-Wd/2-porch/2,.08));V=[(-a,-Wd/2,h-.1),(a,-Wd/2,h-.1),(a,-Wd/2-porch-.2,h-.6),(-a,-Wd/2-porch-.2,h-.6)];put(mesh('prf',V+[(p[0],p[1],p[2]-.10) for p in V],[(0,1,2,3),(4,5,6,7),(2,3,7,6),(0,3,7,4),(1,2,6,5)],[roof]))
            for q in np.linspace(-L/2+.15,L/2-.15,4):box(.14,.14,h-.6,trim,(q,-Wd/2-porch+.1,(h-.6)/2))
    return g.objs
def fence(x0,y0,x1,y1,h=1.1,m=None,kind='picket',gap=None):
    m=m or mat('fwood','#b98a55','#96693a',3,(1,1,5));L=math.hypot(x1-x0,y1-y0);a=math.atan2(y1-y0,x1-x0);at=lambda d:(x0+(x1-x0)*d/L,y0+(y1-y0)*d/L)
    if kind=='picket':
        d=0
        while d<=L:
            hh=h*R.uniform(.93,1.05);z0=.02
            if gap and gap[0]<d<gap[1]:z0=gap[2]
            x,y=at(d);box(.13,.035,hh-z0,m,(x,y,z0+(hh-z0)/2),a,0,R.uniform(-.03,.03));d+=.19
        for z in(.32*h if not gap else max(.42*h,gap[2]+.06),.78*h):x,y=at(L/2);box(L,.05,.09,m,(x-math.sin(a)*-.04,y+math.cos(a)*.04,z),a)
    else:
        for z in np.linspace(.3*h,.92*h,3):x,y=at(L/2);box(L,.05,.13,m,(x,y,z),a)
    d=0
    while d<=L+.01:x,y=at(d);box(.13,.13,h*1.1,m,(x-math.sin(a)*.08,y+math.cos(a)*.08,h*.55),a);d+=2.2
def stonewall(x0,y0,x1,y1,h=.8,cc=(('#b9b6ab','#9c988c'),('#a8a598','#8b887c'),('#cbc7ba','#aeaa9c'))):
    ms=[mat('dst%d'%i,c,d,2) for i,(c,d) in enumerate(cc)];L=math.hypot(x1-x0,y1-y0);a=math.atan2(y1-y0,x1-x0)
    for r_ in range(4):
        d=-R.random()*.3
        while d<L:w=R.uniform(.28,.6);q=(d+w/2)/L;box(w*.96,.36,h/4*.95,R.choice(ms),(x0+(x1-x0)*q,y0+(y1-y0)*q,h/4*(r_+.5)),a+R.uniform(-.03,.03));d+=w
def pebbles(P,n,s=(.03,.08),c=('#c2b6a0','#a2967f')):
    pb=[rock(i,*c) for i in range(3)]
    for _ in range(n):x,y,z=P();put(R.choice(pb),(x,y,z),R.uniform(0,6),R.uniform(*s))
def path_(pts,w,m,z=.016):
    V=[];F=[];n=len(pts)
    for i,(x,y) in enumerate(pts):
        a=pts[max(0,i-1)];b=pts[min(n-1,i+1)];d=np.array([b[0]-a[0],b[1]-a[1]],float);d/=np.linalg.norm(d);V+=[(x-d[1]*w/2,y+d[0]*w/2,z),(x+d[1]*w/2,y-d[0]*w/2,z)]
        if i:F.append((2*i-2,2*i-1,2*i+1,2*i))
    put(mesh('path',V,F,[m]))
def water(pts,z,c=('#3f8fb5','#5fb4cf'),name='water',st=(1,3,1),sc_=.7):put(mesh(name,[(x,y,z) for x,y in pts],[tuple(range(len(pts)))],[mat(name,c[0],c[1],sc_,st)]))
def reeds(P,n=1,h=(.7,1.3),c=('#5f9a3a','#7ab04a','#4a8232')):
    rd_=[grass(70+i,26,.16,h,c,.016) for i in range(3)];ct=mat('cat','#6b4226')
    for x,y,z in P:
        put(R.choice(rd_),(x,y,z),R.uniform(0,6),R.uniform(.8,1.2))
        if R.random()<.35:q=R.uniform(.9,1.25);cyl(x,y,z,.010,q,mat('cst','#6f9a3a'),5);cyl(x,y,z+q,.035,.20,ct,8)
def battower(x=0,y=0,H=9.,base=2.2,b0=2.0,b1=.85,shc=('#9a6a42','#7a4f2e'),slit=True):
    """shingled pyramid on concrete legs, bat door high in the front (-y)"""
    with grab() as g:
        co=mat('conc','#cfc9ba','#b3ad9e',2);wd=mat('shing',shc[0],shc[1],7,(1,1,.4));dk=mat('dark','#1c1512');tr=mat('ttrim','#5a3a24')
        for sx in(-1,1):
            for sy in(-1,1):box(.5,.5,base,co,(sx*(b0-.3),sy*(b0-.3),base/2))
        box(2*b0+.35,2*b0+.35,.24,co,(0,0,base));n=20;Hh=H-base
        for i in range(n):
            q=i/n;q1=(i+1)/n;r0=b0+(b1-b0)*q+.07;r1=b0+(b1-b0)*q1;z0=base+.1+Hh*.86*q;z1=base+.1+Hh*.86*q1+.03
            V=[(-r0,-r0,z0),(r0,-r0,z0),(r0,r0,z0),(-r0,r0,z0),(-r1,-r1,z1),(r1,-r1,z1),(r1,r1,z1),(-r1,r1,z1)];put(mesh('shr',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(3,2,1,0)],[wd]))
            for sd,ax in((-1,0),(1,0),(-1,1),(1,1)):  # vertical joints of the shingles
                k=int(2*r0/.42)
                for j in range(k):
                    u=-r0+(j+.5+.5*(i%2))*2*r0/k
                    if abs(u)<r0:box(.016,.03,(z1-z0)*.8,tr,((u,sd*(r0-.012),z0+.12) if ax==0 else (sd*(r0-.012),u,z0+.12)),0 if ax==0 else math.pi/2)
        zt=base+.1+Hh*.86;r=b1+.22;V=[(-r,-r,zt),(r,-r,zt),(r,r,zt),(-r,r,zt),(0,0,H+.35)];put(mesh('cap',V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)],[mat('caps','#6f4630','#54331f',5)]));ball(0,0,H+.45,.13,mat('gold','#e0ad35'))
        zd=base+Hh*.60;rd=b0+(b1-b0)*.60/.86;box(1.35,.7,1.05,wd,(0,-rd-.05,zd));box(1.05,.08,.72,dk,(0,-rd-.42,zd))
        V=[(-.85,-rd-.55,zd+.48),(.85,-rd-.55,zd+.48),(0,-rd-.55,zd+1.05),(-.85,-rd+.5,zd+.48),(.85,-rd+.5,zd+.48),(0,-rd+.5,zd+1.05)];put(mesh('dor',V,[(0,1,2),(0,2,5,3),(1,4,5,2)],[mat('caps','#6f4630')]))
        for q in np.linspace(-.26,.26,3):box(1.05,.14,.05,tr,(0,-rd-.44,zd+q),0,.5)
        box(.9,.12,1.7,mat('tdoor','#4f7f4a'),(0,-b0-.02,base+1.0)) if False else None
        for z_ in np.arange(.2,base+.2,.32):box(.6,.05,.06,tr,(b0-.3,-b0-.35+.1*z_,z_))
    place(g.objs,x,y);return zd,y-rd-.5
def nettle(seed,h=1.6,pal=('#3f8f34','#4fa23f','#2f7a2c','#62b34a')):
    r=random.Random(seed);V=[];F=[];C=[];N=[];n=int(h/.13);P=[(.05*math.sin(i*.4+seed)*i/n,.04*math.cos(i*.3)*i/n,h*i/n) for i in range(n+1)];tube(V,F,P,list(np.linspace(.022,.010,n+1)),6);nb=len(F);C+=[(*lin('#5a8f3a'),1)]*len(V);N+=[(math.cos(i),math.sin(i),.3) for i in range(len(V))]
    for i in range(2,n+1):
        q=i/n;p=np.array(P[i]);s=(.30*(1-.55*q)+.04)*r.uniform(.85,1.1)*(1 if i<n else .5)
        for sd in(0,math.pi):
            a=i*math.pi/2+sd+r.uniform(-.15,.15);d=np.array([math.cos(a),math.sin(a),0]);t=np.array([-d[1],d[0],0]);dr=r.uniform(.2,.55);L=[];R_=[]
            for j,(u,w) in enumerate(((.08,.0),(.16,.20),(.24,.17),(.34,.27),(.42,.22),(.54,.25),(.62,.17),(.74,.17),(.82,.09),(1.05,.0))):
                m=p+d*s*u+np.array([0,0,s*(.22*u-dr*u*u)]);L.append(m+t*s*w+np.array([0,0,s*w*.25]));R_.append(m-t*s*w+np.array([0,0,s*w*.25]))
            for sgn,E_ in((1,L),(-1,R_)):
                mid=[p+d*s*u+np.array([0,0,s*(.22*u-dr*u*u)-.004]) for u in(.08,.24,.42,.62,.82,1.05)];b=len(V);pts=E_+mid[::-1];V+=pts;F.append(tuple(range(b,b+len(pts))));c=leafcol(r,pal);C+=[c]*len(pts);N+=[tuple(np.array([d[0]*.2+t[0]*sgn*.35-.1,d[1]*.2+t[1]*sgn*.35-.2,1.0]))]*len(pts)
    return mesh('net%d'%seed,V,F,[mat('nstem','#6a9a44','#557f36',5),mat('leaf','#ffffff',vcol=True,rand=.2,trans=.3)],[0]*nb+[1]*(len(F)-nb),C,N)
def nettles(P,h=(1.2,1.9),k=5,seed=0):
    ns=[nettle(seed+i,R.uniform(*h)) for i in range(k)]
    for x,y in P:put(R.choice(ns),(x,y,-.03),R.uniform(0,6),R.uniform(.85,1.12),R.uniform(-.08,.08),R.uniform(-.08,.08))
def bunting(a,b,sag=.5,n=13,cols=('#d8343a','#ffd23f','#3f7fd8','#4fae40')):
    a,b=np.array(a,float),np.array(b,float);P=[a+(b-a)*q-np.array([0,0,sag*4*q*(1-q)]) for q in np.linspace(0,1,n*2+1)];V=[];F=[];tube(V,F,P,[.012]*len(P),5);put(mesh('bst',V,F,[mat('str','#f5ecd6')]))
    for i in range(n):p,q=P[2*i],P[2*i+1];m=(p+q)/2;put(mesh('bnt',[tuple(p),tuple(q+(q-p)*.6),(m[0]+.05,m[1],m[2]-.34)],[(0,1,2)],[mat('bn%d'%(i%len(cols)),cols[i%len(cols)])]))
