import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
bmp=lambda x,y:.03*noise.noise(Vector((x*.4,y*.4,2)))+(.8*noise.noise(Vector((x*.05,y*.05,4)))*min(1,max(0,(abs(x)-9)/10)))
def yard():
    dirt=lambda x,y:((x)/2.6)**2+((y-6.7)/1.7)**2
    meadow(lambda x,y:(dirt(x,y)<1.05 and R.random()<.93) or (abs(x+6)<3.4 and 15<y<22) or (abs(x-4.6)<1.4 and 9.6<y<12),bmp,8800,560,size=.62,tall=.04,sx=5)
    A=np.linspace(0,6.283,44,endpoint=False);put(mesh('dr1',[(2.8*math.cos(a)*(1+.08*math.sin(a*5)),6.7+1.85*math.sin(a)*(1+.08*math.cos(a*4)),.035) for a in A],[tuple(range(44))],[mat('dirt','#d6b27c','#bd9560',1.3)]));pebbles(lambda:(R.gauss(0,1.2),6.7+R.gauss(0,.8),.035),360,(.012,.04),('#e2c79a','#b8935e'));gm=mat('grain','#ffd45a','#f0b83a',9)
    for _ in range(260):ball(R.gauss(.55,.45),6.15+R.gauss(0,.22),.045,.018,gm,.7)
    red=mat('barn','#b8392c','#9c2d22',5,(5,1,.4));wt=mat('trim','#f5ecd6')
    with grab() as g:gable(7.6,6,3.4,2.6,red,mat('rfb','#6d6157','#574d45',4),wt,door='#f5ecd6',win=(-2.5,2.5));[box(.10,.05,2.4,red,(0,-3.10,1.0),0,0,a) for a in(.42,-.42)]
    place(g.objs,-6,18.5,.16)
    # hen house on legs with a ramp
    pk=mat('coop','#e8b45a','#c98f3c',4,(1,1,6));rf=mat('crf','#4f7f6a','#3c6654',4)
    with grab() as g:
        box(2.2,1.7,1.35,pk,(0,0,1.30));V=[(-1.35,-1.1,1.95),(1.35,-1.1,1.95),(1.35,1.1,1.95),(-1.35,1.1,1.95),(-1.35,0,2.75),(1.35,0,2.75)];put(mesh('crf',V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],[rf]));[box(.12,.12,.65,mat('leg','#8a5a34'),(sx*.95,sy*.70,.32)) for sx in(-1,1) for sy in(-1,1)]
        box(.62,.06,.72,mat('dk','#3a2618'),(-.45,-.86,1.05));box(.74,.05,.84,wt,(-.45,-.85,1.06));box(.62,.08,.72,mat('dk','#3a2618'),(-.45,-.87,1.05));box(.56,.06,.50,mat('glass','#4f6a78'),(.52,-.87,1.35));box(.68,.05,.62,wt,(.52,-.86,1.35));box(.56,.08,.50,mat('glass','#4f6a78'),(.52,-.88,1.35))
        box(.50,1.55,.05,mat('rmp','#a9743a','#8a5a2c',3,(1,6,1)),(-.45,-1.52,.34),0,.44);[box(.50,.04,.04,mat('leg','#8a5a34'),(-.45,-.95-.24*i,.60-.112*i)) for i in range(6)]
    place(g.objs,3.6,10.8,-.22,1.1)
    fw=mat('fw2','#f3eee0','#dcd5c2',3,(5,1,1));fence(-10,12.2,2.0,12.2,1.0,fw,'picket');fence(5.8,12.2,11,12.2,1.0,fw,'picket');fence(-5.2,3,-5.2,12.2,1.0,fw,'picket');fence(6.4,3,6.4,12.2,1.0,fw,'picket')
    hy=mat('hay','#e2bd55','#c79c38',6,(1,5,1))
    for x,y,z in((-3.3,10.4,.38),(-2.3,10.7,.38),(-2.85,10.6,1.12)):box(1.05,.72,.72,hy,(x,y,z),R.uniform(-.15,.15))
    cyl(-3.7,8.6,0,.28,.55,mat('buck','#9aa6b0','#7d8a94',3),16,.34);wd=mat('wd','#a9743a','#8a5a2c',3,(6,1,1));box(1.6,.36,.06,wd,(2.5,8.3,.10));[box(1.6,.04,.20,wd,(2.5,8.3+q,.18)) for q in(-.18,.18)]
    trees([(3.0,18),(8.5,17),(-12,24),(6,26),(12,23),(-1,27),(-15,15)],bmp,46);bushes([(-.6,13.4),(1.6,13.8),(7.6,13.2)],1.0);horizon();sun(4.6,(1,.94,.82),(.60,.74,1),1.2)
def stud():
    fl=mat('sfl','#8a5a3a','#74492d',3,(1,6,1));box(12,16,.1,fl,(0,4,-.05));cu=[mat('cu%d'%i,a) for i,a in enumerate(('#b8324a','#9c2840','#c93f58'))]
    n=64
    for i in range(n):x=-5.6+11.2*i/n;d=.16*math.sin(i*1.35);box(.20,.12,5.2,cu[i%3],(x,9.2+d,2.6),.45*math.cos(i*1.35))
    box(13,.1,6,cu[1],(0,9.45,3.0));box(11.6,.5,.8,cu[1],(0,8.9,5.1));gd=mat('gd','#e0b84a','#c79a30',5);[box(11.6,.06,.07,gd,(0,8.62,z)) for z in(4.72,4.80)]
    cyl(0,6.6,-.02,2.7,.10,mat('rug','#2f5f7a','#28506a',2),44);cyl(0,6.6,.0,2.45,.10,mat('rug2','#3f7f9a','#38728c',2),44)
    for sx in(-1,1):
        box(.95,2.6,1.7,mat('wall','#e8d8b4','#d8c69c',2),(sx*5.2,6.2,.85))
        for j in range(3):y=2.5+1.6*j;cyl(sx*3.7,y,0,.045,3.2,mat('iron','#2f3438'),8);ball(sx*3.7,y,3.35,.24,mat('iron','#2f3438'));ball(sx*3.58,y-.10,3.32,.18,emit('spt','#fff2c4',5))
        cyl(sx*3.0,8.2,0,.30,.95,mat('ped','#f0e6cc'),16);put(bush(90+sx,.7,.36,TP,.4,.16,6,90),(sx*3.0,8.2,.9))
    # star-studded sign ring
    for i in range(26):a=2*math.pi*i/26;ball(2.0*math.cos(a),8.75,3.35+.95*math.sin(a),.075,emit('blb','#ffe28a',4))
    lamp(-2.2,1.2,3.8,240,(1,.90,.74),.5);lamp(2.4,1.0,3.8,200,(1,.86,.72),.5);lamp(0,5.4,4.6,120,(1,.92,.8),.5)
    ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(.62,.58,.82,1);b.inputs[1].default_value=.55
SETS={'yard':yard,'stud':stud}
