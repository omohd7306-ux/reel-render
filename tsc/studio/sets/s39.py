import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H0,'..','eng'))
from wl import *
from wsets import *
def far_(e=4.6,c=(1,.93,.78)):sun(e,c,(.60,.76,1),1.25)
_src=open(os.path.join(H0,'s22.py')).read();_a=_src.index('def palm(');_b=_src.index('def hut(');exec(_src[_a:_b])
_s31=open(os.path.join(H0,'s31.py')).read();_a=_s31.index('def stage_(');_b=_s31.index('SETS=');exec(_s31[_a:_b])
def amb(c,e):ws_=bpy.data.worlds.new('w');bpy.context.scene.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=e
def sea_(z,y0,c1=('#3fd0cc','#2fb8c4'),c2=('#2388c0','#3a9ccc'),wd=26):
    """bright lagoon that deepens to blue, small chop, foam line on the reef"""
    nx,ny=110,90;V=[];F=[]
    for j in range(ny):
        y=y0+wd*(j/(ny-1))**1.3
        for i in range(nx):x=-60+120*i/(nx-1);V.append((x,y,z+.03*math.sin(y*2.0+x*.4)+.03*noise.noise(Vector((x*.9,y*1.1,1)))))
    for j in range(ny-1):
        for i in range(nx-1):a=j*nx+i;F.append((a,a+1,a+nx+1,a+nx))
    put(mesh('lg',V,F,[mat('lg',*c1,.5,(.35,1.6,1))],smooth=True))
    put(mesh('deep',[(-900,y0+wd-.3,z-.01),(900,y0+wd-.3,z-.01),(900,1400,z-.01),(-900,1400,z-.01)],[(0,1,2,3)],[mat('dp',*c2,.05,(1,2.6,1))]))
    fo=mat('foam','#ffffff','#eafaff',2)
    for q in range(2):
        V=[];n=120;yy=y0+wd-.6+1.5*q
        for i in range(n):x=-60+120*i/(n-1);w=.10+.34*abs(math.sin(x*.7+q*2)*math.sin(x*.23+1));V+=[(x,yy+.3*math.sin(x*.4+q),z+.06),(x,yy+w+.3*math.sin(x*.4+q),z+.06)]
        put(mesh('rf',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],[fo]))
def shoreline(ed,z=.05):
    fo=mat('foam','#ffffff','#eafaff',2);V=[];n=160
    for i in range(n):x=-40+80*i/(n-1);V+=[(x,ed(x)-.05+.10*math.sin(x*2.3),z),(x,ed(x)+.34+.16*math.sin(x*1.7+1),z-.02)]
    put(mesh('sw',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],[fo]))
def shrubs(P,s=(.8,1.3)):
    bs=[bush(i,1.4,.75,TP,.85,.26,9,90) for i in range(3)]
    for x,y,z in P:put(R.choice(bs),(x,y,z),R.uniform(0,6),R.uniform(*s))
def hibis(b,n,sx=5.2,y=(1.5,11),rej=lambda x,y:False):
    fl=[flower(90+i,q,.40) for i,q in enumerate(('#ff5a7a','#ffd23f','#ffffff','#ff8a3a'))]
    for _ in range(n):
        x,yy=R.gauss(0,sx),R.uniform(*y)
        if not rej(x,yy):put(R.choice(fl),(x,yy,b(x,yy)),R.uniform(0,6),R.uniform(.8,1.5))
