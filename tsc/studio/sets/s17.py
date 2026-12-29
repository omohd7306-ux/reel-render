import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
def far_(e=4.5):sun(e,(1,.92,.78),(.60,.74,1),1.2)
def timber(x,y,W,H,rz=0,s=1,wall='#f3e8d0',beam='#6b4326',doors=(),wins=(),roof='#b5523a'):
    """half timbered house front with steep roof"""
    wm=mat('tw'+wall,wall,'#dfd0b2',2);bm=mat('tb','#6b4326','#54331c',4,(1,1,5));rf=mat('tr'+roof,roof,'#8f3d2a',5,(5,1,1));dk=mat('dk','#3a2618');g_=mat('gls','#7fa3b5','#5f8395',2);wh=mat('trim','#f5ecd6')
    with grab() as g:
        box(W,4,H,wm,(0,2,H/2));V=[(-W/2-.4,-.5,H),(W/2+.4,-.5,H),(W/2+.4,4.5,H),(-W/2-.4,4.5,H),(-W/2-.4,2,H+2.6),(W/2+.4,2,H+2.6)];put(mesh('thr',V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],[rf]));box(W+.9,.14,.16,bm,(0,-.5,H))
        n=int(W/1.5);[box(.15,.10,H,bm,(-W/2+W*i/n,-.02,H/2)) for i in range(n+1)];[box(W,.10,.15,bm,(0,-.02,z)) for z in(.12,H*.52,H-.1)]
        [box(.13,.08,1.55,bm,(-W/2+W*(i+.5)/n,-.02,H*.76),0,0,(-1)**i*.62) for i in range(n)]
        for dx in doors:
            box(1.35,.12,2.1,dk,(dx,-.05,1.05));box(1.22,.10,1.02,mat('sdr','#4f7f5a','#3f6a49',3,(5,1,1)),(dx,-.12,.55));[box(1.22,.05,.10,wh,(dx,-.19,z)) for z in(.12,.98)];box(1.5,.05,.05,wh,(dx,-.18,.55),0,0,.68);box(.62,.06,1.0,mat('sdr','#4f7f5a'),(dx-1.0,-.13,1.62));box(1.5,.14,.14,bm,(dx,-.06,2.14))
        for wx,wz in wins:
            box(.95,.08,1.0,wh,(wx,-.05,wz));box(.82,.10,.86,g_,(wx,-.06,wz));box(.06,.13,.9,wh,(wx,-.06,wz));box(.9,.13,.06,wh,(wx,-.06,wz));[box(.36,.06,1.0,mat('sht','#4f7f5a','#3f6a49'),(wx+q*.68,-.05,wz)) for q in(-1,1)];box(1.1,.26,.2,mat('fbx','#8a5a34'),(wx,-.2,wz-.6));[put(flower(int(q*9)%7,('#ff5f7a','#ffd23f','#ffffff')[k%3],.34),(wx+q,-.24,wz-.5),q*7,1.) for k,q in enumerate(np.linspace(-.45,.45,6))]
    place(g.objs,x,y,rz,s)
def yard():
    ov=lambda x,y:((x)/4.4)**2+((y-7.6)/2.9)**2
    b=lambda x,y:.03*noise.noise(Vector((x*.4,y*.4,2)))+(.7*noise.noise(Vector((x*.05,y*.05,4)))*min(1,max(0,(abs(x)-11)/10)))
    meadow(lambda x,y:(ov(x,y)<1.02 and R.random()<.975) or (y>10.8 and abs(x)<9),b,8800,600,size=.66,tall=.05,sx=5.4)
    A=np.linspace(0,6.283,50,endpoint=False);put(mesh('cob',[(4.5*math.cos(a)*(1+.05*math.sin(a*5)),7.6+3.0*math.sin(a)*(1+.05*math.cos(a*4)),.03) for a in A],[tuple(range(50))],[mat('dirt','#cdb48a','#b3976a',1.4)]))
    cs=[mat('cb%d'%i,a,b_,5) for i,(a,b_) in enumerate((('#b9b1a2','#9c9484'),('#a8a196','#8c8578'),('#c9bfae','#aca28f')))]
    y=4.7
    while y<10.6:
        x=-4.5+R.uniform(0,.2)
        while x<4.5:
            if ov(x,y)<.98:ball(x+R.uniform(-.03,.03),y+R.uniform(-.03,.03),.025,R.uniform(.115,.145),R.choice(cs),.42)
            x+=.27
        y+=.23
    timber(-1.2,13.2,12.5,3.4,.0,1,doors=(-3.6,.4),wins=((-1.6,1.7),(2.6,1.7),(4.6,1.7)));timber(9.5,16,7,4.4,-.35,1,'#f1d9b0',roof='#8a4a3a',doors=(),wins=((-1.4,2.9),(1.4,2.9),(1.4,1.2)))
    # easel and blackboard
    w=mat('wd','#b57f48','#96653a',3,(6,1,1));box(1.55,.06,1.10,mat('bb','#27423a','#223a33',2),(-1.45,8.8,1.72),0,-.10);[box(1.70,.09,.09,w,(-1.45,8.77+q*.1,1.72+q*1.16),0,-.10) for q in(-.5,.5)];[box(.09,.09,1.24,w,(-1.45+q,8.78,1.72),0,-.10) for q in(-.81,.81)];[box(.09,.09,2.5,w,(-1.45+q*.62,8.95,1.2),0,-.12,q*.10) for q in(-1,1)];box(.08,.08,2.4,w,(-1.45,9.5,1.1),0,.30)
    # trough, hay, pump
    st=mat('sto','#a8a196','#8c8578',4);box(1.9,.7,.55,st,(3.0,10.3,.28));box(1.7,.5,.05,mat('wtr','#6fb8d8','#8fd0e8',2),(3.0,10.3,.53));cyl(4.2,10.5,0,.10,1.35,mat('iron','#2f3f3a'),12);box(.5,.07,.07,mat('iron','#2f3f3a'),(4.0,10.42,1.1));hy=mat('hay','#e2bd55','#c79c38',6,(1,5,1));box(1.05,.72,.62,hy,(-4.2,10.6,.31),.2);box(1.05,.72,.62,hy,(-4.15,10.7,.93),-.1)
    fence(-14,11.4,-5.6,11.4,1.0,mat('fw2','#f3eee0','#dcd5c2',3,(5,1,1)),'picket')
    trees([(-9.5,15),(5.9,20.5),(-4,23),(14.5,22),(2.5,24)],b,46,TP,(7,9));bushes([(-5.6,10.6),(5.2,11.3),(6.3,10.8),(-6.6,9.9)],1.0);horizon();far_()
