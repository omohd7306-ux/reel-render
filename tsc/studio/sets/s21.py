import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
import wsets as ws
def nogr(f):
    og=ws.ground;ws.ground=lambda *a:None;f();ws.ground=og
def far_(e=4.5,c=(1,.94,.82)):sun(e,c,(.60,.74,1),1.2)
def swhouse(x,y,rz=0,s=1,c='#a8372c'):
    """falu red cottage with white corners"""
    with grab() as g:gable(5.6,4,2.6,1.9,mat('fr'+c,c,'#8f2c22',5,(1,1,6)),mat('sr','#6b5a4f','#574a41',4),mat('trim','#fbf6ea'),door='#fbf6ea',win=(-1.7,1.7),chim=1.6);[box(.16,.16,2.6,mat('trim','#fbf6ea'),(sx*2.8,sy*2.0,1.3)) for sx in(-1,1) for sy in(-1,1)]
    place(g.objs,x,y,rz,s)
def lake(z=-.6,y0=20):water([(-600,y0),(600,y0),(600,900),(-600,900)],z,('#3a8fc4','#62b4dc'),'lake',(.05,.25,1),.6)
def shoreh(y=230,h=16):hills(y,h,mat('sh1','#4f8f6a','#6aa582',.05),4,500);hills(y+90,h*1.5,mat('sh2','#7fa9b0','#94bcc0',.02),7,700)
def yard():
    ed=lambda x:14.0+.6*math.sin(x*.4)
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))-min(1,max(0,(y-ed(x))/3))*2.0
    meadow(lambda x,y:y>ed(x)-.3 or (abs(x-.4)<4.2 and 8.0<y<13.5) or (abs(x)<1.4 and 5.8<y<7.2 and R.random()<.7),b,8600,520,size=.68,tall=.05,sx=5.4,y1=15)
    A=np.linspace(0,6.283,40,endpoint=False);put(mesh('dr1',[(.4+4.6*math.cos(a)*(1+.06*math.sin(a*5)),10.8+3.0*math.sin(a)*(1+.06*math.cos(a*4)),.035) for a in A],[tuple(range(40))],[mat('dirt','#dcbf8a','#c2a26c',1.3)]));lake(-.9,ed(0)-.2)
    lg=mat('lg','#8a5f3a','#6b4628',5,(1,1,4));en=mat('en','#e2bf88','#cfa86c',8)
    def logp(x,y,n,L=2.2,rz=0):
        for r_ in range(n):
            for i in range(n-r_):
                o=.40*(i+r_*.5)-.2*(n-1);cyl_=cyl
                n_=12;V=[(xx,o+.19*math.cos(a),.20+.345*r_+.19*math.sin(a)) for xx in(-L/2,L/2) for a in np.linspace(0,6.283,n_,endpoint=False)];F=[(k,(k+1)%n_,n_+(k+1)%n_,n_+k) for k in range(n_)]+[tuple(range(n_)),tuple(range(n_,2*n_))[::-1]];put(mesh('lg',V,F,[lg,en],[0]*n_+[1,1]),(x,y,0),rz)
    logp(-4.6,8.6,4,2.4,.5);logp(5.4,8.4,3,2.2,-.6);[put(R.choice([rock(1),rock(2)]),(x,ed(x)+.4,-.1),R.uniform(0,6),R.uniform(.2,.5)) for x in [R.uniform(-16,16) for _ in range(40)]]
    swhouse(-8.6,12.4,.5);swhouse(9.6,12.8,-.5,1,'#d9a63a');trees([(-6.4,15.4),(-12,14),(12.8,16)],b,0,TP,(6,8));bushes([(-5.6,11.6),(6.8,11.4),(-10.6,10.6)],1.0)
    # two finished ships far on the water
    shoreh();far_()
def rowset(yng=True):
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))
    st=mat('stk','#b98548');sd=[tree(60+i,.75,.02,.3,3,34,.13,.13,TP,.28) for i in range(4)]
    for j in range(12):
        y=9.2+1.7*j
        for i in range(-9,10):
            x=i*1.25+.05*math.sin(i*3+j);
            if abs(x)<.4 and j<1:continue
            put(R.choice(sd),(x,y,b(x,y)),R.uniform(0,6),R.uniform(.5,.8));box(.035,.035,.8,st,(x+.10,y,.3))
def isle():
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))-max(0,y-31)*.4
    meadow(lambda x,y:abs(x)<1.4 and 5.9<y<7.4 and R.random()<.7,b,9000,560,size=.68,tall=.05,sx=5.2);rowset();lake(-1.2,34);swhouse(-9.4,17,.5);swhouse(11.5,22,-.4,1,'#d9a63a')
    trees([(-14,24),(15,28),(-7,30),(6.5,31)],b,0,TP,(6,8));bushes([(-5.8,8.6),(5.8,8.6),(-8.4,10.4)],1.0);shoreh();far_()
