import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from wl import *
from wsets import *
bmp=lambda x,y:.04*noise.noise(Vector((x*.3,y*.3,2)))+(.9*noise.noise(Vector((x*.05,y*.05,4)))*min(1,max(0,(abs(x)-8)/10)))
def field():
    meadow(lambda x,y:abs(x)<.35 and y>7,bmp,9000,640,size=.72,tall=.05,sx=5.2);wd=mat('fwood','#b98a55','#96693a',3,(1,1,5));fence(0,7.6,0,30,1.05,wd,'rail')
    P=[(R.gauss(-2.5,.55),R.uniform(7.6,9.4)) for _ in range(30)]+[(R.gauss(2.5,.45),R.uniform(7.8,9.6)) for _ in range(26)]+[(R.gauss(4.3,.45),R.uniform(6.6,8.4)) for _ in range(24)]+[(-1.45+R.gauss(0,.12),7.35+R.gauss(0,.1)) for _ in range(3)]+[(1.5+R.gauss(0,.12),7.45+R.gauss(0,.1)) for _ in range(3)]
    nettles(P,(1.25,2.0));o=lambda x,y,d,c,rz:place(gable(6.4,4.4,2.6,2.0,mat('cw'+c,c),mat('thatch','#d9b45c','#b98f3c',4,(1,1,5)),mat('trim','#f5ecd6'),door=d,win=(-1.9,1.9),chim=2.2),x,y,rz)
    o(-9.5,21,'#3f7fa5','#fbf3dc',.35);o(10,22,'#c8402f','#f7e3c0',-.35)
    for x0,c in((-1,'#e2c25a'),(1,'#8a5f3a')):
        put(mesh('plot',[(x0*(2.0+i*.9),14+j*2.0,.05+bmp(x0*(2.0+i*.9),14+j*2)) for j in range(4) for i in range(7)],[(j*7+i,j*7+i+1,j*7+i+8,j*7+i+7) if x0>0 else (j*7+i+1,j*7+i,j*7+i+7,j*7+i+8) for j in range(3) for i in range(6)],[mat('pl'+c,c,None)]))
    trees([(-5.5,24),(5.2,25),(-14,17),(14,17),(0,33),(-8,34),(8,35)],bmp,50);bushes([(-6.2,12),(6.4,12.4),(-5.4,9.6)],1.1);horizon();sun(4.6,(1,.94,.82),(.60,.74,1),1.2)
