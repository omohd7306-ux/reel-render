import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
import wsets as ws
def nogr(f):
    og=ws.ground;ws.ground=lambda *a:None;f();ws.ground=og
def far_(e=4.5,c=(1,.94,.82)):sun(e,c,(.60,.74,1),1.2)
def amb(c,e):ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=e
def castle(x,y,z=0,s=1,rz=0):
    st=mat('cas','#b5aa98','#978c7a',1.2);rf=mat('casr','#4f6f9a','#3f5a80',3);dk=mat('dk','#3a2f28')
    with grab() as g:
        for tx,ty,r,h in((-4,0,1.4,7),(4,0,1.4,7),(-1.8,3,1.2,9.5),(2.2,3.4,1.1,8.2)):
            cyl(tx,ty,0,r,h,st,18);cyl(tx,ty,h,r*1.18,.5,st,18);cyl(tx,ty,h+.5,r*1.2,2.4,rf,18,.04);[box(.22,.1,.7,dk,(tx,ty-r-.01,h*.6),0) ]
        box(7,1.2,4.6,st,(0,0,2.3));[box(.55,1.3,.6,st,(-3+1.0*i,0,4.9)) for i in range(7)];box(1.7,.2,2.6,dk,(0,-.6,1.3));box(4,3,6,st,(0,3,3))
    place(g.objs,x,y,rz,s,z)
def mead():
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))+(1.6*noise.noise(Vector((x*.05,y*.05,4)))+.05*(y-15))*min(1,max(0,(y-15)/10))
    meadow(lambda x,y:abs(x)<1.4 and 5.9<y<7.4 and R.random()<.7,b,9000,480,size=.70,tall=.06,sx=5.4)
    bg=tree(5,6.2,.34,.36,13,150,1.35,.40,TP,1.9);put(bg,(.95,8.9,-.1),.6)
    castle(-9,44,2.2,1.1,.25);th=mat('tht','#c9a05a','#a5803f',7,(1,.3,1));pw=mat('thw','#efe4c8','#d9cba6',2)
    for x,y,r_,s in((-5.8,17,.3,1),(7.6,19,-.35,1.05),(12,16,-.5,1)):
        with grab() as g:
            cyl(0,0,0,1.9,1.9,pw,20);cyl(0,0,1.8,2.5,2.2,th,20,.10);box(.9,.2,1.5,mat('dr','#7a4a2c'),(0,-1.86,.75))
        place(g.objs,x,y,r_,s,b(x,y)-.05)
    stonewall(-15,12.4,-2.2,13.2,.75);stonewall(2.4,13.2,15,12.4,.75);trees([(-3.4,20),(4.4,22),(-12,20),(14,24),(0,30)],b,46,TP,(6,8));bushes([(-2.7,10.4),(3.9,10.8),(-5.0,11.4),(6.0,11.2)],1.0);horizon();far_()
def shore():
    ed=lambda x:9.6+.5*math.sin(x*.4+1)+.25*math.sin(x*1.1)
    b=lambda x,y:.06*noise.noise(Vector((x*.4,y*.4,2)))-max(0,y-ed(x)+1.0)*.12+min(1,max(0,(abs(x)-6)/6))*2.2*max(0,1-max(0,y-8)/5)
    ground(120,60,-50,-24,220,150,b,mat('sd2','#d9c092','#c2a672',1.6));water([(-600,ed(0)-.4),(600,ed(0)-.4),(600,900),(-600,900)],-.10,('#2f86b8','#62b8d8'),'sea',(.05,.25,1),.6);fo=mat('foam','#ffffff','#dff2fa',2);V=[];n=90
    for i in range(n):x=-24+48*i/(n-1);V+=[(x,ed(x)-.30+.10*math.sin(x*2.3),b(x,ed(x))+.04),(x,ed(x)-.05+.12*math.sin(x*1.7+1),b(x,ed(x)+.1)+.08)]
    put(mesh('swash',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],[fo]))
    gs=[grass(i,60,.24,(.35,.75),('#6fae4a','#8fc860','#559a3a','#b0cf70'),.014) for i in range(5)];k=0
    while k<1500:
        x,y=R.uniform(-15,15),R.uniform(-4,9.0)
        if abs(x)>1.7+max(0,y-5)*.28 and noise.noise(Vector((x*.4,y*.4,6)))>-.20:put(R.choice(gs),(x,y,b(x,y)-.02),R.uniform(0,6),R.uniform(.6,1.2))
        k+=1
    pebbles(lambda:(R.gauss(0,3),R.uniform(4.8,9.0),.05),420,(.015,.07),('#c9bca2','#9c9184'));rk=[rock(i,'#8f8a84','#6b675f') for i in range(4)];[put(R.choice(rk),(x,y,b(x,y)),R.uniform(0,6),s) for x,y,s in((-2.6,9.6,.5),(-3.4,9.9,.8),(3.3,10.0,.7),(4.4,9.3,.45),(2.6,10.8,.4),(-4.6,11,.9))]
    hm=mat('hl','#5aa845','#6fb552',.1);cf=mat('hcl','#9a948a','#706a60',.25,(1,1,.4))
    for x,y,w,d,h in((-26,60,17,12,7),(34,85,24,16,8)):
        n=30;V=[(x+w*math.cos(a)*(1+.14*math.sin(a*4+x)),y+d*math.sin(a),h) for a in np.linspace(0,6.283,n,endpoint=False)];W=[(p[0]+(p[0]-x)*.12,p[1]+(p[1]-y)*.12,-3) for p in V];put(mesh('hl%d'%x,V,[tuple(range(n))],[hm]));put(mesh('hc%d'%x,V+W,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[cf]))
    castle(-25,58,7,1.,.35);far_()
