import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
def amb(c,e):ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=e
def blade(pts,w,pal):
    V=[];F=[];C=[];N=[];n=len(pts);c0,c1=np.array(lin(pal[0])),np.array(lin(pal[1]))
    for i,p in enumerate(pts):
        p=np.array(p,float);q=i/(n-1);a=np.array(pts[min(i+1,n-1)],float)-np.array(pts[max(0,i-1)],float);a/=np.linalg.norm(a);s=np.cross(a,[0,-1,0]);s/=np.linalg.norm(s)+1e-9;ww=w*(1-q)**.55*(.7+.5*math.sin(math.pi*min(1,q*1.2)))+.004;f=np.cross(s,a)
        V+=[p-s*ww+f*ww*.35,p,p+s*ww+f*ww*.35];c=c0*(1-q)+c1*q;C+=[(*(c*.85),1),(*(c*1.15),1),(*c,1)];N+=[tuple(f*1-s*.5+np.array([0,0,.4])),tuple(f+np.array([0,0,.4])),tuple(f+s*.5+np.array([0,0,.4]))]
        if i:b=3*i;F+=[(b-3,b-2,b+1,b),(b-2,b-1,b+2,b+1)]
    return mesh('bld',V,F,[mat('leafb','#ffffff',vcol=True,trans=.35)],None,C,N)
