import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H0,'..','eng'))
from wl import *
from wsets import *
_w27=open(H0+'/s27.py').read();exec(_w27[_w27.index('def blade('):_w27.index('def sav()')])
_w28=open(H0+'/s28.py').read();exec(_w28[_w28.index('def gmac('):_w28.index('def blad()')])
def far_(e=4.5,c=(1,.94,.82)):sun(e,c,(.60,.74,1),1.2)
def amb(c,e):ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=e
def court():
    f=lambda x,y:0
    ga,gb=mat('ga','#5fbf4a','#54b040',.8),mat('gb','#46a038','#3f9432',.8)
    for i in range(-6,24):y=i*1.6;put(mesh('st',[(-14,y,0),(14,y,0),(14,y+1.6,0),(-14,y+1.6,0)],[(0,1,2,3)],[ga if i%2 else gb]))
    ground(200,200,-100,-60,20,20,lambda x,y:-.04,mat('gg','#4fae40','#6cc452',.3))
    LN=[(-4.1,2.3,-4.1,25.7),(4.1,2.3,4.1,25.7),(-5.4,2.3,-5.4,25.7),(5.4,2.3,5.4,25.7),(-5.4,2.3,5.4,2.3),(-5.4,25.7,5.4,25.7),(-4.1,8.0,4.1,8.0),(-4.1,20.,4.1,20.),(0,8.0,0,20.)];wt=mat('wln','#ffffff','#f0f4f0',4)
    for x0,y0,x1,y1 in LN:path_([(x0+(x1-x0)*q,y0+(y1-y0)*q) for q in(0,.5,1)],.12,wt,.022)
    ol=lambda x,y:any((abs(x-x0)<.09 and y0-.05<y<y1+.05) if x0==x1 else (abs(y-y0)<.09 and x0-.05<x<x1+.05) for x0,y0,x1,y1 in LN)
    g1=[grass(i,60,.30,(.035,.085),('#7ad35c','#68c44c','#8fe06c'),.010) for i in range(4)];g2=[grass(20+i,60,.30,(.035,.085),('#4fae40','#429c36','#62bf4e'),.010) for i in range(4)]
    k=0
    while k<13500:
        y=-3+24*R.random()**1.35;x=R.gauss(0,4.0);k+=1
        if ol(x,y):continue
        put(R.choice(g1 if int(math.floor(y/1.6))%2 else g2),(x,y,0),R.uniform(0,6),R.uniform(.8,1.2))
    # net
    wd=mat('npw','#2f5a44');[cyl(q,14,0,.06,1.12,wd,10) for q in(-6.2,6.2)];tp=mat('ntp','#ffffff');box(12.4,.05,.11,tp,(0,14,1.02));box(.07,.04,1.0,tp,(0,13.97,.5));nm=mat('nmm','#2a3a34');[box(.014,.014,.95,nm,(q,14,.50)) for q in np.arange(-6.1,6.15,.16)];[box(12.3,.014,.014,nm,(0,14,q)) for q in np.arange(.08,.98,.15)]
    # umpire chair
    gc=mat('ugr','#2f6b4a','#255a3c',4);[box(.07,.07,1.9,gc,(6.9+a,14+b,.95),0,0,-a*.12) for a in(-.4,.4) for b in(-.35,.35)];[box(.85,.05,.06,gc,(6.9,13.62,.35+.35*j)) for j in range(5)];box(.9,.8,.08,gc,(6.9,14,1.9));box(.9,.08,.8,gc,(6.9,14.4,2.3))
    # hedge walls and stands with a crowd
    hd=[bush(60+i,1.5,.62,('#2f8a34','#3f9f40','#257a2e','#4fae4a'),.75,.16,9,110) for i in range(3)];[put(R.choice(hd),(x,30.2+R.uniform(-.1,.1),-.1),R.uniform(0,6),R.uniform(.9,1.1)) for x in np.arange(-15,15.1,.62)];[put(R.choice(hd),(sd*10.2+R.uniform(-.1,.1),y,-.1),R.uniform(0,6),R.uniform(.8,1.)) for sd in(-1,1) for y in np.arange(6,30,.75)]
    stc=mat('stc','#2f6b4a','#27593e',1);cw=[mat('cw%d'%i,c) for i,c in enumerate(('#ffffff','#ff7f6a','#ffd23f','#6fb8ff','#f2b0d0','#b98af0','#ffa94f'))];sk=mat('csk','#f2cfae','#c98f62',.7,rand=.3)
    for j in range(7):
        y=32+1.1*j;z=1.2+.75*j;box(34,1.1,z,stc,(0,y,z/2))
        for x in np.arange(-15,15.1,.62):
            if R.random()<.90 and abs(x)>.5:q=x+R.uniform(-.1,.1);ball(q,y,z+.22,.21,R.choice(cw),1.25);ball(q,y-.02,z+.60,.145,sk)
    for sd in(-1,1):
        for j in range(5):
            x=sd*(12.2+1.1*j);z=1.0+.75*j;box(1.1,26,z,stc,(x,18.5,z/2))
            for y in np.arange(7,31,.62):
                if R.random()<.88:q=y+R.uniform(-.1,.1);ball(x,q,z+.22,.21,R.choice(cw),1.25);ball(x-sd*.02,q,z+.60,.145,sk)
    box(4.6,.4,2.3,mat('scb','#1f4a36'),(-7.5,40.2,7.6));box(4.8,.3,2.5,mat('scr','#fff6dc'),(-7.5,40.35,7.6));[box(.42,.1,.55,mat('scy','#ffd23f'),(-9+.75*i,39.95,7.95-1.0*j)) for i in range(5) for j in range(2) if (i+j)%3]
    fl=[flower(80+i,q,.5) for i,q in enumerate(('#b98af0','#ffffff','#8a5fd0','#ff9fc4'))];[put(R.choice(fl),(R.uniform(-9.5,9.5),R.uniform(28.6,29.6),0),R.uniform(0,6),R.uniform(1,1.6)) for _ in range(380)]
    trees([(-20,44),(-13,46),(12,46),(20,43),(4,48),(-28,38),(28,38)],lambda x,y:0,30,TP,(9,11),(55,110));horizon();far_()
