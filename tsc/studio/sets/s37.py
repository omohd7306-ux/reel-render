import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H0,'..','eng'))
from wl import *
from wsets import *
def far_(e=4.6,c=(1,.93,.78)):sun(e,c,(.60,.74,1),1.2)
def roll(y0,a=1.6):return lambda x,y:.035*noise.noise(Vector((x*.3,y*.3,2)))+(a*noise.noise(Vector((x*.05,y*.05,4)))+.05*(y-y0))*min(1,max(0,(y-y0)/10))
def far3():hills(95,22,mat('ph1','#8fd05c','#6cbc4c',.035),2,400,60);hills(145,38,mat('ph2','#d8cc62','#9acb60',.018),5,500,90);hills(220,58,mat('ph3','#7fb09a','#a0c8a8',.02),4,600)
def verge(b,rej,n=1500,sx=5.5,cols=('#ffffff','#ffd23f','#ff6f91','#b98af0'),s=(.9,1.5),y=(1,24)):
    fl=[flower(90+i,q,.42) for i,q in enumerate(cols)]
    for _ in range(n):
        x,yy=R.gauss(0,sx),R.uniform(*y)
        if not rej(x,yy):put(R.choice(fl),(x,yy,b(x,yy)),R.uniform(0,6),R.uniform(*s))
RX=lambda y:.0 if y<15 else .045*(y-15)**1.6*math.cos((y-15)*.045)
def road():
    b=roll(24);w=1.62;on=lambda x,y,p=0:abs(x-RX(y))<w+p+.12*math.sin(y*1.7+(x>0)*2)
    meadow(lambda x,y:on(x,y),b,14500,0,size=.85,tall=.16,sx=5.4);verge(b,lambda x,y:on(x,y,.15),620)
    rd=mat('rd','#d2ab6c','#bd9556',1.6);ys=np.linspace(-10,70,90);V=[]
    for y in ys:[V.append((RX(y)+sd*(w+.06),y,b(RX(y),y)+.03)) for sd in(-1,1)]
    put(mesh('road',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(ys)-1)],[rd]))
    rt=mat('rut','#b98c50','#a87c44',2)
    for sd in(-.62,.62):
        V=[]
        for y in ys:x=RX(y)+sd+.05*math.sin(y*.8);V+=[(x-.13,y,b(RX(y),y)+.036),(x+.13,y,b(RX(y),y)+.036)]
        put(mesh('rutm',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(ys)-1)],[rt]))
    ms=[grass(40+i,26,.15,(.05,.13),GP,.012) for i in range(4)]
    for _ in range(520):
        y=R.uniform(1,40);x=RX(y)+R.gauss(0,.13);put(R.choice(ms),(x,y,b(RX(y),y)+.03),R.uniform(0,6),R.uniform(.7,1.4))
    pebbles(lambda:(lambda y:(RX(y)+R.choice([-1,1])*R.uniform(.9,1.9),y,.04))(R.uniform(2,22)),260,(.02,.06))
    fw=mat('rf','#d0a46a','#a87f4c',3,(1,1,5));fence(-3.3,3.5,-3.3,20,1.05,fw,'rail');fence(3.5,3.5,3.5,17,1.05,fw,'rail')
    bushes([(-4.4,9),(4.7,8.6),(-4.6,13),(5.2,13.5),(4.4,18.6),(-4.4,18.5)],1.05)
    place(gable(7.6,4.6,2.6,2.2,mat('fhw','#fff3da','#f0dfba',2),mat('fhr','#c8543a','#a8402b',4),mat('ft','#ffffff'),chim=2.2,door='#2f7f6a',win=(-2.4,2.4)),-9.6,25,.35,1.1)
    with grab() as g:
        bm=mat('barn','#c8483a','#a83628',3,(6,1,1));wt=mat('ft','#ffffff');box(6,5,3.4,bm,(0,0,1.7));put(mesh('bg',[(-3,-2.5,3.4),(3,-2.5,3.4),(2.2,-2.5,5.0),(0,-2.5,6.0),(-2.2,-2.5,5.0)],[(0,1,2,3,4)],[bm]))
        rf=mat('brf','#6b7482','#565f6c',4)
        for sd in(-1,1):put(mesh('brr',[(sd*3.3,-2.8,3.3),(sd*3.3,2.8,3.3),(sd*2.3,2.8,5.1),(sd*2.3,-2.8,5.1),(0,2.8,6.15),(0,-2.8,6.15)],[(0,1,2,3),(3,2,4,5)],[rf]))
        box(2.4,.1,2.5,wt,(0,-2.53,1.25));box(2.1,.14,2.2,bm,(0,-2.55,1.15));box(.12,.2,3.0,wt,(0,-2.56,1.2),0,0,.72);box(.12,.2,3.0,wt,(0,-2.56,1.2),0,0,-.72);box(1.0,.12,1.0,wt,(0,-2.53,4.4))
    place(g.objs,11.5,27,-.35,1.1)
    trees([(-6.8,15),(7.4,16.5),(-12,20),(14,19),(-5.5,31),(9,38),(-13,33)],b,46,TP,(6,8));far3();far_()
