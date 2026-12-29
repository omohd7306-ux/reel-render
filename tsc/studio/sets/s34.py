import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H0,'..','eng'))
from wl import *
from wsets import *
def far_(e=4.6,c=(1,.94,.80)):sun(e,c,(.60,.74,1),1.2)
def amb(c,e):ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=e
LG=('#86d24a','#4fae34','#d8f29a');LB=('#c9a052','#a07a38','#ecd49a')
def bleaf(L,Wd,seed=0,pal=LG,droop=.55,torn=5,nu=46,nv=8):
    """banana leaf along +x: long paddle, midrib, a few tears to the rib"""
    r=random.Random(seed);V=[];F=[];C=[];c0,c1,cv=[np.array(lin(q)) for q in pal];T=[(r.uniform(.18,.92),r.choice((-1,1)),r.uniform(.25,.95)) for _ in range(torn)]
    for i in range(nu+1):
        u=i/nu;w=Wd/2*(math.sin(math.pi*min(1,.03+u*.97)**.62)**.55 if 0<u<1 else .04);w=max(w,.02)*(1 if u>.06 else .25)
        for j in range(nv+1):
            q=2*j/nv-1;sag=.0
            for a,sd,dp in T:
                if q*sd>1-dp:sag+=.10*math.exp(-((u-a)/.022)**2)
            x=L*u*(1-.10*u);y=q*w*(1-sag*2.2);z=.38*L*u-droop*L*1.25*u*u-.30*Wd*abs(q)**1.5+.012*math.sin(u*60+seed)*abs(q)-sag*.5*Wd
            V.append((x,y,z));mid=abs(q)<.10;n=.5+.5*noise.noise(Vector((u*5+seed,q*2,0)));vein=max(0,1-abs(((u*26+abs(q)*.8)%1)-.5)*5)*.35;c=(c0*n+c1*(1-n))*(1-vein)+cv*vein*.6+c0*vein*.4;c=cv if mid else c;C.append((*(c*(1-1.2*sag)),1))
    for i in range(nu):
        for j in range(nv):a=i*(nv+1)+j;F.append((a,a+nv+1,a+nv+2,a+1))
    return mesh('bl%d'%seed,V,F,[mat('bleafm','#ffffff',vcol=True,trans=.28)],None,C,None,True)
def fruit(x,y,z,az,el,L,m,r=.05,cur=1.):
    V=[];F=[];P=[];R_=[]
    for i in range(8):
        u=i/7;a=el+cur*u;P.append((x+math.cos(az)*L*(math.sin(a)-math.sin(el)),y+math.sin(az)*L*(math.sin(a)-math.sin(el)),z-L*(math.cos(a)-math.cos(el))*(1 if cur>0 else 1)));R_.append(r*(.35 if i==0 else .85 if i==1 else .8 if i==6 else .30 if i==7 else 1))
    tube(V,F,P,R_,7);return V,F
def bunchm(green=0,seed=0,tiers=6):
    """a hanging bunch: origin at the top of the stalk"""
    r=random.Random(seed);V=[];F=[];c=mat('bnG','#a8cf3a','#86b82e',6) if green else mat('bnY','#ffdf3a','#f7c92a',6)
    with grab() as g:
        for t in range(tiers):
            n=9-t//2
            for i in range(n):
                a=i*2*math.pi/n+t*.4;v,f=fruit(.10*math.cos(a),.10*math.sin(a),-.22-.17*t,a,.35,.24*(1-.05*t),c,.042,1.5);b=len(V);V+=[tuple(q) for q in v];F+=[tuple(k+b for k in q) for q in f]
        put(mesh('bf',V,F,[c],smooth=True));V2=[];F2=[];tube(V2,F2,[(0,0,.35),(0,0,-.3),(0,0,-1.2),(.06,0,-1.7)],[.05,.05,.035,.03],7);put(mesh('bs',V2,F2,[mat('bst','#8fbf4a','#6fa038',4)],smooth=True))
        o=ball(.07,0,-1.86,.13,mat('bfl','#8f2f6a','#6a1f4e',4),1.7)
    return g.objs
