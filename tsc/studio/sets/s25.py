import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
def far_(e=4.5,c=(1,.93,.78)):sun(e,c,(.60,.74,1),1.2)
def frhouse(x,y,rz=0,s=1,wall='#f0dcb4',sh='#5f8fb5',z=0):
    with grab() as g:
        box(6,4.4,3.6,mat('fh'+wall,wall,'#dcc498',2),(0,0,1.8));V=[(-3.4,-2.6,3.5),(3.4,-2.6,3.5),(3.4,2.6,3.5),(-3.4,2.6,3.5),(-3.4,0,5.0),(3.4,0,5.0)];put(mesh('fr',V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],[mat('tile','#c8683f','#a9502f',6,(4,1,1))]));wt=mat('trim','#fbf6ea');gl=mat('gls','#7fa3b5');sm_=mat('sh'+sh,sh)
        for q in(-1.9,1.9):
            for z_ in(1.1,2.6):box(.85,.10,.95,wt,(q,-2.21,z_));box(.72,.12,.82,gl,(q,-2.22,z_));box(.05,.14,.82,wt,(q,-2.23,z_));[box(.36,.07,.98,sm_,(q+k*.63,-2.23,z_)) for k in(-1,1)]
        box(1.0,.10,2.0,sm_,(0,-2.21,1.0));box(1.2,.08,2.15,wt,(0,-2.20,1.06));cyl(1.8,.6,4.4,.24,1.2,mat('chm','#b57a5a'),10)
    place(g.objs,x,y,rz,s,z)
def poplar(seed,h=8):return tree(seed,h,.16,.12,12,110,.62,.30,('#5f9a3a','#7ab84a','#4c8232','#8fca58'),.42)
def road():
    pth=lambda x:7.0+.3*math.sin(x*.35)
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))+(1.4*noise.noise(Vector((x*.05,y*.05,4)))+.05*(y-16))*min(1,max(0,(y-16)/10))
    meadow(lambda x,y:abs(y-pth(x))<.86 or (abs(x)<1.3 and y<6.2 and R.random()<.72),b,9000,560,size=.68,tall=.05,sx=5.4,flc=('#e0403a','#ffffff','#ffd23f','#b07fe0'))
    path_([(x,pth(x)) for x in np.linspace(-34,34,46)],1.95,mat('dirt','#e0c792','#c8aa72',1.2));pebbles(lambda:(R.uniform(-9,9),7.0+R.gauss(0,.7),.02),420,(.015,.05),('#d8c7a8','#b8a486'))
    # lavender rows and wheat behind
    lv=[grass(60+i,46,.20,(.34,.56),('#8f6fc8','#a588dc','#7a5cb5','#6f9a4a'),.018) for i in range(4)]
    for j in range(9):
        for i in range(46):x=-15+.68*i;y=11.0+.85*j;put(R.choice(lv),(x+R.uniform(-.06,.06),y,b(x,y)),R.uniform(0,6),R.uniform(1.0,1.3))
    pp=[poplar(i,R.uniform(7,9)) for i in range(4)];[put(pp[i%4],(x,y,b(x,y)-.1),R.uniform(0,6),R.uniform(.9,1.1)) for i,(x,y) in enumerate(((-8.5,20),(-6.4,20.6),(-4.3,21),(3.6,21),(5.8,20.6),(8,20),(10.2,19.6),(-10.6,19.6)))]
    frhouse(-1.0,27,.12,1,z=b(-1,27)-.1);frhouse(-13,26,.3,1,'#f3e4c8','#7a9a5a',b(-13,26)-.1);frhouse(13,28,-.3,1,'#efd2a8','#b5633a',b(13,28)-.1)
    with grab() as g:st=mat('cst','#d8c6a0','#c0ab82',2);box(2.4,2.4,7,st,(0,0,3.5));V=[(-1.5,-1.5,7),(1.5,-1.5,7),(1.5,1.5,7),(-1.5,1.5,7),(0,0,10.6)];put(mesh('sp',V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[mat('sl','#6f7f95','#5a687c',4)]));box(.8,.1,1.2,mat('dk','#3a2f28'),(0,-1.22,5.6))
    place(g.objs,6.0,34,.1,1,b(6,34)-.1);stonewall(-16,9.5,-3.0,9.9,.6);stonewall(3.4,9.9,16,9.5,.6);bushes([(-2.4,10.0),(2.8,10.0)],.8);horizon();far_()
SM=(('#d8c29a','#b89f74'),('#c9b28a','#a89068'),('#e2d0ac','#c4ad82'),('#bda780','#9c8660'))
def rocks_():return [rock(i,*SM[i%4]) for i in range(8)]
def crust(P,rk,s=(.16,.34),n=1):
    """cover points (x,y,z) with stones"""
    for x,y,z in P:put(R.choice(rk),(x,y,z),R.uniform(0,6),R.uniform(*s))
