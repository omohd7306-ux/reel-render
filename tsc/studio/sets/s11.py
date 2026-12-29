import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
import wsets as ws
def tall(x,y,w,h,c,d,seed=0,step=True,rz=0):
    """old Flemish town house, front at -y"""
    r=random.Random(seed);wl=mat('tb'+c,c,'#%02x%02x%02x'%tuple(int(int(c[i:i+2],16)*.88) for i in(1,3,5)),3,(1,1,3));tr=mat('trim','#f5ecd6');gl=mat('glass','#4f6a78','#6d8894',.6);sh=mat('sh'+d,d);rf=mat('trf','#8a4a3a','#6f382c',4)
    with grab() as g:
        box(w,5,h,wl,(0,2.5,h/2));n=5
        for i in range(n):q=w*(1-(i+.0)/n);box(q,.5,.48,wl,(0,.25,h+.24+i*.48));box(q+.14,.60,.08,tr,(0,.25,h+.48+i*.48))
        V=[(-w/2,.4,h),(w/2,.4,h),(w/2,5,h),(-w/2,5,h),(0,.4,h+2.3),(0,5,h+2.3)];put(mesh('rt',V,[(0,4,5,3),(1,2,5,4)],[rf]))
        fl=int((h-2.6)/1.75)
        for k in range(fl):
            for sx in((-w*.27,w*.27)):
                z=3.55+k*1.75;box(.98,.12,1.30,tr,(sx,-.02,z));box(.78,.18,1.10,gl,(sx,-.02,z));box(.05,.22,1.1,tr,(sx,-.02,z));box(.78,.22,.05,tr,(sx,-.02,z+.12))
                for q in(-1,1):box(.34,.08,1.22,sh,(sx+q*.70,-.05,z))
                if r.random()<.75:
                    box(.95,.24,.18,mat('fb','#8a5a34'),(sx,-.18,z-.74));[put(R.choice(FLW),(sx+e,-.20,z-.68),R.uniform(0,6),.75) for e in np.linspace(-.38,.38,7)]
        dx=w*.24*(1 if seed%2 else -1);box(1.12,.14,2.25,tr,(dx,-.02,1.32));box(.92,.2,2.05,sh,(dx,-.03,1.22));ball(dx+.32,-.16,1.2,.05,mat('gold','#e0ad35'));box(1.4,.55,.16,mat('stp','#cfc8b8','#b3ac9c',2),(dx,-.35,.08));box(1.25,.30,.14,mat('stp','#cfc8b8'),(dx,-.20,.23))
        wx=-dx;box(1.35,.12,1.35,tr,(wx,-.02,1.65));box(1.15,.18,1.15,gl,(wx,-.02,1.65));box(.05,.22,1.15,tr,(wx,-.02,1.65));box(1.15,.22,.05,tr,(wx,-.02,1.75));box(w+.1,.16,.12,tr,(0,-.03,2.62))
    place(g.objs,x,y,rz);return x+dx