def bplant(seed,h=2.5,nl=9,LL=2.3,pal=LG,sick=0,bn=None):
    r=random.Random(seed)
    with grab() as g:
        V=[];F=[];lean=r.uniform(-.1,.1);tube(V,F,[(0,0,-.05),(lean*.3,0,h*.3),(lean*.7,.02,h*.7),(lean,.03,h)],[.19,.165,.13,.09],12);put(mesh('ps',V,F,[mat('pst'+str(sick),*(('#a8cc6a','#7fa84a') if not sick else ('#a8854a','#86683a')),5,(4,4,.6))],smooth=True))
        for i in range(nl):
            q=i/nl;el=(.95 if not sick else -.55)-(.75 if not sick else .4)*((i%4)/4.)*r.uniform(.8,1.2);L=LL*r.uniform(.82,1.08)*(1 if not sick else .75);put(bleaf(L,L*.30,seed*20+i,pal if not (sick and i%4==0) else ('#b8b04a','#98923a','#ecd49a'),.62 if not sick else .95,r.randint(3,8)),(lean,.03,h-.05-.05*(i%3)),i*2.4+r.uniform(-.2,.2),1,0,-el*.62)
        if bn is not None:
            V=[];F=[];a=-1.5;tube(V,F,[(lean,0,h-.05),(lean+.05,-.28,h+.12),(lean+.05,-.50,h-.1)],[.06,.055,.05],7);put(mesh('ar',V,F,[mat('bst','#8fbf4a','#6fa038',4)],smooth=True))
            for o in bunchm(bn,seed):o.location=Vector(o.location)+Vector((lean+.05,-.50,h-.35))
    return g.objs
def copier(T):
    for g_ in T:
        for o in g_:o.location.x+=1000
    def cp(gs,x,y,z,rz,s):
        M=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(s,4)
        for o in gs:n=o.copy();sc.collection.objects.link(n);q=o.location.copy();q.x-=1000;n.matrix_world=M@Matrix.LocRotScale(q,o.rotation_euler,o.scale)
    return cp
def bagh(sick=0):
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))+(1.8*noise.noise(Vector((x*.05,y*.05,4)))+.06*(y-20))*min(1,max(0,(y-20)/10))
    if not sick:meadow(lambda x,y:(abs(x)<1.7 and 5.5<y<7.6 and R.random()<.5),b,12800,360,size=.80,tall=.12,sx=5.2,flc=('#ff7a4a','#ffd23f','#ffffff','#ff5f9a'))
    else:meadow(lambda x,y:(abs(x)<1.7 and 5.5<y<7.6 and R.random()<.5) or R.random()<.25,b,9000,0,size=.62,tall=.05,sx=5.4,pal=('#b8a84a','#98a03e','#cfc060','#86923a'),c=('#a8a04a','#8f8a3e'))
    pal=LG if not sick else LB;T=[bplant(100+i,2.3+.15*i,9 if not sick else 7,2.3,pal,sick,(None if sick else [1,0,None][i])) for i in range(3)];cp=copier(T);k=0
    for j in range(7):
        for i in range(-6,7):
            x=i*3.0+(1.5 if j%2 else 0)+R.uniform(-.25,.25);y=9.6+2.9*j+R.uniform(-.3,.3)
            if abs(x)<1.25 and y<16:continue
            k+=1;cp(T[k%3],x,y,b(x,y),R.uniform(-.5,.5),R.uniform(.92,1.12))
    cp(T[1],-2.9,7.6,0,.2,.95);cp(T[0],3.0,7.4,0,-.3,.95)
    if sick:
        for x,y in((-1.2,11.5),(1.5,13),(-4.2,8.2)):cp(T[2],x,y,.15,R.uniform(0,6),.8)
    trees([(-14,34),(12,36),(22,34)],b,26,TP if not sick else ('#a8a04a','#8f8a3e','#b8b05a'),(6,8));hills(105,46,mat('mt1','#4f9f62','#6fbf78',.03) if not sick else mat('mt1','#a09a5a','#b8b070',.03),5,400);hills(190,95,mat('mt2','#7fb0b8','#9cc8d0',.02),6,600);far_(4.7 if not sick else 3.9,(1,.93,.78) if not sick else (1,.86,.66))