def arc(x,y,h,lx,ly,n=12):return [(x+lx*(q**1.8),y+ly*(q**1.8),h*(q-.18*q**3*abs(lx)/max(.1,h))) for q in np.linspace(0,1,n)]
PG=(('#3f9a2c','#8ad24a'),('#358a2a','#6fc23c'),('#5aa832','#b4dc58'),('#4a9a34','#d8d468'))
def sav():
    MX,MY=1.6,14.6
    f=lambda x,y:.03*noise.noise(Vector((x*.7,y*.7,0)))+.35*noise.noise(Vector((x*.13,y*.13,4)))*min(1,max(0,(abs(x)-2.2)/4))+(1.4*noise.noise(Vector((x*.05,y*.05,2)))*min(1,max(0,(y-22)/10)))
    ground(170,170,-60,-22,170,170,f,mat('soil','#d09a5c','#b97f45',.7));gr=[rock(i,a,b) for i,(a,b) in enumerate((('#e4bf8a','#c79a62'),('#b98556','#98683e'),('#f0d8ac','#d6b67e')))]
    tr=lambda x,y:abs(x-.25*math.sin(y*.5))<1.75 or math.hypot(x-MX,y-MY)<3.1 or (abs(x)<2.4 and 7.6<y<11.6)
    for _ in range(1500):x,y=R.gauss(0,2.6),R.uniform(-2,14);put(R.choice(gr),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.015,.06))
    for _ in range(26):x,y=R.gauss(0,6),R.uniform(2,20);tr(x,y) or put(R.choice(gr),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.15,.5))
    # carpet of short blades, then giant grass
    g1=[grass(i,16,.34,(.16,.42),('#4fae35','#3c9628','#74c844','#9ad455'),.030) for i in range(6)];g2=[grass(20+i,12,.36,(.5,1.1),('#4aa632','#378c26','#6cc040','#a6d85a'),.045) for i in range(6)];k=0
    while k<5200:
        x,y=R.gauss(0,5.5),R.uniform(-3,26);k+=1
        e=abs(x-.25*math.sin(y*.5))
        if tr(x,y):
            if e>1.15 and math.hypot(x-MX,y-MY)>2.8 and R.random()<.5 or R.random()<.14:put(R.choice(g1),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.35,.7))
            continue
        put(R.choice(g1 if R.random()<.55 else g2),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.7,1.25))
    G_=[]
    for i in range(16):
        n0=set(sc.collection.objects);h=R.uniform(2.2,6.4);G_.append(blade(arc(0,0,h,R.gauss(0,.9),R.gauss(0,.5)),R.uniform(.06,.13),PG[i%4]))
    k=0
    while k<430:
        x,y=R.gauss(0,6.5),R.uniform(1.5,30)
        if tr(x,y) or (abs(x)<3.4 and y<4.8) or (-5.2<x<1 and 9<y<18 and R.random()<.8):continue
        for _ in range(R.randint(2,5)):put(R.choice(G_),(x+R.gauss(0,.16),y+R.gauss(0,.16),f(x,y)-.05),R.uniform(0,6),R.uniform(.7,1.15))
        k+=1
    pt=[mat('pt%d'%i,a,b,3) for i,(a,b) in enumerate((('#c77fe0','#a95fc8'),('#ffd23f','#f0b42a'),('#ff9fb5','#f57f9a')))];ct=mat('ctr','#ffcf3f','#e0a020',20);st=mat('stm','#6fb045','#549232',3)
    for x,y,h,r,mi in((-2.7,7.6,2.5,.52,0),(2.9,8.0,2.9,.56,1),(-3.2,10.6,3.6,.6,2),(-2.2,4.6,1.4,.34,1),(2.5,5.0,1.6,.38,0),(5.2,11,3.8,.66,2),(-5.4,9.4,3.4,.62,1),(-6.2,14,4.6,.7,0),(6.4,16,5.0,.7,1)):
        z=f(x,y);V=[];F=[];tx,ty=x+R.uniform(-.3,.3),y+R.uniform(-.2,.1);tube(V,F,[(x,y,z),((x+tx)/2+.05,(y+ty)/2,z+h*.55),(tx,ty,z+h)],[.05,.04,.035],8);put(mesh('fs',V,F,[st],smooth=True));n=9
        for i in range(n):
            a=i*2*math.pi/n;d=np.array([math.cos(a),-.55,math.sin(a)]);d/=np.linalg.norm(d);s=np.array([-math.sin(a),0,math.cos(a)]);o=np.array([tx,ty,z+h]);put(mesh('pe',[o+d*r*.12,o+d*r*.55+s*r*.24,o+d*r*.95+s*r*.16,o+d*r*1.04,o+d*r*.95-s*r*.16,o+d*r*.55-s*r*.24],[(0,1,2,3,4,5)],[pt[mi]]))
        ball(tx,ty-.06,z+h,r*.26,ct,.7)
    # termite mound
    mm=mat('mnd','#cf7a3c','#a85a28',1.1);V=[];F=[];nu,nv=64,44;H=6.2
    for j in range(nv+1):
        q=j/nv
        for i in range(nu):
            a=2*math.pi*i/nu;r=2.55*(1-q)**.72*(1+.16*math.sin(a*5+q*3)+.22*noise.noise(Vector((math.cos(a)*1.4,math.sin(a)*1.4,q*4))))+.02;V.append((MX+r*math.cos(a)+.25*math.sin(q*4),MY+r*math.sin(a),-.1+H*q+.10*noise.noise(Vector((a*2,q*6,1)))))
    for j in range(nv):
        for i in range(nu):a=j*nu+i;b=j*nu+(i+1)%nu;F.append((a,b,b+nu,a+nu))
    put(mesh('mnd',V,F,[mm],smooth=True))
    for ox,h,r in((-1.35,3.0,.95),(1.6,3.6,1.0)):
        V=[];F=[]
        for j in range(25):
            q=j/24
            for i in range(32):a=2*math.pi*i/32;rr=r*(1-q)**.7*(1+.2*noise.noise(Vector((math.cos(a)*1.5+ox,math.sin(a)*1.5,q*4))))+.02;V.append((MX+ox+rr*math.cos(a),MY-.7+rr*math.sin(a),-.1+h*q))
        for j in range(24):
            for i in range(32):a=j*32+i;b=j*32+(i+1)%32;F.append((a,b,b+32,a+32))
        put(mesh('mnd2',V,F,[mm],smooth=True))
    dk=mat('hole','#3a1c10');
    for hx,hz,hr in((-.55,.62,.50),(.75,1.7,.30),(-.35,2.5,.24),(.35,3.5,.18)):
        y=MY-2.62*(1-max(0,(hz+.1)/H))**.72*1.05-.05;put(mesh('ho',[(MX+hx+hr*math.cos(a),y-.05+.14*math.sin(a)*(hz>1)*0,hz+hr*1.05*math.sin(a)) for a in np.linspace(0,6.283,24,endpoint=False)],[tuple(range(24))],[dk]))
    # flat-topped acacias
    ts=[tree(i,5.5,.20,.62,12,120,1.25,.42,['#4f9a3a','#3c842c','#6cb548'],3.2) for i in range(3)]
    for x,y,s in((-13,34,1.5),(9,40,1.7),(-2,52,1.8),(22,48,2.0),(-26,50,2.0),(4,75,2.),(-14,80,2.2),(34,80,2.3),(-40,85,2.4)):put(R.choice(ts),(x,y,f(x,y)-.1),R.uniform(0,6),(s*1.25,s*1.25,s*.72))
    hills(110,14,mat('farhill','#8fb85a','#a8c86c',.05),2,300,60);hills(200,38,mat('farhill2','#7f9fb5','#98b4c2',.02),4,500,90);sun(4.6,(1,.92,.74),(.62,.74,1),1.2)
