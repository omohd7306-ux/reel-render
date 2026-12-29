import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
import wsets as ws
def nogr(f):
    og=ws.ground;ws.ground=lambda *a:None;f();ws.ground=og
def far_(e=4.6,c=(1,.92,.76)):sun(e,c,(.60,.76,1),1.25)
def palm(seed,h=5.5,lean=.9):
    r=random.Random(seed);V=[];F=[];mi=[];tm=mat('ptr','#a8845a','#7f603c',5,(1,1,8));lf=mat('plf','#4fa83a','#3a8a2e',3);lf2=mat('plf2','#74c44a','#5aa83c',3);m=16;n=9;pts=[]
    for k in range(m+1):q=k/m;pts.append((lean*q*q,.15*math.sin(q*3+seed),h*q))
    for k,(x,y,z) in enumerate(pts):rr=.20-.09*k/m+(.02 if k%2 else 0);V+=[(x+rr*math.cos(a),y+rr*math.sin(a),z) for a in np.linspace(0,6.283,n,endpoint=False)]
    F=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(m) for i in range(n)];mi=[0]*len(F);top=pts[-1]
    for j in range(13):
        a=j*2*math.pi/13+r.uniform(-.15,.15);L=r.uniform(2.0,2.7);up=r.uniform(.35,.95)
        for i in range(11):
            q=i/11;qx=lambda u:(top[0]+L*u*math.cos(a),top[1]+L*u*math.sin(a),top[2]+up*math.sin(min(1,u*1.3)*math.pi*.5)*.7-1.55*u*u*1.0)
            p0=qx(q);p1=qx(q+1/11);w=.52*math.sin(math.pi*min(1,q*.92+.10))+.05
            for sd in(-1,1):
                nx,ny=-math.sin(a)*sd,math.cos(a)*sd;b=len(V);V+=[p0,((p0[0]+p1[0])/2+0,(p0[1]+p1[1])/2,(p0[2]+p1[2])/2),(p1[0]+nx*w+.10*math.cos(a),p1[1]+ny*w+.10*math.sin(a),p1[2]-.26*w-.05)];F.append((b,b+1,b+2) if sd>0 else (b,b+2,b+1));mi.append(1+(j%2))
    me=mesh('palm%d'%seed,V,F,[tm,lf,lf2],mi);return me
def hut(x,y,rz,s,c,rf='#c8603a'):
    with grab() as g:gable(4.6,3.6,2.4,1.5,mat('hu'+c,c),mat('hr'+rf,rf,'#a84c2c',5),mat('trim','#fbf6ea'),door='#fbf6ea',win=(-1.4,1.4),glass='#7fa3b5')
    place(g.objs,x,y,rz,s)
def hillsg():
    hm=mat('gh1','#4f9a3f','#6fb552',.05);hm2=mat('gh2','#6aa88a','#86bca0',.03);hills(120,16,hm,3,420);hills(210,30,hm2,9,620)
def lagw(y0,z=-.02,c=('#5a8a72','#86a873')):
    """shallow muddy lagoon with a little chop"""
    nx,ny=120,120;V=[];F=[]
    for j in range(ny):
        y=y0+58*(j/(ny-1))**1.4
        for i in range(nx):x=-40+80*i/(nx-1);V.append((x,y,z+.035*math.sin(y*2.1+x*.5)+.03*noise.noise(Vector((x*1.1,y*1.3,1)))))
    for j in range(ny-1):
        for i in range(nx-1):a=j*nx+i;F.append((a,a+1,a+nx+1,a+nx))
    put(mesh('lw',V,F,[mat('lw',*c,.7,(.35,1.6,1))],None,None,None,True));water([(-600,y0+55),(600,y0+55),(600,600),(-600,600)],z-.03,('#5f9a88','#86b498'),'lw2',(.05,.25,1),.6)
