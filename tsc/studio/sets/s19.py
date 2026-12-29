import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
def far_(e=4.5,c=(1,.94,.82)):sun(e,c,(.60,.74,1),1.2)
def amb(c,e):ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=e
def kit():
    """old english kitchen: hearth on the right, bare wall for the wheel on the left"""
    pl=mat('pl','#e8d3a8','#d3b987',1.6);st=[mat('hs%d'%i,a,b,5) for i,(a,b) in enumerate((('#a89a86','#8a7d6b'),('#b9ab95','#978a76'),('#978a78','#7a6e5e')))];bm=mat('bm','#6b4326','#4f2f1a',4,(5,1,1));bmv=mat('bmv','#6b4326','#4f2f1a',4,(1,1,5));fl=[mat('fs%d'%i,a,b,4) for i,(a,b) in enumerate((('#b5a48a','#9a8a72'),('#a8977e','#8d7d66'),('#c2b196','#a5957c')))]
    box(9,.2,4.4,pl,(0,7.4,2.2));[box(.2,10,4.4,pl,(sx*3.8,3,2.2)) for sx in(-1,1)];box(9,12,.1,pl,(0,2,4.4))
    for y in (6.6,4.6,2.6,.6):box(9,.28,.30,bm,(0,y,4.2))
    for x in(-3.0,-1.62):box(.20,.16,4.4,bmv,(x,7.28,2.2))
    box(3.0,.16,.20,bm,(-1.6,7.28,3.35))
    y=-3.0
    while y<7.4:
        x=-4.2+R.uniform(0,.4)
        while x<4.2:w=R.uniform(.6,.95);box(w-.05,.80,.10,R.choice(fl),(x+w/2,y+.42,-.05),R.uniform(-.01,.01));x+=w
        y+=.86
    box(9,12,.06,mat('und','#7d6f5a'),(0,2,-.10))
    ms=mat('mort','#8f8270','#7d705f',4);n=22;V=[];x0,x1=-1.12,2.12
    for i in range(n+1):a=math.pi*i/n;xx=.5-1.02*math.cos(a);V+=[(xx,6.62,1.72+.30*math.sin(a)),((x0 if i==0 else x1 if i==n else xx),6.62,2.45)]
    V+=[];put(mesh('spd',V+[(x0,6.62,1.7),(x1,6.62,1.7)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]+[(0,1,2*n+2),(2*n,2*n+3,2*n+1)],[ms]))
    # hearth: arch opening x -.55..1.55, z 0..1.75
    def blk(x,z,w,h,yy=6.9):box(w-.03,.62,h-.03,R.choice(st),(x,yy,z))
    for z in np.arange(.15,2.0,.29):
        for sx in(-.86,1.86):blk(sx+R.uniform(-.02,.02),z,.56,.29)
    for j in range(11):a=math.pi*(j+.5)/11;box(.36,.64,.36,st[j%3],(.5-1.16*math.cos(a),6.86,1.74+.44*math.sin(a)),0,0,-(math.pi/2-a)*.80)
    for z in np.arange(2.42,4.4,.30):
        x=-.95+.10*(z-2.4);x1=1.95-.10*(z-2.4)
        while x<x1:w=min(R.uniform(.35,.6),x1-x);blk(x+w/2,z,w,.30,6.95);x+=w
    box(3.5,.86,.14,bm,(.5,6.62,2.36));dk=mat('soot','#2a201a','#1c1512',2);box(2.2,.1,2.2,dk,(.5,7.28,1.1));box(2.2,.62,.12,st[0],(.5,6.9,.02))
    # iron dogs that carry the spit
    ir=mat('ir','#3a3f45','#2b2f34',5);[box(.07,.07,1.05,ir,(x,6.32,.52)) for x in(-.40,1.40)];[box(.07,.42,.07,ir,(x,6.36,.05)) for x in(-.40,1.40)]
    for j,(x,cc) in enumerate(((-.7,'#c8743a'),(-.32,'#d98a4a'),(.06,'#b5632f'))):cyl(x+2.6,7.22,2.75-.08*j,.20-.025*j,.04,mat('cp%d'%j,cc,None),20);box(.05,.05,.4,mat('cp%d'%j,cc),(x+2.6,7.2,3.05-.08*j))
    [cyl(x,6.55,2.43,.10,.24,mat('pt%d'%i,c),14,.075) for i,(x,c) in enumerate(((-.6,'#3f7fa5'),(-.25,'#d9a23a'),(1.2,'#4f8f5a'),(1.55,'#c8543a')))]
    # window with garden light on the left wall side + table
    w=mat('win','#e8dcc0');box(1.15,.12,1.25,bm,(-2.32,7.26,2.0));box(1.0,.14,1.1,emit('sky','#cfeaff',1.6),(-2.32,7.25,2.0));box(1.0,.15,.38,emit('gr','#7fc860',1.1),(-2.32,7.24,1.63));[box(.05,.18,1.1,bm,(-2.32+q,7.22,2.0)) for q in(-.17,.17)];box(1.0,.18,.05,bm,(-2.32,7.22,2.05))
    tb=mat('tb','#a9743a','#8a5a2c',3,(1,5,1));box(1.0,2.0,.09,tb,(2.75,4.6,.86));[box(.1,.1,.84,tb,(2.75+a*.4,4.6+b_*.85,.42)) for a in(-1,1) for b_ in(-1,1)];[ball(2.6+.2*i,4.3+.25*(i%2),1.0,.13,mat('vg%d'%i,c)) for i,c in enumerate(('#e0403a','#f0a03a','#6fae3f'))];cyl(2.8,5.1,.9,.17,.32,mat('jug','#4f7fa5'),16,.12)
    cyl(-2.9,5.2,0,.36,.72,mat('brl','#9a6a42','#7a4f2e',3,(1,1,5)),18,.30)
    lamp(.5,6.35,.55,46,(1,.55,.20),.35);lamp(.5,5.6,.9,60,(1,.62,.28),.4);lamp(-1.2,1.2,3.6,190,(1,.90,.74),.6);lamp(-2.3,5.6,2.2,40,(.8,.92,1),.4);amb((.80,.74,.72),.62)