def tat():
    ed=lambda x:14.6+.5*math.sin(x*.35+1)+.3*math.sin(x*.9)
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))-max(0,y-12.4)*.13
    sand=lambda x,y:y>11.2+.5*math.sin(x*.8)+.35*math.sin(x*2.1)
    meadow(lambda x,y:sand(x,y) or (abs(x)<1.6 and 5.7<y<7.3 and R.random()<.5),b,13500,0,size=.78,tall=.10,sx=5.4,y1=12)
    V=[];xs=np.linspace(-45,45,180);n=len(xs);YS=(-.35,0,1.2,3,6)
    for q in YS:V+=[(x,11.2+.5*math.sin(x*.8)+.35*math.sin(x*2.1)+q,b(x,11.4+q)+.035) for x in xs]
    put(mesh('sand',V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(YS)-1) for i in range(n-1)],[mat('sd','#ffe9b8','#f3d596',1.4)],smooth=True))
    hibis(b,210,rej=sand);sea_(-.30,13.6);shoreline(ed,-.22)
    P=[palm(i,h,l) for i,(h,l) in enumerate(((5.4,1.4),(6.2,-1.3),(4.8,.9),(5.8,-.8)))]
    for x,y,k,a,s in((-2.75,12.3,0,.2,.92),(4.6,11.4,1,.0,1.),(-7.2,12.2,2,1.,1.05),(7.6,12.0,3,2.,1.),(-11,11.6,1,.5,1.1),(11.4,11.8,0,3.,1.),(-5.6,9.2,3,.4,.8),(15,12.2,2,1.,1.1),(-15,12.4,0,2.,1.)):put(P[k],(x,y,b(x,y)-.1),a,s)
    shrubs([(-5.0,10.2,-.05),(5.2,10.4,-.05),(-8.4,10.6,-.05),(8.6,10.2,-.05),(-3.2,10.9,-.05),(6.7,10.9,-.05)],(.7,1.1))
    rk=[rock(i,'#cfc8ba','#a8a092') for i in range(3)]
    for x,y,s in((-9,17,.9),(9.6,18.5,1.1),(-13,21,1.3),(5.8,22,.7),(15,24,1.5),(-5.6,25,.8)):put(R.choice(rk),(x,y,-.45),R.uniform(0,6),s)
    # canoe on the sand
    cw=mat('cn','#e8683a','#d0522a',3,(1,1,4));V=[];F=[]
    for i,u in enumerate(np.linspace(-1,1,11)):w=.36*(1-u*u)**.6;z=.10+.42*abs(u)**3;V+=[(2.0*u,-w,z+.34),(2.0*u,0,z-.02),(2.0*u,w,z+.34)]
    F=[f for i in range(10) for f in((3*i,3*i+3,3*i+4,3*i+1),(3*i+1,3*i+4,3*i+5,3*i+2))]
    with grab() as g:put(mesh('canoe',V,F,[cw],smooth=True));box(.12,.62,.05,mat('cn2','#ffe9b8'),(-.5,0,.40));box(.12,.62,.05,mat('cn2','#ffe9b8'),(.6,0,.40))
    place(g.objs,2.3,12.5,.35,1.05,b(2.3,12.5)+.06);far_()
def khet():
    b=lambda x,y:.03*noise.noise(Vector((x*.3,y*.3,2)))+(1.3*noise.noise(Vector((x*.05,y*.05,4)))+.05*(y-24))*min(1,max(0,(y-24)/10))
    meadow(lambda x,y:7.9<y<20 or (abs(x)<1.6 and 5.7<y<7.4 and R.random()<.5),b,13000,520,size=.80,tall=.10,sx=5.4)
    so=mat('soil','#a8703f','#8a5a32',3);xs=np.linspace(-26,26,40)
    for r_ in range(9):
        y=8.4+1.25*r_;V=[];pr=((-.52,.02),(-.24,.17),(.24,.17),(.52,.02))
        for x in xs:V+=[(x,y+a,z+.02*noise.noise(Vector((x*1.3,y,a)))) for a,z in pr]
        put(mesh('rg',V,[(4*i+k,4*i+4+k,4*i+5+k,4*i+1+k) for i in range(len(xs)-1) for k in range(3)],[so],smooth=True))
        cb=[bush(70+i,.40,.17,('#4fae3a','#6cc850','#3a9630','#8fdc68'),.22,.10,7,60) for i in range(2)] if r_==0 else cb
        for x in np.arange(-13,13.1,.58):
            if r_==0 and abs(x)<2.2:continue
            put(R.choice(cb),(x+R.uniform(-.06,.06),y,.08),R.uniform(0,6),R.uniform(.44,.62))
    fw=mat('rf','#d0a46a','#a87f4c',3,(1,1,5));fence(-15,21,15,21,1.05,fw,'rail')
    place(gable(7,4.4,2.6,2.1,mat('kw','#fff3da','#f0dfba',2),mat('kr','#d8543a','#b8402b',4),mat('ft','#ffffff'),chim=2.0,door='#2f7f9a',win=(-2.2,2.2)),-7.4,25.5,.28,1.05,.0)
    trees([(6.4,24),(10.5,26),(-13,25),(2.4,30),(15,29),(-3,32)],b,46,TP,(6,8));horizon();far_()
