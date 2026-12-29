import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
def far_(e=4.5,c=(1,.94,.82),a=(.60,.74,1)):sun(e,c,a,1.2)
def amb(c,e):ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=e
def tea():
    wl=mat('pl','#f0e4c8','#e2d3b0',2);wd=mat('flr','#b5854f','#9a6d3d',4,(1,6,1));tr=mat('ltr','#fffaf0');tl=[mat('tl%d'%i,a) for i,a in enumerate(('#8fd0c4','#a5dcd0','#7cc4b6'))]
    box(8,10,.1,wd,(0,2,-.05));box(8,.12,4,wl,(0,6.4,2));[box(.12,10,4,wl,(sx*3.6,2,2)) for sx in(-1,1)];box(8,10.4,.1,tr,(0,2,4.0))
    for i in range(24):
        for j in range(4):box(.27,.04,.27,tl[(i*5+j*3)%3],(-3.3+.29*i,6.32,1.10+.29*j))
    # base units and worktop at the back
    cb=mat('cb','#3f7f8f','#36707f',3);wt=mat('wt','#e8c890','#d6b274',4,(6,1,1));box(7,.8,.90,cb,(0,5.9,.45));box(7.1,.9,.08,wt,(0,5.86,.94))
    for i in range(7):x=-3+1.0*i;box(.88,.05,.72,mat('cd','#4f93a3','#468695',2),(x,5.48,.46));box(.05,.06,.18,mat('hd','#f0d27a'),(x+.32,5.44,.62))
    # sink, tap, kettle, mugs, plant
    st=mat('stl','#c4ccd4','#a8b2bb',5);cyl(-1.9,5.8,.96,.30,.05,st,20);cyl(-1.9,6.15,.96,.035,.45,st,10);box(.06,.34,.06,st,(-1.9,6.0,1.40));cyl(-.75,5.9,.98,.19,.30,mat('ket','#e0503f'),18,.14);ball(-.75,5.9,1.30,.05,mat('blk','#20242c'));box(.06,.06,.18,mat('blk','#20242c'),(-.52,5.9,1.16),0,0,.5)
    for i,(x,c) in enumerate(((2.05,'#ffd23f'),(2.32,'#e0607a'),(2.58,'#5fa8d8'))):cyl(x,5.85,.98,.095,.18,mat('mg%d'%i,c),16,.10)
    cyl(3.05,5.8,.98,.16,.24,mat('pt','#c8703a'),16,.20);put(bush(4,.55,.26,TP,.3,.13,5,70),(3.05,5.8,1.15))
    # window with green garden: right of centre
    box(1.75,.12,1.45,tr,(.95,6.34,2.35));box(1.6,.14,1.3,emit('sky','#bfe4ff',1.4),(.95,6.33,2.35));box(1.6,.15,.42,emit('gr','#7fcf5a',1.05),(.95,6.32,1.92));[ball(.35+.42*i,6.28,2.12,.17,emit('tr%d'%i,('#5fb84a','#4aa03c','#6fc858')[i%3],.9),.9) for i in range(4)];box(.05,.18,1.3,tr,(.95,6.30,2.35));box(1.6,.18,.05,tr,(.95,6.30,2.45));box(1.85,.26,.07,tr,(.95,6.24,1.62))
    # shelf left
    box(1.7,.30,.06,wt,(-1.75,6.2,2.55));[(cyl(-2.4+.28*i,6.18,2.58,.09,.24,mat('jr%d'%i,c),14)) for i,c in enumerate(('#d9a23a','#c8543a','#6b8a4a','#8a5a9a','#4f7fa5'))]
    # table in front
    box(2.5,1.0,.08,mat('tt','#d99a56','#c4833f',4,(6,1,1)),(0,4.2,.90));[box(.09,.09,.86,mat('tb','#fffaf0'),(sx*1.12,4.2+sy*.38,.43)) for sx in(-1,1) for sy in(-1,1)]
    lamp(0,3.2,3.7,210,(1,.93,.80),.5);lamp(-1.6,.6,3.4,130,(1,.95,.86),.6);lamp(1,5.6,2.6,46,(.82,.93,1),.4);amb((.84,.84,.90),.64)