def palace(q=1.,x0=0,y0=13.6):
    """the ideal palace: grotto base, arches, pillars, towers, three giants. q = how much is built"""
    rk=rocks_();st=mat('pst','#cdb78e','#a8916a',2.4);dk=mat('pdk','#4a3a28','#3a2d20',2);W_=6.2;H=3.0*min(1,q*1.5)
    X=lambda x,y,z:(x0+x,y0+y,z)
    box(2*W_,4.2,H,st,X(0,.6,H/2));dn=3.4
    # crusty front
    for i in range(int(150*dn/2)):x=R.uniform(-W_,W_);z=R.uniform(0,H);put(R.choice(rk),X(x,-1.55,z),R.uniform(0,6),R.uniform(.12,.30))
    # arches / grottos
    for k in range(-3,4):
        x=k*1.72
        if H<2.0:break
        if k in(-2,0,2):
            box(1.0,.5,1.65,dk,X(x,-1.62,.95));ball(*X(x,-1.62,1.78),.5,dk,.9)
            for a in np.linspace(0,math.pi,13):put(R.choice(rk),X(x+.66*math.cos(a),-1.86,1.70+.62*math.sin(a)),R.uniform(0,6),.17)
            for z in np.arange(.1,1.7,.2):[put(R.choice(rk),X(x+sd*.66,-1.86,z),R.uniform(0,6),.16) for sd in(-1,1)]
        else:
            for sd in(-.34,.34):
                cyl(*X(x+sd,-1.80,0),.15,H*.9,st,10)
                for z in np.arange(.1,H*.9,.17):a=z*3+sd*5;put(R.choice(rk),X(x+sd+.13*math.cos(a),-1.80-.10+.06*math.sin(a),z),a,.10)
            sh=mat('shl','#f4e6cc','#dcc8a2',3);[ball(*X(x,-1.75,.5+.42*j),.17,sh,.5) for j in range(int(H/.55))]
    n=int(46*min(1,q*1.5))
    for i in range(n):put(R.choice(rk),X(-W_+2*W_*i/45,-1.5,H+.05),R.uniform(0,6),R.uniform(.20,.34))
    if q<.7:
        # scaffold and loose stones
        w=mat('scf','#b98548','#96653a',3,(1,1,5));[box(.11,.11,H+1.3,w,X(x,-2.5,(H+1.3)/2)) for x in(-3.2,-.9,1.4,3.7)];box(7.4,.6,.08,w,X(.25,-2.35,H*.62));box(7.4,.6,.08,w,X(.25,-2.35,H+.15));[box(.08,.08,3.0,w,X(x,-2.55,H*.55),0,0,.7*(1 if j%2 else -1)) for j,x in enumerate((-2.1,.2,2.6))];return
    # upper terrace: Hindu temple, mosque, castle, towers
    g=mat('pgr','#7fb060','#5f9048',2);box(2*W_-.6,3.2,.10,g,X(0,.7,H+.04))
    # 1 temple with stepped spire
    for j in range(7):s=1.5-.19*j;box(s,s,.34,st,X(-4.1,.2,H+.2+.33*j));[put(R.choice(rk),X(-4.1+s*.5*math.cos(a),.2+s*.5*math.sin(a)-.05,H+.22+.33*j),a,.10) for a in np.linspace(3.3,6.1,7-j//2)]
    ball(*X(-4.1,.2,H+2.75),.20,mat('gdp','#e8c25a','#c79c38',3),1.2);box(.5,.1,.7,dk,X(-4.1,-.60,H+.45))
    # 2 mosque with dome and minarets
    box(1.9,1.5,1.0,st,X(-.2,.2,H+.5));ball(*X(-.2,.1,H+1.25),.82,mat('dom','#e2d0ac','#c8b488',2),1.05);cyl(*X(-.2,.1,H+2.0),.05,.5,mat('gdp','#e8c25a'),8,.01)
    for sd in(-1,1):cyl(*X(-.2+sd*1.25,-.3,H),.19,2.3,st,12,.15);ball(*X(-.2+sd*1.25,-.3,H+2.42),.24,mat('dom','#e2d0ac'),1.2);cyl(*X(-.2+sd*1.25,-.3,H+1.7),.28,.08,st,12)
    for x in(-.75,-.2,.35):box(.30,.1,.55,dk,X(x,-.57,H+.42));ball(*X(x,-.57,H+.70),.15,dk,1.)
    # 3 castle keep
    box(1.9,1.6,1.9,st,X(4.0,.2,H+.95));[box(.26,1.7,.26,st,X(3.18+.33*j,.2,H+2.02)) for j in range(6)]
    for sd in(-1,1):cyl(*X(4.0+sd*1.0,-.55,H),.36,2.5,st,14);cyl(*X(4.0+sd*1.0,-.55,H+2.5),.46,.9,mat('cn','#8f7a58','#75633f',3),14,.03)
    box(.55,.1,.9,dk,X(4.0,-.62,H+.5));ball(*X(4.0,-.62,H+.95),.275,dk,1.)
    # three tall giants between temple and mosque... at the front of the east side
    for j,x in enumerate((1.45,2.05,2.65)):
        z0=.0;hh=4.4+.18*(j==1);cyl(*X(x,-2.05,z0),.27,hh*.62,st,12,.20);cyl(*X(x,-2.05,hh*.60),.20,hh*.16,st,12,.27);ball(*X(x,-2.05,hh*.84),.27,mat('gh','#e2d0ac','#c4ad82',3),1.15)
        [ball(*X(x+sd*.09,-2.30,hh*.86),.045,dk) for sd in(-1,1)];box(.18,.05,.04,dk,X(x,-2.31,hh*.80));cyl(*X(x,-2.05,hh*.90),.30,.16,st,12);[put(rk[(i+j)%8],X(x+.24*math.cos(i*2.4),-2.05+.22*math.sin(i*2.4)-.03,.15+i*.11),i,.10) for i in range(24)]
    for i in range(70):x=R.uniform(-W_+.3,W_-.3);put(R.choice(rk),X(x,R.uniform(-.9,.9),H+.08),R.uniform(0,6),R.uniform(.08,.18))
    # spiral corner towers
    for sd in(-1,1):
        cyl(*X(sd*6.0,-1.0,0),.62,4.6,st,16,.50);cyl(*X(sd*6.0,-1.0,4.6),.74,1.6,mat('cn','#8f7a58','#75633f',3),16,.03)
        for i in range(64):a=i*.42;z=.1+i*.07;put(R.choice(rk),X(sd*6.0+.60*math.cos(a),-1.0+.60*math.sin(a),z),a,.13)
def base(seed_trees=True):
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))
    return b