FLW=[]
def town():
    FLW.extend([flower(i+1,q,.34) for i,q in enumerate(('#ff5f7f','#ffd23f','#ffffff','#ff9f5a'))]);sun(4.8,(1,.93,.80),(.62,.72,1),1.25)
    co=[mat('cb%d'%i,a,b,5) for i,(a,b) in enumerate((('#b3a896','#998e7c'),('#a59a88','#8b806e'),('#c0b6a4','#a69b88')))];put(mesh('gd',[(-60,-30,-.02),(60,-30,-.02),(60,90,-.02),(-60,90,-.02)],[(0,1,2,3)],[mat('mrt','#8a7f6e','#7a6f60',2)]))
    cs=[]
    for m in co:
        V=[(-.5,-.5,0),(.5,-.5,0),(.5,.5,0),(-.5,.5,0),(-.40,-.40,.026),(.40,-.40,.026),(.40,.40,.026),(-.40,.40,.026)];cs.append(mesh('cob',V,[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],[m]))
    y=-7
    j=0
    while y<13:
        x=-9+(.13 if j%2 else 0)
        while x<9:put(R.choice(cs),(x+R.uniform(-.01,.01),y,0),R.uniform(-.06,.06),(.255,.255,1.));x+=.27
        y+=.27;j+=1
    xs=[(-9.6,12.4,3.4,6.2,'#c8825a','#3f6f5a'),(-6.1,12.2,3.4,7.8,'#e8c88a','#a8433a'),(-2.6,12.4,3.4,6.4,'#b8603f','#2f5f7a'),(.9,12.2,3.4,8.1,'#d9a07a','#3f7f5a'),(4.4,12.4,3.4,6.3,'#efd9a8','#8a3f5a'),(7.9,12.2,3.4,7.6,'#b5694a','#2f5f7a')]
    for i,(x,y,w,h,c,d) in enumerate(xs):print('door',round(tall(x,y,w,h,c,d,i),2),y,flush=True)
    for x,rz in((-12.5,.0),):0
    tall(-11.8,4.5,4.2,6.6,'#e0b98a','#3f6f5a',3,rz=math.pi/2);tall(11.6,8.5,4.2,6.8,'#c97f58','#a8433a',2,rz=-math.pi/2)
    # church tower behind, lamps, planters, bench-wall, fish stall
    st=mat('chs','#d9ccb0','#bfb193',3);box(3.2,3.2,15,st,(3.2,30,7.5));V=[(1.4,28.2,15),(5,28.2,15),(5,31.8,15),(1.4,31.8,15),(3.2,30,23)];put(mesh('sp',V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[mat('slate','#66707c','#4f5863',3)]))
    ir=mat('iron','#2f3a38')
    for x,y in((-3.9,9.0),(4.6,8.6)):cyl(x,y,0,.10,.5,ir,10);cyl(x,y,.5,.05,2.4,ir,8);box(.32,.32,.42,mat('lgl','#fff2c4'),(x,y,3.1));box(.42,.42,.07,ir,(x,y,3.36));box(.36,.36,.05,ir,(x,y,2.88))
    pl=mat('fb','#8a5a34')
    for x,y in((-1.0,11.2),(2.95,11.2),(6.0,10.9),(-3.4,11.0)):box(.8,.5,.45,pl,(x,y,.22));put(bush(int(x*7)+70,.55,.30,TP,.35,.14,6,80),(x,y,.35),0,1);[put(R.choice(FLW),(x+R.uniform(-.35,.35),y-.15+R.uniform(-.08,.08),.42),R.uniform(0,6),1.) for _ in range(9)]
    stw=mat('stp','#cfc8b8','#b3ac9c',2);box(2.0,.6,.42,stw,(-2.55,10.55,.21));box(2.1,.7,.07,stw,(-2.55,10.55,.44))
    wd=mat('wd','#b98548','#96693a',3,(1,6,1));box(2.4,1.0,.08,wd,(-5.5,10.4,.86));[box(.09,.09,.84,wd,(-5.5+a,10.4+b,.42)) for a in(-1.1,1.1) for b in(-.42,.42)];[box(.07,.07,2.4,wd,(-5.5+a,10.85,1.2)) for a in(-1.15,1.15)]
    aw=[mat('aw0','#f7f1e2'),mat('aw1','#3f7fa5')]
    for i in range(8):x0=-6.8+i*.325;put(mesh('aw',[(x0,9.6,2.15),(x0+.325,9.6,2.15),(x0+.325,10.95,2.55),(x0,10.95,2.55),(x0,9.6,1.93),(x0+.325,9.6,1.93)],[(0,1,2,3),(0,4,5,1)],[aw[i%2]]))
    ic=mat('ice','#e6f4fb','#cfe6f2',4);box(2.2,.85,.10,ic,(-5.5,10.35,.94));fm=mat('fsh','#7fa3b8','#a9c4d2',4,(6,1,1))
    for i in range(9):
        x=-6.4+.23*i;V=[];F=[];tube(V,F,[(x,10.05,1.02),(x,10.14,1.02),(x,10.30,1.02),(x,10.48,1.02),(x,10.56,1.02)],[.015,.055,.075,.035,.07],8);put(mesh('fs',V,F,[fm],smooth=True))
    ts=tree(5,5.6,.20,.40,13,115,1.15,.36,TP,1.7);put(ts,(6.6,9.6,0),1);put(ts,(-8.4,9.2,0),3)
