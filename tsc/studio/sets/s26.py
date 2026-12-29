import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
def far_(e=4.5,c=(1,.94,.82)):sun(e,c,(.60,.74,1),1.2)
def amb(c,e):ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=e
def park():
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))+(1.5*noise.noise(Vector((x*.05,y*.05,4)))+.05*(y-15))*min(1,max(0,(y-15)/10))
    pth=lambda y:-2.9+.5*math.sin(y*.35);meadow(lambda x,y:(abs(x)<1.4 and 5.9<y<7.4 and R.random()<.55) or (abs(x-6.6)<1.3 and 6.2<y<7.6 and R.random()<.5) or (abs(x-6.9)<1.0 and 8.0<y<10) or abs(x-pth(y))<.62,b,11000,700,size=.66,tall=.07,sx=5.6)
    path_([(pth(y),y) for y in np.linspace(-8,34,40)],1.15,mat('pth','#ecd6a6','#d6ba84',2),.05)
    # bench
    wd=mat('bw','#c98a4e','#a56c38',4,(6,1,1));ir=mat('irn','#3f5a4a');[box(1.7,.12,.05,wd,(2.35,9.3+.15*j,.46)) for j in range(3)];[box(1.7,.05,.12,wd,(2.35,9.72,.66+.17*j)) for j in range(3)];[box(.07,.5,.46,ir,(2.35+q,9.45,.23)) for q in(-.7,.7)];[box(.07,.06,.7,ir,(2.35+q,9.76,.70)) for q in(-.7,.7)]
    # playground slide
    rd=mat('sr','#e8483a');ye=mat('sy','#ffc62e');bl=mat('sb','#3f8fd8');sx,sy=-5.4,14.5
    for q in(-.45,.45):box(.09,.09,2.5,bl,(sx+q,sy+.45,1.25));box(.09,.09,2.5,bl,(sx+q,sy-.45,1.25))
    box(1.05,1.05,.09,ye,(sx,sy,1.75));[box(.9,.06,.06,ye,(sx,sy+.55,.3+.32*j)) for j in range(5)];L=math.hypot(2.6,1.6);box(L,.85,.07,rd,(sx+1.75,sy,.98),0,0,math.atan2(1.6,2.6));[box(L,.06,.26,ye,(sx+1.75,sy+q,1.08),0,0,math.atan2(1.6,2.6)) for q in(-.45,.45)];V=[(sx-.7,sy-.7,2.5),(sx+.7,sy-.7,2.5),(sx+.7,sy+.7,2.5),(sx-.7,sy+.7,2.5),(sx,sy,3.3)];put(mesh('ro',V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[rd]))
    # little wooden outhouse
    with grab() as g:
        pl=mat('pl','#c9935a','#a87342',5,(5,1,.6));rf=mat('orf','#c8483a','#a8362c',4);dr=mat('odr','#7fb8a0','#69a08a',4,(5,1,.6))
        box(1.45,1.35,2.15,pl,(0,0,1.075));box(.84,.10,1.78,dr,(0,-.70,.94));box(.98,.06,1.92,mat('otr','#f0dfc0'),(0,-.68,.98));V=[(-.95,-.98,2.08),(.95,-.98,2.08),(.95,0,2.68),(-.95,0,2.68),(-.95,.98,2.08),(.95,.98,2.08)];put(mesh('rfo',V+[(p[0],p[1],p[2]+.09) for p in V],[(0,1,2,3),(3,2,5,4),(6,7,8,9),(9,8,11,10),(0,1,7,6),(4,5,11,10)],[rf]));put(mesh('gbo',[(-.70,-.66,2.1),(.70,-.66,2.1),(0,-.66,2.62),(-.70,.66,2.1),(.70,.66,2.1),(0,.66,2.62)],[(0,1,2),(3,5,4)],[pl]))
        ht=mat('oht','#3a2a20');put(mesh('hrt',[(.13*math.sin(a)**3*1.0,-.765,1.48+.12*(math.cos(a)*.81-.31*math.cos(2*a)-.12*math.cos(3*a)-.06*math.cos(4*a))) for a in np.linspace(0,6.283,28,endpoint=False)],[tuple(range(28))],[ht]));ball(.32,-.79,.95,.045,mat('okn','#ffd23f'))
    place(g.objs,6.9,9.0,.06)
    trees([(-4.0,21),(4.6,20),(-12,20),(13,24),(0,30),(10.6,14.5),(-9.6,16.5)],b,46,TP,(6,8));bushes([(-1.6,12.5),(5.4,13.2),(-7.6,12.2),(5.0,10.8),(9.0,10.6)],1.0)
    fence(-15,17.4,15,17.4,1.0,mat('wf','#fbf6ea','#e8e0cc',3));horizon();far_()
FL=('#f2909c','#dd6b7c');
def bore(name,cy,rad,y0,y1,m,nu=48,dv=.12,sq=1.):
    V=[];F=[];nv=int((y1-y0)/dv)
    for j in range(nv+1):
        y=y0+(y1-y0)*j/nv;cx,cz=cy(y)
        for i in range(nu):a=2*math.pi*i/nu;r=rad(y,a);V.append((cx+r*math.cos(a),y,cz+r*sq*math.sin(a)))
    for j in range(nv):
        for i in range(nu):a=j*nu+i;b=j*nu+(i+1)%nu;F.append((a,a+nu,b+nu,b))
    put(mesh(name,V,F,[m],smooth=True))