DX,DY=.10,9.4
def daftar():
    b=lambda x,y:.03*noise.noise(Vector((x*.3,y*.3,2)))
    pt=lambda x,y:abs(x-DX)<.92 and y>-6
    meadow(lambda x,y:pt(x,y) or y>8.8,b,11500,430,size=.74,tall=.08,sx=5.0,y1=9)
    pv=mat('pv','#f0dcb0','#dcc490',2);put(mesh('pth',[(DX-.86,-8,.03),(DX+.86,-8,.03),(DX+.86,9.1,.03),(DX-.86,9.1,.03)],[(0,1,2,3)],[pv]))
    for i in range(16):y=-3+.78*i;box(1.68,.03,.012,mat('pvl','#c8ac78'),(DX,y,.034))
    # white seaside office with a green veranda, open doorway and dark hall
    w=mat('ow','#fff6e4','#f4e6c8',2);t=mat('ot','#ffffff');gr=mat('og','#3f9a86','#2f8270',3);D0,D1=DX-.62,DX+.62
    box(7.0,.3,4.2,w,(D0-3.5,DY,2.1));box(7.0,.3,4.2,w,(D1+3.5,DY,2.1));box(D1-D0,.3,1.75,w,(DX,DY,3.325))
    box(.12,.36,2.5,t,(D0-.05,DY-.02,1.25));box(.12,.36,2.5,t,(D1+.05,DY-.02,1.25));box(1.55,.36,.14,t,(DX,DY-.02,2.52));box(1.8,.44,.08,gr,(DX,DY-.05,2.64))
    fl=mat('hf','#c98f52','#b57a40',4,(4,1,1));box(1.3,5,.06,fl,(DX,DY+2.4,.0));wl2=mat('hw','#8fc4b4','#7ab09f',2);box(.1,5,2.7,wl2,(D0-.05,DY+2.5,1.3));box(.1,5,2.7,wl2,(D1+.05,DY+2.5,1.3));box(1.5,.1,2.7,wl2,(DX,DY+4.9,1.3));box(1.5,5,.1,t,(DX,DY+2.5,2.6));lamp(DX,DY+2.2,2.2,26,(1,.86,.6),.15);box(.5,.05,.4,mat('pf','#e8b83a'),(DX,DY+4.82,1.5));box(.40,.06,.30,mat('pf2','#5fb0d8'),(DX,DY+4.80,1.5))
    for x in(-4.6,-2.35,2.55,4.8):
        box(1.1,.10,1.5,mat('gl','#7fb8cc','#6aa4ba',.8),(x,DY-.16,1.55));[box(.09,.16,1.66,t,(x+e,DY-.18,1.55)) for e in(-.58,0,.58)];[box(1.24,.16,.09,t,(x,DY-.18,z)) for z in(.75,1.55,2.35)];[box(.42,.08,1.66,gr,(x+sd*.86,DY-.17,1.55)) for sd in(-1,1)]
        bx=mat('fbx','#c8683f','#a8502c',4);box(1.3,.26,.24,bx,(x,DY-.32,.56));fl_=[flower(95+i,q,.30) for i,q in enumerate(('#ff5a7a','#ffd23f','#ffffff'))];[put(R.choice(fl_),(x+R.uniform(-.6,.6),DY-.32+R.uniform(-.09,.09),.66),R.uniform(0,6),R.uniform(.7,1.)) for _ in range(22)]
    rf=mat('orf','#d8603f','#b84a2c',5,(5,1,1));put(mesh('or',[(-8,DY-.7,4.0),(8,DY-.7,4.0),(8,DY+3.2,6.4),(-8,DY+3.2,6.4)],[(0,1,2,3)],[rf]));box(16,.12,.2,t,(0,DY-.7,3.98))
    box(1.7,.9,.10,mat('stp','#e0cfa8','#ccb88c',3),(DX,DY-.45,.03))
    shrubs([(-1.55,DY-.55,0),(1.75,DY-.55,0),(-3.5,DY-.6,0),(3.7,DY-.6,0),(-5.9,DY-.7,0),(6.1,DY-.7,0)],(.45,.65))
    P=[palm(i,h,l) for i,(h,l) in enumerate(((5.2,1.2),(5.8,-1.1)))];put(P[1],(-3.4,7.6,-.1),.0,.95);put(P[0],(3.7,7.9,-.1),3.0,.9)
    trees([(-9,14),(9,14.5),(-4,17),(4.5,17),(0,19)],b,30,TP,(8,10));horizon();far_()
