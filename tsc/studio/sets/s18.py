import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
import wsets as ws
def nogr(f):
    og=ws.ground;ws.ground=lambda *a:None;f();ws.ground=og
def far_(e=4.5,c=(1,.94,.82)):sun(e,c,(.60,.74,1),1.2)
def waves(y0=-14,y1=60,flat=None,z0=0,c=('#2f8fc0','#57b4dc')):
    """rolling sea; calm near the action"""
    nx,ny=150,170;V=[];F=[]
    for j in range(ny):
        y=y0+(y1-y0)*(j/(ny-1))**1.25
        for i in range(nx):
            x=-38+76*i/(nx-1);cal=min(1,max(.16,(math.hypot(x,(y-6)*.8)-3)/7));h=.42*math.sin(y*.62+x*.10+.7*math.sin(x*.21))+.22*math.sin(y*1.3-x*.35)+.12*noise.noise(Vector((x*.7,y*.9,1)))
            V.append((x,y,z0+cal*h-.02))
    for j in range(ny-1):
        for i in range(nx-1):a=j*nx+i;F.append((a,a+1,a+nx+1,a+nx))
    put(mesh('wv',V,F,[mat('wv',*c,.8,(.35,1.3,1))],None,None,None,True));water([(-600,y1-2),(600,y1-2),(600,900),(-600,900)],z0-.25,c,'sea2',(.05,.25,1),.6)
    fo=mat('foam','#f4fbff','#cfeaf5',2)
    for _ in range(260):
        x=R.uniform(-30,30);y=R.uniform(-6,46);cal=min(1,max(.16,(math.hypot(x,(y-6)*.8)-3)/7));h=.42*math.sin(y*.62+x*.10+.7*math.sin(x*.21))+.22*math.sin(y*1.3-x*.35)+.12*noise.noise(Vector((x*.7,y*.9,1)))
        if math.hypot(x,y-6)<2.2 or cal*h<.10*cal:continue
        n=12;w=R.uniform(.25,.9)*(1+y*.03);put(mesh('fm',[(x+w*math.cos(a),y+.10*w*math.sin(a)*(1+.4*math.sin(3*a)),z0+cal*h+.05) for a in np.linspace(0,6.283,n,endpoint=False)],[tuple(range(n))],[fo]))
def stac(x,y,s,seed,z=-2.6,g=True):
    n=16;m=9;r_=random.Random(seed);V=[];F=[];mi=[]
    for k in range(m):
        q=k/(m-1);rr=(1.0-.62*q**1.3)*(1+.0*q)
        for i in range(n):a=2*math.pi*i/n;j=1+.28*noise.noise(Vector((math.cos(a)*1.4+seed,math.sin(a)*1.4,q*2.2)));V.append((x+s*rr*j*math.cos(a),y+s*.8*rr*j*math.sin(a),z+s*1.9*q+.12*s*noise.noise(Vector((a,q*5,seed)))))
    for k in range(m-1):
        for i in range(n):F.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i));mi.append(1 if g and k>=m-3 else 0)
    F.append(tuple(range((m-1)*n,m*n)));mi.append(1 if g else 0);put(mesh('st%d'%seed,V,F,[mat('stk','#9a948a','#6f6a62',.8,(1,1,.4)),mat('gst','#6fae55','#8fc070',.6)],mi))
