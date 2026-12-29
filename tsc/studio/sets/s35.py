import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H0,'..','eng'))
from wl import *
from wsets import *
def far_(e=4.6,c=(1,.93,.78)):sun(e,c,(.60,.74,1),1.2)
def earthm():
    return [(.02,.16,.50),(.05,.34,.66),(.13,.46,.10),(.08,.34,.07),(.42,.42,.13),(.95,.97,1)]
def vemit():
    m=bpy.data.materials.new('ve');m.use_nodes=True;n=m.node_tree.nodes;n.clear();a=n.new('ShaderNodeVertexColor');a.layer_name='c';e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial');m.node_tree.links.new(a.outputs[0],e.inputs[0]);m.node_tree.links.new(e.outputs[0],o.inputs[0]);m.cycles.emission_sampling='NONE';return m
def earth(x,y,z,r,rot=(0,0,0),k=1.7,d0=(0,-.45,1),cap=1.35,nr=250,na=420,nc=520,cs=.017):
    """green toon planet: a fine cap facing the camera, puffy clouds on top"""
    d0=Vector(d0).normalized();u=d0.cross(Vector((1,0,0))).normalized();w=d0.cross(u);E=earthm();o=Vector(rot);P=[];C=[]
    dr=lambda th,a:d0*math.cos(th)+(u*math.cos(a)+w*math.sin(a))*math.sin(th)
    hf=lambda v:(lambda q:noise.noise(q)+.5*noise.noise(q*2.1)+.25*noise.noise(q*4.3)+.13*noise.noise(q*9)+.07*noise.noise(q*19))(v*k+o)
    for i in range(nr+1):
        for j in range(na):
            v=dr(cap*i/nr+1e-4,2*math.pi*j/na);h=hf(v);q=min(1,max(0,(h+.30)/.05));l=min(1,max(0,(h+.38)/.10));g=E[2] if noise.noise((v*k+o)*3+Vector((7,0,0)))>-.05 else E[3];g=E[4] if h>.45 else g
            sea=[p*(1-l)+c*l for p,c in zip(E[0],E[1])];c=[p*(1-q)+e*q for p,e in zip(sea,g)];lt=.62+.62*max(0,v.dot(Vector(SUN)));C.append((*[min(1,e*lt) for e in c],1));P.append(v*(1+.003*q))
    put(mesh('earth',P,[(i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na) for i in range(nr) for j in range(na)],[vemit()],None,C,None,True),(x,y,z),0,r)
    m=emit('cle','#f6faff',.97);m.cycles.emission_sampling='NONE';rr=random.Random(6);n=0;t=0;c0=Vector((x,y,z))
    while n<nc and t<60000:
        t+=1;v=dr(cap*math.sqrt(rr.random()),rr.uniform(0,6.283))
        if noise.noise(v*k*1.7+o*3)+.4*noise.noise(v*k*4.5+o)<.27:continue
        p=c0+v*r*1.012;S=r*cs*rr.uniform(.7,1.7);b=ball(p.x,p.y,p.z,S,m);b.scale=(S*1.5,S*1.5,S*.55);b.rotation_euler=v.to_track_quat('Z','Y').to_euler();n+=1
# ---------- floating country ----------
CC=(0,24)
def cells():
    r=random.Random(11);S=[(0,0)]+[(5.0*math.cos(a+.3),4.4*math.sin(a+.3)) for a in np.linspace(0,2*math.pi,6)[:-1]]+[(10.*math.cos(a),8.6*math.sin(a)) for a in np.linspace(0,2*math.pi,10)[:-1]]
    S=[(x+r.uniform(-.7,.7),y+r.uniform(-.7,.7)) for x,y in S];return S
def coast(a):return 12.6+1.0*math.sin(3*a+1)+.8*math.sin(5*a)+.4*math.sin(9*a+2)
def cellpoly(i,S):
    n=140;P=[];x0,y0=S[i]
    for k in range(n):
        a=2*math.pi*k/n;d=(math.cos(a),math.sin(a));lo,hi=0,30
        for _ in range(22):
            m=(lo+hi)/2;x,y=x0+d[0]*m,y0+d[1]*m;ok=math.hypot(x,y/.86)<coast(math.atan2(y/.86,x)) and all((x-x0)**2+(y-y0)**2<=(x-u)**2+(y-v)**2 for j,(u,v) in enumerate(S) if j!=i)
            lo,hi=(m,hi) if ok else (lo,m)
        P.append((x0+d[0]*lo,y0+d[1]*lo))
    return P