def nest():
    so=mat('so','#b57d48','#93622f',.9);V=[];F=[];nu,nv=64,34
    for j in range(nv+1):
        for i in range(nu):th=2*math.pi*i/nu;ph=math.pi*j/nv;d=np.array([math.sin(ph)*math.cos(th),math.sin(ph)*math.sin(th),math.cos(ph)]);r=1+.10*noise.noise(Vector(d*2.2))+.035*noise.noise(Vector(d*8));V.append((d[0]*3.7*r,5.0+d[1]*7.0*r,1.75+d[2]*2.45*r))
    for j in range(nv):
        for i in range(nu):a=j*nu+i;b=j*nu+(i+1)%nu;F.append((a,a+nu,b+nu,b))
    put(mesh('cav',V,F,[so],smooth=True));ground(60,60,-5,-4,10,16,lambda x,y:-.02+.04*noise.noise(Vector((x*.8,y*.8,1))),mat('sof','#c98f56','#a8713a',1.2));pb=[rock(i,'#d8a468','#ab7842') for i in range(3)]
    for _ in range(320):x,y=R.uniform(-3,3),R.uniform(-.5,9.5);put(R.choice(pb),(x,y,0),R.uniform(0,6),R.uniform(.015,.07))
    # leaf beds along the walls
    lf=mat('lfb','#6fc24a','#4fa034',4);lv=mat('lfv','#a6dc7a');wd=mat('twg','#9a6a3c','#7a4f2a',5)
    def bed(x,y,rz=0,s=1):
        with grab() as g:
            n=18;V=[(0,0,.36)]
            for i in range(n):a=2*math.pi*i/n;V.append((.78*math.cos(a)*(1+.12*math.cos(a)),.34*math.sin(a),.36+.10*abs(math.sin(a))+.10*max(0,math.cos(a))**3))
            put(mesh('lb',V,[(0,1+i,1+(i+1)%n) for i in range(n)],[lf]));box(1.45,.025,.02,lv,(0,0,.375));[cyl(sx*.52,sy*.20,0,.035,.40,wd,6) for sx in(-1,1) for sy in(-1,1)];ball(.58,0,.45,.13,mat('plw','#fff4dc','#ecdcb8',4),.55)
        place(g.objs,x,y,rz,s)
    for x,y,rz in((-1.95,6.9,.25),(1.95,6.9,-.25+math.pi),(-1.05,8.6,.1),(1.15,8.6,math.pi-.1),(-2.4,4.7,.5)):bed(x,y,rz)
    bed(0,5.0,0,1.08)
    # shelf with drops of medicine, sign wall
    box(1.5,.28,.06,wd,(0,9.9,1.55));[ball(-.55+.28*j,9.86,1.69,.10,emit('md%d'%(j%3),('#6fe0ff','#ffd23f','#ff9fc0')[j%3],.9),1.2) for j in range(5)]
    cp=emit('cap','#ffdf9a',2.0);st=mat('mst','#fff1d6')
    for x,y,s in((-2.75,5.8,1.1),(2.75,5.9,1.15),(-2.2,8.4,1.),(2.35,8.5,1.),(-2.9,3.5,.9),(2.9,3.4,.9)):cyl(x,y,0,.07*s,.75*s,st,10);ball(x,y,.78*s,.27*s,cp,.65);lamp(x*.9,y-.3,1.15*s,42*s,(1,.78,.46),.25)
    rt=mat('rt','#e0c090','#b8905a',6)
    for _ in range(22):
        x,y=R.uniform(-2.8,2.8),R.uniform(4,10);z=4.0;V=[];F=[];P=[(x,y,z)]
        for i in range(8):P.append((P[-1][0]+R.gauss(0,.12),P[-1][1]+R.gauss(0,.12),P[-1][2]-R.uniform(.06,.18)))
        tube(V,F,P,list(np.linspace(.035,.006,9)),6);put(mesh('rt',V,F,[rt],smooth=True))
    lamp(0,1.6,3.0,170,(1,.86,.62),.5);lamp(0,7.4,3.1,95,(1,.84,.56),.4);lamp(0,-1.6,2.0,80,(1,.92,.8),.5);amb((.95,.80,.66),.72)
SETS={'sav':sav,'nest':nest}
