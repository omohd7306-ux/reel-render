import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H0,'..','eng'))
from wl import *
from wsets import *
def far_(e=4.6,c=(1,.93,.78)):sun(e,c,(.60,.74,1),1.2)
def stm():return mat('gst','#f0cf8c','#ddb56c',1.3),mat('gst2','#fbe9bd','#eed49c',2),mat('ggl','#5f8fae','#86b4c8',.6),mat('grf','#8a94a6','#707a8e',3)
def arch(x,w,h,m,y,t=.34,n=14,wd=.26):
    """pointed arch ring, springing at height h"""
    R0=w*1.05;P=[]
    for sd in(-1,1):
        cx=x-sd*(R0-w/2)
        a1=math.acos((R0-w/2)/R0)
        for i in range(n):
            a=a1*(i+.5)/n;L=a1*R0/n;box(wd,t,L*1.08,m,(cx+sd*(R0+wd/2)*math.cos(a),y,h+(R0+wd/2)*math.sin(a)),0,0,-sd*a)
    return h+R0*math.sin(a1)
def wing(L,Wd,h,x,y,rz=0):
    """golden college range: buttresses, gothic windows, battlements"""
    s1,s2,gl,rf=stm()
    with grab() as g:
        box(L,Wd,h,s1,(0,0,h/2));box(L+.3,Wd+.3,.4,s2,(0,0,.2));box(L+.25,Wd+.25,.25,s2,(0,0,h));box(L+.2,Wd+.2,.16,s2,(0,0,h*.52))
        for q in np.arange(-L/2+.3,L/2,.95):box(.55,.3,.5,s2,(q,-Wd/2,h+.35))
        n=int(L/2.3)
        for i in range(n):
            q=-L/2+L*(i+.5)/n
            for z,hh in((h*.12,h*.30),(h*.60,h*.26)):
                box(1.06,.12,hh+.2,s2,(q,-Wd/2-.02,z+hh/2));box(.80,.18,hh,gl,(q,-Wd/2-.02,z+hh/2));put(mesh('gt',[(q-.40,-Wd/2-.12,z+hh),(q+.40,-Wd/2-.12,z+hh),(q,-Wd/2-.12,z+hh+.42)],[(0,1,2)],[gl]));put(mesh('gt2',[(q-.56,-Wd/2-.09,z+hh),(q+.56,-Wd/2-.09,z+hh),(q,-Wd/2-.09,z+hh+.66)],[(0,1,2)],[s2]));box(.07,.22,hh+.3,s2,(q,-Wd/2-.03,z+hh/2+.1))
        for i in range(n+1):q=-L/2+L*i/n;box(.34,.8,h*.86,s1,(q,-Wd/2-.2,h*.43));box(.40,.86,.16,s2,(q,-Wd/2-.2,h*.87));put(mesh('pn',[(q-.18,-Wd/2-.45,h+.5),(q+.18,-Wd/2-.45,h+.5),(q+.18,-Wd/2-.05,h+.5),(q-.18,-Wd/2-.05,h+.5),(q,-Wd/2-.25,h+1.5)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[s2]))
    place(g.objs,x,y,rz)
def rotunda(x,y,s=1):
    s1,s2,gl,rf=stm();dm=mat('dome','#7f9fae','#6a8b9c',1)
    with grab() as g:
        cyl(0,0,0,6.4,2.6,s1,48);cyl(0,0,2.5,6.7,.3,s2,48);cyl(0,0,2.8,5.4,5.0,s1,48);cyl(0,0,7.7,6.0,.45,s2,48);cyl(0,0,8.1,5.6,.5,s2,48);cyl(0,0,8.5,3.9,2.0,s1,40);cyl(0,0,10.4,4.1,.25,s2,40)
        n=22
        for i in range(n):
            a=2*math.pi*(i+.5)/n;cyl(5.75*math.cos(a),5.75*math.sin(a),2.8,.24,4.9,s2,12)
            a=2*math.pi*i/n;box(.75,.12,1.5,gl,(5.40*math.cos(a),5.40*math.sin(a),4.2),a+math.pi/2);box(.75,.12,1.0,gl,(5.40*math.cos(a),5.40*math.sin(a),6.4),a+math.pi/2)
            if i%2:box(.6,.12,1.1,gl,(3.9*math.cos(a),3.9*math.sin(a),9.4),a+math.pi/2)
            a=2*math.pi*i/n;box(.9,.12,1.5,mat('gdk','#6b5638'),(6.4*math.cos(a),6.4*math.sin(a),1.0),a+math.pi/2)
        V=[];F=[];m=40;R_=[(3.95*math.cos(u),10.5+3.7*math.sin(u)) for u in np.linspace(0,1.42,12)]
        for r,z in R_:V+=[(r*math.cos(a),r*math.sin(a),z) for a in np.linspace(0,2*math.pi,m+1)[:-1]]
        put(mesh('dm',V,[(i*m+k,i*m+(k+1)%m,(i+1)*m+(k+1)%m,(i+1)*m+k) for i in range(11) for k in range(m)],[dm],smooth=True))
        for k in range(16):a=k*math.pi/8;V=[];F=[];tube(V,F,[(1.01*r*math.cos(a),1.01*r*math.sin(a),z) for r,z in R_],[.09]*12,5);put(mesh('rb',V,F,[s2]))
        cyl(0,0,14.0,.75,1.3,s2,16);cyl(0,0,15.3,.85,.9,dm,16,.1);ball(0,0,16.4,.2,mat('gold','#f2c03a'))
    place(g.objs,x,y,0,s)
def ivy(x,y,h,w,n,seed):
    r=random.Random(seed);V=[];F=[];C=[];N=[]
    for _ in range(n):
        q=r.random();p=np.array([x+r.gauss(0,w)*(1-.4*q),y-r.uniform(.02,.12),h*q]);leaf(V,F,C,N,r,p,(-.2,-.8,.5),r.uniform(.12,.2),TP,None,.6,.4)
    put(mesh('ivy%d'%seed,V,F,[mat('leaf','#ffffff',vcol=True,rand=.2,trans=.3)],None,C,N))
def gali(night=False):
    b=lambda x,y:.03*noise.noise(Vector((x*.3,y*.3,2)))*(1 if y<5 or y>9 else 0)
    walk_=lambda x,y:5.75<y<9.0
    meadow(lambda x,y:walk_(x,y),b,13500,650,size=.78,tall=.08,sx=5.2)
    # flagstones
    r=random.Random(5);ms=[mat('fs%d'%i,c,d,1.5) for i,(c,d) in enumerate((('#ead9b4','#dcc89c'),('#dfcfa8','#cfbb8e'),('#f3e6c6','#e6d4ac')))];put(mesh('fb',[(-14,5.75,.012),(14,5.75,.012),(14,9.0,.012),(-14,9.0,.012)],[(0,1,2,3)],[mat('grt','#a8946a')]))
    for j in range(4):
        x=-12+r.random()
        while x<12:w=r.uniform(.8,1.3);box(w*.96,.76,.05,r.choice(ms),(x+w/2,6.18+.80*j,.03));x+=w
    s1,s2,gl,rf=stm();Y=8.75
    # cloister arcade
    xs=[-8.4,-5.1,-1.8,1.8,5.1,8.4]
    for x in xs:
        box(.52,.52,.36,s2,(x,Y,.18));[cyl(x+dx,Y+dy,.34,.13,2.1,s2,14) for dx,dy in((-.12,-.12),(.12,-.12),(-.12,.12),(.12,.12))];box(.56,.56,.20,s2,(x,Y,2.50))
    for a,c in zip(xs,xs[1:]):arch((a+c)/2,c-a-.42,2.58,s2,Y);
    for i,(a,c) in enumerate(zip(xs,xs[1:])):
        # wall above each arch, cut to the arch line
        w=c-a;n=26;h0=2.58;W2=w-.42;R0=W2*1.05+.24;top=5.6;V=[];F=[]
        for k in range(n+1):
            x=a+w*k/n;u=abs(x-(a+c)/2);d=R0-W2/2-.24+u+.0;z=h0+(math.sqrt(max(0,R0*R0-(R0-.24-W2/2+u)**2)) if (R0-.24-W2/2+u)<R0 else 0);V+=[(x,Y-.12,z),(x,Y-.12,top),(x,Y+.12,z),(x,Y+.12,top)]
        for k in range(n):q=4*k;F+=[(q,q+4,q+5,q+1),(q+2,q+3,q+7,q+6),(q,q+2,q+6,q+4)]
        put(mesh('aw',V,F,[s1]))
    box(17.4,.55,.22,s2,(0,Y,5.65));[box(.5,.4,.5,s2,(q,Y,6.0)) for q in np.arange(-8.4,8.5,.95)]
    for i,x in enumerate(xs):ivy(x,Y-.2,(3.6,4.9,3.0,5.2,3.4,4.6)[i],.20,(260,360,230,380,240,320)[i],40+i)
    # plinth
    box(1.12,.74,.10,s2,(0,7.1,.05));box(.92,.58,.62,s1,(0,7.1,.40));box(1.14,.76,.10,s2,(0,7.1,.74))
    tc=mat('terra','#d8743f','#bf5f30',4)
    for x in(-2.9,2.9,-6.6,6.6):cyl(x,7.9,0,.26,.46,tc,18,.36);put(bush(66,.62,.30,TP,.35,.13,6,80),(x,7.9,.30),x,1.);[put(flower(90+i,q,.32),(x+.1*i-.1,7.75,.72),i,1.2) for i,q in enumerate(('#ff6f91','#ffd23f','#ffffff'))]
    wing(26,6,6.4,-1,33);wing(13,6,5.2,-17,27,.9);wing(13,6,5.2,17.5,27,-.9);path_([(0,y) for y in np.linspace(9.0,29.5,14)],1.5,mat('pth','#ecd9b4','#d6be92',2),.05)
    trees([(-6.6,17),(6.8,18),(-10.5,23),(10.8,23)],b,34,TP,(5.6,7),(50,110));bushes([(-3.2,11.8),(3.2,11.8),(-5.8,12.2),(5.8,12.2)],.95);horizon()
    if not night:far_()
    else:sun(1.5,(.55,.70,1),(.17,.24,.50),1.1);lamp(1.5,5.6,2.7,34,(1,.72,.34),.12);lamp(-1.7,7.8,2.4,20,(1,.72,.34),.12)
def raat():gali(True)
def quad():
    b=lambda x,y:.03*noise.noise(Vector((x*.3,y*.3,2)))
    px=lambda y:3.9+.5*math.sin(y*.3)
    meadow(lambda x,y:(abs(x)<1.7 and 5.5<y<7.6 and R.random()<.55) or abs(x-px(y))<.75 or 12.3<y<13.7,b,13500,620,size=.80,tall=.09,sx=5.3)
    pm=mat('pth','#ecd9b4','#d6be92',2);path_([(px(y),y) for y in np.linspace(-8,26,40)],1.4,pm,.05);path_([(x,13.0) for x in np.linspace(-20,20,20)],1.3,pm,.05)
    rotunda(-.6,34,1.05);wing(17,6,5.8,-17.5,30,.35);wing(17,6,5.8,17.5,30,-.35)
    fl=[flower(80+i,q,.5) for i,q in enumerate(('#ff6f91','#ffd23f','#ffffff','#b98af0'))]
    for _ in range(330):x=R.choice((-1,1))*R.uniform(1.2,7.5);put(R.choice(fl),(x-.6,R.uniform(14.2,15.0),0),R.uniform(0,6),R.uniform(.8,1.3))
    trees([(-6.8,16.5),(7.4,17.5),(-10.5,21),(11,22),(-14,15),(14.5,16)],b,40,TP,(5.6,7.2),(52,110));bushes([(-4.6,15.6),(3.8,15.8),(6.0,15.4),(-8.6,14.9),(9.0,15.2)],1.0)
    ir=mat('irn','#2f4a44')
    for x,y in((-3.4,12.0),(5.6,12.0)):cyl(x,y,0,.05,2.7,ir,10);cyl(x,y,0,.12,.3,ir,10);ball(x,y,2.86,.19,mat('lmpg','#fff6d8','#ffe9b0'));cyl(x,y,3.02,.16,.10,ir,10,.05)
    horizon();far_()
SETS={'gali':gali,'raat':raat,'quad':quad}
