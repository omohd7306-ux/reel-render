import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
ST=(('#d2b98c','#b79c6e'),('#e2cda2','#c4a97a'))
TX=('#7aa83e','#94b84a','#5f9234','#b0c45a','#4f8a32')
def field():
    bad=lambda x,y:(abs(x)<2.6 and 14.2<y<20) or (abs(x)<.55 and y<14.2 and R.random()<.8) or (-13.8<x<-6.6 and 11.6<y<18)
    b=lambda x,y:.05*noise.noise(Vector((x*.2,y*.2,1)))*min(1,max(0,(abs(x)-3)/4)) if abs(x)<9 else .5*noise.noise(Vector((x*.04,y*.04,1)))*(abs(x)-9)/9
    meadow(bad,b,8200,520,TX,c=('#7fb04a','#9cc45c'));
    path_([(0,-12),(.1,4),(-.05,9),(0,15)],1.05,mat('dirt','#cda873','#b48d58',1.2));pebbles(lambda:(R.gauss(0,.5),R.uniform(-3,15),0),260,(.02,.06),ST[0])
    ex=[grass(40+i,54,.32,(.10,.26),TX,.012) for i in range(3)]
    for _ in range(2600):
        x,y=R.gauss(-10.4,2.4),R.uniform(1,11.6);put(R.choice(ex),(x,y,b(x,y)),R.uniform(0,6),R.uniform(.7,1.3))
    battower(0,17);w=mat('plk','#c9a06a','#a87e4a',4,(1,1,9))
    with grab() as g:o=gable(5.6,4.4,2.5,1.5,w,mat('rfm','#8a4a3a','#6f382c',4),mat('trim','#f5ecd6'),door='#3f6f8a',win=(-1.7,1.7),porch=1.5)
    place(o,-10.8,16)
    trees([(9,24),(13,15),(-18,26),(16,34),(-5.5,33),(7,40),(-22,14),(20,24)],b,40,['#5f9a34','#4a822c','#7ab048','#3f7428','#93c258'])
    bushes([(4.4,19),(-4.2,21),(5.6,14.5),(-7.4,18.6),(-14.6,13)],1.2);fence(5.2,10,14,10.6,1.1,None,'rail');fence(-24,12.5,-15,12,1.1,None,'rail')
    horizon(('#8fb35c','#a8c872'),('#86a88c','#9cbaa8'),18,40);sun(4.7,(1,.93,.78),(.60,.74,1),1.2)
def inn():
    w=mat('inw','#a8743f','#865628',5,(1,1,7));w2=mat('inw2','#b98650','#94652f',4,(6,1,1));d=mat('dkb','#5a3a22')
    box(5.4,8,.1,mat('flr','#8a6238','#6f4c2a',4,(1,6,1)),(0,0,-.05));box(5.4,.12,6,w,(0,2.9,3))
    for sx in(-1,1):box(.12,8,6,w,(sx*2.45,0,3))
    for i in range(12):box(.02,.03,6,d,(-2.4+i*.44,2.82,3))
    for sx in(-1,1):
        for i in range(17):box(.03,.02,6,d,(sx*2.37,-3.6+i*.42,3))
    for z in(1.0,1.75,2.5,3.25,4.0):
        for x0 in(-1.35,1.35):box(1.75,.62,.05,w2,(x0,2.55,z),0,.42);box(1.75,.03,.05,d,(x0,2.27,z-.13),0,.42)
        for sx in(-1,1):box(.62,3.6,.05,w2,(sx*2.12,.6,z),0,0,sx*.42)
    for x in(-2.3,-.42,.42,2.3):box(.09,.09,6,d,(x,2.3,3))
    for y in(-1.4,.2,1.6):box(4.9,.14,.16,d,(0,y,3.15))
    lamp(-.9,-.9,2.3,230,(1,.72,.40),.25);lamp(1.4,.6,3.9,130,(1,.80,.55),.2);lamp(.4,-2.6,1.8,110,(.75,.85,1),.4)
    ws=bpy.data.worlds.new('w');sc.world=ws;ws.use_nodes=True;b=ws.node_tree.nodes['Background'];b.inputs[0].default_value=(.42,.40,.62,1);b.inputs[1].default_value=.6