def hall():
    st=[mat('hs%d'%i,a,b,5) for i,(a,b) in enumerate((('#a59a88','#877c6c'),('#b5aa98','#968b79'),('#968b7a','#7a6f60')))];fl=[mat('f%d'%i,a) for i,a in enumerate(('#b0a48e','#998d78'))]
    for i in range(-5,6):
        for j in range(-5,9):box(.88,.88,.08,fl[(i+j)%2],(i*.9,j*.9,-.04))
    box(10,14,.05,mat('und','#6f6456'),(0,1,-.10));z=0;box(9,.2,6,mat('mort','#7d7262'),(0,7.1,3))
    for r_ in range(13):
        x=-4.4+(.4 if r_%2 else 0)
        while x<4.4:w=R.uniform(.7,1.1);box(w-.04,.2,.42,R.choice(st),(x+w/2,6.95,.23+.46*r_));x+=w
    [box(.2,14,6,st[1],(sx*4.3,1,3)) for sx in(-1,1)]
    # banners and window slits
    for x,c,c2 in((-2.7,'#a8263a','#ffd23f'),(2.7,'#2f5fa8','#ffd23f')):
        box(1.1,.05,2.4,mat('bn'+c,c),(x,6.80,3.0));V=[(x-.55,6.80,1.8),(x+.55,6.80,1.8),(x,6.80,1.35)];put(mesh('bt'+c,V,[(0,1,2)],[mat('bn'+c,c)]));box(1.3,.09,.09,mat('gd',c2),(x,6.76,4.22));ball(x,6.74,3.1,.30,mat('gd',c2),1.)
    for x in(-.75,.75):box(.62,.14,2.1,mat('dkw','#4a3a2e'),(x,6.84,3.2));box(.48,.16,1.95,emit('win','#dff0ff',1.7),(x,6.83,3.2));box(.05,.18,1.95,mat('dkw','#4a3a2e'),(x,6.82,3.2));[box(.48,.18,.05,mat('dkw','#4a3a2e'),(x,6.814,3.2+q)) for q in(-.45,.15)]
    wd=mat('tb','#9a6438','#7a4a28',3,(6,1,1));box(3.6,1.05,.10,wd,(0,4.2,.88));[box(.14,.8,.86,wd,(sx*1.5,4.2,.43)) for sx in(-1,1)];box(3.7,1.12,.02,mat('clt','#f6efdc','#e8dcc0',2),(0,4.2,.94));box(3.7,.02,.30,mat('clt','#f6efdc'),(0,3.64,.80))
    for sx in(-1,1):
        cyl(sx*3.4,5.6,0,.05,1.7,mat('ir','#2f3338'),8);ball(sx*3.4,5.6,1.86,.15,emit('fl','#ffb040',5),1.5)
    lamp(-3.2,5.0,2.2,70,(1,.62,.28),.3);lamp(3.2,5.0,2.2,70,(1,.62,.28),.3);lamp(0,.8,4.4,300,(1,.88,.70),.7);lamp(0,5.8,3.2,50,(.80,.90,1),.5);amb((.76,.74,.80),.62)
