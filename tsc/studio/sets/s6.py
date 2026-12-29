import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
GP=('#58b324','#419e1f','#76c832','#348c1f','#93cf42');MP=('#6cc23a','#7fd048','#5cb430');TH=('#c987ea','#dca6f6','#b56fdc')
TALL=[];CUT=[];FIX=None
def hill(fence=True):
    bump=lambda x,y:.0 if abs(x)<8 and y<16 else .9*max(0,(y-16)/22)*(.6+.6*noise.noise(Vector((x*.05,y*.05,1))))+.2*noise.noise(Vector((x*.08,y*.08,4)))
    ground(160,130,-80,-14,80,65,bump,mat('gg','#5cae2e','#79c43c',.35))
    gT=[grass(i,54,.32,(.38,.80),GP,.013) for i in range(5)];gS=[grass(30+i,60,.32,(.05,.13),MP,.011) for i in range(4)]
    n=0
    while n<8200:
        y=-3+31*R.random()**1.35;x=R.gauss(0,3.6)
        if abs(x)>11:continue
        TALL.append(put(R.choice(gT),(x,y,bump(x,y)),R.uniform(0,6),R.uniform(.7,1.2)));n+=1
    for _ in range(8200):
        y=-3+31*R.random()**1.35;x=R.gauss(0,3.6);CUT.append(put(R.choice(gS),(x,y,bump(x,y)),R.uniform(0,6),R.uniform(.8,1.3)))
    th=[flower(60+i,c,.17,16) for i,c in enumerate(TH)];ot=[flower(1,'#ffffff',.30),flower(3,'#ffd23f',.28),flower(5,'#ff8aa0',.30)]
    for _ in range(70):
        cx,cy=R.gauss(0,3.6),R.uniform(1.5,24)
        for _ in range(8):x,y=cx+R.gauss(0,.32),cy+R.gauss(0,.32);CUT.append(put(R.choice(th),(x,y,bump(x,y)),R.uniform(0,6),R.uniform(.8,1.3)))
    for _ in range(300):x,y=R.gauss(0,3.8),R.uniform(0,24);CUT.append(put(R.choice(ot),(x,y,bump(x,y)),R.uniform(0,6),R.uniform(.7,1.1)))
    for _ in range(170):x,y=R.gauss(0,3.8),R.uniform(1,24);TALL.append(put(R.choice(ot),(x,y,bump(x,y)),R.uniform(0,6),R.uniform(1.7,2.5)))
    wd=mat('wood','#b98a56','#96693a',3,(1,1,6));wdx=mat('woodx','#c4955e','#a0733f',3,(6,1,1));wdy=mat('woody','#c4955e','#a0733f',3,(1,6,1))
    if fence:
        for i in range(-6,7):box(.13,.13,1.25,wd,(i*1.35,12,.60),R.uniform(-.1,.1),R.uniform(-.03,.03))
        for z in(.38,.72,1.05):box(16.4,.05,.12,wdx,(0,11.93,z),0,0,R.uniform(-.004,.004))
        for sx in(-8.1,8.1):
            for i in range(9):box(.13,.13,1.25,wd,(sx,12-i*1.5,.60))
            for z in(.38,.72,1.05):box(.05,13,.12,wdy,(sx,5.8,z))
    rk=[rock(i,'#c9c2b4','#a59c8c') for i in range(4)]
    for _ in range(26):x,y=R.uniform(-14,14),R.uniform(15,34);put(R.choice(rk),(x,y,bump(x,y)),R.uniform(0,6),R.uniform(.25,.8))
    ts=[tree(i,R.uniform(7,9),.32,.33,14,115,1.45,.42) for i in range(4)]
    for x,y in((-9.5,19),(10,20),(-14,28),(14.5,30),(-4.5,35),(5.5,40),(-18,17),(18,16)):put(R.choice(ts),(x,y,bump(x,y)-.1),R.uniform(0,6),R.uniform(.8,1.15))
    for _ in range(46):x,y=R.uniform(-60,60),R.uniform(48,100);put(R.choice(ts),(x,y,bump(x,y)),R.uniform(0,6),R.uniform(.9,1.3))
    hills(120,22,mat('farhill','#6bb04c','#8cc262',.05),2,400);hills(210,46,mat('farhill2','#7fa9b5','#93bbc4',.02),4,600);sun(4.7,(1,.93,.78),(.60,.72,1),1.2)
