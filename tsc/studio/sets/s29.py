import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
def far_(e=4.5,c=(1,.94,.82)):sun(e,c,(.60,.74,1),1.2)
def hall(L,Wd,h,x,y,tower=True,rz=0):
    """red brick college hall, front at -y"""
    with grab() as g:
        bk=bw('hbk','#c9694a','#b35638','#e6c9a8','xz',.62,.22,.02);sd=bw('hsd','#c9694a','#b35638','#e6c9a8','yz',.62,.22,.02);tr=mat('htr','#fbf3e0','#e8dcc0',2);rf=mat('hrf','#5f7a86','#4b636f',3);gl=mat('hgl','#4f7f9a','#79a9c0',.5);dr=mat('hdr','#6b3f2a','#54301f',4)
        box(L,Wd,h,bk,(0,0,h/2));box(.02,Wd,h,sd,(-L/2-.01,0,h/2));box(.02,Wd,h,sd,(L/2+.01,0,h/2));box(L+.3,Wd+.3,.35,tr,(0,0,.17));box(L+.4,Wd+.4,.32,tr,(0,0,h));rh=2.2;a,b=L/2+.35,Wd/2+.35
        put(mesh('hrfm',[(-a,-b,h+.15),(a,-b,h+.15),(a,b,h+.15),(-a,b,h+.15),(-a+1.6,0,h+rh),(a-1.6,0,h+rh)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],[rf]))
        for r_ in range(2):
            for q in np.arange(-L/2+1.2,L/2-1,1.75):
                if abs(q)<2.1:continue
                z=1.75+r_*2.7;box(1.05,.10,1.7,tr,(q,-Wd/2-.03,z));box(.82,.16,1.48,gl,(q,-Wd/2-.03,z));box(.06,.20,1.48,tr,(q,-Wd/2-.03,z));box(.82,.20,.06,tr,(q,-Wd/2-.03,z+.2))
        # portico
        for q in(-1.5,-.5,.5,1.5):cyl(q,-Wd/2-1.1,.35,.17,3.1,tr,14)
        box(4.0,1.7,.35,tr,(0,-Wd/2-.75,.17));box(3.9,1.5,.30,tr,(0,-Wd/2-.75,3.6));put(mesh('ped',[(-2.05,-Wd/2-1.55,3.75),(2.05,-Wd/2-1.55,3.75),(0,-Wd/2-1.55,4.75),(-2.05,-Wd/2,3.75),(2.05,-Wd/2,3.75),(0,-Wd/2,4.75)],[(0,1,2),(0,2,5,3),(1,4,5,2)],[tr]));box(1.3,.14,2.4,dr,(0,-Wd/2-.04,1.5))
        if tower:
            box(2.6,2.6,h+4.2,bk,(0,.2,(h+4.2)/2));box(.02,2.6,h+4.2,sd,(-1.31,.2,(h+4.2)/2));box(.02,2.6,h+4.2,sd,(1.31,.2,(h+4.2)/2));box(3.0,3.0,.3,tr,(0,.2,h+4.2));put(mesh('spr',[(-1.5,-1.3,h+4.3),(1.5,-1.3,h+4.3),(1.5,1.7,h+4.3),(-1.5,1.7,h+4.3),(0,.2,h+7.4)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[rf]))
            z=h+2.9;y_=-1.14;put(mesh('ck',[(.92*math.cos(a),y_,z+.92*math.sin(a)) for a in np.linspace(0,6.283,32,endpoint=False)],[tuple(range(32))],[mat('ckr','#d9a63a')]));put(mesh('ck2',[(.78*math.cos(a),y_-.03,z+.78*math.sin(a)) for a in np.linspace(0,6.283,32,endpoint=False)],[tuple(range(32))],[tr]));bl=mat('ckb','#2a2420');box(.07,.03,.50,bl,(0,y_-.06,z+.22));box(.38,.03,.07,bl,(.17,y_-.06,z));[box(.05,.03,.12,bl,(.64*math.sin(a),y_-.05,z+.64*math.cos(a)),0,0,a) for a in np.arange(0,6.28,.5236)]
    place(g.objs,x,y,rz)
def post(x,y):
    ir=mat('irn','#2f4a44');cyl(x,y,0,.05,2.7,ir,10);cyl(x,y,0,.12,.3,ir,10);ball(x,y,2.86,.19,mat('lmpg','#fff6d8','#ffe9b0'));cyl(x,y,3.02,.16,.10,ir,10,.05)
def lowwall(y,x0,x1,h=.60):
    bk=bw('lwb','#c98a6a','#b5745a','#ead2b4','xz',.40,.14,.014);box(x1-x0,.34,h,bk,((x0+x1)/2,y,h/2));box(x1-x0+.1,.46,.09,mat('cop','#f2e8d2','#ddd0b4',3),((x0+x1)/2,y,h+.04))
def ivybed(y,x0,x1,n=170):
    fl=[flower(80+i,q,.55) for i,q in enumerate(('#ff6f91','#ffd23f','#ffffff','#b98af0'))];[put(R.choice(fl),(R.uniform(x0,x1),y+R.uniform(-.3,.25),0),R.uniform(0,6),R.uniform(.7,1.2)) for _ in range(n)]
def camp():
    b=lambda x,y:.035*noise.noise(Vector((x*.3,y*.3,2)))+(1.0*noise.noise(Vector((x*.05,y*.05,4)))+.04*(y-34))*min(1,max(0,(y-34)/10))
    px=lambda y:4.2+.5*math.sin(y*.3)
    meadow(lambda x,y:(abs(x)<1.7 and 5.5<y<7.6 and R.random()<.5) or abs(x-px(y))<.78 or (abs(x+4.6)<.7 and y>10.5) or 9.1<y<9.75,b,12500,520,size=.72,tall=.08,sx=5.2)
    pm=mat('pth','#ecd9b4','#d6be92',2);path_([(px(y),y) for y in np.linspace(-8,24,40)],1.45,pm,.05);path_([(-4.6+.2*math.sin(y*.5),y) for y in np.linspace(10.3,24,20)],1.3,pm,.05)
    lowwall(9.42,-3.7,3.2);ivybed(9.85,-3.6,3.1);post(-3.3,8.4);post(5.6,11);post(-6.0,14)
    hall(19,7,6.0,.2,28,True);hall(11,6,5.0,-17,31,False,.35);hall(11,6,5.0,17.5,32,False,-.35)
    # bench
    wd=mat('bwd','#c98a4e','#a56c38',4,(6,1,1));ir=mat('irn','#2f4a44');[box(1.7,.12,.05,wd,(-5.6,8.2+.15*j,.46)) for j in range(3)];[box(1.7,.05,.12,wd,(-5.6,8.62,.66+.17*j)) for j in range(3)];[box(.07,.5,.46,ir,(-5.6+q,8.35,.23)) for q in(-.7,.7)]
    trees([(-7.2,13.5),(7.8,14.5),(-10,20),(11,21),(-3.4,18.6),(6.4,19.5),(-14,16),(15,16)],b,46,TP,(6,7.6));bushes([(-2.6,11.6),(2.4,12.0),(6.6,12.6),(-8.2,10.8),(8.8,11.2)],1.0);horizon();far_()
def tree_():
    ZG=-6.5;f=lambda x,y:ZG+.5*noise.noise(Vector((x*.08,y*.08,4)))+max(0,(y-40)*.05)
    ground(200,200,-80,-22,110,110,f,mat('soil','#58a63c','#468c2e',.4));g2=[grass(20+i,34,.6,(.3,.7),('#4aa632','#378c26','#6cc040','#a6d85a'),.03) for i in range(6)]
    for _ in range(4200):x,y=R.gauss(0,12),R.uniform(4,44);put(R.choice(g2),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.8,1.5))
    fl=[flower(90+i,q,.8) for i,q in enumerate(('#ffffff','#ffd23f','#ff9fc4'))];[(lambda x,y:put(R.choice(fl),(x,y,f(x,y)),R.uniform(0,6),R.uniform(1,1.8)))(R.gauss(0,12),R.uniform(8,40)) for _ in range(420)]
    bk=mat('brk','#8a5f3e','#6b4628',3,(1,1,4));lf=lambda V,F,C,N,p,n_,sp,s,down=.2:[leaf(V,F,C,N,R,np.array(p)+np.array([R.gauss(0,sp),R.gauss(0,sp*.8),R.gauss(0,sp*.7)]),None,s,TP,np.array(p)) for _ in range(n_)]
    def br(P,r0,r1,n=14):V=[];F=[];tube(V,F,P,list(np.linspace(r0,r1,len(P))),n);put(mesh('br',V,F,[bk],smooth=True))
    br([(-6,7.6,-.9),(-3.4,6.9,-.42),(-1.6,6.5,-.25),(.2,6.35,-.20),(1.8,6.45,-.22),(3.4,6.9,.05),(5.4,7.6,.7)],.34,.12);br([(-3.4,6.9,-.42),(-2.7,7.4,.5),(-2.5,7.9,1.6),(-1.9,8.4,2.9)],.17,.05);br([(1.8,6.45,-.22),(2.3,7.0,.6),(2.4,7.6,1.5),(3.0,8.2,2.6)],.13,.04);br([(-1.8,6.5,-.28),(-1.5,5.8,-.75),(-1.1,5.2,-1.2)],.09,.03)
    # nest
    tw=[mat('tw%d'%i,c) for i,c in enumerate(('#a5784a','#8a5f3a','#c2935c'))]
    for _ in range(420):
        a=R.uniform(0,6.283);q=R.uniform(0,1);r=.42+.24*q;z=-.08+.26*q+R.uniform(-.03,.03);L=R.uniform(.18,.34);o=cyl(.62+r*1.12*math.cos(a),6.25+r*.8*math.sin(a),z,.009,L,R.choice(tw),5);o.rotation_euler=(math.pi/2+R.gauss(0,.35),0,a+R.gauss(0,.45));o.location=(.62+r*1.12*math.cos(a),6.25+r*.8*math.sin(a),z)
    tl=tree(5,1.6,.02,.1,10,95,.8,.26,TP,.9)
    for x,y,z,s in((-3.0,8.2,2.2,1.1),(-1.7,8.9,3.0,1.2),(2.9,8.4,2.0,1.1),(3.9,7.5,.7,.9),(-4.0,7.4,.3,1.1),(1.4,9.6,3.3,1.2),(-3.4,6.4,-1.9,.8),(3.3,6.2,-1.7,.8),(-2.4,5.2,2.55,.55),(2.3,5.1,2.7,.55),(0,10,3.9,1.2)):put(tl,(x,y,z),R.uniform(0,6),s)
    ts=[tree(i,8,.32,.33,14,115,1.45,.42,TP) for i in range(4)];[put(R.choice(ts),(x,y,f(x,y)-.1),R.uniform(0,6),R.uniform(.8,1.1)) for x,y in((-9,24),(9,22),(-14,34),(13,36),(3,46),(-5,50),(22,44),(-24,48))]
    with grab() as gh:hall(17,7,6,-1,40,True)
    for o in gh.objs:m_=o.matrix_world.copy();m_.translation.z+=ZG+.1;o.matrix_world=m_
    horizon();far_()
