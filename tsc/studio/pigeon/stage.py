exec(open(E_+'/stkit3.py').read())
for _i in range(7,21):exec('from props%d import *'%_i)
from props9 import _face
sys.path.insert(0,os.path.join(D,'..'));from sets import light
import json as _js,re as _re
_W=_js.load(open(D+'/words.json',encoding='utf8'));_SL=[l for l in open(D+'/script.txt',encoding='utf8').read().splitlines() if l.strip()];_LW=[];_k=0
for _l in _SL:_n=len([w for w in _re.sub(r'\[[^\]]*\]',' ',_l).split() if _re.search(r'\w',w)]);_LW.append(_W[_k:_k+_n]);_k+=_n
def wd(i,j):return _LW[i][j]['start']
def Ls(i):return _LW[i][0]['start']
def Le(i):return _LW[i][-1]['end']
def TK(v,i):return 1 if Ls(i)<v<Le(i) else 0
SHAFT=()
FADE=('chef','idea','wings','selfie')
SHAKE=[(wd(12,2),4),(wd(6,3),9),(wd(16,2),7)]
w_=math.sin
rig.LK.update({
'jul':dict(top='#f6f6f0',top2='#d8d8cc',leg='#4f5a6a',hair='#4a2f1e',shoe='#2b1d18',hat=None,must=.55,glass=1,vest='#7fae9a'),
'jul2':dict(top='#f6f6f0',top2='#d8d8cc',leg='#4f5a6a',hair='#4a2f1e',shoe='#2b1d18',hat=None,must=.9,glass=1,vest='#7fae9a'),
'jul3':dict(top='#f6f6f0',top2='#d8d8cc',leg='#4f5a6a',hair='#4a2f1e',shoe='#2b1d18',hat=None,must=1.2,glass=1,vest='#7fae9a'),
'chf':dict(top='#ffffff',top2='#e2e2e2',leg='#3a3a44',hair='#2a1d17',shoe='#17120f',hat='toque',must=1.0,fat=1.3,apron='#ececec'),
'of1':dict(top='#3a4256',top2='#2a3040',leg='#4a4f63',hair='#d8d4cc',shoe='#17120f',hat='bowler',hc='#262b38',must=1.0,vest='#c8433a'),
'of1n':dict(top='#3a4256',top2='#2a3040',leg='#4a4f63',hair='#d8d4cc',shoe='#17120f',hat=None,must=1.0,vest='#c8433a'),
'of2':dict(top='#4f5a48',top2='#3a4434',leg='#4a4f45',hair='#8a4b25',shoe='#17120f',hat='bowler',hc='#262b38',must=0,glass=1,vest='#ffd23f'),
'of2n':dict(top='#4f5a48',top2='#3a4434',leg='#4a4f45',hair='#8a4b25',shoe='#17120f',hat=None,must=0,glass=1,vest='#ffd23f'),
'kid':dict(top='#3fae6a',top2='#2f8a52',leg='#3a5a8a',hair='#2a1d17',shoe='#f4f4f4',hat=None,must=0),
'pat':dict(top='#8f5fb0',top2='#6f4590',skirt='#8f5fb0',hair='#9fa0ad',shoe='#2b1d18',hat='bonnet',female=1)})
HANG={'l':(.36,.12,.86),'r':(.36,.12,.86)}
def Kb(K,x,y,z=0,S=.30,seed=0,tol=.6,sh=1,pre=None,**k):
    t=K.t;K.X(x,y,z,lambda c:(pre and pre(c),pigeon(c,S,t,seed,**k)),tol=tol,sh=sh,ext=(-1.2*S,1.2*S,-.8*S,1.9*S))
def at(k,u,w,fn):
    c=k.c;c.save();c.translate(u,w);fn(c);c.restore()
def bigit(K,x,y,z,fn,e=3.,tol=30.):K.L.append(It(x,y,fn,z=z,ext=(-e,e,-e,e),tol=tol,sh=0,big=5))
def near(s,f,d,sx=0.,sy=0.):C,R,ft=basis(s,f);P=C+R[2]*d+R[0]*sx+R[1]*sy;return float(P[0]),float(P[1]),float(P[2])
def flashov(K,s,f,a):
    if a<=.01:return
    x,y,z=near(s,f,1.0);bigit(K,x,y,z,lambda c:c.drawRect(skia.Rect.MakeLTRB(-3,-3,3,3),skia.Paint(Color=skia.Color(255,255,240,int(235*min(1,a))))))