def isl(dug=0):
    """whole small island seen from the air: reef, beach, green ring, plateau (green or mined grey)"""
    r0=lambda a:1+.07*math.sin(2*a+.6)+.045*math.sin(3*a+2)+.02*math.sin(7*a)
    A,B=12.5,10.0
    def h(x,y):
        a=math.atan2(y/B,x/A);q=math.hypot(x/A,y/B)/r0(a);z=.9*(1-q)/.12 if q>.88 else .9+.25*min(1,(.88-q)/.1)+1.5*sm_((.70-q)/.12)
        if dug and q<.62:z-=.55*sm_((.62-q)/.06)
        return max(-.8,z),q
    sm_=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
    n=170;V=[];F=[];mi=[]
    for j in range(n+1):
        for i in range(n+1):x,y=-15+30*i/n,-12.5+25*j/n;V.append((x,y,h(x,y)[0]+(.05*noise.noise(Vector((x*1.2,y*1.2,3))))))
    for j in range(n):
        for i in range(n):
            x,y=-15+30*(i+.5)/n,-12.5+25*(j+.5)/n;z,q=h(x,y);a=j*(n+1)+i
            if q>1.10:continue
            F.append((a,a+1,a+n+2,a+n+1));mi.append(0 if q>.90 else 2 if dug and q<.60 else 1)
    put(mesh('isl',V,F,[mat('is','#fff0c4','#f6dfa4',1),mat('ig','#5cb848','#7fd060',.8),mat('id','#d8cdb4','#b8ab90',1.2)],mi,smooth=True))
    # reef rings
    for k,(s0,s1,c,z) in enumerate(((.96,1.36,('#7fe8dc','#5fd8d0'),-.02),(1.30,1.62,('#3fc4cc','#34b0c4'),-.05))):
        V=[];m=140
        for i in range(m):a=2*math.pi*i/m;w=s1+.05*math.sin(5*a+k);V+=[(A*s0*r0(a)*math.cos(a),B*s0*r0(a)*math.sin(a),z+.0),(A*w*r0(a)*math.cos(a),B*w*r0(a)*math.sin(a),z)]
        put(mesh('rr%d'%k,V,[(2*i,2*i+1,2*((i+1)%m)+1,2*((i+1)%m)) for i in range(m)],[mat('rr%d'%k,*c,.6)]))
    fo=mat('foam','#ffffff')
    for s in(1.015,1.365):
        V=[];m=200
        for i in range(m):a=2*math.pi*i/m;w=.012+.02*abs(math.sin(a*13)*math.sin(a*5+1));V+=[(A*s*r0(a)*math.cos(a),B*s*r0(a)*math.sin(a),.03),(A*(s+w)*r0(a)*math.cos(a),B*(s+w)*r0(a)*math.sin(a),.03)]
        put(mesh('fr',V,[(2*i,2*i+1,2*((i+1)%m)+1,2*((i+1)%m)) for i in range(m)],[fo]))
    put(mesh('oc',[(-700,-300,-.12),(700,-300,-.12),(700,900,-.12),(-700,900,-.12)],[(0,1,2,3)],[mat('oc','#1f86c4','#2f9ad0',.12,(1,2,1))]))
    ts=[tree(500+i,1.5,.05,.25,9,70,.42,.17,pl,.55) for i,pl in enumerate((TP,['#5cb83c','#7ccc50','#48a034','#96dc66'],['#4fae3a','#6cc44c','#3a9a30','#84d058'],['#8fd050','#a8e068','#6cb83e','#78c848']))];ps=[palm(40+i,5.5,1.2) for i in range(2)];k=0
    while k<(950 if not dug else 520):
        x,y=R.uniform(-13,13),R.uniform(-10.5,10.5);z,q=h(x,y)
        if q>.87 or .795<q<.83 or (dug and q<.66):continue
        k+=1;put(R.choice(ts),(x,y,z-.05),R.uniform(0,6),R.uniform(.55,.95))
    for i in range(70):a=R.uniform(0,6.283);q=R.uniform(.86,.92);x,y=A*q*r0(a)*math.cos(a),B*q*r0(a)*math.sin(a);put(R.choice(ps),(x,y,h(x,y)[0]-.03),R.uniform(0,6),R.uniform(.17,.24))
    rd=mat('road','#f2e6c8');V=[];m=160
    for i in range(m):
        a=2*math.pi*i/m
        for q in(.80,.822):x,y=A*q*r0(a)*math.cos(a),B*q*r0(a)*math.sin(a);V.append((x,y,h(x,y)[0]+.07))
    put(mesh('ring',V,[(2*i,2*i+1,2*((i+1)%m)+1,2*((i+1)%m)) for i in range(m)],[rd]))
    hc=('#ffffff','#ffd86a','#ff9f8a','#8fd0e8');rf=('#d8543a','#3f7fb8','#e08a3a')
    for i in range(34):
        a=i*2*math.pi/34+R.uniform(-.05,.05);q=.852;x,y=A*q*r0(a)*math.cos(a),B*q*r0(a)*math.sin(a);z=h(x,y)[0];rz=R.uniform(0,3)
        with grab() as g:box(.52,.38,.30,mat('h'+hc[i%4],hc[i%4]),(0,0,.15));c=rf[i%3];put(mesh('hr',[(-.30,-.25,.28),(.30,-.25,.28),(.30,.25,.28),(-.30,.25,.28),(-.30,0,.50),(.30,0,.50)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],[mat('r'+c,c)]))
        place(g.objs,x,y,rz,1.,z)
    if dug:
        rk=[pinn(i) for i in range(5)];k=0
        while k<760:
            x,y=R.uniform(-8.5,8.5),R.uniform(-7,7);z,q=h(x,y)
            if q>.605:continue
            k+=1;put(R.choice(rk),(x,y,z-.05),R.uniform(0,6),R.uniform(.16,.34))
    for s_,(x,y) in enumerate(((-40,60),(52,88),(8,140),(-90,150))):pass
    far_(4.8)
