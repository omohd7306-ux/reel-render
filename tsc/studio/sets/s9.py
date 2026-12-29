import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
import wsets as ws
bmp=lambda x,y:.05*noise.noise(Vector((x*.3,y*.3,2)))+(.7*noise.noise(Vector((x*.05,y*.05,4)))*min(1,max(0,(abs(x)-9)/12)))
def far_():horizon(('#5fb052','#7fc468'),('#6fa39f','#88b7b4'),26,56);sun(4.6,(1,.94,.82),(.60,.74,1),1.2)
def village(x,y):
    st=mat('chs','#d9ccb0','#bfb193',3);rf=mat('chr','#7a5a4a','#614538',4);tr=mat('trim','#f5ecd6')
    with grab() as g:
        gable(7,4,3,2.2,st,rf,tr,door='#5a3a24',win=(-2.2,2.2));box(2.4,2.4,7,st,(4.4,0,3.5));V=[(3.1,-1.3,7),(5.7,-1.3,7),(5.7,1.3,7),(3.1,1.3,7),(4.4,0,11)];put(mesh('sp',V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[rf]))
    place(g.objs,x,y,-.25)
def cottage(x,y,rz,c='#fbf3dc',d='#c8402f',s=1):
    with grab() as g:gable(6,4.2,2.5,2.0,mat('cw'+c,c,shd_(c)),mat('cr'+d,'#b5683f','#8f4d2c',4),mat('trim','#f5ecd6'),door=d,win=(-1.8,1.8),chim=1.8)
    place(g.objs,x,y,rz,s)
def shd_(c):return '#%02x%02x%02x'%tuple(int(int(c[i:i+2],16)*.92) for i in(1,3,5))
def yard():
    conc=mat('conc','#bdb8ac','#a39d90',.9);meadow(lambda x,y:(y>6.0 and abs(x)<9) or (abs(x-.15)<.9 and y>4.6 and R.random()<.8),lambda x,y:0 if y>5 and abs(x)<10 else bmp(x,y),8200,520,sx=4.4,size=.72,tall=.06)
    put(mesh('yd',[(-9,6.05,.012),(9,6.05,.012),(9,22,.012),(-9,22,.012)],[(0,1,2,3)],[conc]))
    fence(-9,6,9,6,1.15,mat('fwood','#c0925c','#9c6e3f',3,(1,1,5)),'picket',(8.45,9.95,.62));fence(-9,6,-9,22,1.15);fence(9,6,9,22,1.15)
    bk=mat('brk','#a8553a','#8f452e',3,(1,1,3));tr=mat('trim','#f5ecd6')
    with grab() as g:gable(9,6,3.4,1.8,bk,mat('rfs','#5c6672','#464f5a',4),tr,door='#4a5a66',win=(-2.8,2.8),chim=3.2)
    for i in range(10):
        for x0 in np.arange(-4.4,4.5,.55):box(.50,.02,.012,mat('mort','#c98a6e'),(x0+(.27 if i%2 else 0),-3.012,.3+i*.32));
    sc.collection.objects.link  # noqa
    place(g.objs,-4.2,19)
    # lorry, its open back towards us
    gr=mat('tk','#3f7fa5','#356d8f',2);dk=mat('tkd','#2b3036');wd=mat('wd','#b98548','#96693a',3,(1,6,1));wh=mat('tkw','#e8e4da')
    X,Y=1.6,12.0
    box(2.3,4.4,.14,wd,(X,Y+2.2,.95));[box(.08,4.4,1.9,gr,(X+sd*1.12,Y+2.2,1.95)) for sd in(-1,1)];box(2.3,.08,1.9,gr,(X,Y+4.4,1.95));box(2.4,4.5,.08,wh,(X,Y+2.2,2.94))
    for sd in(-1,1):
        for z in(1.5,2.0,2.5):box(.03,4.4,.10,wh,(X+sd*1.17,Y+2.2,z))
        for y in(Y+.9,Y+3.6,Y+5.7):
            w=cyl_(X+sd*.98,y,.45,.45,.28,dk)
        box(.12,.08,2.05,wh,(X+sd*1.12,Y,1.95));ball(X+sd*.95,Y-.02,.78,.09,emit('tl','#ff4a3a',1.5))
    box(2.2,1.7,1.9,gr,(X,Y+5.6,1.6));box(1.9,.1,.7,mat('glass','#4f6a78','#6d8894',.6),(X,Y+6.46,2.1));L=math.hypot(2.3,.95);box(1.5,L,.07,wd,(X,Y-1.12,.49),0,math.atan2(.95,2.3));
    for q in np.linspace(.12,.9,8):box(1.5,.06,.04,dk,(X,Y-2.24*(1-q),.95*q+.06))
    for x,y in((-3.2,13.2),(-3.7,13.8),(6.2,12),(6.8,13)):box(.7,.7,.7,mat('crate','#b98548','#9a6b36',2,(1,7,1)),(x,y,.35),R.uniform(0,1))
    trees([(-11,16),(11.5,18),(9.5,27),(-13,30),(3,31),(14,30),(-3,36)],bmp,44);bushes([(-7.6,4.4),(7.4,4.2),(6.6,2.2)],1.1);far_()