def lag():
    ed=lambda x:6.3+.35*math.sin(x*.5+1)+.2*math.sin(x*1.3)
    b=lambda x,y:.05*noise.noise(Vector((x*.4,y*.4,2)))+.10-max(0,y-ed(x)+.6)*.16+.05*max(0,4-y)
    ground(80,24,-40,-14,200,90,b,mat('sd','#dcc490','#c4a870',1.6));lagw(5.6);fo=mat('foam','#f4f0dc','#dfe0c4',2);V=[];n=80
    for i in range(n):x=-18+36*i/(n-1);V+=[(x,ed(x)-.05+.08*math.sin(x*3),.075),(x,ed(x)+.18+.10*math.sin(x*2.2+1),.055)]
    put(mesh('sw',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],[fo]))
    gs=[grass(i,60,.26,(.35,.8),('#6fae3f','#8fc84f','#559a34','#b0cf62'),.014) for i in range(5)];k=0
    while k<900:
        x,y=R.uniform(-14,14),R.uniform(-3,5.6)
        if abs(x)>1.9+max(0,y-3.6)*.9 and noise.noise(Vector((x*.4,y*.4,6)))>-.25:put(R.choice(gs),(x,y,b(x,y)-.02),R.uniform(0,6),R.uniform(.6,1.1))
        k+=1
    # far bank: green, palms, colourful houses, wooden boats
    gb=lambda x,y:-.4+1.2*min(1,max(0,(y-30)/3))+.5*max(0,(y-34)/12);ground(130,30,-65,29.5,130,34,gb,mat('gg','#5aa845','#78c25c',.30))
    P=[palm(i,R.uniform(5,7.5),R.uniform(-1.2,1.4)) for i in range(5)]
    for x,y,s in((-13,33,1.1),(-9.5,34.5,1.25),(-3.6,34,1.05),(1.5,35,1.2),(6.4,33.6,1.0),(11,35,1.25),(17,34,1.1),(-19,35,1.2),(23,35,1.2)):put(R.choice(P),(x,y,gb(x,y)-.1),R.uniform(0,6),s)
    for x,y,r_,c in((-6.6,35.5,.1,'#ffd86a'),(-15.5,36,.2,'#7fc8e0'),(4.2,36,-.1,'#ff9f8a'),(13.5,36.5,-.2,'#a8dca0'),(20,37,-.2,'#ffd86a'),(-22,37,.2,'#ff9f8a')):hut(x,y,r_,1.05,c)
    bs=[bush(i,1.6,.9,TP,.9,.3,9,80) for i in range(3)];[put(R.choice(bs),(x,R.uniform(33,40),.8),R.uniform(0,6),R.uniform(1,2)) for x in np.linspace(-30,30,34)]
    for x,y,c in((-7.5,25,'#d8432f'),(8.8,22,'#2f7fb5')):
        n=12;V=[]
        for u,w_,z in((0,.0,.75),(.12,.42,.62),(.5,.62,.5),(.88,.42,.62),(1,.0,.75)):V+=[(x+4.4*(u-.5),y-w_,z),(x+4.4*(u-.5),y+w_,z),(x+4.2*(u-.5)*.9,y,-.12)]
        put(mesh('bt',V,[f for i in range(4) for f in((3*i,3*i+3,3*i+5,3*i+2),(3*i+1,3*i+2,3*i+5,3*i+4))],[mat('bt'+c,c)]));box(.9,1.0,.7,mat('trim','#fbf6ea'),(x-.4,y,.75))
    hillsg();far_()