def church():
    wl=mat('wl','#e2d6bc','#cbbd9e',1.4);st=mat('stn','#c4b698','#a89a7e',3);wd=mat('pw','#8a5230','#6b3d20',3,(6,1,1));wv=mat('pwv','#8a5230','#6b3d20',3,(1,1,5));fl=[mat('f%d'%i,a) for i,a in enumerate(('#b9ab93','#a39580'))]
    for i in range(-6,7):
        for j in range(-5,16):box(.78,.78,.08,fl[(i+j)%2],(i*.8,j*.8,-.04))
    box(12,16,.05,mat('und','#8f8270'),(0,4,-.10));box(10,.2,7,wl,(0,11,3.5));[box(.2,16,7,wl,(sx*4.6,4,3.5)) for sx in(-1,1)]
    # stained glass
    cs=['#e0403a','#3f7fd8','#ffd23f','#4fae40','#b05fd0','#f08a3a']
    def glass(x,y,z,w,h,rz=0,side=0):
        n=5;m=8
        for i in range(n):
            for j in range(m):
                xx=(i-(n-1)/2)*w/n;zz=(j-(m-1)/2)*h/m;top=zz-h*.22
                if top>0 and (xx/(w/2))**2+(top/(h*.28))**2>1.05:continue
                e=emit('sg%d'%((i*3+j*2)%6),cs[(i*3+j*2)%6],1.15);loc=(x+xx,y,z+zz) if not side else (x,y+xx,z+zz);box(w/n-.03 if not side else .06,.06 if not side else w/n-.03,h/m-.03,e,loc)
    box(1.75,.10,3.3,st,(0,10.86,3.75));glass(0,10.78,3.75,1.45,2.9)
    for sx in(-1,1):
        for y in(3.5,6.5,9.2):glass(sx*4.46,y,3.0,1.2,2.4,0,1)
        for y in(2.0,5.0,8.0):cyl(sx*3.6,y,0,.26,6.5,st,14);cyl(sx*3.6,y,0,.36,.3,st,14)
    # pulpit
    box(1.5,1.0,.9,wv,(0,9.6,.45));box(1.62,1.1,.09,wd,(0,9.6,.92));box(1.32,.12,.75,wv,(0,9.15,1.25));[box(.10,.9,.75,wv,(sx*.66,9.6,1.25)) for sx in(-1,1)];box(1.5,.24,.08,wd,(0,9.10,1.66));box(.62,.40,.05,mat('bk','#fffaf0'),(0,9.12,1.74),0,-.35)
    for y in(3.9,6.35,7.8):
        for sx in(-1,1):
            X=sx*1.75;box(2.3,.42,.08,wd,(X,y,.46));box(2.3,.08,.95,wd,(X,y+.26,.55));[box(.08,.52,.92,wv,(X+q*1.15,y+.04,.46)) for q in(-1,1)]
    box(1.05,14,.03,mat('cpt','#a8263a','#8f1f30',2),(0,4,.02))
    lamp(0,2,5.6,420,(1,.90,.74),.8);lamp(0,8.4,4.6,160,(1,.88,.7),.5);amb((.80,.78,.92),.62)
