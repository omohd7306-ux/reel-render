# what the characters do. stage(s,f) is called for every frame and returns the list of things to draw (runs inside comp.py)
exec(open(E_+'/stkit3.py').read())
for _i in range(7,21):exec('from props%d import *'%_i)
sys.path.insert(0,os.path.join(D,'..'));from sets import light
SHAFT=()                     # sets with sun rays
FADE=('end',)                # scenes that fade in instead of a hard cut (use at a change of place or time)
SHAKE=[(2.2,6),(5.9,9)]      # (voice second, pixels) camera bumps on impacts
rig.LK.update({              # clothes: top/top2 coat, leg or skirt, hair, shoe, hat (None cap bowler top straw boater safari bonnet tric wigk wigq), must moustache 0..1.2, vest, apron, glass, fat, female
'grd':dict(top='#2f4a8a',top2='#1f3368',leg='#26324a',hair='#6b3a22',shoe='#17120f',hat='bowler',hc='#262b38',must=0,vest='#ffffff'),
'grd2':dict(top='#2f4a8a',top2='#1f3368',leg='#26324a',hair='#c4752e',shoe='#17120f',hat='bowler',hc='#262b38',must=.9,vest='#ffffff')})
w_=math.sin
ATT={'l':(.24,.02,.62),'r':(.24,.02,.62)};SAL={'l':(.24,.02,.62),'r':(.20,.16,1.44)}      # attention, salute
def Peng(K,x,y,S=.62,tol=.6,**k):t=K.t;K.X(x,y,0,lambda c:penguin(c,S,t,**k),tol=tol,sh=1,ext=(-.8,.8,-.1,1.4))
def twk(K,x,y,z,r=.6,n=5,s=1.5):[K.X(x+r*math.cos(.5+j*6.283/n),y,z+r*.8*math.sin(.5+j*6.283/n),lambda c,j=j:spark(c,s*abs(w_(K.v*6+j*1.4)),'#fff6b0'),tol=3.) for j in range(n)]
def stage(s,f):
    t=f/FPS;v=t*SP;i=s.id;L=[];GL.clear();K=Kit(L,t,v)      # v = voice second, t = video second
    if i=='hook':
        x=-1.5+1.5*sm(U(v,0,1.9));go=v<1.8
        Peng(K,x,6.8,.66,d=.7 if go else 0,ph=v*11,w=1 if go else 0,medals=4,hat='cap',expr='smug' if v<2.7 else 'happy',arms=.25*(v>2.2),seed=1)
        for j,q in enumerate((-1.25,-.42,.42,1.25)):K.Q('grd' if j%2 else 'grd2',q,8.7,180,expr='calm' if v<2.2 else 'shock' if j==1 else 'happy',arms=ATT,seed=j,tol=.4)
        v>2.2 and twk(K,.0,6.5,.75,.75)
    elif i=='salami':
        up=v>5.85
        Peng(K,.0,6.8,.66,medals=4,hat='cap',expr='smug',salute=sm(U(v,6.35,6.65)),seed=1,jump=.05*hopz(U(v,6.35,6.65),1))
        for j,(x,y) in enumerate(((-1.15,7.4),(1.15,7.4),(-1.0,8.8),(1.0,8.8),(-.9,10.2),(.9,10.2))):K.Q('grd' if j%2 else 'grd2',x,y,180-(-1 if x<0 else 1)*-24,expr='calm',arms=SAL if up else ATT,jump=.04*hopz(U(v,5.8,6.0),1),seed=j,tol=.4)
        v>6.6 and twk(K,.0,6.5,.8,.7)
    elif i=='end':
        Peng(K,.0,6.7,.62,medals=4,hat='cap',expr='joy',arms=1,jump=.10*abs(w_(t*8)),seed=1)
        for j,q in enumerate((-1.0,1.0)):K.Q('grd' if j else 'grd2',q,7.4,180-14*(1 if q>0 else -1),expr='joy',jump=.06*abs(w_(t*8+j+1)),arms=cheer(t,j),seed=j,tol=.4)
        g=pop(9.8,v);g>0 and K.X(.0,5.4,2.05,lambda c:(c.scale(g*.74,g*.74),c.rotate(3*w_(t*7)),subs(c)),tol=3.)
    return L
# look of every scene: mood, haze distance, tint, character light, shadow strength, wind [, (focus distance, blur)]
W0={'lawn':light('s41','mahal'),'street':light('s11','town')}
CFG={s.id:W0[s.set] for s in SH}
CFG['hook']=CFG['hook'][:6]+((4.4,.45),)
BLOB=set()                   # indoor scenes: soft blob under the feet instead of a sun shadow