def bimar():bagh(1)
def pot(x,y,r,h,m,z=0):cyl(x,y,z,r*.78,h,m,18,r);cyl(x,y,z+h-.09,r*1.06,.11,m,18);cyl(x,y,z+h-.02,r*.9,.03,mat('soilp','#6b4a32','#54382a',5),18)
def fern(seed,n=11,L=.7,pal=('#6cc04a','#4fa234','#c4ec8a')):
    r=random.Random(seed)
    return [(bleaf(L*r.uniform(.8,1.1),L*.20,seed*30+i,pal,.75,12,20,4),i*2*math.pi/n+r.uniform(-.2,.2),-r.uniform(.3,.8)) for i in range(n)]
def kaanch():
    wt=mat('iron','#ffffff','#eef4f2',2);gl=mat('pane','#dff2f8','#cfe8f2',.4);R0=5.2;yb=17.
    put(mesh('fl',[(-9,-9,0),(9,-9,0),(9,30,0),(-9,30,0)],[(0,1,2,3)],[mat('flg','#5fae48','#4f9a3c',.6)]))
    br=brick('fbr','#d98a5e','#c8744a','#e8cdb0',1.4,.5,.25,.02,False);put(mesh('pth',[(-1.75,-9,.02),(1.75,-9,.02),(1.75,16.9,.02),(-1.75,16.9,.02)],[(0,1,2,3)],[br]));[box(.16,26,.16,mat('krb','#efe4cc','#dccfae',3),(sd*1.83,4,.08)) for sd in(-1,1)]
    rib=lambda y,w=.10:[box(w,w,.62,wt,(R0*math.cos(a),y,1.9+R0*math.sin(a)),0,0,-a) for a in np.linspace(0,math.pi,29)]+[box(w,w,2.0,wt,(sd*R0,y,.95)) for sd in(-1,1)]
    for y in np.arange(1.0,17.1,2.0):rib(y,.13 if int(y)%4==1 else .09)
    for a in np.linspace(0,math.pi,13):box(.06,18,.06,wt,(R0*math.cos(a),8.5,1.9+R0*math.sin(a)))
    for z in(.9,1.9):[box(.07,18,.07,wt,(sd*R0,8.5,z)) for sd in(-1,1)]
    # end wall: spokes and a door
    for a in np.linspace(0,math.pi,13)[1:-1]:
        n=8
        for i in range(n):q=1.5+(R0-1.5)*(i+.5)/n;box(.06,.06,(R0-1.5)/n+.02,wt,(q*math.cos(a),yb,1.9+q*math.sin(a)),0,0,math.pi/2-a)
    [box(.10,.10,.42,wt,(1.5*math.cos(a),yb,1.9+1.5*math.sin(a)),0,0,-a) for a in np.linspace(0,math.pi,13)];box(2*R0,.10,.10,wt,(0,yb,1.9));[box(.08,.08,1.9,wt,(q,yb,.95)) for q in(-4.2,-3.2,-2.2,-1.1,1.1,2.2,3.2,4.2)]
    # snowy garden outside
    put(mesh('sn',[(-60,17.6,-.05),(60,17.6,-.05),(60,120,-.05),(-60,120,-.05)],[(0,1,2,3)],[mat('snow','#ffffff','#e4eefc',.1)]));put(mesh('sn2',[(-60,-20,-.06),(-9,-20,-.06),(-9,120,-.06),(-60,120,-.06)],[(0,1,2,3)],[mat('snow','#ffffff')]));put(mesh('sn3',[(9,-20,-.06),(60,-20,-.06),(60,120,-.06),(9,120,-.06)],[(0,1,2,3)],[mat('snow','#ffffff')]))
    ht=[tree(700+i,5.5,.24,.33,14,60,1.2,.36,['#ffffff','#e6f0fb','#cfe0f2'],2.4) for i in range(2)];[put(ht[i%2],(x,y,-.1),i,s) for i,(x,y,s) in enumerate(((-9,24,1),(9,25,1.1),(-4,33,1.),(5,34,1.1),(-16,30,1.2),(16,31,1.2)))]
    # Chatsworth-like great house, far
    sw=mat('st','#f0ddb0','#dcc490',2);gls=mat('gls','#6d8aa0');box(22,6,8,sw,(0,62,4));[box(1.1,.2,2.0,gls,(q,58.9,zz)) for q in np.arange(-9.5,9.6,1.9) for zz in(2.4,5.6)];box(23,6.4,.5,mat('snow','#ffffff'),(0,62,8.2));hills(120,30,mat('snh','#f4f8ff','#dbe6f6',.03),3,400)
    # beds of tropical plants
    T=[bplant(100+i,1.7+.2*i,8,1.8,LG,0,[None,0][i]) for i in range(2)];cp=copier(T)
    for i,(x,y,s) in enumerate(((-3.6,7.6,.85),(3.7,8.2,.9),(-3.9,11.6,1.),(3.9,12.4,1.),(-3.5,15.2,.9),(3.6,15.8,.9))):cp(T[i%2],x,y,0,i,s)
    tc=mat('terra','#d8743f','#bf5f30',4);pot(0,9.0,.46,.62,tc);cp(T[0],0,9.0,.45,.1,.80)
    fs=[fern(20+i) for i in range(4)];fl=[flower(90+i,q,.4) for i,q in enumerate(('#ff5f9a','#ffb03f','#ffffff','#a06ae0'))];g=[grass(i,54,.30,(.10,.26),GP,.012) for i in range(4)]
    for sd in(-1,1):
        for y in np.arange(1.5,16.8,.75):
            x=sd*R.uniform(2.3,3.1)
            for me,a,el in R.choice(fs):put(me,(x,y,.05),a,R.uniform(.7,1.1),0,el*.6)
            for _ in range(5):put(R.choice(fl),(sd*R.uniform(2.0,3.6),y+R.uniform(-.4,.4),.05),R.uniform(0,6),1.2)
        for _ in range(900):put(R.choice(g),(sd*R.uniform(1.95,5.0),R.uniform(-2,16.8),0),R.uniform(0,6),R.uniform(.8,1.3))
    for sd in(-1,1):
        for y in(5.0,8.6,12.2):pot(sd*1.45,y+1.2,.24,.34,tc);[put(me,(sd*1.45,y+1.2,.33),a,.62,0,el*.7) for me,a,el in fs[int(y)%4]]
    for y in(3.2,8,13):lamp(0,y,5.6,170,(1,.95,.84),.6)
    sun(3.4,(1,.95,.86),(.72,.84,1),1.0)