def macro(tall):
    """ground level: grass blades as tall as trees"""
    ground(60,60,-30,-8,60,60,lambda x,y:.10*noise.noise(Vector((x*.6,y*.6,0)))*(1 if abs(x)>1.8 or y>8 else .25),mat('soil','#b98a5a' if not tall else '#7a5a40','#a0744a' if not tall else '#634832',1.6))
    rk=[rock(i,'#d8c7a8','#b8a486') for i in range(5)]
    for _ in range(190):
        x,y=R.gauss(0,5),R.uniform(1.5,20);s=R.uniform(.03,.14) if abs(x)<1.8 and y<9 else R.uniform(.08,.5);put(R.choice(rk),(x,y,-.02),R.uniform(0,6),s)
    if tall:g=[grass(i,7,.40,(2.4,4.6),GP,.065) for i in range(6)];g2=[grass(20+i,12,.45,(1.0,2.2),GP,.045) for i in range(4)];N1,N2=900,500
    else:g=[grass(i,8,.40,(.45,1.0),GP,.045) for i in range(6)];g2=[grass(20+i,12,.45,(.2,.5),MP,.035) for i in range(4)];N1,N2=650,560
    def ok(x,y):return not(abs(x)<1.55 and y<7.4) and not(y<1.2)
    for m,n in((g,N1),(g2,N2)):
        k=0
        while k<n:
            x,y=R.gauss(0,6 if y_(k) else 3.2),R.uniform(1.2,26)
            if ok(x,y):put(R.choice(m),(x,y,-.03),R.uniform(0,6),R.uniform(.8,1.3));k+=1
            else:k+=0
    # thyme: woody stem, small leaves, purple flower heads
    def thyme(seed,h):
        r=random.Random(seed);V=[];F=[];C=[];N=[]
        for i in range(5):
            a=r.uniform(0,6.28);e=np.array([math.cos(a)*h*.35,math.sin(a)*h*.35,h*r.uniform(.75,1.05)]);n0=len(V);tube(V,F,[(0,0,0),(e[0]*.35,e[1]*.35,h*.45),tuple(e)],[.045,.034,.02],6);C+=[(*lin('#8a6a3a'),1)]*(len(V)-n0);N+=[(math.cos(a),math.sin(a),.3)]*(len(V)-n0)
            for j in range(16):t=r.uniform(.25,.9);p=np.array([e[0]*t,e[1]*t,h*t*e[2]/h]);leaf(V,F,C,N,r,p,(0,0,1),.24,['#4f9a34','#6ab548','#3f8428'],None,.5)
            for j in range(34):d=np.array([r.gauss(0,1),r.gauss(0,1),r.gauss(0,.8)]);d/=np.linalg.norm(d);leaf(V,F,C,N,r,e+d*.12,tuple(d*.6+np.array([0,0,.5])),.17,TH,None,.6)
        return mesh('thy%d'%seed,V,F,[mat('leaf','#ffffff',vcol=True,rand=.12,trans=.3)],None,C,N,True)
    T=[thyme(i,1.9) for i in range(4)]
    for x,y,s in((-1.15,5.7,1.15),(-2.3,6.6,1.2),(2.5,6.2,1.0),(-3.4,4.6,1.),(3.6,8.5,1.2),(1.9,9.5,1.1),(-1.2,10.5,1.2),(.6,12,1.2),(-4.5,11,1.3)):put(R.choice(T),(x,y,-.05),R.uniform(0,6),s*(1 if not tall else .75))
    for x,y in((-.4,8.2),(1.2,8.7)):[put(R.choice(rk),(x+R.gauss(0,.2),y+R.gauss(0,.2),.0),R.uniform(0,6),.22) for _ in range(3)]
    # ant hill
    for _ in range(420):a=R.uniform(0,6.28);d=R.random()**.5*.95;put(R.choice(rk),(1.75+d*math.cos(a),7.7+d*math.sin(a),.62*(1-d/.95)+R.uniform(-.03,.03)),R.uniform(0,6),R.uniform(.05,.10))
    hills(60,16,mat('farhill','#6bb04c','#8cc262',.05),2,200,40)
    if tall:sun(1.5,(.75,.88,1),(.40,.55,.62),.78)
    else:sun(5.0,(1,.90,.68),(.62,.72,.95),1.15)