def tube_():
    fl=mat('fle',*FL,1.4);cy=lambda y:(.45*math.sin(y*.33),-.30*y);bore('t',cy,lambda y,a:1.28+.10*math.sin(y*4.4)+.07*noise.noise(Vector((math.cos(a)*1.6,math.sin(a)*1.6,y*.9))),-4,30,fl)
    vn=mat('ven','#c2485e')
    for i in range(8):
        a=i*.8+.3;V=[];F=[];L=[(cy(y)[0]+1.17*math.cos(a+.25*math.sin(y*.8+i)),y,cy(y)[1]+1.17*math.sin(a+.25*math.sin(y*.8+i))) for y in np.linspace(-3,29,90)];tube(V,F,L,[.016]*len(L),5);put(mesh('v',V,F,[vn],smooth=True))
    for y in np.arange(-2,30,3.4):x,z=cy(y);lamp(x,y,z+.75,34,(1,.80,.72),.35)
    put(mesh('ec',[(cy(29.5)[0]+1.6*math.cos(a),29.5,cy(29.5)[1]+1.6*math.sin(a)) for a in np.linspace(0,6.283,24,endpoint=False)],[tuple(range(24))],[emit('ecm','#ffb0a0',.7)]));amb((1,.62,.62),.34)
def stom():
    fl=mat('fle',*FL,1.1);V=[];F=[];nu,nv=96,54
    for j in range(nv+1):
        for i in range(nu):
            th=2*math.pi*i/nu;ph=math.pi*j/nv;d=np.array([math.sin(ph)*math.cos(th),math.sin(ph)*math.sin(th),math.cos(ph)]);fold=.075*math.sin(9*th+3.2*noise.noise(Vector(d*1.7)))*math.sin(ph);r=1+fold+.06*noise.noise(Vector(d*3));V.append((d[0]*4.7*r,5.4+d[1]*7.4*r,1.5+d[2]*3.3*r))
    for j in range(nv):
        for i in range(nu):a=j*nu+i;b=j*nu+(i+1)%nu;F.append((a,a+nu,b+nu,b))
    put(mesh('cav',V,F,[fl],smooth=True))
    # back ledge
    ld=mat('led','#f7a3ac','#e88794',1.6);V=[];F=[];n=60
    for i in range(n):
        x=-5+10*i/(n-1);f=7.75+.25*math.sin(x*1.7)+.12*math.sin(x*4.1)
        V+=[(x,f-.12,-.4),(x,f,.22+.04*math.sin(x*3)),(x,f+.35,.34+.03*math.sin(x*2.2)),(x,13,.46)]
        if i:
            for k in range(3):a=4*(i-1)+k;F.append((a,a+4,a+5,a+1))
    put(mesh('ledge',V,F,[ld],smooth=True))
    water([(-8,-6),(8,-6),(8,9),(-8,9)],0,('#b6ff4e','#93ea34'),'acid',(1,2.2,1),1.1);fo=emit('acf','#c4f27a',.85)
    for i in range(120):x,y=R.gauss(0,1.9),R.uniform(1.6,7.5);ball(x,y,-.02,R.uniform(.03,.13),fo,.75)
    # way out: a ring in the wall
    rm=mat('rim','#ffb3bb','#f08d9b',2);dk=mat('dkp','#5a1c2c');cx,cy_,cz=1.75,10.9,1.55;V=[];F=[];nu,nv=36,12
    for i in range(nu):
        a=2*math.pi*i/nu
        for j in range(nv):b=2*math.pi*j/nv;r=.78+.07*math.sin(a*8)+.24*math.cos(b);V.append((cx+r*math.cos(a),cy_+.24*math.sin(b),cz+r*math.sin(a)))
    for i in range(nu):
        for j in range(nv):F.append((i*nv+j,((i+1)%nu)*nv+j,((i+1)%nu)*nv+(j+1)%nv,i*nv+(j+1)%nv))
    put(mesh('rim',V,F,[rm],smooth=True));put(mesh('hol',[(cx+.75*math.cos(a),cy_-.02,cz+.75*math.sin(a)) for a in np.linspace(0,6.283,30,endpoint=False)],[tuple(range(30))],[dk]))
    lamp(0,1.4,3.6,210,(1,.86,.72),.6);lamp(-2.4,6.2,2.9,95,(1,.74,.62),.4);lamp(2.2,8.6,3.2,95,(1,.80,.66),.4);lamp(0,6.4,.35,26,(.80,1,.35),.5);lamp(0,-1.2,2.2,90,(1,.9,.8),.6);amb((1,.66,.62),.40)