def cyl_(x,y,z,r,w,m):
    V=[];F=[];n=18
    for sx in(-1,1):V+=[(x+sx*w/2,y+r*math.cos(a),z+r*math.sin(a)) for a in np.linspace(0,2*math.pi,n,endpoint=False)]
    F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))];return put(mesh('whl',V,F,[m]))
def river():
    c=lambda y:1.55+.9*math.sin(y*.16-.9)
    def b(x,y):
        d=abs(x-c(y))-2.75;return bmp(x,y)*min(1,max(0,d)) -.9*min(1,max(0,(.35-d)/.9))
    bad=lambda x,y:abs(x-c(y))<2.75
    ground(130,190,-50,-20,150,220,b,mat('gg','#58a842','#76c25a',.30));og=ws.ground;ws.ground=lambda *a:None;meadow(bad,b,9000,620,sx=5.4,size=.8,tall=.10);ws.ground=og
    water([(-20,-20),(30,-20),(30,110),(-20,110)],-.24,('#3f8fc0','#62b4d6'),'rv',(1.6,.35,1),.45)
    P=[]
    for _ in range(130):y=R.uniform(3,40);sd=R.choice([-1,1]);y>8.5 and P.append((c(y)+sd*(2.6+R.uniform(-.1,.25)),y,-.22))
    reeds(P,h=(.5,1.0));pebbles(lambda:(lambda y,sd:(c(y)+sd*(2.55+R.gauss(0,.12)),y,-.22))(R.uniform(-1,28),R.choice([-1,1])),420,(.05,.20),('#c2bcae','#a29b8c'))
    trees([(-6,17),(-8.5,24),(8.5,18),(11,24),(-5.5,33),(9,34),(-13,14),(14,14),(-2.5,44),(7,46)],b,40);bushes([(-4.2,12.5),(-5.2,10.2),(6.6,12),(-3.6,20)],1.2);village(-5,52);cottage(9,56,.3);far_()
def thick():
    b=bmp;meadow(lambda x,y:False,b,8600,560,size=.75,tall=.06);bushes([(-1.45,7.5),(-.75,7.42),(-.05,7.5),(.65,7.42),(1.35,7.5),(-2.1,7.9),(2.05,7.9)],.40,.20,sp=.26,ls=.13);bushes([(-1.6,10.1),(-.5,10.5),(.7,10.4),(1.9,10.0),(-2.9,10.0),(3.1,10.2),(0,11.5),(-4.1,11),(4.3,11.2)],1.9,.70,sp=.9)
    trees([(-6,16),(-2.5,19),(3.2,18),(7,15),(-10,20),(11,21),(0,26),(-5,30),(6,29)],b,50);cottage(-13,34,.4);village(12,58);far_()
def cabbage(seed):
    r=random.Random(seed);V=[];F=[];C=[];N=[]
    for i in range(26):
        a=r.uniform(0,6.283);e=r.uniform(.05,1.4);d=np.array([math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)]);s=np.array([-math.sin(a),math.cos(a),0]);u=np.cross(d,s);u=u if u[2]>0 else -u;p=d*.13+np.array([0,0,.10]);w=.16
        k=len(V);V+=[p-u*.08,p-s*w*.8+d*.05,p-s*w*.6+u*.17+d*.10,p+u*.24+d*.13,p+s*w*.6+u*.17+d*.10,p+s*w*.8+d*.05];F.append(tuple(range(k,k+6)));C+=[leafcol(r,['#8fd66a','#b5e88a','#74c45a','#d0f4a8'])]*6;N+=[(d+np.array([-.3,-.5,1.2]))/np.linalg.norm(d+np.array([-.3,-.5,1.2]))]*6
    return mesh('cab%d'%seed,V,F,[mat('leaf','#ffffff',vcol=True,rand=.2,trans=.3)],None,C,N)