def y_(k):return k%2
def nest():
    so=mat('soil2','#8a5a38','#6b4329',1.4);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=1);o=bpy.context.object;me=o.data
    for q in me.vertices:
        p=q.co.copy();q.co=Vector((p.x*3.5,p.y*4.0,p.z*2.3))*(1+.16*noise.noise(p*2.2)+.05*noise.noise(p*7));q.co.z=max(q.co.z,-1.05+.05*noise.noise(p*9))
    me.materials.append(so)
    for p in me.polygons:p.use_smooth=True
    bpy.data.objects.remove(o);bme=me;put(bme,(0,2.6,1.05))
    rk=[rock(i,'#b08a62','#8f6c49') for i in range(4)]
    for _ in range(120):a=R.uniform(0,6.28);d=R.uniform(1.7,3.2);x,y=d*math.cos(a),2.6+d*1.1*math.sin(a);(y>.4) and put(R.choice(rk),(x,y,.0),R.uniform(0,6),R.uniform(.06,.24))
    ew=mat('egg','#fff6e2','#f3e4c4',2)
    for cx,cy,n in((-1.7,4.3,26),(1.9,4.2,26),(-2.2,2.7,12)):
        for i in range(n):r_=R.random()**.5*.55;a=R.uniform(0,6.28);ball(cx+r_*math.cos(a),cy+r_*math.sin(a),.12+.30*(1-r_/.55)*R.random(),.13,ew,1.35)
    rt=mat('root','#c9a06a','#a67f4c',3)
    for i in range(16):
        x,y=R.uniform(-2.4,2.4),R.uniform(2.2,5.6);V=[];F=[];L=[(x+.12*math.sin(q*2+i),y+.1*math.cos(q*3+i),3.4-q*.32) for q in range(R.randint(4,7))];tube(V,F,L,list(np.linspace(.055,.008,len(L))),6);put(mesh('rt%d'%i,V,F,[rt],smooth=True))
    # glowing mushrooms give the light
    cp=emit('cap','#ffcf7a',1.5);st=mat('stm','#fff1d6')
    for x,y,s in((-1.15,5.2,.9),(-.9,5.4,.6),(1.2,5.3,.8),(2.6,3.2,.7),(-2.7,3.6,.8)):cyl(x,y,0,.06*s,.45*s,st,10);ball(x,y,.48*s,.20*s,cp,.7);lamp(x,y-.35,.75*s,46*s,(1,.72,.38),.2)
    a=bpy.data.lights.new('ar','AREA');a.energy=190;a.size=1.4;a.color=(1,.88,.66);o=bpy.data.objects.new('ar',a);o.location=(-.6,.2,2.6);o.rotation_euler=(.75,0,-.15);sc.collection.objects.link(o)
    sun(0,(1,1,1),(.50,.42,.52),.42)
def var(v):
    v=FIX if FIX is not None else v
    for o in TALL:o.hide_render=v=='c'
    for o in CUT:o.hide_render=v!='c'
def fx(k,fn):
    def f():
        global FIX;FIX=k;fn();var('')
    return f
SETS={'hill':hill,'openhill':lambda:hill(False),'macrosoil':lambda:macro(0),'macrograss':lambda:macro(1),'antnest':nest}