def twk(K,x,y,z,r=.6,n=5,s=1.5):[K.X(x+r*math.cos(.5+j*6.283/n),y,z+r*.8*math.sin(.5+j*6.283/n),lambda c,j=j:spark(c,s*abs(w_(K.v*6+j*1.4)),'#fff6b0'),tol=3.) for j in range(n)]
def tbl(c,w=.9,h=.74,top='#e0a860',cl='#ff8a5a',stripe=1):
    k=Cv(c);[k.line([(q,0),(q,h-.1)],.09) or k.line([(q,0),(q,h-.1)],.048,'#b98350') for q in(-w*.42,w*.42)];k.path([(-w/2,h-.12),(w/2,h-.12),(w/2,h),(-w/2,h)],top,.042,True,False)
    if cl:
        k.path([(-w/2,h-.12),(w/2,h-.12),(w/2-.04,h-.36),(-w/2+.04,h-.36)],cl,.038,True,False)
        if stripe:[k.path([(-w/2+.05+w/5*j,h-.13),(-w/2+.05+w/5*j+w/10,h-.13),(-w/2+.06+w/5*j+w/10,h-.35),(-w/2+.06+w/5*j,h-.35)],'#ffffff',0,True,False) for j in range(5)]
def pcard(c,s=1.,wing=0,a=0):
    k=Cv(c);c.save();c.rotate(a);c.scale(s,s);k.shade(k.path([(-.25,-.18),(.25,-.18),(.25,.18),(-.25,.18)],'#fbf8ef',.022,True,False),.02,-.02,30)
    k.path([(-.22,-.10),(.22,-.10),(.22,.15),(-.22,.15)],'#9fd4f2',.012,True,False);k.path([(-.22,-.10),(.22,-.10),(.22,.04),(.08,.06),(-.06,.03),(-.22,.05)],'#7cc55a',0,True,False)
    for x0,y0 in((-.13,-.02),(.02,-.05),(.13,.0)):k.path([(x0-.04,y0),(x0+.04,y0),(x0+.04,y0+.03),(x0,y0+.06),(x0-.04,y0+.03)],'#e8583a',.008,True,False)
    k.path([(-.06,.0),(-.03,.02),(-.03,-.03)],'#4a9a3a',0,True,False)
    if wing:k.path([(-.22,-.10),(-.22,.04),(-.15,-.02),(-.10,-.10)],'#8a9ab4',.008,True,False);k.path([(.22,-.10),(.22,.02),(.16,-.04),(.12,-.10)],'#8a9ab4',.008,True,False)
    k.line([(-.22,-.14),(.0,-.14)],.012,'#c9b8a0');c.restore()
def kcam(c,s=1.,t=0,face=0,flash=0,expr='happy',parts=1.,seed=3):
    k=Cv(c);c.save();c.scale(s,s);q=1-parts
    c.save();c.translate(-.9*q,.4*q);c.rotate(-140*q);b=k.path([(-.20,0),(.20,0),(.20,.26),(-.20,.26)],'#b5743a',.030,True,False);k.shade(b,0,.04,30);c.restore()
    c.save();c.translate(.9*q,.2*q);k.oval(.06,.13,.085,.085,'#3a4050',.026);k.oval(.06,.13,.05,.05,'#8fd0f0',.014);k.oval(.04,.15,.015,.015,'#ffffff',0);c.restore()
    c.save();c.translate(-.2*q,1.0*q);k.path([(-.14,.26),(-.04,.26),(-.04,.32),(-.14,.32)],'#5a5f6a',.02,True,False);c.restore()
    c.save();c.translate(.3*q,-.8*q);k.line([(-.17,.24),(-.05,.48),(.05,.48),(.17,.24)],.022,'#8a5a34');c.restore()
    if face and parts>=1:_face(k,-.09,.10,.30,t,seed,expr,0,0,.10,.022)
    if flash>.02:[k.line([(.06+.10*math.cos(r),.13+.10*math.sin(r)),(.06+.36*flash*math.cos(r),.13+.36*flash*math.sin(r))],.030,'#fff3a0') for r in[j*.785 for j in range(8)]]
    c.restore()
def stampf(c,s=1.,a=0):
    k=Cv(c);c.save();c.rotate(a);c.scale(s,s);k.path([(-.09,0),(.09,0),(.09,.05),(-.09,.05)],'#c8302a',.02,True,False);k.line([(0,.05),(0,.15)],.05);k.line([(0,.05),(0,.15)],.03,'#8a5a34');k.oval(0,.19,.05,.045,'#8a5a34',.02);c.restore()
def bowlr(c,s=1.,a=0,cc='#262b38'):
    k=Cv(c);c.save();c.rotate(a);c.scale(s,s);k.path([(-.17,0),(.17,0),(.17,.03),(-.17,.03)],cc,.02,True,False);k.path([(-.11,.03),(-.10,.13),(0,.17),(.10,.13),(.11,.03)],cc,.02,True,True);c.restore()
