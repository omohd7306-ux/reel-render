import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
import wsets as ws
SEA=('#2f86b8','#4fa9d0')
def sea(z=-9,y0=-200):water([(-600,y0),(600,y0),(600,900),(-600,900)],z,SEA,'sea',(.05,.25,1),.6)
def nogr(f):
    og=ws.ground;ws.ground=lambda *a:None;f();ws.ground=og
STC=(('#c9bfa8','#ada28a'),('#b8ad95','#978c76'),('#d8cfba','#bcb29b'))
def scot(x,y,rz=0,d='#3f7fa5',s=1,c='#f3ead6'):
    st=mat('sw'+c,c,'#d9cdb2',2)
    with grab() as g:gable(6.2,4.4,2.5,2.0,st,mat('sl','#66707c','#4f5863',5,(1,6,1)),mat('trim','#f5ecd6'),door=d,win=(-1.8,1.8),chim=2.2)
    place(g.objs,x,y,rz,s)
def lighthouse(x,y,z=0,s=1):
    with grab() as g:
        w=mat('lw','#faf6ec');r=mat('lr','#d8343a')
        for i in range(5):cyl(0,0,i*1.7,1.25-.12*i,1.7,(w,r)[i%2],20,1.25-.12*(i+1))
        cyl(0,0,8.5,.95,.2,mat('lk','#2b3036'),20);cyl(0,0,8.7,.55,1.0,emit('ll','#ffe9a0',1.5),14);cyl(0,0,9.7,.75,.8,r,16,.05)
    place(g.objs,x,y,0,s,z)
def far_(e=4.7):sun(e,(1,.94,.82),(.60,.74,1),1.2)
def cliff():
    ed=lambda x:13.5+1.6*math.sin(x*.35)+1.0*math.sin(x*.9+1)
    b=lambda x,y:.05*noise.noise(Vector((x*.3,y*.3,2)))-(9.5*min(1,max(0,(y-ed(x))/1.6))**.7 if y>ed(x) else 0)
    ground(150,150,-60,-30,240,240,b,mat('gg','#5aa845','#78c25c',.30));nogr(lambda:meadow(lambda x,y:y>ed(x)-.1,b,8600,720,y1=15,size=.8,tall=.08))
    rk=[rock(i,'#b0a48e','#8a7f6c') for i in range(4)]
    for _ in range(90):x=R.uniform(-22,22);put(R.choice(rk),(x,ed(x)+R.uniform(.0,1.2),b(x,ed(x))-R.uniform(.2,5)),R.uniform(0,6),R.uniform(.5,1.6))
    sea();lighthouse(5.6,12.2);stonewall(-14,11,-4.4,11.8,.75,STC)
    for x,y,s in((-26,60,1),(18,85,1.4),(-6,120,1.8)):
        put(rk[0],(x,y,-9),R.uniform(0,6),9*s);put(rk[1],(x+6*s,y+3,-9.5),R.uniform(0,6),6*s)
    bushes([(-4.6,9.0),(-5.6,7.0),(6.8,8.6)],1.0);scot(-11,13.2,.5,'#d8432f');far_()