def appletree(seed,h=4.6):
    t=tree(seed,h,.24,.36,13,130,1.25,.30,TP,2.1);return t
def apples(x,y,h,n=46,s=1):
    ap=[mat('ap1','#f0412e','#d82f22',3),mat('ap2','#ff6a3a','#e8432f',3)]
    for _ in range(n):
        a=R.uniform(0,6.283);u=R.uniform(-.75,.6);r=math.sqrt(1-u*u)*R.uniform(1.9,2.35)*s;ball(x+r*math.cos(a),y+r*math.sin(a),h*.70+1.25*s*u,.095,R.choice(ap))
def bagh():
    b=roll(26,1.2);meadow(lambda x,y:(abs(x)<1.5 and 5.8<y<7.4 and R.random()<.4),b,14500,520,size=.80,tall=.10,sx=5.2)
    ts=[appletree(300+i,h) for i,h in enumerate((4.6,4.9,4.4))]
    put(ts[0],(-.15,8.55,-.05),.4,1.);apples(-.15,8.55,4.6,60)
    k=0
    for y in(13.5,18.5,24):
        for x in(-9.6,-5.0,4.6,9.4) if y<14 else (-12,-7.4,-2.6,2.4,7.4,12):
            k+=1;h=(4.6,4.9,4.4)[k%3];put(ts[k%3],(x,y,b(x,y)-.05),k*1.3,1.);apples(x,y,h,26)
    ap=[mat('ap1','#f0412e'),mat('ap2','#ff6a3a')]
    for _ in range(34):x,y=R.gauss(0,1.9),R.uniform(7.3,10.5);ball(x,y,.085,.085,R.choice(ap))
    # basket and ladder
    bs=mat('bsk','#c98f4a','#a06c30',9,(1,1,4));cyl(2.0,9.2,0,.34,.46,bs,18,.42);[ball(2.0+R.gauss(0,.15),9.2+R.gauss(0,.15),.50+R.uniform(0,.10),.09,R.choice(ap)) for _ in range(22)]
    wd=mat('ldw','#d8a868','#b5854a',4,(1,1,5));[box(.07,.07,3.2,wd,(-2.3+q,9.5,1.45),0,-.22) for q in(-.24,.24)];[box(.5,.05,.05,wd,(-2.3,9.18+.066*j*3.2/1.0*.33,.35+.33*j)) for j in range(8)]
    fw=mat('rf','#d0a46a','#a87f4c',3,(1,1,5));fence(-14,28,14,28,1.05,fw,'rail');trees([(-15,32),(-6,34),(5,33),(15,31)],b,40,TP,(6,8));far3();far_()
def maidan():
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))+(1.6*noise.noise(Vector((x*.05,y*.05,7)))+.115*(y-12))*min(1,max(0,(y-12)/14))
    meadow(lambda x,y:abs(x)<.8 and y<9 and R.random()<.35,b,16500,900,size=.85,tall=.14,sx=6.4,y1=40);verge(b,lambda x,y:False,500,9,s=(1.1,1.9),y=(10,34))
    rd=mat('rd','#e9cd98','#d6b67c',1.6);V=[];xs=np.linspace(-60,60,80)
    f=lambda x:44+3*math.sin(x*.09)
    for x in xs:V+=[(x,f(x),b(x,f(x))+.25),(x,f(x)+2.8,b(x,f(x)+2.8)+.25)]
    put(mesh('road2',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(xs)-1)],[rd]))
    trees([(-9,19),(10,21),(-13,26),(15,30),(-7,37),(8,39),(-18,36),(20,38)],b,50,TP,(6,8),(55,110));bushes([(-6.5,14.5),(6.8,15.5)],1.0);far3();far_()