def dukan():
    b=lambda x,y:.03*noise.noise(Vector((x*.3,y*.3,2)))+(1.2*noise.noise(Vector((x*.05,y*.05,4)))+.05*(y-22))*min(1,max(0,(y-22)/10))
    meadow(lambda x,y:(abs(x)<1.7 and 5.5<y<7.4 and R.random()<.55) or (abs(x)<3.2 and 8.6<y<11.5),b,12500,430,size=.72,tall=.07,sx=5.0)
    wd=mat('stw','#d8a066','#b8804a',4,(5,1,1));y0=9.7
    box(4.6,1.3,.10,wd,(0,y0,.92));box(4.6,.08,.75,wd,(0,y0-.6,.52));[box(.12,.12,3.0,mat('stp','#ffffff'),(q,y0+e,1.5)) for q in(-2.3,2.3) for e in(-.6,.75)]
    st=[mat('aw0','#ffd23f'),mat('aw1','#ffffff')];n=10
    for i in range(n):
        x0,x1=-2.7+5.4*i/n,-2.7+5.4*(i+1)/n;m=st[i%2];V=[(x0,y0+.95,3.15),(x1,y0+.95,3.15),(x1,y0-1.15,2.62),(x0,y0-1.15,2.62)]+[(x0+(x1-x0)*q/6,y0-1.16,2.62-.24-.09*math.sin(math.pi*q/6)) for q in range(7)];put(mesh('aw',V,[(0,1,2,3),(3,2,10,9,8,7,6,5,4)],[m]))
    # crates of fruit, banana hands
    cr=mat('crt','#c08a50','#a06f3c',4,(4,1,1));Y=mat('bnY','#ffdf3a','#f7c92a',6);AP=[mat('ap%d'%i,c) for i,c in enumerate(('#e8382e','#8fce3a','#ff9a2e'))]
    for i,q in enumerate((-1.75,-.58,.58,1.75)):
        box(1.05,.9,.08,cr,(q,y0-.1,1.02));[box(1.05,.05,.24,cr,(q,y0-.1+e,1.12)) for e in(-.44,.44)];[box(.05,.9,.24,cr,(q+e,y0-.1,1.12)) for e in(-.5,.5)]
        if i in(1,2):
            for a in range(3):
                for d in range(3):
                    V=[];F=[];cx,cy=q-.33+.33*a,y0-.36+.26*d
                    for f_ in range(5):v,f=fruit(cx-.10+.05*f_,cy,1.20+.05*(d%2),-1.57+.14*(f_-2),.5,.20,Y,.036,1.5);bb=len(V);V+=[tuple(z) for z in v];F+=[tuple(k+bb for k in z) for z in f]
                    put(mesh('hd',V,F,[Y],smooth=True))
        else:[ball(q-.38+.19*a+R.uniform(-.02,.02),y0-.42+.19*d,1.20+.02*R.random(),.10,AP[0 if i==0 else 2]) for a in range(5) for d in range(4)];[ball(q-.29+.19*a,y0-.33+.19*d,1.35,.10,AP[1 if i==0 else 2]) for a in range(4) for d in range(3)]
    for q in(-1.5,-.5,.5,1.5):
        for o in bunchm(0,int(q*10)+40,4):o.location=Vector((q,y0-.3,2.70))+Vector(o.location)*.62;o.scale=Vector(o.scale)*.62
    path_([(-14,13.2),(-6,12.8),(0,13.1),(6,12.7),(14,13.3)],1.5,mat('pth','#e6d3a4','#d2bc88',2),.05);place(gable(6,4,2.6,1.9,mat('h1','#ff9f7a','#f08a64',2),mat('r1','#6b7a94','#54627a',4),mat('ht','#ffffff'),chim=1.5,door='#3f7f8a'),-7.6,20,.25,1.05);place(gable(6,4,2.8,1.9,mat('h2','#8fd0d8','#76bcc6',2),mat('r2','#c8583a','#a8462c',4),mat('ht','#ffffff'),chim=-1.5,door='#e0a83a'),7.4,20.5,-.25,1.05)
    bushes([(-4.2,15.4),(4.4,15.2),(-10.6,15.6),(10.6,15.4),(-2.2,16.2),(2.0,16.4)],1.2);trees([(-3.2,19),(2.8,20),(-12.5,20),(12.8,19),(0,26)],b,46,TP,(6.5,8.5));horizon();far_(4.6,(1,.94,.82))
SETS={'bagh':bagh,'bimar':bimar,'kaanch':kaanch,'dukan':dukan}