def cal(c,n,s=1.):
    k=Cv(c);c.save();c.scale(s,s);k.shade(k.path([(-.22,-.24),(.22,-.24),(.22,.20),(-.22,.20)],'#ffffff',.03,True,False),.02,-.02,30);k.path([(-.22,.10),(.22,.10),(.22,.20),(-.22,.20)],'#e8432f',.03,True,False)
    [k.oval(q,.20,.025,.04,'#cfd6da',.012) for q in(-.11,.11)];ch.text(c,str(n),0,-.10,.26,'#17120f');c.restore()
def feather(c,s=1.,sd=1,t=0):
    k=Cv(c);c.save();c.scale(s*sd,s);[k.path([(0,0),(.10+.06*j,.30-.05*j),(.18+.07*j,.26-.06*j),(.08,0)],('#8a9ab4','#9fb0c8','#6f83a6')[j%3],.022,True,False) for j in range(4)];c.restore()
def corners(c,hw,hh,L=.07):
    k=Cv(c)
    for sx in(-1,1):
        for sy in(-1,1):k.line([(sx*hw,sy*(hh-L)),(sx*hw,sy*hh),(sx*(hw-L),sy*hh)],.012,'#ffffff',False)
    k.line([(-.03,0),(.03,0)],.006,'#ffffff');k.line([(0,-.03),(0,.03)],.006,'#ffffff')
def coinrain(K,v,a,n=18,y=6.8,w=1.6,top=2.9):
    for j in range(n):
        r_=random.Random(j*7+3);q=(v-a)*(.75+.35*r_.random())-r_.random()*.8
        if q<0:continue
        z=top+.3-1.55*(q%2.1);x=-w+2*w*r_.random()+.08*w_(v*3+j)
        if z>.1:K.X(x,y+.8*r_.random(),z,lambda c,j=j:coin(c,.075,v*7+j),tol=3.)
