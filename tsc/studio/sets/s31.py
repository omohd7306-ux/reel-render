import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H0,'..','eng'))
from wl import *
from wsets import *
def far_(e=4.5,c=(1,.94,.82)):sun(e,c,(.60,.74,1),1.2)
def amb(c,e):ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=e
def snowcone(x,y,H,rb,rt):
    V=[];F=[];C=[];nu,nv=72,30;sn=np.array(lin('#ffffff'));bl=np.array(lin('#4a689f'));gr=np.array(lin('#5f9a78'))
    for j in range(nv+1):
        q=j/nv;r=rt+(rb-rt)*(1-q)**2.1
        for i in range(nu):
            a=2*math.pi*i/nu;n=noise.noise(Vector((math.cos(a)*3,math.sin(a)*3,q*3)));V.append((x+r*(1+.05*n)*math.cos(a),y+r*(1+.05*n)*math.sin(a),-6+H*q+(1.2*math.sin(a*7)*(q>.98))));sl=.76+.07*math.sin(a*11)+.05*math.sin(a*23+2);w=min(1,max(0,(q-sl)/.02));g=min(1,max(0,(.30-q)/.25));c=(bl*(1-g)+gr*g)*(1-w)+sn*w;C.append((*c,1))
    for j in range(nv):
        for i in range(nu):a=j*nu+i;b=j*nu+(i+1)%nu;F.append((a,b,b+nu,a+nu))
    put(mesh('fuji',V,F,[mat('fujim','#ffffff',vcol=True)],None,C,None,True))
def hill():
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))+(2.2*noise.noise(Vector((x*.045,y*.045,4)))+.07*(y-15))*min(1,max(0,(y-15)/12))
    meadow(lambda x,y:(abs(x)<1.7 and 5.7<y<7.6 and R.random()<.45),b,12800,760,size=.80,tall=.12,sx=5.2)
    fence(-14,14.2,14,14.2,1.05,mat('rf','#c9a06a','#a87f4c',3,(1,1,5)),'rail')
    # terraces on the hillside: bands of rice green
    tg=[mat('tg%d'%i,a,c,.4) for i,(a,c) in enumerate((('#9ade5c','#84cc4a'),('#6cc24a','#5ab03c'),('#b4e66e','#9cd658')))]
    for k in range(9):
        y=30+3.2*k;z=1.4+1.25*k;V=[];n=50
        for i in range(n):x=-34+68*i/(n-1);yy=y+2.0*math.sin(x*.14+k*.5);V+=[(x,yy,z-1.5),(x,yy+.05,z),(x,yy+4.4,z+.04)]
        F=[]
        for i in range(n-1):a=3*i;F+=[(a,a+3,a+4,a+1),(a+1,a+4,a+5,a+2)]
        put(mesh('tr',V,F,[tg[k%3]],[0]*len(F),None,None,False))
    # farmhouse with dark tiles and a little red gate
    with grab() as g:
        wl_=mat('jw','#fff4de','#efe0c2',2);wd=mat('jwd','#7a4f2e','#5e3a20',4,(1,1,4));rf=mat('jrf','#4f6478','#3d5062',5);box(6.0,4,2.5,wl_,(0,0,1.25));[box(.16,.10,2.5,wd,(q,-2.02,1.25)) for q in(-2.95,-1.5,0,1.5,2.95)];box(6.1,.12,.18,wd,(0,-2.02,2.42));box(1.35,.08,1.95,mat('sho','#fffaf0'),(-.75,-2.04,1.0));[box(.04,.1,1.95,wd,(-.75+q,-2.06,1.0)) for q in(-.45,0,.45)];[box(1.35,.1,.04,wd,(-.75,-2.06,q)) for q in(.5,1.0,1.5)];box(1.2,.08,.9,mat('sho','#fffaf0'),(.75,-2.04,1.5));[box(.04,.1,.9,wd,(.75+q,-2.06,1.5)) for q in(-.3,0,.3)]
        for sd in(-1,1):
            V=[]
            for i in range(9):
                q=i/8;y_=sd*(3.0*(1-q));z_=2.45+1.75*q-.35*math.sin(q*math.pi);V+=[(-3.7+.15*q,y_,z_),(3.7-.15*q,y_,z_)]
            put(mesh('jr',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)],[rf]))
        box(7.4,.3,.22,rf,(0,0,4.28))
    place(g.objs,-5.6,21,.22,1.05,b(-5.6,21)-.1)
    rd=mat('tor','#e8432f','#cf3524',4);tx,ty=5.4,17.6;tz=b(tx,ty);[cyl(tx+q,ty,tz-.1,.11,2.5,rd,12) for q in(-.95,.95)];box(2.9,.22,.20,rd,(tx,ty,tz+2.45));box(3.2,.30,.12,mat('tok','#2f3440'),(tx,ty,tz+2.61));box(2.3,.14,.15,rd,(tx,ty,tz+2.0))
    PK=['#ffb3cf','#ff9cc0','#ffd0e2','#f78fb5','#ffe3ee'];ps=[tree(200+i,5.0,.26,.34,14,120,1.25,.30,PK,2.4) for i in range(2)];[put(ps[i%2],(x,y,b(x,y)-.1),i,s) for i,(x,y,s) in enumerate(((3.6,20.5,1.0),(8.4,18.5,1.1),(-10.5,18,1.0)))]
    trees([(-8.6,17),(10.8,20),(-13,22),(14,24),(1.4,24)],b,30,TP,(6,7.6),(62,110));hills(105,24,mat('farhill','#6fbf5a','#8fd070',.05),2,400);snowcone(-18,330,118,170,14);hills(200,26,mat('farhill2','#7fb0a0','#98c4b4',.02),4,600);far_()