def gar(night=False):
    b=base();meadow(lambda x,y:(abs(x)<1.6 and 5.9<y<7.8 and R.random()<.7) or (y>10.6 and abs(x)<7),b,8800,420,size=.68,tall=.05,sx=5.4)
    A=np.linspace(0,6.283,40,endpoint=False);put(mesh('dr1',[(7.6*math.cos(a),12.6+2.6*math.sin(a),.035) for a in A],[tuple(range(40))],[mat('dirt','#d6bc88','#bb9d68',1.3)]))
    palace(.55);rk=rocks_()
    for cx,cy,n in((-2.6,9.4,34),(2.9,9.2,40)):
        for i in range(n):a=R.uniform(0,6.283);r=R.uniform(0,.95);put(R.choice(rk),(cx+r*math.cos(a),cy+.6*r*math.sin(a),max(.05,.62*(1-r)-.05)),R.uniform(0,6),R.uniform(.13,.24))
    # vegetables
    cb=[bush(70+i,.32,.17,('#7fb84a','#9ad060','#5f9a3a'),.12,.10,4,60) for i in range(2)];[put(cb[(i+j)%2],(-6.4+.62*i,7.0+.75*j,0),i) for i in range(5) for j in range(3)];[put(cb[(i+j)%2],(4.0+.62*i,7.0+.75*j,0),i) for i in range(5) for j in range(3)]
    trees([(-9.6,14),(9.8,14.6),(-12,19),(12.5,20),(-4,24),(5,25)],b,46,TP,(6.5,8.5));bushes([(-7.8,10.6),(8.0,10.6)],1.0);horizon()
    if not night:far_()
    else:
        sun(.85,(.55,.68,1),(.16,.22,.46),.75);lamp(.95,6.7,1.0,26,(1,.66,.28),.10);lamp(-1.6,9.6,1.6,40,(1,.62,.26),.12)
def nite():gar(True)
def pal():
    b=base();meadow(lambda x,y:(abs(x)<1.5 and 5.9<y<7.6 and R.random()<.7) or (y>10.2 and abs(x)<7.6) or abs(x)<.75,b,8800,520,size=.68,tall=.05,sx=5.6)
    A=np.linspace(0,6.283,44,endpoint=False);gv=mat('grv','#e6d6b0','#cdb98c',2);put(mesh('gr1',[(8.4*math.cos(a),12.0+2.4*math.sin(a),.035) for a in A],[tuple(range(44))],[gv]));path_([(0,-8),(0,2),(0,8),(0,11)],1.4,gv);palace(1.)
    for sd in(-1,1):
        for y in(9.6,):put(bush(int(20+sd),.9,.42,TP,.5,.17,9,90),(sd*2.3,y,0),sd)
        for y in(8.2,):cyl(sd*1.75,y,0,.20,.30,mat('pt','#c8703a'),14,.25);put(bush(int(40+y*3+sd),.55,.24,TP,.3,.13,6,70),(sd*1.75,y,.26))
    trees([(-10.2,13),(10.4,13.4),(-9.4,19),(9.2,20),(-3,24),(3.4,25),(-15,18),(15,19)],b,46,TP,(7,9));bushes([(-8.2,10.4),(8.2,10.4)],1.0);horizon();far_()
SETS={'road':road,'gar':gar,'nite':nite,'pal':pal}