def stad():
    b=lambda x,y:0.;tr=lambda y:y<9.9
    ground(170,170,-85,-40,60,60,b,mat('gg','#4fae40','#6cc452',.30))
    tk=mat('trk','#c9653f','#b35534',2.2);TW=2.35;put(mesh('tk',[(-TW,-12,.02),(TW,-12,.02),(TW,13.6,.02),(-TW,13.6,.02)],[(0,1,2,3)],[tk]))
    wt=mat('chalk','#fff8ea')
    for x in(-2.28,-.76,.76,2.28):put(mesh('ln',[(x-.035,-12,.03),(x+.035,-12,.03),(x+.035,13.6,.03),(x-.035,13.6,.03)],[(0,1,2,3)],[wt]))
    put(mesh('ln2',[(-TW,7.2,.034),(TW,7.2,.034),(TW,7.36,.034),(-TW,7.36,.034)],[(0,1,2,3)],[wt]))
    g=[grass(i,54,.32,(.10,.26),GP,.012) for i in range(5)];gl=[grass(20+i,34,.24,(.22,.44),GP,.012) for i in range(3)];n=0
    while n<8800:
        y=R.uniform(0,15.8);x=R.gauss(0,4.6)
        if abs(x)<TW+.10 and y<13.7:continue
        n+=1;put(R.choice(g if R.random()>.12 else gl),(x,y,0),R.uniform(0,6),R.uniform(.7,1.3))
    for _ in range(420):
        x,y=R.choice([-1,1])*R.uniform(2.6,5.5),R.uniform(2,13.5);put(flower(90+_%4,('#ffffff','#ffd23f','#ff6f91','#b98af0')[_%4],.34),(x,y,0),R.uniform(0,6),R.uniform(.8,1.4))
    fl=[flower(90+i,q,.34) for i,q in enumerate(('#ffffff','#ffd23f','#ff6f91','#b98af0'))];[put(R.choice(fl),(R.gauss(0,5.5),R.uniform(13.8,15.8),0),R.uniform(0,6),R.uniform(.9,1.6)) for _ in range(420)]
    # grandstand
    wd=mat('gsw','#e8c48a','#cfa468',3,(6,1,1));wh=mat('gst','#ffffff');rf=mat('gsr','#c8483a','#a83628',5,(1,5,1));cw=[mat('cw%d'%i,c) for i,c in enumerate(('#4f7fd0','#e8783a','#4fae6a','#b06ad0','#f0c83a','#e85a78','#3aa8b0'))];hd=mat('hdw','#fffaf2');ht=[mat('ht%d'%i,c) for i,c in enumerate(('#efdba6','#2b2f3a','#8a5a34','#f4ead2'))]
    bodies=[]
    for r_ in range(6):
        y=17+1.05*r_;z=.9+.62*r_;box(30,1.05,z,wd,(0,y,z/2))
        for x in np.arange(-13.6,13.7,.72):
            if R.random()<.10:continue
            q=x+R.uniform(-.1,.1);cyl(q,y-.05,z,.25,.62,R.choice(cw),12,.17);ball(q,y-.05,z+.80,.23,hd)
            k=R.random()
            if k<.62:m=R.choice(ht);cyl(q,y-.05,z+.92,.32,.045,m,14);cyl(q,y-.05,z+.95,.19,.17,m,12)
            else:ball(q,y+.02,z+.90,.21,mat('hr%d'%int(k*30%3),('#5a351f','#2a1d17','#c4752e')[int(k*30%3)]),1.)
    box(30.4,.10,.95,wh,(0,16.4,.48));[box(.10,.14,.95,rf,(q,16.35,.48)) for q in np.arange(-15,15.1,.6)]
    for q in np.linspace(-14.5,14.5,9):cyl(q,16.5,0,.10,6.9,wh,10)
    put(mesh('grf',[(-15.8,15.6,6.7),(15.8,15.6,6.7),(15.8,24,8.4),(-15.8,24,8.4),(-15.8,15.6,6.5),(15.8,15.6,6.5)],[(0,1,2,3),(4,5,1,0)],[rf]));box(31.6,.12,.45,wh,(0,15.55,6.5))
    for q in np.linspace(-14.5,10.9,8):bunting((q,15.45,6.2),(q+3.62,15.45,6.2),.55,9)
    box(30,.2,7,mat('bkw','#8a5a3a','#6e4428',2,(6,1,1)),(0,23.6,3.5))
    # finish posts with bunting over the track
    for sd in(-1,1):cyl(sd*2.6,7.28,0,.09,3.6,wh,12);ball(sd*2.6,7.28,3.7,.16,mat('gold','#e8b83a'));
    bunting((-2.6,7.28,3.5),(2.6,7.28,3.5),.42,13)
    for sd in(-1,1):
        for y in(11.4,13.2):cyl(sd*5.2,y,0,.05,3.8,wh,8)
        put(mesh('fg%d'%sd,[(sd*5.2,11.4,3.75),(sd*5.2+1.2,11.35,3.65),(sd*5.2+1.15,11.4,2.95),(sd*5.2,11.4,3.0)],[(0,1,2,3)],[mat('fgc%d'%sd,'#3f7fd8' if sd<0 else '#ffd23f')]))
    trees([(-19,22),(19,21),(-22,30),(22,29),(-12,31),(0,33),(12,31)],b,40,TP,(8,10));far3();far_()
SETS={'road':road,'bagh':bagh,'maidan':maidan,'stad':stad}