def cott(x,y,rz=0,s=1,door='#c8433a'):
    st=mat('cst','#b9b2a4','#8f897c',4);w2=mat('cw','#efe8d8','#d9cfba',2);th=mat('thc','#c9a85e','#a5843f',7,(1,.3,1));dk=mat('dkc','#3a2618')
    with grab() as g:
        box(4.6,3.0,1.9,st,(0,0,.95));n=14
        V=[];
        for x_ in(-2.55,2.55):
            for i in range(n+1):a=math.pi*i/n;V.append((x_,-1.75*math.cos(a),1.75+1.25*math.sin(a)**.8))
        put(mesh('thr',V,[(i,i+1,n+2+i,n+1+i) for i in range(n)]+[tuple(range(n+1))[::-1],tuple(range(n+1,2*n+2))],[th]))
        for q in(-1.7,-.6,.6,1.7):
            box(.05,.03,.5,mat('rp','#8a6a3a'),(q,-1.72,1.95),0,.25);ball(q,-1.80,1.62,.12,st)
        box(.85,.10,1.55,mat('dr'+door,door),(0,-1.52,.78));box(1.05,.08,1.72,w2,(0,-1.50,.84));[box(.55,.10,.5,mat('gls','#7fa3b5'),(q,-1.52,1.15)) or box(.68,.08,.63,w2,(q,-1.51,1.15)) for q in(-1.45,1.45)];cyl(1.9,0,2.6,.18,.7,st,10)
    place(g.objs,x,y,rz,s)
def cove():
    ed=lambda x:12.4+.8*math.sin(x*.3)+.4*math.sin(x*.9)
    b=lambda x,y:.05*noise.noise(Vector((x*.3,y*.3,2)))-(min(1,max(0,(y-ed(x))/5))*2.2)+9.5*min(1,max(0,(-x-8)/16))**1.4+7*min(1,max(0,(x-10)/18))**1.4*(1 if y<30 else max(0,1-(y-30)/12))
    ground(150,130,-60,-30,240,200,b,mat('gg','#5aa845','#78c25c',.30));nogr(lambda:meadow(lambda x,y:y>ed(x)-.9 or (abs(x)<1.5 and 5.9<y<7.4 and R.random()<.7),b,8600,380,y1=13,size=.68,tall=.05,sx=5))
    sm_=mat('sandy','#e8d5a8','#d4bb86',1.5);V=[];F=[];n=80
    for i in range(n):x=-30+60*i/(n-1);V+=[(x,ed(x)-1.0+.2*math.sin(x*2),b(x,ed(x)-1.0)+.05),(x,ed(x)+.9,b(x,ed(x)+.9)+.06),(x,ed(x)+2.6,b(x,ed(x)+2.6)+.06),(x,ed(x)+4.2,b(x,ed(x)+4.2)+.03)]
    for i in range(n-1):F+=[(i*4+k,i*4+4+k,i*4+5+k,i*4+1+k) for k in range(3)]
    put(mesh('bch',V,F,[sm_]));water([(-600,ed(0)+1),(600,ed(0)+1),(600,900),(-600,900)],-1.35,('#2f8fc0','#57b4dc'),'sea',(.05,.25,1),.6)
    rk=[rock(i,'#a39c92','#7d766c') for i in range(4)];[put(R.choice(rk),(x,ed(x)+R.uniform(-.6,2.6),b(x,ed(x)+1)-.1),R.uniform(0,6),R.uniform(.15,.5)) for x in [R.uniform(-22,22) for _ in range(90)]]
    cott(-4.6,11.6,.35);cott(-9.2,9.0,.7,1,'#3f7fa5');cott(5.6,12.0,-.35,1,'#3f7fa5');cott(10.6,10.0,-.6,1,'#c8433a')
    stonewall(-16,8.0,-3.4,9.4,.7);stonewall(3.6,9.4,16,8.2,.7)
    stac(-13,52,8,3);stac(8,64,10,5);stac(24,80,15,8);stac(-2,95,7,9);stac(-46,90,22,11)
    far_()
def sea():
    waves();stac(-22,75,9,3);stac(14,100,12,5);far_(4.6)