def pinn(seed,c=('#d8d0bc','#b0a68e')):
    """jagged limestone pinnacle"""
    r=random.Random(seed);V=[];F=[];n=9;m=7
    for i in range(m):
        q=i/(m-1)
        for k in range(n):a=2*math.pi*k/n;w=(.52*(1-q)**.75+.05)*(1+.42*(r.random()-.5));V.append((w*math.cos(a)+.12*math.sin(q*4+seed),w*math.sin(a),1.6*q+.10*r.random()))
    F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(m-1) for k in range(n)]+[tuple((m-1)*n+k for k in range(n))]
    return mesh('pinn%d'%seed,V,F,[mat('pn'+c[0],c[0],c[1],3,(1,1,2.5))])
def khan():
    b=lambda x,y:.10*noise.noise(Vector((x*.4,y*.4,2)))+.04*noise.noise(Vector((x*1.6,y*1.6,2)))-1.1*min(1,max(0,(y-9.5)/3))+.10*max(0,y-26)
    ground(120,120,-60,-20,240,240,b,mat('kg','#e8dabc','#d2c19a',.8))
    g=[grass(i,54,.32,(.10,.26),GP,.012) for i in range(5)];fl=[flower(i+1,q,.32) for i,q in enumerate(('#ffffff','#ffd23f'))]
    # surviving green: tufts at the near edge and islands of grass
    k=0
    while k<5200:
        x,y=R.gauss(0,5.2),R.uniform(-2,8.6);k+=1
        if noise.noise(Vector((x*.45+4,y*.45,3)))>(.02 if y>5.2 else -.18) and not(abs(x)<1.5 and 5.8<y<7.4):put(R.choice(g),(x,y,b(x,y)),R.uniform(0,6),R.uniform(.7,1.2)) if R.random()>.03 else put(R.choice(fl),(x,y,b(x,y)),R.uniform(0,6),1.)
    ps=[pinn(i) for i in range(6)];k=0
    while k<430:
        y=R.uniform(9.6,46);x=R.uniform(-.75,.75)*(y+4);k+=1
        if abs(x)<1.2 and y<11:continue
        put(R.choice(ps),(x,y,b(x,y)-.12),R.uniform(0,6),R.uniform(.7,1.7)*(1+.012*y))
    for x,y,s in((-2.6,8.6,.7),(2.7,8.8,.8),(-3.6,7.6,.55),(3.7,7.4,.6)):put(R.choice(ps),(x,y,b(x,y)-.08),R.uniform(0,6),s)
    pebbles(lambda:(R.gauss(0,3.4),R.uniform(3,9),.03),320,(.02,.07),('#d8ccae','#b8aa88'))
    # rusty conveyor
    ru=mat('ru','#b8683a','#94502c',3);[box(.16,.16,4.4-.34*i,ru,(6+1.7*i,23+.3*i,(4.4-.34*i)/2-1)) for i in range(5)];box(10.5,.5,.35,ru,(9.4,23.6,2.9),.18,0,.19)
    P=[palm(i,h,l) for i,(h,l) in enumerate(((5.4,1.2),(6.0,-1.1),(4.8,.8)))];[put(P[i%3],(x,y,b(x,y)-.2),i*1.1,1.) for i,(x,y) in enumerate(((-9.5,30),(-13,34),(14,33),(18,38),(-19,37),(5,42),(-4,44)))]
    trees([(-24,46),(24,48)],b,40,TP,(6,8),(50,80));sea_(-.6,95,wd=30);far_()