def isle():
    def b(x,y):
        a=math.atan2(y-6,x);r=math.hypot((x)/27,(y-6)/15)*(1+.12*math.sin(a*3+1)+.08*math.sin(a*5));return -14+14.5*min(1,max(0,(1.03-r)*9))**.5+(.5*noise.noise(Vector((x*.12,y*.12,3))) if r<.9 else 0)
    ground(80,50,-40,-22,260,180,b,mat('gg','#5aa845','#78c25c',.10));sea()
    ins=lambda x,y:b(x,y)>-.2
    rk=[rock(i,'#b0a48e','#8a7f6c') for i in range(4)];k=0
    while k<150:
        a=R.uniform(0,6.283);r=R.uniform(.97,1.06);x,y=27*r*math.cos(a)/(1+.12*math.sin(a*3+1)+.08*math.sin(a*5)),6+15*r*math.sin(a)/(1+.12*math.sin(a*3+1)+.08*math.sin(a*5));put(R.choice(rk),(x,y,-9+R.uniform(0,6)),R.uniform(0,6),R.uniform(1,3));k+=1
    ts=[tree(i,R.uniform(3.5,4.6),.18,.3,9,80,.8,.34,TP,1.4) for i in range(3)];k=0;H=[(-9,8,.2,'#d8432f'),(-3,10,-.2,'#3f7fa5'),(3,8,.1,'#3f7f5a'),(9,11,.3,'#d9a23a'),(-14,4,.5,'#3f7fa5'),(12,4,-.4,'#d8432f'),(-1,3,0,'#8a4fa5')]
    for x,y,r_,d in H:scot(x,y,r_,d,.62)
    for q in range(8):0
    while k<58:
        x,y=R.uniform(-24,24),R.uniform(-7,19)
        if ins(x,y) and all(math.hypot(x-h[0],y-h[1])>3.2 for h in H) and abs(y-6-1.5*math.sin(x*.25))>1.2:put(R.choice(ts),(x,y,b(x,y)-.1),R.uniform(0,6),R.uniform(.6,1.1));k+=1
        elif k==0:k=0
    V=[(x,6+1.5*math.sin(x*.25)) for x in np.linspace(-20,20,40)];m=mat('dirt','#d9bd8a','#c2a26c',1.2)
    for (x,y) in V:put(mesh('ln',[(x-.9,y-.5,b(x,y)+.10),(x+.9,y-.5,b(x,y)+.10),(x+.9,y+.5,b(x,y)+.10),(x-.9,y+.5,b(x,y)+.10)],[(0,1,2,3)],[m]))
    lighthouse(21,8,b(21,8),.55);fm=mat('fm','#e2c25a','#c9a83e',1,(1,8,1))
    for x,y,w,d in((-15,11,5,4),(6,1,5,3.4),(15,8,3.6,4)):put(mesh('fld',[(x-w/2+w*i/6,y-d/2+d*j/6,b(x-w/2+w*i/6,y-d/2+d*j/6)+.12) for j in range(7) for i in range(7)],[(j*7+i,j*7+i+1,j*7+i+8,j*7+i+7) for j in range(6) for i in range(6)],[fm]))
    for x,y,s in((-60,70,2),(50,90,2.4)):put(rk[0],(x,y,-10),1,9*s)
    far_(4.8)
def vill():
    bad=lambda x,y:abs(y-4.9-.15*math.sin(x))<1.15 or (abs(x)<1.9 and 6<y<8.6 and R.random()<.75)
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))-max(0,y-34)*.35
    meadow(bad,b,8200,560,size=.75,tall=.06,sx=5);path_([(-30,4.9),(-8,4.8),(-3,4.9),(0,4.9),(3,4.9),(8,5),(30,4.9)],2.2,mat('dirt','#d9bd8a','#c2a26c',1.2));pebbles(lambda:(R.uniform(-8,8),R.uniform(3.9,5.9),0),420,(.02,.07),('#d8c7a8','#b8a486'))
    w=mat('wd','#a9743a','#8a5a2c',3,(6,1,1));cr=mat('cork','#d6ab6e','#c2935a',9)
    for x in(-1.45,1.45):box(.13,.13,2.45,w,(x,8.3,1.22))
    box(2.75,.10,1.75,cr,(0,8.28,1.50))
    for z in(.62,2.38):box(2.95,.14,.12,w,(0,8.26,z))
    for x in(-1.42,1.42):box(.12,.14,1.8,w,(x,8.26,1.5))
    V=[(-1.75,7.9,2.55),(1.75,7.9,2.55),(1.75,8.3,2.95),(-1.75,8.3,2.95),(1.75,8.7,2.55),(-1.75,8.7,2.55)];put(mesh('brf',V,[(0,1,2,3),(3,2,4,5),(1,4,2),(0,3,5)],[mat('slate','#66707c','#4f5863',3)]))
    scot(-7.0,15,.35,'#d8432f');scot(7.4,15.5,-.35,'#3f7fa5',1,'#fbe9c6');scot(.8,25,0,'#3f7f5a');stonewall(-14,10.2,-2.6,10.2,.8,STC);stonewall(2.6,10.2,14,10.2,.8,STC)
    trees([(-3.4,13.5),(4.0,20),(-12,19),(12.5,20),(-4,30),(9,30)],b,0,TP,(5.5,7));bushes([(-2.3,9.4),(2.4,9.5),(-4.4,9.4),(4.8,9.4)],1.0);
    for x in(-1.0,-.4,.3,.9):put(flower(9,'#ff7f9a',.42),(x*1.1,7.95,0),x,1.1)
    sea(-7,40);hills(300,16,mat('farhill2','#7fa9b8','#94bac6',.02),4,900);far_()
