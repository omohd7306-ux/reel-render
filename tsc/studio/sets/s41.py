import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H0,'..','eng'))
from wl import *
from wsets import *
def far_(e=4.6,c=(1,.93,.78)):sun(e,c,(.60,.76,1),1.25)
def B0(x,y):return .035*noise.noise(Vector((x*.3,y*.3,2)))+(1.5*noise.noise(Vector((x*.045,y*.045,4)))+.06*(y-26))*min(1,max(0,(y-26)/10))
def fachwerk(x,y,rz=0,s=1,wall='#fff3da',beam='#7a4a2c',roof=('#c8583a','#a8432a'),z=0,L=4.6,seed=0):
    """half-timbered cottage with flower boxes"""
    with grab() as g:
        w=mat('fw'+wall,wall,None);bm=mat('fb'+beam,beam,'#5e3820',4,(1,1,3));rf=mat('fr'+roof[0],roof[0],roof[1],5,(5,1,1));wt=mat('ft','#ffffff');gl=mat('gl','#7fb8cc','#6aa4ba',.8);W=3.4;H=2.5;P=H+2.1
        box(L,W,H,w,(0,0,H/2));put(mesh('gb',[(-L/2,-W/2,H),(-L/2,W/2,H),(-L/2,0,P),(L/2,-W/2,H),(L/2,W/2,H),(L/2,0,P)],[(0,1,2),(3,5,4)],[w]))
        a,b=L/2+.35,W/2+.42;zz=H-.42*(P-H)/(W/2)
        for sd in(-1,1):put(mesh('rf',[(-a,sd*b,zz+.12),(a,sd*b,zz+.12),(a,0,P+.14),(-a,0,P+.14),(-a,sd*b,zz),(a,sd*b,zz)],[(0,1,2,3),(0,4,5,1)],[rf]))
        for q in np.linspace(-L/2+.07,L/2-.07,6):box(.14,.08,H,bm,(q,-W/2-.02,H/2))
        for q in(.08,1.25,H-.07):box(L,.08,.13,bm,(0,-W/2-.02,q))
        n=5;dx=(L-.14)/n
        for i in(0,4):sd=1 if i%2==0 else -1;box(.11,.07,1.45,bm,(-L/2+.07+dx*(i+.5),-W/2-.015,.66),0,0,sd*.62)
        for i in(1,3):x_=-L/2+.07+dx*(i+.5);box(dx-.16,.08,.86,wt,(x_,-W/2-.02,1.86));box(dx-.28,.10,.74,gl,(x_,-W/2-.03,1.86));box(.05,.14,.76,wt,(x_,-W/2-.03,1.86));box(dx,.24,.17,bm,(x_,-W/2-.14,1.36));fl=[flower(70+j,c,.26) for j,c in enumerate(('#ff4f6a','#ffd23f','#ffffff'))];[put(R.choice(fl),(x_+R.uniform(-.34,.34),-W/2-.15,1.42),R.uniform(0,6),R.uniform(.7,1.)) for _ in range(12)]
        box(.82,.12,1.85,mat('fd%d'%seed,('#3f8f7a','#c8483a','#3f6fa8')[seed%3]),(0,-W/2-.05,.92));box(.55,.55,1.3,mat('chim','#a8553a','#8a4230',4),(L*.28,.3,P-.15))
    place(g.objs,x,y,rz,s,z)