def mount():
    b=lambda x,y:.10*noise.noise(Vector((x*.3,y*.3,2)))+max(0,(y-12)*.10)+max(0,abs(x)-7)*.12
    meadow(lambda x,y:False,b,7000,620,c=('#5a9a48','#74b45c'))
    rk=[rock(i,'#a8a093','#7f776b') for i in range(5)]
    for x,y,s in((-5.2,15,1.7),(-3.9,17,2.0),(4.6,16.5,1.8),(6.2,14.6,1.6),(-2.6,13.8,.6),(3.0,13.6,.5),(4.2,10.5,.5),(-4.0,9.6,.6),(-3.0,6.3,.3),(.6,18,1.0)):put(R.choice(rk),(x,y,b(x,y)+s*.2),R.uniform(0,6),s)
    pn=['#2f7a4a','#246a3e','#3f8f58','#1f5c36']
    ps=[tree(40+i,R.uniform(8,10),.24,.20,20,90,.95,.32,pn,1.3) for i in range(3)]
    for x,y in((-7,12),(8,12),(-11,17),(11.5,16),(-6,22),(5.5,23),(-14,25),(14,24),(0,27)):put(R.choice(ps),(x,y,b(x,y)-.1),R.uniform(0,6),R.uniform(.8,1.2))
    for _ in range(46):x,y=R.uniform(-50,50),R.uniform(32,80);put(R.choice(ps),(x,y,b(x,y)*.5),0,R.uniform(.8,1.3))
    bk=mat('bark','#7a5436','#5c3d26',5,(1,1,.3));V=[];F=[];tube(V,F,[(2.35,7.2,-.1),(2.2,7.2,1.4),(2.1,7.15,2.6),(2.2,7.1,5.5)],[.30,.24,.21,.17],10);tube(V,F,[(2.1,7.15,2.35),(1.2,7.02,2.62),(0,7.0,2.60),(-1.4,7.0,2.66),(-2.3,7.05,2.82)],[.13,.10,.085,.065,.03],9);put(mesh('tr0',V,F,[bk],smooth=True))
    bs=[bush(80+i,.7,.42,TP,.5,.2,5,90) for i in range(2)]
    for x,z in((-2.3,2.55),(1.3,2.6),(2.3,4.6),(1.7,5.2),(2.9,5.0)):put(R.choice(bs),(x,7.1,z),R.uniform(0,6),1.1)
    hills(100,75,mat('mt1','#7f96b8','#9db0cc',.03),5,300,60);hills(180,120,mat('mt2','#a9bddb','#c4d4ea',.02),9,500,80);sun(4.6,(1,.92,.80),(.60,.74,1),1.2)
def lodge():
    bad=lambda x,y:(abs(x)<5 and y>9.6 and y<18) or (abs(x-.1)<.5 and y<10 and R.random()<.75)
    b=lambda x,y:.05*noise.noise(Vector((x*.3,y*.3,2)))+max(0,abs(x)-8)*.08
    meadow(bad,b,7600,420);path_([(.1,-10),(.2,3),(0,10)],1.0,mat('dirt','#cda873','#b48d58',1.2));pebbles(lambda:(R.gauss(.1,.5),R.uniform(-3,9.6),0),240,(.02,.06),ST[0])
    lg=mat('log','#a06a3a','#7f5029',4,(.3,1,9));tr=mat('ltr','#6b4426','#563419',4)
    with grab() as g:
        o=gable(8.2,5,2.7,2.0,lg,mat('rfg','#4f6f5a','#3c5a48',4),tr,door='#b5533a',win=(-2.5,2.5),chim=2.4,porch=1.7)
        for z in np.arange(.15,2.6,.3):cylh=box(8.35,.10,.05,tr,(0,-2.52,z))
    place(g.objs,0,14)
    pn=['#2f7a4a','#246a3e','#3f8f58','#1f5c36'];trees([(-7,18),(7.5,17),(-9.5,12),(10,12),(-4,24),(4,25),(13,22),(-14,20)],b,44,pn,(8,10));bushes([(-4.8,10.4),(4.9,10.3),(5.6,8.2),(-5.4,7.6)],1.2)
    for x,y in((3.4,8.6),(3.75,8.7),(3.58,8.65)):cyl(x,y,0,.16,.42,mat('logc','#b98a55','#96693a'),12)
    horizon(('#4f9a58','#6cb070'),('#7f96b8','#9db0cc'),34,70);sun(4.0,(1,.78,.55),(.62,.62,1),1.15)