def city():
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))-max(0,y-24)*.16
    meadow(lambda x,y:abs(x)<1.7 and 5.9<y<7.6 and R.random()<.6,b,9000,620,size=.68,tall=.05,sx=5.2)
    # skyline of an invented city on a bay
    g=[mat('bd%d'%i,a,b_,.4,(1,1,.2)) for i,(a,b_) in enumerate((('#8fb8d8','#7aa5c8'),('#c8d8e4','#b4c6d4'),('#a8c4c8','#92b0b4'),('#d8cbb4','#c4b59c'),('#7f9fc0','#6c8cae')))];wn=mat('wn','#eaf6ff')
    for i in range(46):
        x=-46+2.1*i+R.uniform(-.5,.5);y=92+R.uniform(-8,14);h=R.uniform(6,14)+14*math.exp(-((x-6)/13)**2)*R.uniform(.5,1.2);w=R.uniform(2.4,4.2);box(w,w,h,g[i%5],(x,y,h/2-10));m=int(h/1.6)
        for j in range(m):box(w*.82,.08,.42,wn,(x,y-w/2-.04,-9.2+1.6*j))
        if R.random()<.25:cyl(x,y,h-10,.12,3.0,wn,6)
    water([(-300,60),(300,60),(300,78),(-300,78)],-6.2,('#4fa9d8','#7cc8e8'),'bay',(.05,.25,1),.6)
    # the institute: friendly glass and brick building
    br=mat('br','#c8704a','#b05f3c',5);gl=mat('gl','#8fd0e8','#6fb8d4',.8);wt=mat('trim','#fffaf0')
    with grab() as q:
        box(6,4,5.2,br,(0,0,2.6));box(2.4,.3,5.6,gl,(0,-2.05,2.8));[box(2.4,.36,.08,wt,(0,-2.06,z)) for z in(1.4,2.8,4.2)];box(.08,.36,5.6,wt,(0,-2.06,2.8));box(6.3,4.3,.22,wt,(0,0,5.3))
        for sx in(-1,1):
            for z in(1.0,2.6,4.2):box(1.15,.10,.95,wt,(sx*2.1,-2.02,z));box(1.0,.12,.80,gl,(sx*2.1,-2.04,z))
        box(1.5,1.0,.12,wt,(0,-2.6,2.1));[cyl(sx*.65,-3.0,0,.06,2.1,wt,10) for sx in(-1,1)]
    place(q.objs,4.4,16.5,-.22)
    path_([(4.2,14),(3.0,11.5),(2.0,10.0),(-1,9.2),(-8,8.8),(-20,9)],1.1,mat('dirt','#e2cda0','#cdb482',1.2))
    # gum trees
    GM=TP;trees([(-4.4,14),(-8.5,18),(9.4,17),(-1.0,22),(-14,24)],b,0,GM,(6,8));bushes([(1.0,14.0),(-2.6,12.6),(7.6,13.0),(-6.4,11.6)],1.0);far_()
def planet():
    b=lambda x,y:.05*noise.noise(Vector((x*.3,y*.3,2)))-.0095*max(0,math.hypot(x,y-8)-7)**2
    meadow(lambda x,y:((x+2.5)/1.5)**2+((y-9.2)/.95)**2<1.1 or (abs(x)<1.4 and 6.0<y<7.4 and R.random()<.6),b,9000,900,size=.70,tall=.06,sx=5.6,flc=('#ff9fd0','#ffe05f','#9fd0ff','#ffffff','#ffb05f'),y1=22)
    # a pond of tea
    A=np.linspace(0,6.283,34,endpoint=False);put(mesh('teap',[(-2.5+1.35*math.cos(a),9.2+.85*math.sin(a),.05) for a in A],[tuple(range(34))],[mat('teaw','#c8783a','#e0985a',1.2)]));st=[rock(i,'#e8dcf0','#c4b4d4') for i in range(3)];[put(st[j%3],(-2.5+1.45*math.cos(a),9.2+.93*math.sin(a),0),a,.16) for j,a in enumerate(np.linspace(0,6.283,18,endpoint=False))]
    # houses: tea cups upside down and tea pots
    cs=('#ff8fb0','#8fd8f0','#ffd86a','#a8e08a')
    def cup(x,y,s,c,rz=0):
        m=mat('cu'+c,c);w=mat('trim','#fffaf0');dk=mat('dk','#6b3f5a')
        with grab() as g:
            n=22;V=[];pr_=((0,1.15),(.25,1.12),(.9,.98),(1.5,.72),(1.72,.45),(1.74,0.001))
            for z,r in pr_:V+=[(r*math.cos(a),r*math.sin(a),z) for a in np.linspace(0,6.283,n,endpoint=False)]
            put(mesh('cup',V,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(pr_)-1) for i in range(n)],[m],None,None,None,True));cyl(0,0,.0,1.19,.10,w,22);cyl(0,0,1.70,.50,.14,w,20);box(.55,.16,.85,dk,(0,-1.06,.42));box(.68,.10,.98,w,(0,-1.04,.48));[cyl(sx*.62,-.92,.82,.15,.02,w,14) for sx in(-1,1)]
            for i in range(9):a=-1.2+2.4*i/8;ball(1.02+.50*math.cos(a),0,.85+.42*math.sin(a),.10,m)
        place(g.objs,x,y,rz,s)
    cup(3.1,12.5,1.0,cs[0],-.3);cup(-4.8,13.5,1.15,cs[1],.3);cup(.3,17.5,1.1,cs[2]);cup(7.0,15.5,1.0,cs[3],-.4);cup(-9,17,1.1,cs[0],.4)
    # sugar cube path, lollipop trees
    sg=mat('sg','#fffdf8');[box(.42,.42,.16,sg,(.9+.55*math.sin(j*.7),8.0+.62*j,.05),j*.5) for j in range(9)]
    for i,(x,y,h,c) in enumerate(((-1.6,12.6,2.6,'#ff9fc4'),(1.7,14.5,3.0,'#b0e88f'),(5.4,10.8,2.2,'#ffe07a'),(-6.6,10.4,2.4,'#b0e88f'),(-3.0,17,3.2,'#ffd0e4'))):cyl(x,y,b(x,y)-.2,.10,h,mat('lt','#fffaf0'),10,.07);put(tree(20+i,1.7,.02,.1,8,120,.62,.24,(c,)*3 if False else TP,.7),(x,y,b(x,y)+h-1.1))
    far_(4.3,(1,.90,.86),(.80,.70,1))
SETS={'tea':tea,'city':city,'planet':planet}