def garden():
    bed=lambda x,y:any(abs(x-a)<.42 and 5.4<y<11.5 for a in(-1.3,0,1.3))
    meadow(lambda x,y:bed(x,y) or (abs(x-3.1)<.5 and y<13),bmp,8000,520,size=.72,tall=.05);so=mat('soil','#7a5236','#5f3e28',2);cb=[cabbage(i) for i in range(4)]
    for a in(-1.3,0,1.3):
        V=[];F=[];n=16
        for j in range(n+1):y=5.4+6.1*j/n;V+=[(a-.44,y,.0),(a-.25,y,.10),(a+.25,y,.10),(a+.44,y,.0)]
        for j in range(n):
            for i in range(3):F.append((4*j+i,4*j+i+1,4*j+i+5,4*j+i+4))
        put(mesh('bed',V,F,[so]))
        for y in np.arange(5.7,11.4,.62):
            if not(a==0 and 6.4<y<8.0):put(R.choice(cb),(a+R.uniform(-.05,.05),y,.07),R.uniform(0,6),R.uniform(.95,1.35))
    path_([(3.1,-10),(3.1,4),(3.0,10),(1.5,14)],.95,mat('dirt','#cda873','#b48d58',1.2));cottage(.3,18,0,'#fbf3dc','#3f7f5a')
    hd=[tree(90+i,1.5,.05,.05,14,110,.5,.17,TP,.55) for i in range(2)]
    for y in np.arange(4,20,.8):put(R.choice(hd),(-4.4,y,-.1),R.uniform(0,6));put(R.choice(hd),(5.2,y,-.1),R.uniform(0,6))
    trees([(-8,20),(8.5,21),(-7,30),(6,31),(13,26),(-14,26)],bmp,44);bushes([(-3.2,14.6),(4.0,15)],1.1);far_()
def farm():
    pond=lambda x,y:((x)/1.9)**2+((y-7.0)/1.15)**2
    b=lambda x,y:bmp(x,y)*min(1,max(0,pond(x,y)-1))-.10*max(0,1-pond(x,y))
    meadow(lambda x,y:pond(x,y)<1.12 or (abs(x+4)<3.2 and 14.5<y<21),b,8200,560,size=.72,tall=.05);A=np.linspace(0,6.283,40,endpoint=False)
    put(mesh('mudr',[(2.05*math.cos(a)*(1+.06*math.sin(a*5)),7+1.28*math.sin(a)*(1+.06*math.cos(a*4)),.018) for a in A],[tuple(range(40))],[mat('mud1','#8a6242','#73502f',1.5)]))
    put(mesh('mud',[(1.55*math.cos(a)*(1+.07*math.sin(a*4)),7+.90*math.sin(a)*(1+.07*math.cos(a*5)),.030) for a in A],[tuple(range(40))],[mat('mud2','#6b4a30','#7d5a3c',1.0)]))
    with grab() as g:gable(7.4,6,3.4,2.4,mat('barn','#b8392c','#9c2d22',5,(5,1,.4)),mat('rfb','#6d6157','#574d45',4),mat('trim','#f5ecd6'),door='#f5ecd6',win=(-2.4,2.4))
    place(g.objs,-4,18,.12);hy=mat('hay','#e2bd55','#c79c38',6,(1,5,1))
    for x,y,z in((3.2,12,.4),(4.2,12.3,.4),(3.7,12.1,1.15),(-7.6,13,.4)):box(1.1,.75,.75,hy,(x,y,z),R.uniform(-.2,.2))
    w=mat('fw2','#f3eee0','#dcd5c2',3,(5,1,1));fence(-9,11.2,9,11.2,1.05,w,'rail');fence(5.4,1,5.4,11.2,1.05,w,'rail');fence(-6.4,1,-6.4,11.2,1.05,w,'rail')
    trees([(6.5,19),(10,16),(-11,22),(2.5,27),(14,26),(-16,17),(8,33)],b,46);bushes([(1.6,14.6),(7.2,13)],1.1);far_()
SETS={'yard':yard,'river':river,'thick':thick,'garden':garden,'farm':farm}