def pub():
    bad=lambda x,y:(abs(x)<4.6 and y>11.2 and y<18) or (abs(x-.0)<.6 and y>8.6 and y<12)
    meadow(bad,bmp,8800,460,size=.70,tall=.04,sx=5.2);wl=mat('pw','#fbf3dc','#ece0c0',2);tr=mat('blk','#3a2a20');th=mat('thatch','#d9b45c','#b98f3c',4,(1,1,5));path_([(0,8.4),(0,11.6)],1.2,mat('stp','#cfc8b8','#b3ac9c',2))
    with grab() as g:
        gable(8.6,5,3.1,2.5,wl,th,mat('trim','#f5ecd6'),over=.55,door='#2f6b4a',win=(-2.6,2.6),chim=-3.2)
        for x in(-4.2,-1.5,1.5,4.2):box(.16,.06,3.1,tr,(x,-2.53,1.55))
        for z in(.12,2.6):box(8.6,.06,.16,tr,(0,-2.54,z))
        for x in(-2.6,2.6):box(1.5,.35,.24,mat('fb','#8a5a34'),(x,-2.72,.80));[put(flower(40+k,q,.34),(x+e,-2.74,.86),R.uniform(0,6),.9) for k,(e,q) in enumerate(zip(np.linspace(-.6,.6,7),('#ff5f7f','#ffd23f','#ffffff','#ff9f5a','#ff5f7f','#b98af0','#ffd23f')))]
        for x in(-1.0,1.0):box(.22,.2,.34,emit('lamp','#ffe9a0',1.6),(x,-2.62,2.15))
    place(g.objs,.0,14.4);cyl(3.4,10.4,0,.07,3.1,tr,8);box(1.1,.07,.07,tr,(3.0,10.4,3.0));box(.80,.08,.86,mat('sgn','#2f6b4a'),(2.85,10.4,2.42));box(.70,.10,.76,mat('sg2','#f5ecd6'),(2.85,10.4,2.42));cyl(2.85,10.32,2.14,.11,.34,mat('btl','#3f9a5a'),12);cyl(2.85,10.32,2.48,.045,.18,mat('btl','#3f9a5a'),10)
    w2=mat('wd','#b98548','#96693a',3,(6,1,1))
    for x,y,L in((-3.3,9.4,1.9),(3.6,8.4,1.7)):
        box(L,.75,.06,w2,(x,y,.74));[box(L,.26,.05,w2,(x,y+s*.68,.44)) for s in(-1,1)];[box(.08,1.5,.07,w2,(x+a,y,.40)) for a in(-L*.36,L*.36)];[box(.08,.08,.74,w2,(x+a,y+b,.37)) for a in(-L*.36,L*.36) for b in(-.26,.26)]
    bunting((-6.5,10.6,4.0),(-.3,11.2,3.75),.5);bunting((-.3,11.2,3.75),(6.2,10.4,4.0),.5);[cyl(x,y,0,.05,4.1,mat('pole','#f5ecd6'),8) for x,y in((-6.5,10.6),(6.2,10.4))]
    nettles([(R.gauss(-5.6,.4),R.uniform(8.5,10)) for _ in range(14)]+[(R.gauss(5.8,.4),R.uniform(8.6,10)) for _ in range(12)],(1.0,1.6),4,20)
    trees([(-8,17),(8,17.5),(-11,24),(11.5,24),(-4,27),(5,28),(-15,18),(15,19)],bmp,46);bushes([(-5.2,12),(5.2,12),(-7.2,12.4)],1.1);horizon();sun(4.6,(1,.94,.82),(.60,.74,1),1.2)
def macro():
    f=lambda x,y:.30*noise.noise(Vector((x*.35,y*.35,1)))+.55*max(0,1-abs(x-.10*math.sin(y*.3)-3.1)/.9)*.9+.10*abs(math.sin((x*.55+y*.8)))+.02*y
    ground(110,110,-26,-10,60,70,f,mat('leafs','#3f8f30','#58a83e',.9));gl=mat('spk','#e4f6e0','#c4ecc0',1.2,(1,1,.5),trans=.35);bl=mat('blb','#8fd86a','#a8e688',2);tp=mat('tip','#ffffff')
    def spike(x,y,h,r):
        z=f(x,y);ball(x,y,z+.10*h,r*2.3,bl,1.0);V=[];F=[];lx,ly=R.uniform(-.10,.10)*h,R.uniform(-.06,.06)*h;tube(V,F,[(x,y,z+.15*h),(x+lx*.3,y+ly*.3,z+.45*h),(x+lx*.7,y+ly*.7,z+.78*h),(x+lx,y+ly,z+h)],[r*1.5,r,r*.6,r*.22],12);put(mesh('spk',V,F,[gl],smooth=True));ball(x+lx,y+ly,z+h,r*.42,tp)
    k=0
    while k<150:
        x,y=R.uniform(-16,16),R.uniform(1.5,44)
        if math.hypot(x,(y-6.4))<2.6 or (abs(x)<.9 and y<6):continue
        spike(x,y,R.uniform(1.6,3.2),R.uniform(.07,.12));k+=1
    fz=[grass(i,16,.8,(.10,.24),('#6ab84a','#7cc85a'),.02) for i in range(3)]
    for _ in range(900):x,y=R.uniform(-12,12),R.uniform(-3,26);put(R.choice(fz),(x,y,f(x,y)),R.uniform(0,6),R.uniform(.7,1.2))
    hills(60,14,mat('lh','#4a9a3a','#6abf4c',.06),3,200,40);sun(4.4,(1,.96,.86),(.70,.86,.95),1.3)
SETS={'field':field,'pub':pub,'macro':macro}