def shore():
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))-max(0,y-11.5)*.14
    meadow(lambda x,y:y>12.2 or (abs(x)<1.5 and 5.9<y<7.4 and R.random()<.7),b,8600,560,size=.72,tall=.08,sx=5.2,y1=13);lagw(13.4,-.35)
    P=[palm(i,R.uniform(4.6,6.2),l) for i,l in enumerate((1.3,-1.2,.8,-.7))];put(P[0],(-3.1,10.2,-.1),.2);put(P[1],(3.4,10.6,-.1),-.3);put(P[2],(-6.4,11.4,-.1),1.);put(P[3],(6.6,11.2,-.1),2.);put(P[1],(9.5,12,-.1),1.2);put(P[0],(-10,12,-.1),2.2)
    bushes([(-4.4,9.6),(4.9,9.4),(-7.8,10),(8.0,10)],.9)
    gb=lambda x,y:-.4+1.2*min(1,max(0,(y-40)/3))+.5*max(0,(y-44)/12);ground(150,30,-75,39.5,130,34,gb,mat('gg2','#5aa845','#78c25c',.30))
    for x,s in((-17,1.2),(-8,1.3),(-1,1.1),(5,1.3),(13,1.2),(22,1.3)):put(P[int(x)%4],(x,45,1.),x,s)
    for x,r_,c in((-12,.1,'#ffd86a'),(2,.0,'#ff9f8a'),(9,-.1,'#7fc8e0'),(18,-.1,'#a8dca0'),(-22,.1,'#7fc8e0')):hut(x,47,r_,1.15,c)
    hillsg();far_()
def under():
    b=lambda x,y:.16*noise.noise(Vector((x*.35,y*.35,2)))+.10*noise.noise(Vector((x*1.1,y*1.1,5)))+.02*max(0,y-9)**1.3
    ground(90,60,-45,-16,220,150,b,mat('mud','#b8a468','#94864e',.8));gs=[grass(i,46,.22,(.7,1.7),('#6f9a3f','#8fb84f','#4f8034','#a8b858'),.026) for i in range(5)]
    for _ in range(420):
        x,y=R.uniform(-13,13),R.uniform(-1,24)
        if abs(x)<1.9 and y<8.6:continue
        if noise.noise(Vector((x*.35,y*.35,9)))>-.18:put(R.choice(gs),(x,y,b(x,y)-.05),R.uniform(0,6),R.uniform(.7,1.5))
    rk=[rock(i,'#8f9a78','#6f7a5c') for i in range(4)];[put(R.choice(rk),(x,y,b(x,y)-.05),R.uniform(0,6),s) for x,y,s in((-2.8,8.4,.6),(2.9,8.9,.8),(-3.6,10.4,1.1),(4.2,11,1.),(-1.8,10.8,.35),(1.7,10.5,.3),(-5.5,7.5,.7),(5.8,7.6,.6))]
    sh=mat('shl','#fff0d8','#e8c8a8',4);[ball(R.uniform(-3,3),R.uniform(4,9),.10,R.uniform(.04,.08),sh,.5) for _ in range(26)]
    # hazy layers of green water
    for i,(y,c1,c2) in enumerate(((26,'#7fae78','#9cc48a'),(34,'#8fbf88','#acd29a'))):put(mesh('hz%d'%i,[(-70,y,-1),(70,y,-1),(70,y,30),(-70,y,30)],[(0,1,2,3)],[emit('hzm%d'%i,c1 if i else '#86b67e',1.0)])) if i==0 else None
    # the surface seen from below
    nx,ny=70,50;V=[];F=[]
    for j in range(ny):
        for i in range(nx):x=-30+60*i/(nx-1);y=-12+38*j/(ny-1);V.append((x,y,3.9+.10*math.sin(x*1.1+y*.8)+.10*noise.noise(Vector((x*.8,y*.8,3)))))
    for j in range(ny-1):
        for i in range(nx-1):a=j*nx+i;F.append((a+nx,a+nx+1,a+1,a))
    em=emit('srf','#a9d6a0',.95);me=mesh('srf',V,F,[em],None,None,None,True);o=put(me)
    try:o.visible_shadow=False;o.visible_diffuse=False
    except Exception:pass
    sun(3.4,(.96,1,.74),(.62,.90,.62),1.25)
SETS={'lag':lag,'under':under,'shore':shore}
