import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
def blade(pts,w,pal=('#6fae3a','#8ac24c')):
    """one giant grass blade with a centre fold"""
    V=[];F=[];C=[];N=[];n=len(pts);c0,c1=np.array(lin(pal[0])),np.array(lin(pal[1]))
    for i,p in enumerate(pts):
        p=np.array(p,float);q=i/(n-1);a=np.array(pts[min(i+1,n-1)],float)-np.array(pts[max(0,i-1)],float);a/=np.linalg.norm(a);s=np.cross(a,[0,-1,0]);s/=np.linalg.norm(s)+1e-9;ww=w*(1-q)**.55*(.7+.5*math.sin(math.pi*min(1,q*1.2)))+.004;f=np.cross(s,a)
        V+=[p-s*ww+f*ww*.35,p,p+s*ww+f*ww*.35];c=c0*(1-q)+c1*q;C+=[(*(c*.85),1),(*(c*1.15),1),(*c,1)];N+=[tuple(f*1-s*.5+np.array([0,0,.4])),tuple(f+np.array([0,0,.4])),tuple(f+s*.5+np.array([0,0,.4]))]
        if i:b=3*i;F+=[(b-3,b-2,b+1,b),(b-2,b-1,b+2,b+1)]
    return mesh('bld',V,F,[mat('leafb','#ffffff',vcol=True,trans=.35)],None,C,N)
def arc(x,y,h,lx,ly,n=14):return [(x+lx*(q**1.8),y+ly*(q**1.8),h*(q-.18*q**3*abs(lx)/max(.1,h))) for q in np.linspace(0,1,n)]
def dune():
    f=lambda x,y:.05*math.sin(y*4.2+x*1.1+3*noise.noise(Vector((x*.35,y*.35,0))))+.25*noise.noise(Vector((x*.12,y*.12,4)))*min(1,max(0,(abs(x)-2)/4))+(max(0,y-14)*.16+1.6*noise.noise(Vector((x*.05,y*.05,2)))*min(1,max(0,(y-12)/10)) if y>12 else 0)-.30*math.exp(-(((x-1.55)/.42)**2+((y-6.4)/.34)**2))
    sd=mat('sand','#e4bf82','#d3a868',.5);ground(150,150,-50,-20,170,170,f,sd);gr=[rock(i,a,b) for i,(a,b) in enumerate((('#f3dcae','#dcb97c'),('#e0b47a','#c4965c'),('#fff0d0','#ecd3a0'),('#c99a6a','#a87a4e')))]
    for _ in range(3400):x,y=R.gauss(0,4.5),R.uniform(-1,17);put(R.choice(gr),(x,y,f(x,y)+.01),R.uniform(0,6),R.uniform(.018,.055))
    for _ in range(46):x,y=R.gauss(0,6),R.uniform(3,20);(math.hypot(x,y-6.6)>1.6 and math.hypot(x-1.55,y-6.4)>.8) and put(R.choice(gr),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.10,.42))
    # hero blade: tip at (0,7.2,2.75)
    P=[(-.55+.55*q**1.5+.10*math.sin(q*3),7.45-.25*q,2.75*q) for q in np.linspace(0,1,18)];put(blade(P,.085))
    k=0
    while k<44:
        x,y=R.gauss(0,5.5),R.uniform(7.6,24)
        if abs(x)<1.0 and y<11 or math.hypot(x-1.55,y-6.4)<1.1:continue
        for _ in range(R.randint(4,8)):h=R.uniform(1.8,6.2);put(blade([(a,b,c+f(x,y)-.05) for a,b,c in arc(x+R.gauss(0,.16),y+R.gauss(0,.16),h,R.gauss(0,.9),R.gauss(0,.5))],R.uniform(.05,.12),R.choice((('#6fae3a','#a3cf5a'),('#5a9a3a','#8ac24c'),('#8fae4a','#d0cf74')))))
        k+=1
    for x,y in((-2.3,6.4),(-2.9,8.2),(2.9,7.9),(3.4,5.6),(-3.6,4.8)):
        for _ in range(5):h=R.uniform(1.6,3.8);put(blade([(a,b,c+f(x,y)-.05) for a,b,c in arc(x+R.gauss(0,.12),y+R.gauss(0,.12),h,(1 if x>0 else -1)*R.uniform(.1,1.),R.gauss(0,.3))],R.uniform(.05,.10)))
    # desert flowers, huge at this scale
    pt=[mat('pt%d'%i,a,b,3) for i,(a,b) in enumerate((('#c77fe0','#a95fc8'),('#ffd23f','#f0b42a'),('#ff9fb5','#f57f9a')))];ct=mat('ctr','#ffcf3f','#e0a020',20);st=mat('stm','#7fae4a','#649238',3)
    def flw(x,y,h,r,m):
        z=f(x,y);V=[];F=[];tx,ty=x+R.uniform(-.3,.3),y+R.uniform(-.2,.1);tube(V,F,[(x,y,z),((x+tx)/2+.05,(y+ty)/2,z+h*.55),(tx,ty,z+h)],[.05,.04,.035],8);put(mesh('fs',V,F,[st],smooth=True));n=9
        for i in range(n):
            a=i*2*math.pi/n;d=np.array([math.cos(a),-.55,math.sin(a)]);d/=np.linalg.norm(d);s=np.array([-math.sin(a),0,math.cos(a)]);o=np.array([tx,ty,z+h]);put(mesh('pe',[o+d*r*.12,o+d*r*.55+s*r*.24,o+d*r*.95+s*r*.16,o+d*r*1.04,o+d*r*.95-s*r*.16,o+d*r*.55-s*r*.24],[(0,1,2,3,4,5)],[m]))
        ball(tx,ty-.06,z+h,r*.26,ct,.7)
    for x,y,h,r,m in((-3.3,9.4,2.7,.62,0),(3.6,10.2,3.4,.7,1),(-1.9,12.5,3.8,.6,2),(2.2,13.5,4.4,.62,0),(-5.2,11.4,3.6,.7,1),(5.6,12.6,4.6,.7,2),(-2.7,3.4,1.3,.36,1),(3.2,3.9,1.5,.40,0),(-.9,17,5.0,.7,1),(4.4,17.5,5.4,.7,0)):flw(x,y,h,r,pt[m])
    hills(80,13,mat('dn1','#ecc98c','#dcb274',.05),5,200,40);hills(150,34,mat('dn2','#cfa58a','#dcb8a0',.03),8,500,80);sun(3.5,(1,.90,.70),(.62,.72,1),1.05)