def desh(spread=1.0,shr=.985):
    S=cells();gt=mat('gtop','#4fae40','#6cc452',.5);so=mat('soil','#a8713f','#7d4f2b',1.2,(1,1,2));g=[grass(i,60,.42,(.12,.30),GP,.018) for i in range(5)];fs=[flower(i+1,q,.5) for i,q in enumerate(('#ffffff','#ffd23f','#ff7f9a','#b98af0'))]
    ts=[tree(i,R.uniform(2.6,3.6),.16,.36,8,90,.72,.30,TP,1.15) for i in range(4)];hs=0
    for i in range(len(S)):
        P=cellpoly(i,S);sx,sy=S[i];ox,oy=CC[0]+sx*(spread-1),CC[1]+sy*(spread-1);rr=random.Random(i);oz=0 if spread<1.05 else rr.uniform(-1.3,1.0);Q=[(sx+(x-sx)*shr+ox,sy+(y-sy)*shr+oy) for x,y in P];cx,cy=sx+ox,sy+oy;n=len(Q)
        put(mesh('ct',[(cx,cy,oz+.12)]+[(x,y,oz) for x,y in Q],[(0,1+k,1+(k+1)%n) for k in range(n)],[gt]))
        L=[[(cx+(x-cx)*q+(.25*noise.noise(Vector((x,y,q*4))) if q<1 else 0),cy+(y-cy)*q,oz-z) for x,y in Q] for q,z in((1,0),(.97,.7),(.80,1.8),(.50,3.2),(.16,4.6))];V=sum(L,[]);put(mesh('cs',V,[(a*n+k,(a+1)*n+k,(a+1)*n+(k+1)%n,a*n+(k+1)%n) for a in range(4) for k in range(n)],[so]))
        inn=lambda x,y,m=.93:_in(x,y,cx,cy,Q,m)
        x0,x1,y0,y1=min(q[0] for q in Q),max(q[0] for q in Q),min(q[1] for q in Q),max(q[1] for q in Q);ar=(x1-x0)*(y1-y0)
        for _ in range(int(ar*9)):
            x,y=R.uniform(x0,x1),R.uniform(y0,y1)
            if inn(x,y,.985):put(R.choice(g),(x,y,oz+.08),R.uniform(0,6),R.uniform(.8,1.3))
        for _ in range(int(ar*.7)):
            x,y=R.uniform(x0,x1),R.uniform(y0,y1)
            if inn(x,y):put(R.choice(fs),(x,y,oz+.08),R.uniform(0,6),1.1)
        T=0;t_=0
        while T<2 and t_<120:
            t_+=1;x,y=R.uniform(x0,x1),R.uniform(y0,y1)
            if inn(x,y,.80) and math.hypot(x-cx,y-cy)>1.5 and (y>cy+.3 or abs(x-cx)>1.6):put(R.choice(ts),(x,y,oz),R.uniform(0,6),R.uniform(.55,.78));T+=1
        wc=('#fff1d0','#f6d7c0','#e8efe0','#f3e2bd')[i%4];rc=('#c8543a','#3f7fa8','#7a5aa8','#4f8f5a','#d08a2e')[i%5]
        if i!=0:place(gable(2.6,1.9,1.3,1.1,mat('hw%d'%(i%4),wc),mat('hr%d'%(i%5),rc,None),mat('ht','#ffffff'),.22,win=(-.8,.8)) if i%2 else gable(1.9,1.7,1.7,1.0,mat('hw%d'%(i%4),wc),mat('hr%d'%(i%5),rc),mat('ht','#ffffff'),.2,win=()),cx-.1,cy+.2,rr.uniform(-.35,.35),1.05,oz+.08)
def _in(x,y,cx,cy,Q,m):
    n=len(Q);a=math.atan2(y-cy,x-cx)%(2*math.pi);k=int(a/(2*math.pi)*n)%n;return math.hypot(x-cx,y-cy)<m*math.hypot(Q[k][0]-cx,Q[k][1]-cy)