def room():
    fl=mat('flr','#b5773f','#955c2c',3,(8,1,1));put(mesh('fl',[(-5,-3,0),(5,-3,0),(5,9.6,0),(-5,9.6,0)],[(0,1,2,3)],[fl]))
    wp=mat('wp','#f2a93f','#eb9d34',1);put(mesh('wl',[(-5,9.5,0),(5,9.5,0),(5,9.5,7),(-5,9.5,7)],[(0,1,2,3)],[wp]));[put(mesh('wls',[(q,-3,0),(q,9.6,0),(q,9.6,7),(q,-3,7)],[(0,1,2,3)],[wp])) for q in(-3.6,3.6)]
    c1,c2,c3=mat('wc1','#d8583f'),mat('wc2','#fff0cf'),mat('wc3','#8a4a2c')
    for i,x in enumerate(np.arange(-3.3,3.4,.82)):
        for j,z in enumerate(np.arange(.45,6.7,.82)):
            for r,m,dy in((.36,c1,.012),(.25,c2,.022),(.13,c3,.032)):put(mesh('dsc',[(x+r*math.cos(a),9.5-dy,z+r*math.sin(a)) for a in np.linspace(0,6.283,24,endpoint=False)],[tuple(range(24))],[m]))
    g=[grass(i,60,.26,(.06,.16),('#5fb84a','#4aa03a','#7fd060'),.012) for i in range(4)];put(mesh('rgb',[(1.9*math.cos(a),5.2+2.2*math.sin(a),.012) for a in np.linspace(0,6.283,40,endpoint=False)],[tuple(range(40))],[mat('rgm','#4aa03a')]))
    for _ in range(1100):
        a,q=R.uniform(0,6.283),math.sqrt(R.random());put(R.choice(g),(1.85*q*math.cos(a),5.2+2.15*q*math.sin(a),.01),R.uniform(0,6),R.uniform(.7,1.1))
    wn=mat('tvw','#8a4f2a','#6b3a1c',4,(5,1,1));box(2.3,.75,.10,wn,(0,8.75,.50));[box(.07,.07,.48,wn,(sx*1.0,8.75+sy*.28,.24)) for sx in(-1,1) for sy in(-1,1)];box(2.15,.70,1.42,wn,(0,8.75,1.27));box(1.62,.06,1.20,mat('tvf','#f0e6d0'),(-.18,8.39,1.28));box(1.46,.06,1.06,mat('tvs','#26323a'),(-.18,8.365,1.28))
    kb=mat('tvk','#ffd23f','#e0a82e');[(lambda o:setattr(o,'rotation_euler',(math.pi/2,0,0)))(cyl(.83,8.36,1.62-.26*j,.085,.07,kb,14)) for j in range(2)];[box(.24,.03,.03,mat('tvd','#3a2418'),(.83,8.39,1.02-.07*j)) for j in range(4)]
    an=mat('ant','#c4ccd4');[put(mesh('an',*(lambda V,F:(tube(V,F,[(0,8.75,1.98),(sx*.55,8.72,2.75)],[.014,.010],6),(V,F))[1])([],[]),[an])) for sx in(-1,1)]
    # lamp, plant, window
    cyl(-2.55,8.6,0,.03,1.7,mat('lpp','#6b4226'),8);cyl(-2.55,8.6,1.65,.42,.55,emit('lps','#ffd890',1.6),18,.26);lamp(-2.4,8.1,1.7,70,(1,.78,.46),.25)
    pt=mat('ptt','#d8583f');cyl(2.5,8.6,0,.24,.42,pt,14,.32);put(bush(77,1.3,.42,TP,.7,.26,8,70),(2.5,8.6,.25))
    lamp(0,2.0,3.6,330,(1,.93,.80),.6);lamp(1.8,6.6,3.4,130,(1,.86,.66),.5);lamp(-1.8,5.2,3.4,110,(1,.86,.66),.5);amb((1,.88,.72),.75)
def tall():
    gmac(5600,560,lambda x,y:abs(x)<1.1 and 4.6<y<7.0);trees([(-14,34),(12,38),(0,52),(24,46),(-26,48)],lambda x,y:0,30,TP,(9,12));horizon();far_(4.7,(1,.93,.78))
    st=mat('pst','#c98f56','#a8713a',5,(1,1,.4));cyl(0,6.28,-.1,.055,1.22,st,10)
SETS={'court':court,'room':room,'tall':tall}