def beach_(snow=False):
    ed=lambda x:8.6+.5*math.sin(x*.35+1)+.25*math.sin(x*1.1)
    b=lambda x,y:.06*noise.noise(Vector((x*.4,y*.4,2)))+.35*max(0,(4.6-y))*.4-max(0,y-ed(x)+1.5)*.10+min(1,max(0,(abs(x)-7)/7))*2.0*max(0,1-max(0,y-7)/5)
    sd=mat('sd2','#d9bf8a','#c4a56c',1.6);ground(120,60,-50,-24,220,150,b,sd);water([(-600,ed(0)-.2),(600,ed(0)-.2),(600,900),(-600,900)],-.10,('#3a9bc8','#6cc4e2'),'sea',(.05,.25,1),.6)
    fo=mat('foam','#ffffff','#dff2fa',2);V=[];n=90
    for i in range(n):x=-24+48*i/(n-1);V+=[(x,ed(x)-.15+.12*math.sin(x*2.3),b(x,ed(x))+.06),(x,ed(x)+.32+.16*math.sin(x*1.7+1),b(x,ed(x)+.3)+.09)]
    put(mesh('swash',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],[fo]))
    gs=[grass(i,60,.24,(.35,.75),('#8fb84f','#a8c865','#6fa03f','#c4cf7a'),.014) for i in range(5)];k=0
    while k<1500:
        x,y=R.uniform(-15,15),R.uniform(-4,8.2)
        if (abs(x)>1.55+abs(y-6)*.18 and noise.noise(Vector((x*.4,y*.4,6)))>-.10):put(R.choice(gs),(x,y,b(x,y)-.02),R.uniform(0,6),R.uniform(.6,1.2))
        k+=1
    pebbles(lambda:(R.gauss(0,3),R.uniform(4.5,8.3),.05),460,(.015,.07),('#c9bca2','#9c9184'));rk=[rock(i,'#8f8a84','#6b675f') for i in range(4)];[put(R.choice(rk),(x,y,b(x,y)),R.uniform(0,6),s) for x,y,s in((-2.6,8.6,.5),(-3.4,8.9,.8),(3.3,9.0,.7),(4.4,8.3,.45),(-1.9,9.4,.3),(2.6,9.8,.4))]
    return b
def bay():
    beach_();h=mat('orkg','#6fae55','#8fc070',.08)
    for x,y,w,z in((-40,75,34,5),(44,95,44,7)):
        n=40;put(mesh('hd%d'%x,[(x+w*math.cos(a),y,-1) for a in np.linspace(0,math.pi,n)]+[(x+w*math.cos(a)*.9,y+6,-1+z*math.sin(a)**.7*(1+.12*math.sin(a*7))) for a in np.linspace(0,math.pi,n)],[(i,i+1,n+i+1,n+i) for i in range(n-1)],[h]))
    cott(-7.4,8.2,.6,.8,'#3f7fa5');far_()
def norw():
    beach_();mt=mat('mtn','#6f86a0','#55697f',.10);sn=mat('snw','#ffffff','#e4eef8',.2);gr=mat('mgr','#4f9a5a','#3f8049',.12)
    for x,y,w,h in((-34,70,24,30),(-6,95,26,40),(26,78,24,33),(52,100,30,44),(-62,95,30,42)):
        n=26;m=10;V=[];F=[];mi=[]
        for k in range(m):
            q=k/(m-1)
            for i in range(n):a=2*math.pi*i/n;r=(1-q)**1.15*(1+.30*noise.noise(Vector((math.cos(a)*1.6+x,math.sin(a)*1.6,q*2.6))));V.append((x+w*r*math.cos(a),y+w*.6*r*math.sin(a),-1+h*q*(1+.10*noise.noise(Vector((a*2,q*4,x))))))
        for k in range(m-1):
            for i in range(n):F.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i));mi.append(1 if k+.9*math.sin(i*2.1)>5.6 else 2 if k<2 else 0)
        put(mesh('mt%d'%x,V,F,[mt,sn,gr],mi))
    red=mat('rcab','#b8392c','#9c2d22',5,(5,1,.4));wt=mat('trim','#f5ecd6');rf=mat('rcr','#4f5863','#3f4751',4)
    for x,y,r_,s in((-6.4,8.0,.5,.75),(6.8,8.6,-.5,.7)):
        with grab() as g:gable(4.2,3.4,2.3,1.6,red,rf,wt,door='#f5ecd6',win=(-1.3,1.3))
        place(g.objs,x,y,r_,s)
    far_(4.5)
SETS={'cove':cove,'sea':sea,'bay':bay,'norw':norw}