def gard():
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))+(.8*noise.noise(Vector((x*.05,y*.05,4)))*min(1,max(0,(y-16)/10)))
    meadow(lambda x,y:abs(x)<1.9 and 5.9<y<7.4 and R.random()<.70,b,9000,620,size=.66,tall=.05,sx=5.2)
    tp=mat('thw','#f3ead6','#dccfb0',2);th=mat('tht','#c9a05a','#a5803f',7,(1,.3,1));bm=mat('bmv','#6b4326','#4f2f1a',4,(1,1,5))
    with grab() as g:
        box(6.2,4.0,2.5,tp,(0,0,1.25));V=[(-3.5,-2.5,2.3),(3.5,-2.5,2.3),(3.5,2.5,2.3),(-3.5,2.5,2.3),(-2.6,0,4.5),(2.6,0,4.5)];put(mesh('thr',V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],[th]));[box(.14,.06,2.5,bm,(q,-2.03,1.25)) for q in(-3.0,-1.0,1.0,3.0)];box(6.2,.06,.14,bm,(0,-2.03,1.5));box(.95,.10,1.85,mat('dr','#3f7f5a'),(0,-2.05,.92))
        for q in(-2.0,2.0):box(.95,.10,.75,mat('trim','#fffaf0'),(q,-2.04,1.5));box(.82,.12,.62,mat('gls','#7fa3b5'),(q,-2.05,1.5));box(.05,.14,.62,mat('trim','#fffaf0'),(q,-2.06,1.5))
        cyl(2.0,0,3.6,.32,1.5,mat('chm','#a8604a','#8a4a38',4),10)
    place(g.objs,-4.2,16.5,.28)
    fence(-14,11.6,14,12.0,.95,mat('fw2','#f3eee0','#dcd5c2',3,(5,1,1)),'picket')
    for i in range(16):x=R.uniform(-6,6);put(flower(i%7,('#ff5f9a','#c86fe0','#ff8a3a','#ffd23f')[i%4],R.uniform(.7,1.05)),(x,R.uniform(10.4,11.4),0),R.uniform(0,6),1.3)
    trees([(3.8,15),(8.4,17.5),(-11,19),(1.4,24),(13,22),(-1,28)],b,46,TP,(6.5,8.5));bushes([(-2.4,12.8),(1.4,13.0),(5.8,12.8),(-6.6,12.8)],1.0);horizon();far_()
def mus():
    wl=mat('pl','#cfdcd8','#bccbc6',2);wd=mat('flr','#a87a4a','#8f6238',4,(1,6,1));tr=mat('ltr','#f3ead6');box(8,10,.1,wd,(0,2,-.05));box(8,.12,4,wl,(0,7,2));[box(.12,10,4,wl,(sx*3.6,2,2)) for sx in(-1,1)];box(8,10.2,.1,tr,(0,2,4.0));box(8,.16,.35,tr,(0,6.92,.18));box(8,.18,.12,tr,(0,6.92,3.6))
    vl=mat('velv','#8f2f4a','#7a263e');gd=mat('gd','#d9a63a','#b5862a',4);box(1.75,.95,.95,mat('pd','#3f4a5a','#343d4b',3),(0,5,.475));box(1.85,1.05,.08,gd,(0,5,.96));box(1.6,.80,.05,vl,(0,5,1.02))
    for x,z in((-2.1,2.2),(2.1,2.2)):
        box(1.35,.08,1.05,gd,(x,6.92,z));box(1.18,.10,.88,mat('cv%d'%x,'#7fb8d8','#5f98b8',.7),(x,6.90,z));box(1.18,.12,.30,mat('cv2%d'%x,'#5fa84f','#4a8a3f',1.4),(x,6.89,z-.28));ball(x+.25*(1 if x<0 else -1),6.86,z+.16,.13,mat('sn','#ffd86a'),.3)
    for sx in(-1,1):cyl(sx*1.75,4.0,0,.16,.04,gd,14);cyl(sx*1.75,4.0,0,.035,.9,gd,8);ball(sx*1.75,4.0,.94,.07,gd)
    lamp(0,3.2,3.7,200,(1,.92,.78),.5);lamp(-2,1,3.4,110,(1,.95,.85),.5);lamp(0,5.4,3.6,70,(1,.9,.7),.3);amb((.80,.84,.92),.62)
SETS={'kit':kit,'church':church,'gard':gard,'mus':mus}
