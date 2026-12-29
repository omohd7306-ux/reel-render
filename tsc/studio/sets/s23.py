import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
def far_(e=4.5,c=(1,.94,.82),a=(.60,.74,1),s=1.2):sun(e,c,a,s)
def amb(c,e):ws_=bpy.data.worlds.new('w');sc.world=ws_;ws_.use_nodes=True;b=ws_.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=e
def trail():
    pth=lambda x:7.0+.35*math.sin(x*.45)
    b=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))+(.9*noise.noise(Vector((x*.05,y*.05,4)))*min(1,max(0,(y-15)/10)))
    el=lambda x,y:(x/2.5)**2+((y-6.2)/1.45)**2
    meadow(lambda x,y:abs(y-pth(x))<.78+.12*math.sin(x*2.1) or el(x,y)<1.05 or (abs(x)<1.5 and y<4.8 and R.random()<.55),b,9000,560,size=.68,tall=.05,sx=5.4)
    path_([(x,pth(x)) for x in np.linspace(-30,30,40)],1.75,mat('mud','#b98a56','#94683c',1.6));pebbles(lambda:(R.uniform(-9,9),7.0+R.choice([-1,1])*R.uniform(.55,.95),.02),240,(.02,.06),('#d8c7a8','#a8926e'))
    A=np.linspace(0,6.283,44,endpoint=False);put(mesh('mdp',[(2.6*math.cos(a)*(1+.07*math.sin(a*5)),6.2+1.5*math.sin(a)*(1+.07*math.cos(a*4)),.045) for a in A],[tuple(range(44))],[mat('mud','#b98a56','#94683c',1.6)]))
    with grab() as g:
        rd=mat('barn','#b8392c','#9c2d22',5,(5,1,.4));wt=mat('trim','#f5ecd6');gable(8,6,3.6,2.8,rd,mat('rfb','#6d6157','#574d45',4),wt,door='#f5ecd6',win=(-2.6,2.6));cyl(5.8,1.0,0,1.25,5.6,mat('silo','#c4ccd4','#aab4be',2),20);ball(5.8,1.0,5.6,1.25,mat('silt','#8a97a6'))
    place(g.objs,-5.4,21,.18);fence(-16,11.0,16,11.6,1.0,mat('fw3','#a9845a','#8a6a44',4,(5,1,1)),'rail')
    for x,y in((4.8,15),(6.8,17.2),(8.6,14.6)):ball(x,y,.62,.72,mat('hay','#e2bd55','#c79c38',6,(1,5,1)),.95)
    trees([(3.6,13.6),(9.6,18.5),(-11.5,17),(1.4,25),(14,22),(-1.6,29)],b,46,TP,(6.5,8.5));bushes([(-1.9,9.6),(2.3,9.5),(5.6,12.4),(-6.8,12.2)],1.0);horizon();far_()
def still():
    b=lambda x,y:.06*noise.noise(Vector((x*.3,y*.3,2)))
    meadow(lambda x,y:((x)/2.6)**2+((y-7)/1.5)**2<1 and R.random()<.8,b,9000,300,size=.74,tall=.09,sx=5.4)
    A=np.linspace(0,6.283,40,endpoint=False);put(mesh('dr1',[(2.8*math.cos(a)*(1+.08*math.sin(a*5)),7+1.6*math.sin(a)*(1+.08*math.cos(a*4)),.05) for a in A],[tuple(range(40))],[mat('dirt','#a8804e','#86633a',1.5)]))
    ps=[tree(40+i,10,.30,.46,12,110,1.35,.42,('#3f8a34','#57a53f','#2f7a2c','#74b84a'),1.8) for i in range(4)]
    for j,(x,y) in enumerate(((-3.6,9.5),(3.9,9.8),(-1.4,12.8),(1.9,12.4),(-5.6,12.6),(5.8,13),(-3.5,15.5),(.3,16),(3.9,16),(-7.8,15.5),(7.9,15.8),(-6,19),(-1.6,19.5),(2.4,19.4),(6.4,19.2),(-9.5,12),(10,12.4))):put(ps[j%4],(x,y,-.1),R.uniform(0,6),R.uniform(.9,1.1))
    bushes([(-2.8,9.4),(2.9,9.6),(-.6,11.4),(.9,11.0),(-4.6,8.4),(4.8,8.2),(-1.9,10.6),(2.2,11.4)],1.2,.7);rk=[rock(i,'#8f9284','#6f7264') for i in range(3)];[put(rk[i%3],(x,y,0),i,s) for i,(x,y,s) in enumerate(((-2.4,8.3,.3),(2.5,8.4,.35),(3.4,7.4,.25)))]
    # plank lean-to with jugs and barrels
    pl=[mat('pl%d'%i,a,b_,4,(1,1,6)) for i,(a,b_) in enumerate((('#8a6a48','#6b5036'),('#9a7a56','#7a5e40'),('#7a5c3e','#5e462e')))]
    [box(.23,.06,1.9+.1*(i%3),pl[i%3],(-3.4+.25*i,9.0,.95)) for i in range(7)];box(2.1,1.5,.07,pl[1],(-2.65,8.4,2.02),0,-.22)
    for x,y in((-3.3,8.3),(-2.75,8.5)):cyl(x,y,0,.26,.62,mat('brl','#9a6a42','#7a4f2e',3,(1,1,5)),18,.22)
    horizon();far_(4.0,(1,.90,.70),(.58,.78,.92),1.6)