def lake():
    shore=lambda y:-1.15-.55*math.sin(y*.45)-.03*(y-8)
    bad=lambda x,y:(y>6.4 and x<shore(y)+.12) or (abs(x-1.2)<2.5 and 16.4<y<21.6) or (abs(x-(1.0+.05*y*0))<.45 and y<16 and R.random()<.55)
    def b(x,y):
        e=x-shore(y) if y>5 else 9
        w=min(1,max(0,(y-5.6)/1.2));return -w*.55*max(0,min(1,-(e-.12)/.7))+(.05*noise.noise(Vector((x*.3,y*.3,2))) if e>1 else 0)+(max(0,x-8)*.05)
    ground(150,150,-60,-30,240,240,b,mat('gg','#5a9f42','#76b856',.30));import wsets as ws;og=ws.ground;ws.ground=lambda *a:None;meadow(bad,b,8200,520);ws.ground=og
    water([(-60,5.2),(3,5.2),(3,60),(-60,60)],-.13,('#5683ad','#93a4bd'),'lk',(.3,1.6,1),.35)
    P=[]
    for _ in range(150):y=R.uniform(6.8,34);x=shore(y)+R.gauss(-.25,.35);P.append((x,y,-.15))
    for _ in range(60):y=R.uniform(16,36);P.append((R.uniform(-14,-3),y,-.15))
    reeds(P);ld=mat('lily','#4f9a3a','#6cb84a',2)
    for _ in range(70):x,y,r_=R.uniform(-9,-2),R.uniform(7.5,24),R.uniform(.12,.26);V=[(x+r_*math.cos(a),y+r_*math.sin(a),-.118) for a in np.linspace(.3,6.0,12)]+[(x,y,-.118)];x<shore(y)-.4 and put(mesh('ly',V,[tuple(range(13))],[ld]))
    path_([(1.0,-10),(1.0,4),(1.15,10),(1.2,17.5)],.95,mat('dirt','#cda873','#b48d58',1.2));pebbles(lambda:(R.gauss(1.05,.45),R.uniform(-3,17),0),260,(.02,.06),ST[0]);battower(1.2,19)
    wd=mat('wd','#a9743a','#8a5a2c',3,(6,1,1));gr=mat('sgreen','#3f5a4a')
    for x,y in((3.6,11.2),(3.9,13.4)):
        for q in(-.12,.06,.24):box(1.5,.14,.05,wd,(x,y+q,.46))
        for z in(.68,.86):box(1.5,.04,.13,wd,(x,y+.36,z))
        for q in(-.6,.6):box(.07,.45,.46,gr,(x+q,y+.06,.23));box(.07,.06,.95,gr,(x+q,y+.38,.47))
    trees([(8.5,20),(11,14),(7.5,27),(13,24),(-16,42),(-9,44),(4,38),(-24,40),(16,33)],b,44);bushes([(5.4,18),(6.6,12.5),(5.2,22),(-1.6,24.6)],1.2)
    horizon(('#5f9a68','#79ad7a'),('#8a86b0','#a59cc4'),20,52);sun(4.1,(1,.74,.48),(.70,.62,1),1.2)
SETS={'field':field,'inn':inn,'mount':mount,'lodge':lodge,'lake':lake}