def seacloud():
    m=mat('cloudm','#ffffff');r=random.Random(3)
    for _ in range(46):
        a=r.uniform(0,6.28);d=r.uniform(17,60);x,y=CC[0]+d*math.cos(a),CC[1]+d*math.sin(a)
        if y<4:continue
        z=r.uniform(-13,-7);S=r.uniform(.8,1.7)
        for _ in range(9):ball(x+r.gauss(0,2.4)*S,y+r.gauss(0,1.2)*S,z+r.uniform(0,1.4)*S,r.uniform(1.0,2.0)*S,m)
def ek():desh(1.0,.985);seacloud();far_()
def pand():desh(1.42,.97);seacloud();far_()
def khali():
    seacloud();far_();g=[grass(i,60,.42,(.12,.30),GP,.018) for i in range(4)];gt=mat('gtop','#4fae40','#6cc452',.5);so=mat('soil','#a8713f','#7d4f2b',1.2);x0,y0=CC
    n=40;L=[[(x0+q*(1+.12*math.sin(3*a)+.08*math.sin(7*a))*math.cos(a),y0+q*math.sin(a),z) for a in np.linspace(0,6.2832,n+1)[:-1]] for q,z in((2.4,0),(2.3,-.5),(1.6,-1.5),(.4,-2.7))]
    put(mesh('t',L[0],[tuple(range(n))],[gt]));V=sum(L,[]);put(mesh('u',V,[(a*n+k,(a+1)*n+k,(a+1)*n+(k+1)%n,a*n+(k+1)%n) for a in range(3) for k in range(n)],[so]))
    for _ in range(260):a=R.uniform(0,6.28);d=2.25*math.sqrt(R.random());put(R.choice(g),(x0+d*math.cos(a),y0+d*math.sin(a),0),R.uniform(0,6),R.uniform(.8,1.3))
# ---------- launch steppe ----------
def pad():
    b=lambda x,y:.03*noise.noise(Vector((x*.3,y*.3,2)))+(1.2*noise.noise(Vector((x*.05,y*.05,4)))+.04*(y-40))*min(1,max(0,(y-40)/10))
    inp=lambda x,y:abs(x)<7.5 and 21<y<34
    meadow(lambda x,y:(abs(x-.1*math.sin(y*.4))<.9 and 8.4<y<22) or inp(x,y) or (abs(x)<1.6 and 5.6<y<8 and R.random()<.5),b,13500,700,size=.85,tall=.10,sx=5.4)
    path_([(.1*math.sin(y*.4),y) for y in np.linspace(8.4,21.5,14)],1.7,mat('pth','#dfc99a','#c9ae78',2),.05)
    co=mat('conc','#d8d4c8','#c2bdae',.8);box(15,13,.5,co,(0,27.5,.12));box(8,8,.9,mat('conc2','#b9b4a6','#a6a192',1),(0,27.5,.3));box(3.6,3.6,.12,mat('soot','#4a4744','#6a6560',1),(0,27.5,.80))
    st=mat('steel','#e06a3a','#c85a30',2);wh=mat('whs','#f3f1ea')
    for sd in(-1,1):
        x=sd*3.5
        for dx in(-.55,.55):
            for dy in(-.55,.55):box(.16,.16,13,st,(x+dx,28+dy,7.2))
        for k in range(13):
            z=1.2+k
            box(1.25,.10,.10,st,(x,27.45,z));box(.10,1.2,.10,st,(x+.55*-sd,28,z))
            box(1.55,.07,.07,st,(x,27.42,z+.5),0,0,.73*(1 if k%2 else -1))
        for z in(5,9,12.6):box(1.7,1.5,.14,wh,(x,28,z));
        box(1.3,.5,.18,st,(x-sd*1.1,28,9.2));box(1.3,.5,.18,st,(x-sd*1.1,28,5.2))
    # bunker, tanks and flags
    for x in(-10.5,-13.4):cyl(x,33,0,1.2,3.2,wh,20);ball(x,33,3.2,1.2,wh,.5);cyl(x,33,1.4,1.22,.35,mat('bb','#3f7fd8'),20)
    place(gable(5,3.4,2.2,1.0,mat('bw2','#f3e2bd'),mat('br2','#3f7fa8'),mat('ht','#ffffff'),win=(-1.6,1.6)),11.4,33,-.25,1.0)
    fence(-16,21,-7.8,21,1.0,None,'rail');fence(7.8,21,16,21,1.0,None,'rail');trees([(-14,40),(15,41),(-20,37),(21,38)],b,40,TP,(6,8),(56,110));hills(110,20,mat('ph1','#8fd05c','#6cbc4c',.035),2,400,60);hills(160,34,mat('ph2','#d9cf72','#9acb60',.018),5,500,90);hills(225,50,mat('ph3','#7fb09a','#a0c8a8',.02),4,600);far_()