def air():
    def b(x,y):
        a=math.atan2(y-8,x*.8);r=math.hypot(x/19,(y-8)/27)*(1+.09*math.sin(a*3+1)+.05*math.sin(a*5));return -4+4.6*min(1,max(0,(1.03-r)*10))**.5
    ground(60,86,-30,-32,220,260,b,mat('gg','#5aa845','#78c25c',.12));water([(-900,-900),(900,-900),(900,1200),(-900,1200)],-1.6,('#3a8fc4','#62b4dc'),'lake',(.4,.6,1),.12)
    sm_=[tree(70+i,1.5,.05,.25,5,60,.36,.26,TP,.6) for i in range(4)];
    for j in range(24):
        for i in range(-9,10):
            x=i*1.7;y=-12+1.7*j
            if math.hypot(x/19,(y-8)/27)<.80 and abs(x+5)>1.4:put(R.choice(sm_),(x,y,b(x,y)-.05),R.uniform(0,6),R.uniform(.8,1.2))
    V=[(-5,-14+1.2*i) for i in range(38)];[put(mesh('ln',[(x-.8,y-.6,b(x,y)+.08),(x+.8,y-.6,b(x,y)+.08),(x+.8,y+.6,b(x,y)+.08),(x-.8,y+.6,b(x,y)+.08)],[(0,1,2,3)],[mat('dirt','#e2cda0','#cdb482',1.2)])) for x,y in V if math.hypot(x/19,(y-8)/27)<.9]
    for x,y,r_,c in((-9,2,.4,'#a8372c'),(-8,14,.2,'#d9a63a'),(9,-14,.1,'#a8372c'),(3,-13,.3,'#a8372c'),(-9,24,0,'#a8372c')):swhouse(x,y,r_,.55,c)
    rk=[rock(i,'#a39c92','#7d766c') for i in range(3)];
    for i in range(80):a=R.uniform(0,6.283);q=R.uniform(.99,1.05)/(1+.09*math.sin(a*3+1)+.05*math.sin(a*5));put(R.choice(rk),(19*q*math.cos(a),8+27*q*math.sin(a),-1.4),R.uniform(0,6),R.uniform(.4,1.2))
    for x,y,s in((-70,60,18),(80,120,26),(-30,190,30)):put(rk[0],(x,y,-6),1,s)
    shoreh(330,22);far_()
def forest():
    b=lambda x,y:.05*noise.noise(Vector((x*.3,y*.3,2)))
    meadow(lambda x,y:abs(x)<1.3+.03*max(0,y) and R.random()<.62,b,9000,520,size=.70,tall=.07,sx=5.4);path_([(0,-6),(.15,2),(0,8),(-.2,16),(.2,26),(0,44)],1.7,mat('dirt','#c9a878','#ab8a5c',1.2))
    lf=mat('lf','#d9a24a');
    ok=[tree(80+i,11.5,.36,.50,11,110,1.35,.42,('#5fb030','#7cc840','#4c9c2a','#93d850'),1.8) for i in range(4)]
    for j in range(11):
        for sx in(-1,1):
            y=3.4+4.0*j;x=sx*(3.5+.2*math.sin(j*2));put(ok[(j+(sx>0))%4],(x,y+.3*sx,b(x,y)-.1),R.uniform(0,6),R.uniform(.92,1.08))
            if j<8:put(ok[(j*2+1)%4],(sx*(8.0+.4*math.cos(j)),y+1.8,b(x,y)-.1),R.uniform(0,6),R.uniform(.9,1.05))
            if j<0:put(ok[j%4],(sx*(10.4),y,b(x,y)-.1),R.uniform(0,6),1.)
    bushes([(-4.6,9),(4.8,7.6),(-5.2,14),(5.0,16)],1.0);horizon();sun(7.0,(1,.90,.68),(.72,.92,.86),2.7,.02)
def port():
    cn=mat('cn','#c4beb0','#aea898',1.2);box(40,14,.2,cn,(0,4.0,-.10))
    for i in range(-14,15):box(.04,14,.02,mat('jt','#9a9486'),(i*1.4,4.0,.01))
    box(40,.5,.34,mat('kb','#d8b83a','#c4a22a',2),(0,10.9,.10));[ (cyl(x,10.2,0,.20,.55,mat('bol','#2b3036'),16),cyl(x,10.2,.55,.28,.10,mat('bol','#2b3036'),16)) for x in(-4.2,-1.0,3.4,7)]
    water([(-600,11.2),(600,11.2),(600,900),(-600,900)],-1.3,('#3a86b4','#5fa9cf'),'sea',(.05,.25,1),.6)
    # planters with greenery on the quay
    for x in(-2.9,2.9,-6,6):box(1.5,.7,.5,mat('plb','#b5633a','#9a5230',4),(x,8.9,.25));put(bush(int(x)+30,.85,.42,TP,.5,.17,8,90),(x-.3,8.9,.42),x);put(bush(int(x)+50,.7,.36,TP,.4,.16,7,80),(x+.4,8.85,.42),x)
    # red warehouse and crane
    with grab() as g:gable(9,5,4.2,2.6,mat('fr#a8372c','#a8372c','#8f2c22',5,(1,1,6)),mat('sr','#6b5a4f','#574a41',4),mat('trim','#fbf6ea'),door='#fbf6ea',win=(-3,3))
    place(g.objs,-11.5,14.5,.5);yl=mat('cry','#e8a83a','#d49628',3)
    for x in(8.4,9.8):box(.22,.22,7,yl,(x,13.0,3.5))
    box(1.9,.3,.3,yl,(9.1,13,7.0));box(7.5,.26,.26,yl,(6.4,13,7.6),0,0,-.22);cyl(3.4,13,5.4,.02,1.4,mat('blk','#20242c'),6);[box(1.6,.10,.10,yl,(9.1,13,.8+1.5*i),0,0,.75*(-1)**i) for i in range(4)]
    shoreh(260,18);far_(4.2)
SETS={'yard':yard,'isle':isle,'air':air,'forest':forest,'port':port}