def swamp():
    b=lambda x,y:.05*noise.noise(Vector((x*.3,y*.3,2)))-(.5*min(1,max(0,(y-10.6)/1.0)) if y>10.6 else 0)
    meadow(lambda x,y:y>10.9 or (abs(y-7.2)<.55 and R.random()<.8),b,9000,460,size=.74,tall=.08,sx=5.4,flc=('#ff9f5f','#ffffff','#ffd23f'),y1=12)
    path_([(x,7.2+.25*math.sin(x*.5)) for x in np.linspace(-30,30,40)],1.2,mat('mud','#a88254','#86643c',1.6));water([(-200,10.9),(200,10.9),(200,200),(-200,200)],-.20,('#4f9a94','#7fbfa8'),'swp',(.4,1.2,1),.7)
    lp=mat('lily','#5fae4a','#4a943a',2);[put(mesh('lp',[(x+r*math.cos(a),y+r*.9*math.sin(a),-.16+.03*(x*7.3%1)) for a in np.linspace(.3,6.0,14)]+[(x,y,-.16+.03*(x*7.3%1))],[tuple(range(15))],[lp])) for x,y,r in [(R.uniform(-12,12),R.uniform(12,24),R.uniform(.25,.6)) for _ in range(60)]]
    # palmettos and cypress-like trees
    V=[];
    def fan(s):
        V=[];F=[]
        for j in range(15):
            a=j*2*math.pi/15;e=.5+.5*((j*7)%5)/5
            for q in np.linspace(-.9,.9,9):
                b0=(.35*math.cos(a),.35*math.sin(a),.3+.55*e);L=.75;d=(math.cos(a+q),math.sin(a+q),.25*e);n=len(V);w=.05;V+=[b0,(b0[0]+L*.5*d[0]-w*d[1],b0[1]+L*.5*d[1]+w*d[0],b0[2]+L*.5*d[2]),(b0[0]+L*d[0],b0[1]+L*d[1],b0[2]+L*d[2]-.12),(b0[0]+L*.5*d[0]+w*d[1],b0[1]+L*.5*d[1]-w*d[0],b0[2]+L*.5*d[2])];F.append((n,n+1,n+2,n+3))
        return mesh('fan',V,F,[mat('fanm','#5fae3f','#7fc850',2)])
    fn=fan(1);[put(fn,(x,y,0),R.uniform(0,6),s) for x,y,s in((-2.6,9.4,1.3),(2.9,9.6,1.45),(-4.6,9.0,1.6),(5.2,9.2,1.5),(-7,9.8,1.6),(7.6,9.9,1.7),(1.5,10.2,1.0),(-1.3,10.3,.9))]
    trees([(-5.4,14),(4.6,15),(-9.5,18),(9.6,17),(.4,22),(-3.5,25),(5.5,26),(-14,22),(14,24)],lambda x,y:-.4,40,TP,(7,9.5));horizon();far_()
def desk():
    wl=mat('pl','#cdbf9a','#bba981',2);wn=mat('wn','#4f6a5a','#435b4d',3);wd=mat('flr','#8f6238','#7a5230',4,(1,6,1));tr=mat('ltr','#6b4326','#54331c',4);box(8,10,.1,wd,(0,2,-.05));box(8,.12,4,wl,(0,6.4,2));[box(.12,10,4,wl,(sx*3.4,2,2)) for sx in(-1,1)];box(8,.16,1.2,wn,(0,6.32,.6));box(8,.2,.09,tr,(0,6.28,1.22));box(8,11,.1,wl,(0,2,4.0))
    # pin board, filing cabinet, window
    box(2.0,.08,1.3,tr,(-.95,6.32,2.35));box(1.86,.10,1.16,mat('crk','#d6ab6e','#c2935a',9),(-.95,6.31,2.35))
    for x,z,c in((-1.6,2.6,'#fffaf0'),(-1.0,2.7,'#ffe9a8'),(-.4,2.5,'#fffaf0'),(-1.35,2.05,'#cfe4f7'),(-.65,2.0,'#fffaf0')):box(.40,.03,.34,mat('pp'+c,c),(x,6.24,z),0,0,R.uniform(-.1,.1));ball(x,6.21,z+.14,.028,mat('pin','#e0303a'))
    for z in(.30,.88,1.46):box(.95,.7,.54,mat('cab','#7a8a6a','#6a7a5c',3),(2.4,5.85,z));box(.26,.05,.06,mat('gd','#d9b64a'),(2.4,5.47,z+.06))
    box(1.25,.10,1.35,tr,(1.35,6.33,2.4));box(1.1,.12,1.2,emit('win','#cfeaff',1.5),(1.35,6.32,2.4));box(1.1,.13,.38,emit('gr','#7fc860',1.05),(1.35,6.31,1.99));box(.05,.16,1.2,tr,(1.35,6.29,2.4));box(1.1,.16,.05,tr,(1.35,6.284,2.4))
    box(2.6,1.05,.09,mat('tb','#a5683c','#8a5230',3,(6,1,1)),(0,4.2,.86));box(2.4,.9,.80,mat('tbb','#7a4a2c','#643a22',3),(0,4.25,.42));cyl(-1.0,4.4,.90,.13,.03,mat('gd','#d9b64a'),16);cyl(-1.0,4.4,.93,.02,.36,mat('gd','#d9b64a'),8);ball(-1.0,4.4,1.34,.17,emit('lmp','#8fe0a0',1.4),.7);box(.5,.36,.10,mat('fl1','#c8a86a'),(.95,4.4,.95),.2);box(.46,.34,.08,mat('fl2','#a8543a'),(.94,4.4,1.04),-.1)
    lamp(0,3.0,3.6,200,(1,.90,.72),.5);lamp(-1,4.2,1.9,30,(1,.88,.6),.2);lamp(1.35,5.4,2.6,50,(.82,.93,1),.4);amb((.78,.76,.82),.62)
SETS={'trail':trail,'still':still,'swamp':swamp,'desk':desk}