def udan():
    b=lambda x,y:.03*noise.noise(Vector((x*.3,y*.3,2)))-max(0,y-31)*.12
    rw=lambda x,y:8.7<y<15.6
    meadow(lambda x,y:rw(x,y) or y>29 or (abs(x)<1.6 and 5.9<y<7.4 and R.random()<.5),b,14000,520,size=.72,tall=.07,sx=6.2,y1=29)
    ts=mat('tar','#8a929c','#7a828c',1.6);put(mesh('rwy',[(-70,8.75,.04),(70,8.75,.04),(70,15.6,.04),(-70,15.6,.04)],[(0,1,2,3)],[ts]));wt=mat('chalk','#ffffff')
    for y in(9.0,15.3):box(140,.13,.012,wt,(0,y,.045))
    for x in np.arange(-60,60,3.2):box(1.7,.20,.012,wt,(x,12.1,.045))
    # little terminal + tower
    with grab() as g:
        w=mat('tw','#fff3da','#f0dfba',2);bl=mat('tb','#3f8fd0','#2f78b8',3);gl=mat('gl','#7fc0d8','#6aa8c4',.8);box(9,3.4,2.6,w,(0,0,1.3));box(9.8,4.2,.28,bl,(0,0,2.74));[box(1.0,.1,1.3,gl,(q,-1.72,1.45)) for q in(-3.6,-2.4,2.4,3.6)];box(1.7,.1,1.9,gl,(0,-1.72,.95));box(3.4,.10,.5,mat('sg','#ffd23f'),(0,-1.9,3.2))
        cyl(5.8,.4,0,.9,5.0,w,16,.7);cyl(5.8,.4,5.0,1.0,1.1,gl,16,1.25);cyl(5.8,.4,6.1,1.45,.22,bl,16);cyl(5.8,.4,6.3,.05,1.1,mat('ft','#ffffff'),6)
    place(g.objs,-7.2,22.0,.16,1.05)
    for sd,x in((1,-3.4),(1,5.2)):cyl(x,17.4,0,.05,3.0,wt,8);put(mesh('wsk%d'%x,[(x,17.4,2.95),(x,17.4,2.45),(x+1.3,17.3,2.50),(x+1.3,17.3,2.74)],[(0,1,2,3)],[mat('wsk','#ff7a3a')]))
    P=[palm(i,h,l) for i,(h,l) in enumerate(((5.6,1.3),(6.2,-1.2),(5.0,.9)))];[put(P[i%3],(x,y,b(x,y)-.1),i*1.3,R.uniform(.9,1.1)) for i,(x,y) in enumerate(((2.6,25),(5.6,27),(9.4,24.6),(13,27),(17,25.4),(-14.6,26),(-18,24.6),(-1.4,28),(22,27),(-23,27),(11,29),(7.6,29)))]
    shrubs([(x,R.uniform(23,28),0) for x in np.linspace(1,24,16)]+[(x,R.uniform(25,28),0) for x in np.linspace(-26,-12,9)],(.9,1.5));sea_(-.5,34,wd=30)
    [lump_(x,y,r_,h_,i) for i,(x,y,r_,h_) in enumerate(((60,330,60,20),(-90,380,80,26)))];far_()
def lump_(x,y,r_,h_,s):
    V=[];n=26;m=8
    for j in range(m):
        q=j/(m-1)
        for i in range(n):a=2*math.pi*i/n;V.append((x+r_*(1-q)*math.cos(a)*1.6,y+r_*(1-q)*math.sin(a),h_*math.sin(q*1.57)*(1+.2*noise.noise(Vector((i*.4,j*.5,s))))-.5))
    put(mesh('lp%d'%s,V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m-1) for i in range(n)],[mat('lp','#7fb8b0','#98c8bc',.05)],smooth=True))
SETS={'tat':tat,'khet':khet,'daftar':daftar,'dweep':isl,'dweep2':lambda:isl(1),'khan':khan,'udan':udan,'manch':stage_}