def stage(s,f):
    t=f/FPS;v=t*SP;i=s.id;L=[];GL.clear();K=Kit(L,t,v);K.sid=i
    if i=='hook':
        a0=wd(0,9);a1=wd(1,3)
        for j in range(5):
            q=(v*.10+j*.21)%1;bigit(K,-14+30*q,4+3*j,8+1.2*w_(v*1.3+j*2),lambda c,j=j:pigeon(c,1.5,t,j,1,'happy',0,1,13,0,1,0,0,.8*max(0,1-((v-a0+.05*j)%1.3)/.25) if v>a0-.1 else 0),4)
        d=28-23.5*sm(U(v,.15,a0));sx=.55*(1-sm(U(v,.15,a0)))+.12*w_(v*2);sy=.30+.06*w_(v*5)
        if v>a1+.30:d=4.5+.6*sm(U(v,a1+.3,a1+.6))
        x,y,z=near(s,f,d,sx,sy);fl=max(0,1-(v-a0)/.45) if v>=a0 else 0;fl=max(fl,max(0,1-(v-a1)/.45) if v>=a1 else 0)
        fc=1 if v<wd(1,0)+.15 or v>wd(1,2) else -1
        bigit(K,x,y,z,lambda c:pigeon(c,.72,t,1,1,'joy' if v>a0 else 'smug',0,fc,14,8*w_(v*3),1,0,0,fl),3)
        flashov(K,s,f,max(0,1-(v-a0)/.25)*.8 if v>=a0 else 0);flashov(K,s,f,max(0,1-(v-a1)/.25)*.8 if v>=a1 else 0)
        g=pop(a1+.30,v)
        if g>0:x,y,z=near(s,f,2.0,.0,-.05);bigit(K,x,y,z,lambda c:pcard(c,1.45*g,1,-4+2*w_(v*2)),2)
    elif i=='shop':
        nm=wd(2,6);tie=wd(3,3);go=wd(3,6)
        x,y,h=walk(K,'jul',[(6.45,-2.0,7.4),(7.7,-.62,7.0),(14,-.62,7.0)],face=180 if v<nm+.6 and v>7.7 else 100 if v>7.7 else None,expr='joy' if nm-.1<v<nm+.8 else 'happy',nod=10*(nm<v<nm+.4),lean=.25*sm(U(v,go-.9,go-.6))*(1-sm(U(v,go-.1,go+.2))),
            arms={'l':(.36,.12,.86),'r':(.30,.14,1.45+.08*w_(v*14))} if nm-.1<v<nm+.8 else {'l':(.10,.46,1.05),'r':(.10,.46,1.0)} if tie-.4<v<go-.5 else {'l':(.36,.12,.86),'r':(.30,.14,1.40+.10*w_(v*12))} if v>go+.3 else HANG,
            hold={'r':lambda k,u,w,S:at(k,u,w,lambda c:pill(c,.12))} if v<nm-.1 else None,seed=1)
        K.X(.35,6.95,0,lambda c:tbl(c,.9),tol=.5,sh=1,ext=(-.6,.6,-.1,.9))
        q=sm(U(v,go,go+1.3))
        Kb(K,.35+1.4*q,6.9-.3*q,.76+1.9*q*q,.30,1,fly=1 if v>go else 0,face=-1 if v<go else 1,expr='happy' if v<tie else 'joy',bag=v>tie,tol=.6 if v<go else 3.,sh=1 if v<go else 0)
        g=pop(go-.55,v);0<g and v<go+.4 and K.X(.0,6.8,1.62,lambda c:heart(c,.18*g),tol=3.)
        v>tie and v<tie+.5 and poof(K,.35,6.85,.95,tie,v,.2)
        if v>Ls(3)-.1:
            px,py,_=walk(K,'pat',[(Ls(3)-.1,2.2,7.9),(Ls(3)+1.1,1.02,7.9),(20,1.02,7.9)],face=230 if v<go+1.0 else 200,expr='sad' if v<go+1.1 else 'joy',arms={'l':(.16,.16,1.42),'r':(.36,.12,.86)} if v<go+1.1 else cheer(t,2),seed=4)
    elif i=='fog':
        lost=wd(4,6);fc=1 if v<lost+.2 else (-1 if ((v-lost)*2.2)%2<1 else 1)
        Kb(K,.05*w_(v*1.3),6.8,1.25+.08*w_(v*4),.45,2,fly=1,face=fc,expr='happy' if v<wd(4,4) else 'shock',flap=14,tol=3.,sh=0)
        dn=sm(U(v,wd(4,3)-.3,wd(4,5)))
        for j in range(9):
            q=(v*.16+j*.113)%1;al=.35+.55*dn if j>2 else .7
            fr_=j<2;K.X(2.4-4.8*q,(6.2 if fr_ else 7.4+.5*(j%3)),(.35 if fr_ else .5+(.35*j)%1.8+.2*w_(v+j)),lambda c,j=j,al=al,fr_=fr_:cloudc(c,(.55 if fr_ else .9+.25*(j%3)),t,j,'#dfe4ee',None,0,(.35 if fr_ else al)),tol=3.)
        g=pop(lost,v);g>0 and K.X(.0,6.6,1.95,lambda c:qmark(c,1.3*g),tol=3.)
    elif i=='weeks':
        b1,b2,b3=wd(5,0),wd(5,2),wd(5,4);back=wd(5,7);lk='jul' if v<b2 else 'jul2' if v<b3 else 'jul3'
        K.Q(lk,-.15,6.75,170 if v<back else 180,expr='sad' if v<back else 'shock',head=8*w_(v*1.5),arms={'l':(.36,.12,.86),'r':(.20,.30,1.50)} if v<back else {'l':(.24,.06,1.70),'r':(.24,.06,1.70)},jump=.10*hopz(U(v,back,back+.35),1),seed=1)
        for n_,a in((1,b1),(2,b2),(4,b3)):
            nx={1:b2,2:b3,4:99}[n_];g=pop(a,v)
            if a<v<nx:K.X(.42,6.5,1.98+.04*w_(v*3),lambda c,n_=n_,g=g:cal(c,n_,.75*g),tol=3.)
        [poof(K,.42,6.45,1.98,a,v,.3) for a in(b2,b3)]
        K.X(-.62,6.5,2.0,lambda c:clockc(c,.14,v*9,v*60),tol=3.)
        [K.X(.9-.25*j+.1*w_(v*2+j),7.4,2.4-((v*.5+j*.31)%1)*2.2,lambda c,j=j:Cv(c).path([(0,0),(.06,.04),(.10,0),(.06,-.03)],'#e0a03a',.012,True,True),tol=3.) for j in range(4)]
        v>back and twk(K,-.15,6.4,1.9,.45,4,.8)
    elif i=='fat':
        ld=wd(6,3);bp=wd(6,4)+.15;q=U(v,Ls(6)-.2,ld)
        fz=lambda c:c.scale(1.28,1.12)
        Kb(K,.35,6.8,3.4*(1-q*q),.50,3,fly=1 if v<ld else 0,face=-1,fat=1,expr='happy' if v<ld else 'smug' if v<bp else 'joy',pre=fz,tol=3. if v<ld else .6,sh=1)
        v>ld and poof(K,.35,6.7,.15,ld,v,.7,('#ecd9a8','#e0c890','#f4e8c4'))
        g=pop(bp,v);g>0 and v<bp+.8 and K.X(-.10,6.7,.80,lambda c:cloudc(c,.30*g,t,2,'#c8e88a',None,0,.9),tol=3.)
        K.Q('jul',-.72,7.3,150,expr='happy' if v<ld else 'shock',jump=.18*hopz(U(v,ld,ld+.4),1),lean=-.1*(v>ld),arms={'l':(.36,.12,.86),'r':(.36,.12,.86)} if v<ld else {'l':(.16,.16,1.42),'r':(.16,.16,1.42)},seed=1)
    elif i=='ask':
        tk=TK(v,7);turn=wd(8,0)+.1;ch_=wd(8,1)
        K.X(.42,6.95,0,lambda c:tbl(c,.62,.72,'#c98f52',None),tol=.5,sh=1,ext=(-.5,.5,-.1,.8))
        Kb(K,.42,6.9,.72,.32,1,fly=0,face=-1 if v<turn else 1,expr='happy' if v<turn else 'smug',tol=.6)
        K.Q('jul',-.38,7.0,100,expr='angry' if v<23.0 else 'think' if v<ch_ else 'shock',talk=tk,lean=.38*sm(U(v,22.1,22.5))*(1-sm(U(v,ch_,ch_+.3))),nod=14 if v<ch_ else 0,
            arms={'l':(.16,.30,1.0),'r':(.10,.40,1.10+.06*w_(v*8))} if v<turn else {'l':(.42,.20,1.30),'r':(.42,.20,1.30)} if v>ch_ else {'l':(.24,.10,1.0),'r':(.24,.10,1.0)},seed=1)
        v>turn and [K.X(.75+.18*j+.05*w_(v*3+j),6.85,1.15+.12*j+.25*((v*.8+j*.3)%1),lambda c,j=j:note(c,.8,('#ffd23f','#5fc0f0','#ff7a9a')[j]),tol=3.) for j in range(3)]
        v>ch_ and K.X(-.25,6.7,1.82,lambda c:sweat(c,t,1,1.),tol=3.)
    elif i=='chef':
        q=U(v,Ls(9),Le(9));hr=wd(9,3)
        K.X(-.38,5.5,0,lambda c:tbl(c,.72,.74,'#c98f52','#f2e6c8',0),tol=.5,sh=1,ext=(-.5,.5,-.1,.9))
        Kb(K,-.38,5.45,.74,.31,2,fly=0,face=1,fat=q,expr='joy',pre=lambda c:c.scale(1+.25*q,1+.1*q),tol=.6)
        bb=.04*w_(v*9)
        K.Q('chf',.42,5.65,240,expr='joy' if v>hr else 'happy',lean=.12,nod=6,arms={'l':(.36,.12,.95),'r':(.10,.46,1.02+bb)},hold={'r':lambda k,u,w,S:(spag(k,u,w,.8,t,7,.32),at(k,u,w-.02,lambda c:spoon(c,.32,-70)))},seed=2)
        [K.X(-.25+.3*j,5.3,1.35+((v*.7+j*.33)%1)*.6,lambda c,j=j:heart(c,.09*pop(hr+.15*j,v)),tol=3.) for j in range(3) if v>hr]
        K.X(.55,6.7,.25,lambda c:[Cv(c).path([(-.12+.12*j,0),(-.18+.12*j+.05*w_(v*9+j),.22),(-.06+.12*j,.40+.06*w_(v*7+j)),(.02+.12*j,.18)],('#ff8a2a','#ffd23f','#ff5a2a')[j],0,True,True) for j in range(3)],tol=3.)
    elif i=='idea':
        qm=wd(10,5);th=wd(11,2);pt=wd(11,5);sp=wd(11,9)
        K.Q('jul',-.1,5.0,180 if v<pt else 120,expr='think' if v<th else 'joy' if v<sp else 'smug',jump=.12*hopz(U(v,th,th+.35),1),
            arms={'l':(.36,.12,.86),'r':(.16,.16,1.42+.04*w_(v*10))} if v<th else {'l':(.24,.06,1.62),'r':(.24,.06,1.62)} if v<pt else {'l':(.36,.12,.95),'r':(.10,.50,1.20)} if v<sp else {'l':(.36,.12,.95),'r':(.10,.42,1.30)},
            hold={'r':lambda k,u,w,S:magn(k,u,w,1.1)} if v>sp-.1 else None,seed=1)
        Kb(K,.55,4.35,.91,.24,2,fly=0,face=-1,expr='happy' if v<pt else 'shock' if v<sp+.6 else 'smug',tol=.6)
        g=pop(qm,v);g>0 and v<th and K.X(.05,4.9,2.05,lambda c:qmark(c,1.1*g),tol=3.)
        g=pop(th,v);g>0 and K.X(-.1,4.9,2.1,lambda c:bulb(c,.9*g),tol=3.)
    elif i=='build':
        sn=wd(12,2);fl=[wd(12,7),wd(12,8),wd(12,9)];tc=wd(12,4)
        pq=sm(U(v,s.v0+.05,sn));ff=max([max(0,1-(v-a)/.3) if v>=a else 0 for a in fl])
        K.X(-.08,4.15,.91,lambda c:kcam(c,.72,t,v>sn+.1 and v<tc+.4 or v>fl[0]-.2,ff,'joy' if v<tc else 'smug',pq),tol=3.,sh=1,ext=(-.4,.4,-.05,.5))
        g=pop(sn,v);v>sn and v<sn+.6 and twk(K,-.06,4.1,1.05,.26,5,.7)
        v>tc and v<fl[0] and K.X(.10,4.05,1.25,lambda c:clockc(c,.06,v*6,v*40),tol=3.)
        K.Q('jul',-.05,5.0,180,expr='happy' if v<sn else 'joy',jump=.05*hopz(U(v,sn,sn+.3),1),arms={'l':(.24,.40,1.05+.05*w_(v*12)),'r':(.24,.40,1.05-.05*w_(v*12))} if v<sn else {'l':(.20,.30,1.30),'r':(.20,.30,1.30)} if v<fl[0] else cheer(t,1),seed=1)
        Kb(K,.27,4.3,.91,.18,4,fly=0,face=-1,expr='shock' if v>fl[0] else 'happy',tol=.6)
    elif i=='office':
        no=wd(14,2);lg=wd(14,4);h1=wd(14,6);h2=wd(14,8)
        x,y,h=walk(K,'jul',[(40.9,-2.1,7.6),(42.6,-.78,7.4),(50,-.78,7.4)],face=110,expr='happy' if v<lg else 'smug',arms={'l':(.20,.36,1.10),'r':(.36,.12,.86)},hold={'l':lambda k,u,w,S:at(k,u,w+.02,lambda c:pigeon(c,.17,t,4,0,'happy',0,1,11,0,1))},seed=1)
        K.X(.58,7.55,0,lambda c:tbl(c,1.3,.76,'#8f6238','#2f5f4a',0),tol=.5,sh=1,ext=(-.8,.8,-.1,.9))
        bo=lambda j:.05*abs(w_(v*10+j))*(v>lg)
        K.Q('of1' if v<h1 else 'of1n',.25,8.0,205,expr='calm' if v<no-.1 else 'angry' if v<lg else 'joy',talk=1 if no-.05<v<Le(14) else 0,jump=bo(0),arms={'l':(.36,.12,.95),'r':(.10,.40,1.25+.12*w_(v*9))} if no<v<lg else {'l':(.22,.32,.95),'r':(.22,.32,.95)} if v>lg else HANG,seed=5)
        K.Q('of2' if v<h2 else 'of2n',.92,8.05,210,expr='calm' if v<no else 'smug' if v<lg else 'joy',jump=bo(1),arms={'l':(.22,.32,.95),'r':(.22,.32,.95)} if v>lg else HANG,hold={'r':lambda k,u,w,S:at(k,u,w,lambda c:stampf(c,.8))} if v<lg else None,seed=6)
        g=pop(no,v);0<g and v<lg and K.X(.6,7.4,2.05,lambda c:cross(c,.9*g),tol=3.)
        for a,x0 in((h1,.25),(h2,.92)):
            if v>a:q=v-a;K.X(x0+.25*q,8.0,1.72+1.8*q-3.2*q*q,lambda c,q=q:bowlr(c,1.,200*q),tol=3.) if 1.72+1.8*q-3.2*q*q>.76 else K.X(x0+.25*1.0,7.7,.77,lambda c:bowlr(c,1.,180),tol=3.)
        v>lg and [K.X(x0+.2*sd,7.8,1.62,lambda c,sd=sd:sweat(c,t,2,.8),tol=3.) for x0 in(.25,.92) for sd in(-1,) if (v*3)%1<.5]
    elif i=='proof':
        up=wd(16,0);sl=wd(16,2)+.02;dr=wd(16,4);mg=wd(17,1);pt=wd(17,3)
        K.X(.30,7.25,0,lambda c:tbl(c,1.2,.76,'#8f6238','#2f5f4a',0),tol=.5,sh=1,ext=(-.75,.75,-.1,.9))
        lgh=v<sl;bo=lambda j:.05*abs(w_(v*10+j))*lgh+.05*abs(w_(v*9+j))*(v>pt)
        K.Q('of1n',.0,7.65,190,expr='joy' if lgh or v>pt else 'shock',lean=.25*(sl<v<mg),jump=bo(0),arms={'l':(.22,.32,.95),'r':(.22,.32,.95)} if lgh else {'l':(.36,.12,.95),'r':(.10,.40,1.05+.10*sm(U(v,mg,mg+.2))-.25*sm(U(v,mg+.25,mg+.45)))} if v<pt+.3 else cheer(t,1),
            hold={'r':lambda k,u,w,S:at(k,u,w,lambda c:stampf(c,.8))} if mg<v<pt+.3 else None,seed=5)
        K.Q('of2n',.66,7.7,200,expr='joy' if lgh or v>pt else 'shock',lean=.25*(sl<v<mg),jump=bo(1),arms={'l':(.22,.32,.95),'r':(.22,.32,.95)} if lgh else {'l':(.36,.12,.95),'r':(.20,.40,1.15)} if v<pt else cheer(t,2),hold={'r':lambda k,u,w,S:at(k,u,w,lambda c:stampf(c,.8))} if v<dr else None,seed=6)
        if dr<v<mg:q=min(1,(v-dr)/.3);K.X(.84,7.45,1.18-.42*q*q,lambda c,q=q:stampf(c,.8,80*q),tol=3.)
        K.Q('jul',-.75,7.1,100 if v<pt else 160,expr='calm' if v<up else 'smug' if v<pt else 'joy',arms={'l':(.36,.12,.86),'r':(.10,.36,1.00)} if v<up else {'l':(.36,.12,.86),'r':(.20,.30,1.55)} if v<sl else {'l':(.36,.12,.86),'r':(.10,.52,.80)} if v<pt else cheer(t,0),
            hold={'r':lambda k,u,w,S:at(k,u,w+.04,lambda c:pcard(c,.55,0,0))} if up-.3<v<sl else None,seed=1)
        if v>sl:[K.X(-.02+.20*j,7.05,.80,lambda c,j=j:pcard(c,.55*pop(sl+.04*j,v),j%2,-15+12*j),tol=3.) for j in range(4)]
        v>sl and v<sl+.45 and poof(K,.25,7.0,.85,sl,v,.45)
        g=pop(pt,v);g>0 and K.X(.25,7.0,1.92,lambda c:tick(c,1.1*g),tol=3.);v>pt and twk(K,.25,6.9,1.9,.6,6,1.1)
    elif i=='fair':
        ar=wd(19,3);dv=wd(19,5);sold=wd(19,7);bk=wd(19,8)
        K.X(.0,7.25,0,lambda c:tbl(c,1.1,.78),tol=.5,sh=1,ext=(-.7,.7,-.1,.9))
        [K.X(sd*1.3,9.0,0,lambda c,sd=sd:flagp(c,.9,t,3+sd,('#e8432f','#3f7fd8')[sd>0],'#ffd23f',0,1.6),tol=.6,sh=1,ext=(-.6,.9,-.1,2.2)) for sd in(-1,1)]
        K.Q('jul',.0,7.7,180,expr='happy' if v<dv else 'joy',arms={'l':(.36,.12,.95),'r':(.36,.12,.95)} if v<dv-.2 else {'l':(.20,.30,1.45),'r':(.20,.30,1.45)} if v<sold else {'l':(.10,.44,1.10),'r':(.36,.12,.95)},
            hold={'l':lambda k,u,w,S:at(k,u+.12,w+.12,lambda c:pcard(c,.75*pop(dv,v),0,0))} if dv<v<sold+.4 else None,seed=1)
        cr=[('lady',-.9,7.0,120,(-2.2,7.0)),('gent2',.92,6.98,240,(2.2,7.1)),('gent3',-1.15,8.25,140,(-2.4,8.3)),('lady2',1.15,8.3,220,(2.4,8.4))]
        for j,(lk,x0,y0,d0,(sx,sy)) in enumerate(cr):
            a=s.v0+.1+.35*j
            walk(K,lk,[(a,sx,sy),(a+1.2,x0,y0),(80,x0,y0)],face=d0 if v>a+1.2 else None,expr='happy' if v<ar else 'shock' if v<ar+.4 else 'joy',
                 arms=cheer(t,j) if v>bk else ({'l':(.36,.12,.86),'r':(.10,.46,1.05)} if (j==0 and sold-.3<v<bk) else HANG),hold={'r':lambda k,u,w,S:at(k,u,w,lambda c:coin(c,.07))} if j==0 and sold-.3<v<bk else None,seed=3+j)
        q=sm(U(v,ar-.6,ar));Kb(K,.42-1.8*(1-q),7.15,.78+2.2*(1-q)**2,.25,4,fly=1 if v<ar else 0,face=1 if v<ar else -1,cam=1,flash=max(0,1-(v-ar-.1)/.3) if v>ar else 0,expr='joy',tol=3.,sh=1)
        v>bk and coinrain(K,v,bk,18,6.8,1.6,2.9);v>dv and v<dv+.5 and twk(K,-.1,7.3,1.6,.35,4,.9)
    elif i=='wings':
        pk=wd(20,9);fl=wd(20,11)+.15;q=sm(U(v,pk-.4,pk+.1))
        x,y,z=near(s,f,1.2);bigit(K,x,y,z,lambda c:corners(c,.27,.47),1)
        for sd in(-1,1):
            a=10*w_(v*14+sd)*q;x,y,z=near(s,f,1.2,sd*(.40-.16*q),-.52+.12*q)
            q>0 and bigit(K,x,y,z,lambda c,sd=sd,a=a:(c.rotate(a*sd),feather(c,.55,-sd,t)),1)
        flashov(K,s,f,max(0,1-(v-fl)/.3) if v>fl else 0)
        if v>fl:x,y,z=near(s,f,1.2);bigit(K,x,y,z,lambda c:[Cv(c).path([(-.30,-.52),(.30,-.52),(.30,.52),(-.30,.52),(-.30,-.52),(-.27,-.49),(-.27,.47),(.27,.47),(.27,-.49),(-.27,-.49)],'#fbf8ef',0,True,False)],1)
        if v>fl+.3:x,y,z=near(s,f,1.2,.18,-.33);g=pop(fl+.3,v);bigit(K,x,y,z,lambda c:pigeon(c,.14*g,t,5,0,'shock',0,-1),1)
    elif i=='selfie':
        sf_=wd(21,1);th=wd(21,3);sc_=wd(21,7);lol=wd(21,11)
        K.Q('kid',-.35,6.9,180 if v<lol else 170,expr='happy' if v<th else 'shock' if v<sc_ else 'joy',arms={'l':(.36,.12,.86),'r':(.28,.30,1.55)} if v<lol else {'l':(.22,.30,.95),'r':(.22,.30,.95)},hold={'r':lambda k,u,w,S:phonec(k,u,w,.5,0,t)} if v<lol else None,jump=.05*abs(w_(v*9))*(v>lol),seed=7)
        cp=v>th+.5
        Kb(K,.85,7.5,0,.30,6,fly=1 if cp else 0,flap=3,face=-1,cam=v>sc_,expr='happy' if v<sc_ else 'smug',tol=.6)
        g=pop(sf_,v)
        if g>0:
            def scr(c):
                c.save();c.translate(0,-.05);bust(c,.42,t,7,'happy' if v<th else 'shock',0,0,None,'#3fae6a',0,'#2a1d17');c.restore()
                if v>th:gg=pop(th,v);Cv(c).oval(.36,-.22,.30*gg,.36*gg,'#f2b48a',.04);Cv(c).path([(.24,.0),(.44,.02),(.42,.10),(.26,.08)],'#fbe2d0',.02,True,False) if gg>.9 else None
            K.X(.62,6.4,1.45+.03*w_(v*2),lambda c:(c.scale(g,g),handset(c,.55,scr)),tol=3.)
    elif i=='end':
        sb=wd(22,8);fl=max(0,1-(v-sb)/.35) if v>sb else 0;fl=max(fl,max(0,1-(v-sb-.7)/.35) if v>sb+.7 else 0)
        b=lambda j:.06*abs(w_(t*8+j))
        K.Q('jul',.0,6.8,180,expr='joy',jump=b(0),arms=cheer(t,1),seed=1);K.Q('chf',-.95,7.4,166,expr='joy',jump=b(1),arms=cheer(t,2),seed=2);K.Q('kid',.95,7.4,194,expr='joy',jump=b(2),arms=cheer(t,3),seed=7)
        for j in range(4):q=v*.9+j*1.571;Kb(K,1.3*math.cos(q),7.6+.5*math.sin(q),2.15+.15*w_(q*2),.22,j,fly=1,face=-1 if math.sin(q)>0 else 1,cam=1,flash=fl,expr='joy',tol=3.,sh=0)
        flashov(K,s,f,fl*.5)
        w2=pop(sb-.3,v);w2>0 and K.X(.0,5.3,2.12,lambda c:(c.scale(w2*.74,w2*.74),c.rotate(3*w_(t*7)),subs(c)),tol=3.)
    return L
CFG={s.id:light({'air':'s21','gaon':'s41','nite':'s25','kit':'s19','desk':'s23','quad':'s36','maidan':'s37','park':'s26'}[s.set],s.set) for s in SH}
BLOB=set(('chef','idea','build'))