def land():
    bad=lambda x,y:abs(y-6.9-.12*math.sin(x*.8))<.62 and R.random()<.93
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))+(.8*noise.noise(Vector((x*.05,y*.05,4)))*min(1,max(0,(abs(x)-7)/9)) if y>9 else 0)
    meadow(bad,b,9200,700,size=.72,tall=.05,sx=5.4);P=[(x,6.9+.12*math.sin(x*.8)) for x in np.linspace(-26,26,60)];path_(P,1.25,mat('dirt','#d9bd8a','#c2a26c',1.2));pebbles(lambda:(R.uniform(-7,9),6.9+R.gauss(0,.35),0),330,(.02,.06),('#d8c7a8','#b8a486'))
    # windmill
    with grab() as g:
        w=mat('wm','#f3ead6','#ddd0b4',2);cyl(0,0,0,2.3,6.5,w,20,1.5);cyl(0,0,6.5,1.6,1.5,mat('wc','#8a4a3a','#6f382c',4),20,.1);tr=mat('ltr','#6b4426');sl=mat('sail','#fbf6e8')
        for a in(.4,.4+math.pi/2,.4+math.pi,.4+1.5*math.pi):
            for r_ in np.linspace(.6,3.9,12):box(.75,.05,.16,sl,((r_)*math.cos(a)-.38*math.sin(a),-1.9,6.6+(r_)*math.sin(a)+.38*math.cos(a)),0,0,-a+math.pi/2)
            box(.10,.10,4.1,tr,(2.05*math.cos(a),-1.95,6.6+2.05*math.sin(a)),0,0,-a+math.pi/2)
        box(1,.2,2,mat('drg','#3f7f5a'),(0,-2.25,1));box(.6,.2,.8,mat('glass','#4f6a78'),(0,-1.92,3.8))
    place(g.objs,-5.2,24,.15);wd=mat('wd','#a9743a','#8a5a2c',3,(6,1,1))
    fence(2.6,9.6,16,10.0,1.0,None,'rail');fence(-16,9.8,-3.0,9.4,1.0,None,'rail')
    # hand cart
    with grab() as g:
        box(2.0,1.1,.08,wd,(0,0,.72));[box(2.0,.06,.36,wd,(0,s*.55,.92)) for s in(-1,1)];box(.06,1.1,.36,wd,(1.0,0,.92))
        for s in(-1,1):
            V=[];F=[];tube(V,F,[(.62*math.cos(a),0,.62*math.sin(a)) for a in np.linspace(0,2*math.pi,25)],[.05]*25,8);put(mesh('whr',V,F,[mat('ir2','#4a3526')],smooth=True),(0,s*.68,.62));[box(.05,.05,1.2,wd,(0,s*.68,.62),0,0,a) for a in(0,.785,1.57,2.356)]
            box(1.5,.07,.07,wd,(-1.6,s*.4,.74),0,0,-.12)
    place(g.objs,2.3,8.3,-.12)
    trees([(-10,17),(8.5,16),(5.0,22),(12,24),(-13,28),(1.5,34),(-1,28)],b,48);bushes([(-4.2,10.8),(4.8,11.0),(7.0,10.6),(-7,11)],1.1);horizon();sun(4.6,(1,.94,.82),(.60,.74,1),1.2)
SETS={'town':town,'land':land}