def spire(x,y,z,s=1):
    with grab() as g:
        st=mat('cst','#e8dcc0','#cfc09c',2);sl=mat('sl','#5f7a9a','#4c6482',4);box(2.6,2.6,7.5,st,(0,0,3.75));put(mesh('sp',[(-1.6,-1.6,7.5),(1.6,-1.6,7.5),(1.6,1.6,7.5),(-1.6,1.6,7.5),(0,0,12.5)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[sl]));box(1.0,.1,1.5,mat('dk','#4a3a30'),(0,-1.32,5.9));box(5,7,4,st,(0,4.6,2));put(mesh('nv',[(-2.9,1,4),(2.9,1,4),(2.9,8.3,4),(-2.9,8.3,4),(0,1,6.6),(0,8.3,6.6)],[(0,4,5,3),(1,2,5,4),(0,1,4)],[sl]))
    place(g.objs,x,y,0,s,z)
def gaon():
    pth=lambda x,y:abs(x-.5*math.sin(y*.18))<.95+.02*y and 9.2<y<24
    meadow(lambda x,y:pth(x,y) or (abs(x)<1.7 and 5.7<y<7.5 and R.random()<.45),B0,13500,540,size=.80,tall=.12,sx=5.4,y1=26)
    path_([(.5*math.sin(y*.18),y) for y in np.linspace(9.2,25,20)],2.2,mat('dirt','#e6cf9e','#d0b27c',1.2),.04);pebbles(lambda:(lambda y:(.5*math.sin(y*.18)+R.uniform(-.95,.95),y,.05))(R.uniform(9.4,20)),260,(.02,.06),('#d8c7a8','#b8a486'))
    RF=(('#c8583a','#a8432a'),('#8a6a4a','#6e5238'),('#d88a3a','#b86e28'))
    for i,(x,y,rz,s,w) in enumerate(((-4.9,13.6,.38,1.,'#fff3da'),(5.2,14.6,-.40,1.05,'#ffe2b8'),(-7.6,19.5,.3,1.1,'#f6e2c8'),(7.4,21,-.28,1.1,'#fff3da'),(-3.4,24.5,.1,1.05,'#ffe9cc'),(3.6,26.5,-.1,1.05,'#fff3da'),(-12.5,16.5,.5,1.1,'#ffe2b8'),(12.6,17.5,-.5,1.1,'#f6e2c8'))):fachwerk(x,y,rz,s,w,roof=RF[i%3],z=B0(x,y)-.05,seed=i)
    spire(1.2,38,B0(1.2,38)-.3,1.05)
    # well and hay
    with grab() as g:
        st=mat('wst','#b9b2a2','#98917f',3);[box(.36,.24,.22,st,(.62*math.cos(a+.2*j),.62*math.sin(a+.2*j),.12+.22*j),a+.2*j+1.57) for j in range(3) for a in np.linspace(0,6.283,12,endpoint=False)];wd=mat('wwd','#a8743a','#865a2a',4,(1,1,4));[box(.12,.12,1.9,wd,(sd*.72,0,.95)) for sd in(-1,1)];put(mesh('wr',[(-1.0,-.6,1.8),(1.0,-.6,1.8),(1.0,.6,1.8),(-1.0,.6,1.8),(-1.0,0,2.35),(1.0,0,2.35)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],[mat('frw','#c8583a','#a8432a',5)]));box(1.4,.08,.08,wd,(0,0,1.45))
    place(g.objs,3.0,10.6,.3,.95,0)
    fence(-9,10.6,-2.3,10.9,.8,mat('rf','#c9a06a','#a87f4c',3,(1,1,5)),'rail');bushes([(-2.6,11.8),(-6.4,11.4),(5.0,11.4),(6.6,11.0)],.8,s=(.7,1.))
    trees([(-9.6,14),(9.8,13.5),(-6,29),(8,29),(-14,24),(15,25),(-1.5,34)],B0,46,TP,(6.5,8.5));horizon();far_()
def pbush(seed):
    """leafy plant without a trunk, ~.55 high"""
    r=random.Random(seed);V=[];F=[];C=[];N=[]
    for i in range(9):
        a=i*.7+r.uniform(-.2,.2);tl=0 if i==0 else r.uniform(.25,.62);L=r.uniform(.42,.58);d=np.array([math.cos(a)*tl,math.sin(a)*tl,1-.35*tl])
        for j in range(26):
            q=r.uniform(.25,1.05);p=d*L*q+np.array([r.gauss(0,.05),r.gauss(0,.05),r.gauss(0,.03)]);leaf(V,F,C,N,r,p,(d[0]*.7,d[1]*.7,.8),.15*r.uniform(.8,1.25),['#3f9a34','#55b040','#6cc452','#358a2e'],None,.62)
    return mesh('pb%d'%seed,V,F,[mat('leaf','#ffffff',vcol=True,rand=.22,trans=.3)],None,C,N,True)
def chateau(x,y,z,s=1):
    with grab() as g:
        w=mat('cw','#fbeed0','#eedbb2',2);t=mat('ct','#ffffff');rf=mat('cr','#5a7fa8','#46688e',4,(5,1,1));gl=mat('gl','#7fb8cc','#6aa4ba',.8);gd=mat('gd','#ffcf3a','#e0a82a',3)
        def block(cx,L,W,H,rh,n,fl=2,yo=0):
            box(L,W,H,w,(cx,yo,H/2));f=yo-W/2;a,b_=L/2+.15,W/2+.15;q=.72;put(mesh('mr',[(cx-a,yo-b_,H),(cx+a,yo-b_,H),(cx+a,yo+b_,H),(cx-a,yo+b_,H),(cx-a*q-.3*(1-q),yo-b_*q*.7,H+rh),(cx+a*q,yo-b_*q*.7,H+rh),(cx+a*q,yo+b_*q*.7,H+rh),(cx-a*q-.3*(1-q),yo+b_*q*.7,H+rh)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],[rf]));box(L+.4,W+.4,.18,t,(cx,yo,H));box(L*.74,.12,.12,gd,(cx,yo-b_*q*.7,H+rh+.05));box(L+.06,W+.1,.12,t,(cx,yo,H/2+.05))
            for i in range(n):
                xx=cx-L/2+L*(i+.5)/n
                for j in range(fl):zc=H*(.26+.50*j);hh=H*.32;box(.66,.10,hh+.18,t,(xx,f-.02,zc));box(.48,.12,hh,gl,(xx,f-.03,zc));box(.05,.14,hh,t,(xx,f-.04,zc));box(.48,.14,.05,t,(xx,f-.04,zc))
                if i%2==0:box(.52,.5,.62,t,(xx,yo-b_*.92,H+.42));box(.34,.52,.42,gl,(xx,yo-b_*.94,H+.40))
        block(-5.6,6.0,3.4,4.2,1.7,6);block(5.6,6.0,3.4,4.2,1.7,6);block(0,5.2,4.4,5.2,2.3,5,2,-.4)
        for sd in(-1,1):block(sd*9.4,2.6,4.6,4.8,2.6,2,2,-.5);[cyl(sd*q,-2.95,0,.17,3.3,t,12) for q in(.75,1.75)]
        box(4.4,.9,.25,t,(0,-2.9,3.4));put(mesh('pd',[(-2.3,-3.35,3.5),(2.3,-3.35,3.5),(0,-3.35,4.6)],[(0,1,2)],[t]));ball(0,-3.4,3.9,.30,gd);box(1.3,.12,2.4,mat('cd','#3f6fa8'),(0,-2.66,1.2));[box(5.4-.5*j,.45,.14,t,(0,-3.9+.34*j,.07+.14*j)) for j in range(3)]
    place(g.objs,x,y,0,s,z)
def mahal():
    b=lambda x,y:.03*noise.noise(Vector((x*.3,y*.3,2)));pt=lambda x,y:abs(x)<.95 and y>8.6 or (15.4<y<20)
    meadow(lambda x,y:pt(x,y) or (abs(x)<1.7 and 5.7<y<7.5 and R.random()<.45),b,12500,360,size=.62,tall=.04,sx=5.4,y1=16)
    gv=mat('grv','#f2e2bc','#dcc898',2);path_([(0,8.4),(0,12),(0,20)],1.9,gv,.035);put(mesh('gr2',[(-16,15.4,.03),(16,15.4,.03),(16,20,.03),(-16,20,.03)],[(0,1,2,3)],[gv]))
    hd=['#2f8a34','#3fa040','#277a2c'];bx=[bush(80+i,.46,.22,hd,.20,.11,7,80) for i in range(2)]
    for sd in(-1,1):
        for y in np.arange(9.0,15.2,.34):put(R.choice(bx),(sd*1.35,y,0),R.uniform(0,6),.55)
        for x in np.arange(1.35,6.6,.34):[put(R.choice(bx),(sd*x,y,0),R.uniform(0,6),.55) for y in(9.0,15.2)]
        for j,(cx,cy) in enumerate(((3.4,11.2),(4.9,13.4),(2.9,13.6))):
            fl=[flower(90+i,q,.34) for i,q in enumerate((('#ff4f6a','#ff8fa8'),('#ffd23f','#ffffff'),('#b06ad0','#e8b0ff'))[j])];[put(R.choice(fl),(sd*cx+.62*math.cos(a)*r_,cy+.62*math.sin(a)*r_,b(sd*cx,cy)+.05),a,1.) for r_ in(.25,.6,1.) for a in np.linspace(0,6.28,int(5+9*r_))]
        # cone topiaries
        for y in(9.0,12.1,15.2):
            V=[];F=[];C=[];N=[];r=random.Random(int(y*10+sd))
            for _ in range(1500):
                q=r.random()**1.4;a=r.uniform(0,6.283);rr=.46*(1-q)+.04;p=np.array([rr*math.cos(a),rr*math.sin(a),.3+1.7*q]);leaf(V,F,C,N,r,p,(math.cos(a)*.85,math.sin(a)*.85,.5),.11,hd,None,.5)
            put(mesh('cone',V,F,[mat('leaf','#ffffff',vcol=True,rand=.22,trans=.3)],None,C,N,True),(sd*1.95,y,0),0,.8);cyl(sd*1.95,y,0,.26,.34,mat('pt','#ffffff','#ece6d8',3),14,.36)
    chateau(0,25,0,.92);trees([(-13.5,23),(13.5,23),(-16,28),(16,28),(-12,33),(12,33),(-4,35),(4,35)],b,46,TP,(7.5,9.5));horizon();far_()
    # fountain
    st=mat('fst','#ffffff','#e8e2d4',3);cyl(0,17.4,0,1.5,.42,st,28,1.56);cyl(0,17.4,.36,1.34,.09,mat('fw','#4fb8dc','#8fdcf0',2),28);cyl(0,17.4,.4,.16,.9,st,12);cyl(0,17.4,1.25,.45,.16,st,20,.70);cyl(0,17.4,1.38,.10,.5,st,10,.05)
def medan():
    meadow(lambda x,y:abs(x)<1.7 and 5.7<y<7.5 and R.random()<.45,B0,13800,760,size=.82,tall=.14,sx=5.6,y1=28)
    A=mat('t1','#ffffff');Bm=mat('t2','#3f6fc8');Cm=mat('t3','#d8483a')
    def tent(x,y,s,m):
        with grab() as g:
            n=12
            for i in range(n):a,a2=6.283*i/n,6.283*(i+1)/n;put(mesh('tn',[(1.5*math.cos(a),1.5*math.sin(a),0),(1.5*math.cos(a2),1.5*math.sin(a2),0),(1.25*math.cos(a2),1.25*math.sin(a2),1.5),(1.25*math.cos(a),1.25*math.sin(a),1.5),(0,0,3.0)],[(0,1,2,3),(3,2,4)],[(A,m)[i%2]]))
            cyl(0,0,2.9,.04,.8,mat('pl','#a8743a'),6);put(mesh('fg',[(0,0,3.65),(0,0,3.35),(.6,0,3.5)],[(0,1,2)],[m]));put(mesh('dr',[(-.35,-1.50,0),(.35,-1.50,0),(0,-1.36,1.3)],[(0,1,2)],[mat('dk','#4a3a30')]))
        place(g.objs,x,y,0,s,B0(x,y))
    tent(-3.6,13.5,1.1,Bm);tent(3.9,14.5,1.1,Bm);tent(-7.8,18,1.2,Cm);tent(8.0,19,1.2,Bm);tent(.6,21,1.2,Cm);trees([(-9.6,14),(9.8,13.5),(-5,27),(5,28),(-14,22),(14,23)],B0,60,TP,(6.5,8.5));bushes([(-5.6,11.6),(5.8,11.4),(1.4,16)],.9);horizon();far_()
def jail():
    st=bw('jst','#b8b2a6','#a29c90','#8a8478','xz',.62,.30,.022);s2=bw('jst2','#aaa498','#98928a','#827c72','yz',.62,.30,.022);fl=mat('jf','#c4b494','#ac9a78',2);put(mesh('fl',[(-6,-6,0),(6,-6,0),(6,12,0),(-6,12,0)],[(0,1,2,3)],[fl]))
    y=9.4;X0,X1,Z0,Z1=.55,1.85,1.75,3.0;box(X0+3.2,.4,5,st,((X0-3.2)/2,y,2.5));box(3.2-X1,.4,5,st,((3.2+X1)/2,y,2.5));box(X1-X0,.4,Z0,st,((X0+X1)/2,y,Z0/2));box(X1-X0,.4,5-Z1,st,((X0+X1)/2,y,(5+Z1)/2))
    ir=mat('ir','#4a525e');[cyl(X0+(X1-X0)*(j+.5)/5,y-.05,Z0,.045,Z1-Z0,ir,8) for j in range(5)];box(X1-X0+.3,.55,.14,mat('sill','#d0cabc'),((X0+X1)/2,y-.08,Z0-.05))
    for sd in(-1,1):box(.4,16,5,s2,(sd*3.2,2,2.5))
    # window view and green climbers, straw bed, bucket
    meadow(lambda x,y:y<11,lambda x,y:-.35 if y<11 else -.35+min(1,(y-11)/3)*1.4,700,90,sx=4,y0=11,y1=24);trees([(3,20),(-1,24),(6,26)],lambda x,y:0,16);horizon()
    vn=[pbush(60+i) for i in range(2)];[put(vn[i%2],(x,y-.26,z-.18),i,.62) for i,(x,z) in enumerate(((.45,1.45),(.75,1.40),(1.15,1.36),(1.55,1.42),(1.95,1.5),(2.05,1.9),(2.0,2.3),(.38,1.85)))]
    sw=[grass(30+i,60,.36,(.05,.12),('#f0d06a','#e0b84a','#ffe28a'),.014) for i in range(3)]
    for _ in range(900):x,yy=R.uniform(-3,3),R.uniform(3,9.1);put(R.choice(sw),(x,yy,0),R.uniform(0,6),R.uniform(.6,1.1),R.uniform(-.5,.5)) if noise.noise(Vector((x*.8,yy*.8,2)))>-.05 else None
    box(2.0,1.0,.42,mat('bed','#e8c86a','#cfa948',5),(-1.95,8.5,.2));box(.7,.8,.16,mat('pil','#ffffff'),(-2.5,8.5,.48))
    sun(3.6,(1,.92,.74),(.62,.72,.95),1.0);lamp(-.6,4.0,2.9,95,(1,.84,.58),.5);lamp(1.2,8.7,2.4,30,(.85,.93,1),.3)
SETS={'gaon':gaon,'medan':medan,'jail':jail,'mahal':mahal}