def nest():
    so=mat('so','#a8713f','#86552c',.9);V=[];F=[];nu,nv=56,30
    for j in range(nv+1):
        for i in range(nu):
            th=2*math.pi*i/nu;ph=math.pi*j/nv;d=np.array([math.sin(ph)*math.cos(th),math.sin(ph)*math.sin(th),math.cos(ph)]);r=1+.10*noise.noise(Vector(d*2.2))+.035*noise.noise(Vector(d*8));V.append((d[0]*3.5*r,5.0+d[1]*6.6*r,1.75+d[2]*2.45*r))
    for j in range(nv):
        for i in range(nu):a=j*nu+i;b=j*nu+(i+1)%nu;F.append((a,a+nu,b+nu,b))
    put(mesh('cav',V,F,[so],smooth=True));ground(60,60,-5,-4,10,16,lambda x,y:-.02+.05*noise.noise(Vector((x*.8,y*.8,1))),mat('sof','#b37c48','#92602f',1.2))
    pb=[rock(i,'#c8965c','#9a6a3a') for i in range(3)]
    for _ in range(300):x,y=R.uniform(-3,3),R.uniform(-.5,9);put(R.choice(pb),(x,y,0),R.uniform(0,6),R.uniform(.02,.09))
    po=mat('pol','#ffc93a','#f0a822',2.2);pg=[rock(20+i,'#ffd658','#f5b52e') for i in range(3)];ball(0,5.9,.72,.86,po,.92)
    for _ in range(300):a,e=R.uniform(0,6.283),R.uniform(-.5,1.5);r=.86;put(R.choice(pg),(r*math.cos(a)*math.cos(e),5.9+r*math.sin(a)*math.cos(e),.72+r*.92*math.sin(e)),R.uniform(0,6),R.uniform(.03,.08))
    hn=mat('hon','#ff9a1f','#ffb73d',.8);put(mesh('hp',[(1.75+.62*math.cos(a)*(1+.1*math.sin(3*a)),5.0+.42*math.sin(a),.05) for a in np.linspace(0,6.283,24,endpoint=False)],[tuple(range(24))],[hn]));put(mesh('hp',[(-1.7+.5*math.cos(a)*(1+.1*math.sin(3*a)),4.8+.34*math.sin(a),.05) for a in np.linspace(0,6.283,24,endpoint=False)],[tuple(range(24))],[hn]))
    rt=mat('rt','#e0c090','#b8905a',6)
    for _ in range(26):
        x,y=R.uniform(-2.6,2.6),R.uniform(3,9.5);z=4.0;V=[];F=[];P=[(x,y,z)]
        for i in range(9):P.append((P[-1][0]+R.gauss(0,.12),P[-1][1]+R.gauss(0,.12),P[-1][2]-R.uniform(.08,.24)))
        tube(V,F,P,list(np.linspace(.035,.006,10)),6);put(mesh('rt',V,F,[rt],smooth=True))
    lamp(0,2.2,3.0,150,(1,.80,.50),.4);lamp(-1.8,4.2,1.6,46,(1,.66,.32),.3);lamp(1.9,6.2,2.4,60,(1,.74,.42),.3);lamp(0,-1.6,2.0,70,(1,.9,.75),.5)
    ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(.8,.6,.45,1);b.inputs[1].default_value=.45
SETS={'dune':dune,'nest':nest}