def finger(seed,h,r,m):
    q=random.Random(seed);V=[];F=[];n=10;nr=9;lx,ly=q.gauss(0,.12),q.gauss(0,.12)
    for j in range(nr+1):
        u=j/nr;rr=r*(1.12-.25*u) if u<.72 else r*.94*math.sqrt(max(0,1-((u-.72)/.28)**2))+.001
        for i in range(n):a=2*math.pi*i/n;V.append((lx*u*u+rr*math.cos(a),ly*u*u+rr*math.sin(a),h*u))
    for j in range(nr):
        for i in range(n):a=j*n+i;b=j*n+(i+1)%n;F.append((a,b,b+n,a+n))
    return mesh('fin%d'%seed,V,F,[m],smooth=True)
def vil():
    wl_=mat('vw','#e86f86','#d2566f',1.2);bore('vt',lambda y:(.25*math.sin(y*.3),2.05),lambda y,a:3.0+.16*math.sin(y*2.1)+.12*noise.noise(Vector((math.cos(a)*2,math.sin(a)*2,y*.6))),-7,34,wl_,56,.18,.72)
    ms=[mat('vi%d'%i,a,b,3,rand=.10) for i,(a,b) in enumerate((('#ff9db2','#f57f98'),('#ffb3c2','#ff92aa'),('#f88299','#e8687f')))];fs=[finger(i,R.uniform(.34,.62),R.uniform(.050,.075),ms[i%3]) for i in range(9)];fb=[finger(20+i,R.uniform(.62,.95),R.uniform(.075,.10),ms[i%3]) for i in range(6)]
    k=0
    while k<6200:
        y=-6+34*R.random()**1.25;a=R.uniform(-math.pi,0) if R.random()<.66 else R.uniform(0,math.pi);cx=.25*math.sin(y*.3);r=2.98+.16*math.sin(y*2.1);x=cx+r*math.cos(a);z=2.05+r*.72*math.sin(a);k+=1
        mid=abs(x-cx)<.95 and a<0
        if mid and 5.2<y<7.3 and R.random()<.7:continue
        nx,nz=-math.cos(a)*.72,-math.sin(a);tl=math.atan2(nx,nz)
        o=put(R.choice(fs if mid or R.random()<.5 else fb),(x,y,z-.04),0,R.uniform(.75,1.2)*(.62 if mid else 1),R.gauss(0,.12),tl+R.gauss(0,.12))
    for _ in range(5200):
        y=-5+26*R.random()**1.2;x=.25*math.sin(y*.3)+R.gauss(0,.75);r=2.98+.16*math.sin(y*2.1)
        if abs(x)>1.7 or (abs(x)<1.3 and 5.4<y<7.0 and R.random()<.5):continue
        put(R.choice(fs),(x,y,2.05-.72*math.sqrt(r*r-x*x)-.03),0,R.uniform(.42,.75),R.gauss(0,.16),R.gauss(0,.16))
    gl=[mat('gl%d'%i,c) for i,c in enumerate(('#ffffff','#ffd23f','#ffa02e'))]
    for _ in range(130):y=R.uniform(5,26);x=R.choice([-1,1])*R.uniform(.5,1.9);box(.055,.055,.055,R.choice(gl),(x,y,R.uniform(.8,2.8)),R.uniform(0,3),R.uniform(0,3))
    for y in np.arange(-5,30,4.2):lamp(.4*math.sin(y),y,3.2,125,(1,.84,.78),.5)
    put(mesh('ec',[(.25+2.9*math.cos(a),33.5,2.05+2.3*math.sin(a)) for a in np.linspace(0,6.283,24,endpoint=False)],[tuple(range(24))],[emit('ecm','#ffb0a0',.8)]));amb((1,.70,.72),.50)
def colon():
    fl=mat('col_','#e09aa6','#c97886',1.3);bore('co',lambda y:(.5*math.sin(y*.24),1.35),lambda y,a:1.72+.26*abs(math.sin(y*1.15))+.09*noise.noise(Vector((math.cos(a)*2,math.sin(a)*2,y*.6)))-.10*math.exp(-((a%(2*math.pi/3))-1)**2/.02),-6,34,fl,60,.10,.80)
    fm=mat('cof','#cf8590','#b56b78',1.5);put(mesh('cfl',[(-1.3,-6,.10),(1.3,-6,.10),(1.3,34,.10),(-1.3,34,.10)],[(0,1,2,3)],[fm]));pb=[rock(i,'#b8707a','#9a5866') for i in range(3)]
    for _ in range(260):y=R.uniform(-4,24);x=R.choice([-1,1])*R.uniform(.7,1.4);put(R.choice(pb),(x,y,.10+max(0,abs(x)-1)*.3),R.uniform(0,6),R.uniform(.04,.15))
    for y in np.arange(-4.5,30,3.6):lamp(.5*math.sin(y*.24),y,2.35,78,(1,.80,.62),.4)
    put(mesh('ec',[(.5*math.sin(33.5*.24)+1.9*math.cos(a),33.5,1.35+1.6*math.sin(a)) for a in np.linspace(0,6.283,24,endpoint=False)],[tuple(range(24))],[emit('ecm','#ffc0a0',.8)]));amb((1,.74,.68),.40)
SETS={'park':park,'tube':tube_,'stom':stom,'vil':vil,'colon':colon}