# ---------- landing steppe ----------
KX,KY=2.35,9.4
def utar():
    b=lambda x,y:.03*noise.noise(Vector((x*.3,y*.3,2)))+(1.4*noise.noise(Vector((x*.05,y*.05,4)))+.05*(y-26))*min(1,max(0,(y-26)/10))
    snow=lambda x,y:noise.noise(Vector((x*.24+3,y*.24,5)))>.30 and y>8.6
    kp=lambda x,y:math.hypot(x-KX,(y-KY))<1.25
    meadow(lambda x,y:snow(x,y) or kp(x,y) or (abs(x)<1.7 and 5.4<y<7.8 and R.random()<.55),b,12500,560,size=.80,tall=.10,sx=5.2)
    V=[];F=[];d=.35
    for y in np.arange(8.4,30,d):
        for x in np.arange(-16,16,d):
            if snow(x+d/2,y+d/2):k=len(V);V+=[(x+a+.10*noise.noise(Vector((x+a,y+c,1))),y+c,b(x+a,y+c)+.055) for a,c in((0,0),(d,0),(d,d),(0,d))];F.append((k,k+1,k+2,k+3))
    put(mesh('snow',V,F,[mat('snow','#f4f9ff','#e2ecf8',2)]))
    # capsule: bell with a round heat shield, scorched
    pr=[(0,-.05),(.95,-.02),(1.12,.10),(1.14,.32),(1.02,.95),(.80,1.50),(.52,1.86),(.34,1.98),(0,2.0)];n=36;V=[(r_*math.cos(a),r_*math.sin(a),z) for r_,z in pr for a in np.linspace(0,2*math.pi,n+1)[:-1]];F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(pr)-1) for k in range(n)]
    with grab() as g:
        put(mesh('cap',V,F,[mat('capm','#8a7f72','#4e4844',2.2,(1,1,.5))],smooth=True));wh=mat('hr','#d8d4cc','#b8b2a6',3);cyl(0,0,.34,1.16,.07,wh,36);cyl(0,0,1.93,.36,.10,wh,24)
        for a in(-2.0,-1.1):ball(.99*math.cos(a),.99*math.sin(a),.98,.17,wh);ball(1.07*math.cos(a),1.07*math.sin(a),.98,.12,mat('gl','#4f7f98'))
    place(g.objs,KX,KY,.2,1.05,.05);[o.__setattr__('rotation_mode','XYZ') for o in g.objs]
    # parachute on the grass
    V=[];F=[];na,nr=48,9
    for i in range(nr+1):
        for k in range(na):
            a=2*math.pi*k/na;q=i/nr;rr=2.9*q*(1+.10*math.sin(5*a)+.05*math.sin(11*a));x,y=6.7+rr*math.cos(a),14.6+.75*rr*math.sin(a);V.append((x,y,b(x,y)+.10+.62*(1-q)**.8+.10*math.sin(12*a+q*6)*q))
    for i in range(nr):
        for k in range(na):F.append((i*na+k,i*na+(k+1)%na,(i+1)*na+(k+1)%na,(i+1)*na+k))
    put(mesh('para',V,F,[mat('po','#ff8a2e'),mat('pw','#fff6ea')],[(k//4)%2 for i in range(nr) for k in range(na)],smooth=True))
    for k in range(7):
        a=2.4+k*.35;p=np.array([6.7+2.8*math.cos(a),14.6+2.1*math.sin(a),.3]);q=np.array([KX,KY+.2,2.05]);V=[];F=[];tube(V,F,[p,(p+q)/2-np.array([0,0,.5]),q],[.018]*3,5);put(mesh('ln',V,F,[mat('lnm','#fff6ea')]))
    trees([(-10,24),(-13,29),(12,30),(16,34),(-6,33)],b,38,TP,(6,8));bushes([(-7,16),(-8.6,18),(10.5,20)],1.2);hills(100,20,mat('ph1','#8fd05c','#6cbc4c',.035),2,400,60);hills(155,34,mat('ph2','#d9cf72','#9acb60',.018),5,500,90);hills(222,58,mat('ph3','#a9c8dc','#e8f2fa',.02),4,600);far_()
# ---------- inside the station ----------
def mir():
    wl_=mat('mw','#f4ead2','#e6d8b8',.6);mt=mat('mm','#a9d3bd','#93c2aa',.6);fl=mat('mf','#6f9f7f','#5f8f70',1.2);mt2=mat('mb','#c9cfd4','#aeb6bd',2);dk=mat('md','#3f4a55');Y0,Y1=-2,9.6;HW,HH=1.95,3.5;ch=.75
    prof=[(-HW+ch,0),(HW-ch,0),(HW,ch),(HW,HH-ch),(HW-ch,HH),(-HW+ch,HH),(-HW,HH-ch),(-HW,ch)];ms=[fl,mt,wl_,wl_,wl_,wl_,wl_,mt]
    for i in range(8):
        (x0,z0),(x1,z1)=prof[i],prof[(i+1)%8];put(mesh('wall',[(x0,Y0,z0),(x1,Y0,z1),(x1,Y1,z1),(x0,Y1,z0)],[(0,1,2,3)],[ms[i]]))
    # end wall with a big round window
    n=48;R0=1.12;zc=1.95;ring=[(R0*math.cos(a),Y1,zc+R0*math.sin(a)) for a in np.linspace(0,2*math.pi,n+1)[:-1]]
    def edge(a):
        lo,hi=0,5
        for _ in range(24):
            m=(lo+hi)/2;x,z=m*math.cos(a),zc+m*math.sin(a);ok=abs(x)<HW and 0<z<HH and abs(x)+z<HW-ch+HH and abs(x)-z<HW-ch
            lo,hi=(m,hi) if ok else (lo,m)
        return (lo*math.cos(a),Y1,zc+lo*math.sin(a))
    out_=[edge(a) for a in np.linspace(0,2*math.pi,n+1)[:-1]];put(mesh('ew',ring+out_,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)],[mt]))
    V=[];F=[];tube(V,F,[(1.14*math.cos(a),Y1-.03,zc+1.14*math.sin(a)) for a in np.linspace(0,2*math.pi,49)],[.10]*49,8);put(mesh('rim',V,F,[mt2],smooth=True))
    for k in range(12):a=k*math.pi/6;ball(1.32*math.cos(a),Y1-.02,zc+1.32*math.sin(a),.045,dk)
    r=random.Random(4);cs=[mat('p%d'%i,c) for i,c in enumerate(('#e8c25a','#e07a4a','#6fa8c8','#d8dde0','#8fb878','#f2efe4'))]
    for sd in(-1,1):
        for j in range(8):
            for z in(1.0,1.62,2.24):
                y=.7+j*1.14;w=r.choice((.95,1.02));m=r.choice((mt2,wl_,wl_,cs[3],cs[r.randrange(6)]));box(.10,w,.54,m,(sd*(HW-.04),y,z));q=r.random()
                if q<.40:[box(.05,.07,.07,cs[r.randrange(6)],(sd*(HW-.11),y-.3+.15*k,z+.10*(k%2)-.04)) for k in range(5)]
                elif q<.62:box(.05,.62,.34,dk,(sd*(HW-.10),y,z));box(.055,.54,.27,emit('scr%d'%(j%3),('#7fe0a0','#7fc8ff','#ffd27f')[j%3],.9),(sd*(HW-.105),y,z))
                else:box(.06,.34,.05,dk,(sd*(HW-.12),y,z))
        for z in(.80,2.62):V=[];F=[];tube(V,F,[(sd*(HW-.20),q,z) for q in np.linspace(0,9.3,20)],[.026]*20,7);put(mesh('hr',V,F,[mat('yel','#f2b52e')],smooth=True))
        V=[];F=[]
        for e in range(3):tube(V,F,[(sd*(1.55-.10*e),q,3.02+.07*e+.06*math.sin(q*2+e)) for q in np.linspace(-1,9.5,30)],[.035]*30,6)
        put(mesh('cab',V,F,[mat('cbl','#e07a4a')],smooth=True))
    for j in range(5):y=.9+j*2;box(.75,1.0,.05,emit('lt','#fff4dc',2.2),(0,y,HH-.03));box(.90,1.15,.05,mt2,(0,y,HH-.005))
    # the little space garden (green!)
    for x,y in((-1.28,6.9),(-1.28,8.1),(1.28,7.6)):
        box(.62,1.05,.30,cs[3],(x,y,.42));g=[grass(i,46,.24,(.16,.40),GP,.010) for i in range(3)]
        for _ in range(11):put(R.choice(g),(x+R.uniform(-.2,.2),y+R.uniform(-.42,.42),.56),R.uniform(0,6),1.0)
        put(flower(3,'#ff7f9a',.34),(x,y,.56),0,1.2);put(flower(4,'#ffd23f',.34),(x,y+.3,.56),1,1.2)
    earth(0,60,-19.5,22.5,(1.3,.4,2.2),2.6,(0,-.75,1),1.3,190,320,420,.022)
    for y,e in((1.2,30),(3.8,46),(6.6,46)):lamp(0,y,2.95,e,(1,.95,.84),.35)
    sun(3.4,(1,.97,.9),(.55,.62,.75),.55)
# ---------- outside ----------
def orbit():
    earth(0,40,-66,64,(1.3,.4,2.2),5.2,(0,-.35,1),1.2,340,560,1500,.0085);wh=mat('ow','#f4f1e6','#dfdaca',1.5);gr=mat('og','#a9b0b6','#8d959c',2);gn=mat('ogn','#8fb89a');dk=mat('md','#3f4a55');pb=brick('solar','#2f57b8','#3a68d0','#c9d4ee',1,.36,.36,.02,False);or_=mat('oo','#e89a3a')
    def cy(p,q,r0,m,r1=None,n=28):
        p,q=Vector(p),Vector(q);d=q-p;L=d.length;o=cyl(0,0,0,r0,L,m,n,r1);o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.location=(p+q)/2
    y=15;z=1.6
    cy((-3.4,y,z),(1.0,y,z),.95,wh);cy((1.0,y,z),(1.8,y,z),.95,wh,.62);cy((1.8,y,z),(3.8,y,z),.62,wh);cy((-4.0,y,z),(-3.4,y,z),.6,gr,.95);[cy((q,y,z),(q+.12,y,z),.98,m) for q,m in((-3.2,gr),(-1.2,or_),(.6,gr),(3.0,gn))]
    ball(4.5,y,z,.85,wh);cy((4.5,y,z+.7),(4.5,y,z+3.6),.62,wh);cy((4.5,y,z+3.6),(4.5,y,z+4.1),.62,gr,.25);cy((4.5,y,z-.7),(4.5,y,z-3.2),.66,wh);cy((4.5,y,z-3.2),(4.5,y,z-3.4),.70,or_)
    # Soyuz docked on the left
    ball(-4.8,y,z,.62,gn);cy((-5.3,y,z),(-6.1,y,z),.45,gr,.60);cy((-6.1,y,z),(-7.4,y,z),.62,gn);[box(1.9,.05,.75,pb,(-6.8,y,z+q)) for q in(-1.5,1.5)]
    def panel(cx,cz,w,h):box(w,.06,h,pb,(cx,y-.02,cz));[box(w+.08,.10,.07,gr,(cx,y,cz+q*h/2)) for q in(-1,0,1)];[box(.07,.10,h,gr,(cx+q*w/2,y,cz)) for q in(-1,1)]
    for sd in(-1,1):cy((-.2,y,z+sd*.9),(-.2,y,z+sd*1.6),.09,gr);panel(-.2,z+sd*3.9,1.9,4.4)
    for sd in(1,-1):pass
    cy((5.1,y,z+2.4),(5.7,y,z+2.4),.08,gr);panel(7.3,z+2.4,3.0,1.4);cy((5.1,y,z-2.0),(5.7,y,z-2.0),.08,gr);panel(7.3,z-2.0,3.0,1.4)
    for q in(-2.6,-1.9,.0):ball(q,y-.86,z+.32,.19,gr,1);ball(q,y-.92,z+.32,.14,mat('gl','#ffe9a0'),1)
    cy((2.7,y,z+.6),(2.7,y,z+1.7),.04,gr);ball(2.7,y,z+1.8,.13,or_)
    sun(4.4,(1,.97,.9),(.45,.55,.80),.55)
SETS={'ek':ek,'pand':pand,'khali':khali,'pad':pad,'utar':utar,'mir':mir,'orbit':orbit}