def hall():
    wl=mat('pl','#e6d9bc','#d6c7a6',2);wd=mat('flr','#8f6238','#7a5230',4,(1,6,1));dk=mat('dkw','#7a4a2c','#623a22',3,(1,1,5));lt=mat('dk2','#a5683c','#8a5230',3,(6,1,1))
    box(9,10,.1,wd,(0,1,-.05));box(9,.12,4.4,wl,(0,6,2.2));[box(.12,10,4.4,wl,(sx*4.2,1,2.2)) for sx in(-1,1)];box(9,.18,1.3,dk,(0,5.94,.65));box(9,.24,.10,lt,(0,5.9,1.34));box(9,11,.1,wl,(0,1,4.4))
    cs=[mat('bk%d'%i,a) for i,a in enumerate(('#8f2432','#2f5f7a','#3f6a49','#c79a3a','#5a3a5f','#b5633a'))]
    for bx in(-2.75,2.75):
        box(1.9,.5,3.0,dk,(bx,5.75,1.5))
        for j in range(5):
            z=.35+.55*j;box(1.7,.42,.46,mat('ins','#4a2c1a'),(bx,5.62,z));x=bx-.80
            while x<bx+.74:w=R.uniform(.05,.10);h=R.uniform(.28,.42);box(w*.94,.26,h,R.choice(cs),(x+w/2,5.45,z-.22+h/2));x+=w+.005
            box(1.8,.5,.05,lt,(bx,5.55,z-.24))
    box(1.5,.08,1.9,lt,(0,5.88,2.55));box(1.34,.10,1.74,emit('win','#dcefff',1.6),(0,5.87,2.55));box(.05,.14,1.74,lt,(0,5.85,2.55));[box(1.34,.14,.05,lt,(0,5.85,2.55+q)) for q in(-.3,.3)]
    for sx in(-1,1):
        for z in range(4):box(.13,.14,2.1,mat('cur','#8f2432','#7a1d2a'),(sx*(.80+.09*z),5.74-.03*(z%2),2.5))
    box(4.2,1.0,.10,lt,(0,3.3,.82));box(4.0,.85,.70,mat('grn','#3f6a49','#35593d',2),(0,3.3,.42));lamp(0,.2,3.8,260,(1,.88,.70),.5);lamp(0,3.8,3.9,120,(1,.88,.7),.4);lamp(0,5.0,2.8,40,(.8,.92,1),.4)
    ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(.72,.74,.88,1);b.inputs[1].default_value=.6
def green():
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))+(.9*noise.noise(Vector((x*.05,y*.05,4)))*min(1,max(0,(y-14)/12)))
    meadow(lambda x,y:abs(x)<1.7 and 5.8<y<7.6 and R.random()<.6,b,9000,700,size=.72,tall=.06,sx=5.4);path_([(-30,10.2),(-8,9.8),(-2,9.6),(3,9.8),(9,10.4),(30,11)],1.6,mat('dirt','#d9bd8a','#c2a26c',1.2))
    timber(-8,24,8,3.2,.3,1,doors=(1.4,),wins=((-1.5,1.7),(3.0,1.7)));timber(9,30,8,3.4,-.3,1,'#f1d9b0',roof='#8a4a3a',wins=((-1.5,1.7),(1.5,1.7)))
    fw=mat('fw2','#f3eee0','#dcd5c2',3,(5,1,1));fence(-14,12.4,14,12.8,1.0,fw,'rail') if False else fence(-14,12.4,14,12.8,1.0,fw,'picket')
    trees([(-3.6,14.5),(3.4,15.5),(7.6,18),(-12,18),(1,28),(15,24)],b,46,TP,(6.5,8.5));bushes([(-1.8,13.6),(1.6,13.8),(5.6,13.4),(-6,13.2)],1.0);horizon();far_()
SETS={'yard':yard,'hall':hall,'green':green}