def green():
    bad=lambda x,y:(abs(x)<1.1 and 5.6<y<7.9 and R.random()<.8)
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))-max(0,y-26)*.4
    meadow(bad,b,8600,640,size=.72,tall=.05,sx=5);w=mat('wd','#a9743a','#8a5a2c',3,(6,1,1));gr=mat('sgreen','#3f5a4a')
    for q in(-.16,0,.16):box(1.9,.14,.05,w,(0,7.3+q,.45))
    for z in(.66,.86):box(1.9,.05,.14,w,(0,7.58,z))
    for q in(-.78,.78):box(.08,.46,.45,gr,(q,7.32,.22));box(.08,.07,1.0,gr,(q,7.60,.50));box(.08,.5,.06,gr,(q,7.3,.68))
    path_([(-20,5.9),(-6,6.0),(-1.5,6.3),(0,6.4),(1.5,6.4),(8,6.0),(20,5.7)],1.1,mat('dirt','#d9bd8a','#c2a26c',1.2));pebbles(lambda:(R.uniform(-6,6),6.3+R.gauss(0,.4),0),260,(.02,.06),('#d8c7a8','#b8a486'))
    ts=tree(3,7.5,.34,.42,17,130,1.5,.42,TP,2.3);put(ts,(2.35,9.2,-.1),.6);stonewall(-16,11.4,16,11.8,.75,STC);bushes([(-2.7,10.4),(-4.6,10.2),(4.9,10.3)],1.0)
    st=mat('chs','#d9ccb0','#bfb193',3);rf=mat('slate','#66707c','#4f5863',3)
    with grab() as g:
        gable(6,4,3,2,st,rf,mat('trim','#f5ecd6'),door='#5a3a24',win=(-1.8,1.8));box(2.4,2.4,7.4,st,(-4.0,0,3.7));V=[(-5.4,-1.4,7.4),(-2.6,-1.4,7.4),(-2.6,1.4,7.4),(-5.4,1.4,7.4),(-4,0,10.4)];put(mesh('sp',V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[rf]));fc=mat('trim','#f5ecd6');put(mesh('ck',[(-4+.8*math.cos(a),-1.23,6.1+.8*math.sin(a)) for a in np.linspace(0,6.283,24,endpoint=False)],[tuple(range(24))[::-1]],[fc]));dk=mat('lk','#2b3036');box(.09,.04,.55,dk,(-4,-1.26,6.35),0,0,.0);box(.09,.04,.42,dk,(-4.13,-1.26,6.24),0,0,-.55)
    place(g.objs,-1.6,21,.1)
    scot(8.5,20,-.3,'#d8432f');trees([(-9,16),(7.0,26),(-12,24),(13,23),(-6,29)],b,0,TP,(5.5,7));sea(-7,34);hills(300,16,mat('farhill2','#7fa9b8','#94bac6',.02),4,900);far_()
def mus():
    wl=mat('pl','#f3e6cc','#e8d8b8',2);wd=mat('flr','#a87a4a','#8f6238',4,(1,6,1));tr=mat('ltr','#7a5434','#64432a',4);box(7,9,.1,wd,(0,0,-.05));box(7,.12,3.6,wl,(0,4.6,1.8));[box(.12,9,3.6,wl,(sx*3.0,0,1.8)) for sx in(-1,1)];box(7,.16,.9,mat('wn','#5f8f7f','#527f70',3),(0,4.52,.45));box(7,.2,.08,tr,(0,4.48,.92));box(7,.2,.14,tr,(0,4.5,3.3))
    [box(.16,9,.9,mat('wn','#5f8f7f'),(sx*2.94,0,.45)) for sx in(-1,1)];box(7,9,.1,wl,(0,0,3.65))
    for x in(-1.6,1.6):box(1.2,.1,1.3,tr,(x,4.5,1.95));box(1.04,.14,1.14,emit('win','#cfeaff',1.6),(x,4.48,1.95));box(.05,.18,1.14,tr,(x,4.46,1.95));box(1.04,.18,.05,tr,(x,4.46,1.95))
    box(1.9,.8,.85,tr,(0,2.7,.425));box(2.0,.9,.08,mat('gd','#d9a63a'),(0,2.7,.88));box(1.7,.62,.04,mat('velv','#a8323a'),(0,2.7,.94))
    for x,y in((-2.3,3.2),(2.3,3.4)):cyl(x,y,0,.25,1.0,mat('ped','#e8dcc4'),16);ball(x,y,1.22,.26,mat('pot','#c8703a','#a85a2c',3),1.2)
    lamp(0,.6,3.2,170,(1,.86,.66),.4);lamp(0,-2.4,2.6,90,(.9,.93,1),.5);lamp(0,2.6,2.6,45,(1,.9,.7),.2)
    ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(.7,.74,.9,1);b.inputs[1].default_value=.6
SETS={'cliff':cliff,'isle':isle,'vill':vill,'green':green,'mus':mus}
