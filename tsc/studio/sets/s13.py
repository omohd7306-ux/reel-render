import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
ZR=-16.
def edge(sd,y):return sd*(7.0+.45*math.sin(y*.55+sd)+.25*math.sin(y*1.3+2*sd))
def land_(ice=False,bridge=False):
    rm=mat('cliff','#a8937a','#7f6b55',.55,(1,1,2.6));rm2=mat('cliff2','#b9a58a','#8f7b64',.9,(1,1,3));gt=mat('gg','#5aa845','#78c25c',.30)
    ny=150
    for sd in(-1,1):
        V=[];F=[];m=[];ys=[-30+i*.9 for i in range(ny)];cols=[(48,.0),(26,.0),(14,.0),(9.0,.0),(0,.0)];nz=14
        for y in ys:
            e=edge(sd,y)
            for d,_ in cols[:-1]:V.append((e+sd*d,y,.05*noise.noise(Vector((d*.3,y*.3,sd)))+(1.0*noise.noise(Vector((d*.05,y*.05,sd+3)))*(d>10))))
            V.append((e,y,-.02))
            for k in range(1,nz+1):
                z=ZR*k/nz*1.12;q=k/nz;V.append((e-sd*(1.6*q**1.6+.55*noise.noise(Vector((y*.35,z*.45,sd*5)))+.25*noise.noise(Vector((y*1.1,z*.2,sd*9)))),y+.3*noise.noise(Vector((y*.5,z*.6,7))),z))
        w=len(cols)+nz
        for i in range(ny-1):
            for j in range(w-1):
                a=i*w+j;q=(a,a+1,a+1+w,a+w);F.append(q if sd<0 else q[::-1]);m.append(0 if j<len(cols)-1 else 1)
        put(mesh('bank%d'%sd,V,F,[gt,rm],m))
    # river with rapids
    wc=('#2f86a8','#8fd0dc') if not ice else ('#4f8aa8','#9cc8d8');put(mesh('rv',[(-9,-60,ZR),(9,-60,ZR),(9,66,ZR),(-9,66,ZR)],[(0,1,2,3)],[mat('rv',*wc,.9,(1.4,.35,1))]))
    rk=[rock(i,'#8f7f6c','#6b5d4e') for i in range(4)];fo=mat('foam','#ffffff')
    for _ in range(150):
        y=R.uniform(-12,60);x=R.choice([-1,1])*R.uniform(3.6,5.6) if R.random()<.72 else R.uniform(-3.4,3.4);s=R.uniform(.25,.9)*(1.2 if abs(x)>3.5 else .8)
        if abs(y-9.4)<2.2 and abs(x)<2.4:continue
        put(R.choice(rk),(x,y,ZR+.1*s),R.uniform(0,6),s);n=9
        V=[(x+s*1.45*math.cos(a)*(1+.2*math.sin(a*3)),y-s*.3+s*1.25*math.sin(a),ZR+.03) for a in np.linspace(0,6.283,n+5,endpoint=False)];put(mesh('fm',V,[tuple(range(len(V)))],[fo]))
    if ice:
        ic=[mat('ice%d'%i,a,b,3) for i,(a,b) in enumerate((('#f4fbff','#dcecf6'),('#e4f2fa','#c8dfee')))]
        for _ in range(330):
            x,y,s=R.uniform(-5.4,5.4),R.uniform(-10,58),R.uniform(.35,1.25);k=R.randint(5,8);a0=R.uniform(0,6);P=[(x+s*R.uniform(.75,1.1)*math.cos(a0+a),y+s*R.uniform(.75,1.1)*math.sin(a0+a)) for a in np.linspace(0,6.283,k,endpoint=False)];h=R.uniform(.10,.26)
            V=[(p[0],p[1],ZR+h) for p in P]+[(p[0],p[1],ZR-.1) for p in P];put(mesh('fl',V,[tuple(range(k))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],[ic[_%2]]))
    # the falls, closing the gorge
    V=[];F=[];n=60
    for i in range(n+1):
        a=math.pi*i/n;x=-11*math.cos(a);y=62+7*math.sin(a)
        for j in range(9):q=j/8;V.append((x*(1-.06*q),y-2.2*q**2+.25*math.sin(i*1.9+j*.4),1.2-17.6*q))
    for i in range(n):
        for j in range(8):a=i*9+j;F.append((a,a+1,a+10,a+9))
    put(mesh('fall',V,F,[mat('fallm','#dff4fb','#8fcbe0',1.2,(3,3,.18))],smooth=True));put(mesh('ftop',[(-60,60,1.0),(60,60,1.0),(60,130,1.6),(-60,130,1.6)],[(0,1,2,3)],[mat('rv',*wc)]))
    for _ in range(90):x,y=R.uniform(-9,9),R.uniform(55,61);ball(x,y,ZR+R.uniform(0,2.2),R.uniform(.7,1.7),mat('mist','#f2fbff'))
    # green cliff tops
    g=[grass(i,54,.32,(.08,.20),GP,.012) for i in range(5)];fl=[flower(i+1,q,.28) for i,q in enumerate(('#ffffff','#ffd23f','#ff7f9a','#b98af0'))]
    for sd,n in((-1,6400),(1,2600)):
        for _ in range(n):
            y=-10+34*R.random()**1.05;d=abs(R.gauss(0,3.3));x=edge(sd,y)+sd*(d+.06)
            if bridge and abs(y-10)<1.3 and d<9:continue
            put(R.choice(g),(x,y,0),R.uniform(0,6),R.uniform(.7,1.3))
        for _ in range(n//11):y=R.uniform(-8,24);x=edge(sd,y)+sd*(.2+abs(R.gauss(0,3.2)));(not(bridge and abs(y-10)<1.4)) and put(R.choice(fl),(x,y,0),R.uniform(0,6),R.uniform(.7,1.2))
    ts=[tree(i,R.uniform(5,6.6),.24,.34,13,110,1.15,.38,TP,1.8) for i in range(4)];P=[(-13.2,16),(-15.5,9),(-12.0,23),(-10.4,29),(-17,20),(-19,13),(13,17),(15.5,11),(11.4,24),(17,20),(10.6,31),(19,5),(-14.5,2.0),(13.8,3.5)]
    for x,y in P:put(R.choice(ts),(x,y,-.1),R.uniform(0,6),R.uniform(.85,1.15))
    for sd in(-1,1):
        for _ in range(26):y=R.uniform(26,58);put(R.choice(ts),(edge(sd,y)+sd*R.uniform(1.4,24),y,-.1),R.uniform(0,6),R.uniform(.8,1.3))
        for _ in range(40):y=R.uniform(4,52);z=R.uniform(-12,-3.4);put(bsh[_%2],(edge(sd,y)-sd*(1.6*(z/ZR)**1.6)+sd*.1,y,z),R.uniform(0,6),R.uniform(.6,1.3))
    if not bridge:put(tree(9,3.6,.20,.42,9,100,.72,.30,TP,1.0),(9.3,9.8,-.05),1)
    for y in np.arange(63,100,6):[put(R.choice(ts),(sd*R.uniform(13,45),y,1),0,R.uniform(.9,1.3)) for sd in(-1,1) for _ in range(3)]
    hills(150,16,mat('farhill','#6fae88','#8fc4a0',.05),2,400);sun(4.6 if not ice else 4.0,(1,.94,.82) if not ice else (.93,.96,1),(.60,.74,1),1.65)
bsh=[]
def bridge_():
    wd=mat('wdb','#b98548','#8f6236',3,(1,6,1));w2=mat('wdc','#9a6a3c','#744c28',3,(1,1,5));ir=mat('iron','#4a525c')
    x=-9.4
    while x<9.4:box(.27,2.5,.10,wd,(x,10,-.02+.10*(1-(x/9.4)**2)),0,R.uniform(-.01,.01));x+=.30
    for s in(-1,1):box(18.9,.14,.26,w2,(0,10+s*1.2,-.18))
    for sx in(-1,1):
        X=sx*7.9
        for s in(-1,1):
            V=[];F=[];tube(V,F,[(X,10+s*1.75,-.2),(X,10+s*1.30,5.6)],[.26,.18],4);put(mesh('tw',V,F,[w2]));V=[];F=[];tube(V,F,[(X+sx*1.0,10+s*1.75,-.2),(X+sx*.1,10+s*1.30,5.5)],[.20,.14],4);put(mesh('tw',V,F,[w2]))
        for z in(3.4,5.4):box(.26,2.95,.26,w2,(X,10,z))
        for a in(.5,-.5):box(.10,2.6,.14,w2,(X,10,4.4),0,a)
    cz=lambda x:1.15+4.3*(x/7.9)**2
    for s in(-1,1):
        for dz in(0,.10):V=[];F=[];tube(V,F,[(x,10+s*1.28,cz(x)+dz) for x in np.linspace(-7.9,7.9,41)],[.055]*41,7);put(mesh('cb',V,F,[ir],smooth=True))
        for sx in(-1,1):V=[];F=[];tube(V,F,[(sx*7.9,10+s*1.28,5.5),(sx*13.5,10+s*1.28,.0)],[.055,.055],7);put(mesh('cb',V,F,[ir]));box(.7,.6,.6,mat('anc','#b3ac9c','#968f7e',2),(sx*13.5,10+s*1.28,.1))
        for x in np.arange(-7.4,7.5,.62):cyl(x,10+s*1.28,.0,.016,cz(x),ir,5)
        for z in(.45,.90):box(17.6,.05,.07,wd,(0,10+s*1.24,z))
    for sd in(-1,1):path_([(sd*9.2,10),(sd*16,10),(sd*40,10.5)],2.3,mat('dirt','#d9bd8a','#c2a26c',1.2),.03)
def gorge():bsh.extend([bush(80+i,.7,.42,TP,.5,.2,5,80) for i in range(2)]);land_()
def ice():bsh.extend([bush(80+i,.7,.42,TP,.5,.2,5,80) for i in range(2)]);land_(True)
def bridge():bsh.extend([bush(80+i,.7,.42,TP,.5,.2,5,80) for i in range(2)]);land_(False,True);bridge_()
SETS={'gorge':gorge,'bridge':bridge,'ice':ice}