def arctic():
    """ledge at z about 1.9 near (0,6.6); cliff falls to a mossy slope on the right at z 0"""
    b=lambda x,y:.05*noise.noise(Vector((x*.4,y*.4,2)))-max(0,y-12)*.10
    ground(120,60,-50,-24,220,150,b,mat('moss','#7fae5a','#9cc070',.6));gs=[grass(i,46,.24,(.10,.30),('#8fbf5a','#b0cf70','#6fa04a','#c9c060'),.016) for i in range(4)]
    for _ in range(1300):x,y=R.uniform(-12,14),R.uniform(-2,12.4);put(R.choice(gs),(x,y,b(x,y)),R.uniform(0,6),R.uniform(.8,1.4))
    fm=[flower(i,c,.14) for i,c in enumerate(('#ffffff','#ffb0d0','#ffe05f'))];[put(R.choice(fm),(R.uniform(-9,12),R.uniform(0,12),0),0,R.uniform(.8,1.3)) for _ in range(260)]
    rk=[rock(i,'#a49c92','#7a7268') for i in range(5)]
    # the cliff: stacked columns on the left
    cm=mat('clf','#a0968a','#736a60',.9,(1,1,.35));tp=mat('clt2','#8fb866','#a8c87a',1.2)
    for i in range(12):
        for j in range(6):
            x=-6.6+.62*i;y=6.0+.62*j+.2*(i%2)
            if x>.62+.10*j:continue
            h=1.84+.05*math.sin(i*2.1+j)+(max(0,j-1.6)*1.15 if True else 0)+max(0,(-1.5-x))*.35*(j>0);n=6;V=[(x+.37*math.cos(a),y+.37*math.sin(a),z) for z in(-.2,h) for a in np.linspace(.3,6.583,n,endpoint=False)];put(mesh('col',V,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n,2*n))],[cm,tp],[0]*n+[1]))
    for x,y,s in((1.3,7.6,.45),(1.05,5.6,.30),(2.6,8.6,.6),(3.8,9.4,.9),(5.2,8.0,.4),(-.2,5.3,.28),(4.6,5.2,.22)):put(R.choice(rk),(x,y,0),R.uniform(0,6),s)
    water([(-600,14),(600,14),(600,900),(-600,900)],-.55,('#2f7fb0','#6fbcd8'),'sea',(.05,.25,1),.6)
    mt=mat('mtn','#7f95ae','#5f758f',.10);sn=mat('snw','#ffffff','#e4eef8',.2);ic=mat('ice','#eef8ff','#c8e4f4',.6)
    for x,y,w,h in((-34,90,26,30),(-4,120,30,38),(28,95,26,28),(60,120,34,40),(-68,120,32,36)):
        n=26;m=10;V=[];F=[];mi=[]
        for k in range(m):
            q=k/(m-1)
            for i in range(n):a=2*math.pi*i/n;r=(1-q)**1.1*(1+.30*noise.noise(Vector((math.cos(a)*1.6+x,math.sin(a)*1.6,q*2.6))));V.append((x+w*r*math.cos(a),y+w*.6*r*math.sin(a),-1+h*q*(1+.10*noise.noise(Vector((a*2,q*4,x))))))
        for k in range(m-1):
            for i in range(n):F.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i));mi.append(1 if k+.9*math.sin(i*2.1)>3.4 else 0)
        put(mesh('mt%d'%x,V,F,[mt,sn],mi))
    for x,y,s in((8,34,1.6),(-6,44,2.2),(17,52,2.6),(2,60,1.8)):n=8;V=[(x+s*(1.4+.4*math.sin(i*3+x))*math.cos(i*.785),y+s*math.sin(i*.785),z) for z in(-.6,.9*s) for i in range(n)];V=[(p[0]*(1) if i<n else x+(p[0]-x)*.55,p[1] if i<n else y+(p[1]-y)*.55,p[2]+(.4*s*math.sin(i*2.7) if i>=n else 0)) for i,p in enumerate(V)];put(mesh('ib%d'%x,V,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n,2*n))],[ic]))
    far_(4.3,(1,.95,.88))
SETS={'mead':mead,'shore':shore,'hall':hall,'arctic':arctic}