def stage_():
    wd=mat('stw','#c98a4e','#a86c38',3,(8,1,1));box(12,7,1.2,wd,(0,8.6,-.60));put(mesh('fl',[(-8,-6,-.9),(8,-6,-.9),(8,5.2,-.9),(-8,5.2,-.9)],[(0,1,2,3)],[mat('car','#8f2f4a','#7a2740',2)]))
    cu=mat('cur','#d8354f','#b8263e',1);V=[];F=[];n=240
    for i in range(n):x=-7+14*i/(n-1);y=11.4+.28*math.sin(x*5.2)+.08*math.sin(x*11);V+=[(x,y,-.2),(x,y,9.0)]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)];put(mesh('cu',V,F,[cu],smooth=True))
    for sd in(-1,1):
        V=[]
        for i in range(60):q=i/59;x=sd*(2.3+2.4*q);y=9.2+.22*math.sin(q*30);V+=[(x,y,-.1),(sd*(1.6+3.1*q),y,9.0)]
        put(mesh('cs',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(59)],[cu],smooth=True))
    gd=mat('gold','#ffd23f','#e8b02e',6);[ball(q,5.25,-.06,.085,emit('blb','#fff0b0',2.4)) for q in np.arange(-3.2,3.3,.42)];box(9,.10,.22,gd,(0,5.18,-.30))
    # crowd from behind
    cw=[mat('cw%d'%i,c) for i,c in enumerate(('#4f7fd0','#d8783a','#4fae6a','#b06ad0','#e8c23a','#d8d8e0'))];hr=[mat('hr%d'%i,c) for i,c in enumerate(('#2a1d17','#5a351f','#8a4b25','#d8a860'))]
    for j in range(3):
        for x in np.arange(-3.6,3.7,.78):q=x+R.uniform(-.1,.1)+.35*(j%2);y=3.9-1.15*j;ball(q,y,-.75,.32,R.choice(cw),1.2);ball(q,y,-.22,.21,R.choice(hr))
    lamp(0,3.2,4.6,520,(1,.94,.80),.5);lamp(-2.6,5.4,4.2,240,(1,.86,.66),.4);lamp(2.6,5.4,4.2,240,(1,.86,.66),.4);lamp(0,9.4,3.6,130,(1,.8,.7),.5);amb((1,.80,.74),.45)
SETS={'hill':hill,'stage':stage_}