def sak():
    b=lambda x,y:.035*noise.noise(Vector((x*.3,y*.3,2)))+(1.0*noise.noise(Vector((x*.05,y*.05,4)))+.04*(y-30))*min(1,max(0,(y-30)/10))
    meadow(lambda x,y:(abs(x)<.9 and R.random()<.93) or (abs(x)<1.7 and 5.5<y<7.6 and R.random()<.5),b,12000,260,size=.72,tall=.08,sx=5.0)
    path_([(.0,y) for y in np.linspace(-8,26,40)],1.7,mat('pth','#f0dcc0','#dcc49e',2),.045)
    PK=['#ffb3cf','#ff9cc0','#ffd0e2','#f78fb5','#ffe3ee'];ts=[tree(200+i,R.uniform(5.2,6.4),.30,.34,15,125,1.35,.34,PK,2.6) for i in range(4)]
    for i,y in enumerate((8.6,12.6,17,22)):
        for sd in(-1,1):put(ts[(i+(sd>0))%4],(sd*(3.3+.25*i),y+.6*(sd>0),b(3,y)),R.uniform(0,6),R.uniform(.95,1.12))
    pm=mat('ptl','#ffb8d2','#ff9cc0',5);me=mesh('ptl',[(-.05,0,0),(0,-.035,.008),(.055,0,0),(0,.035,.012)],[(0,1,2,3)],[pm])
    for _ in range(2600):x,y=R.gauss(0,3.0),R.uniform(0,22);put(me,(x,y,b(x,y)+(.055 if abs(x)<.85 else R.uniform(.05,.14))),R.uniform(0,6),R.uniform(.7,1.3),R.uniform(-.4,.4),R.uniform(-.4,.4))
    hall(17,7,6,0,32,True);trees([(-13,24),(13,25),(-18,30),(19,31)],b,34,TP,(6,8));post(-1.55,10.6);post(1.55,14.6);horizon();far_(4.6,(1,.93,.84))
SETS={'camp':camp,'tree':tree_,'sak':sak}
