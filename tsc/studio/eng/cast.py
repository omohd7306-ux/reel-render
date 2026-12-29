import skia,math,os
from chars import Cv,INK,col
D=os.path.dirname(os.path.abspath(__file__))
TF=skia.Typeface.MakeFromFile(D+'/baloolat.ttf')
def text(c,s,x,y,size,color='#ffffff',ow=0,oc='#17120f'):
    f=skia.Font(TF,100);f.setSubpixel(True);w=f.measureText(s);c.save();c.translate(x,y);k=size/100;c.scale(k,-k)
    if ow:c.drawString(s,-w/2,34,f,skia.Paint(Color=col(oc),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=ow/k,StrokeJoin=skia.Paint.kRound_Join))
    c.drawString(s,-w/2,34,f,skia.Paint(Color=col(color),AntiAlias=True));c.restore();return w*k
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1];d=max(1e-4,math.hypot(dx,dy));L=l1+l2
    if d>L*.999:q=L*.999/d;b=(a[0]+dx*q,a[1]+dy*q);dx,dy=b[0]-a[0],b[1]-a[1];d=L*.999
    h=(l1*l1-l2*l2+d*d)/(2*d);k=math.sqrt(max(0,l1*l1-h*h))*bend
    return (a[0]+dx/d*h-dy/d*k,a[1]+dy/d*h+dx/d*k),b
def limb(k,a,b,l1,l2,bend,w1,w2,c1,c2):
    m,b=ik(a,b,l1,l2,bend)
    k.line([a,m,b],w1+.05,INK,False);k.line([a,m],w1,c1,False);k.line([m,b],w2,c2,False);k.line([a,m],w1,c1,False);return b
SK='#ffffff'
def hand(k,x,y,r=.058):k.oval(x,y,r,r,SK,.022)
LOOK={'sahib':dict(shirt='#fbf6ea',arm='#f3ecdc',leg='#fbf6ea',shoe='#5a3424',hair='#6b3a20',must=1),
'clerk':dict(shirt='#34508c',arm='#2f4a83',leg='#d9c9a3',shoe='#3a2a22',hair='#2b1d16',must=.55),
'hunter':dict(shirt='#8a5a34',arm='#8a5a34',leg='#2d2a30',shoe=None,hair='#1d1615',must=0),
'hunter2':dict(shirt='#5a7a3f',arm='#5a7a3f',leg='#3a3f55',shoe=None,hair='#1d1615',must=0),
'farmer':dict(shirt='#3b4f8f',arm='#3b4f8f',leg='#2d2a30',shoe=None,hair='#1d1615',must=.3),
'aunty':dict(shirt='#c2456a',arm='#c2456a',leg='#2d2a30',shoe=None,hair='#1d1615',must=0),
'seth':dict(shirt='#7a2f8f',arm='#7a2f8f',leg='#f0dcae',shoe='#d9a63a',hair='#1d1615',must=.3)}
def man(c,kind='sahib',d=1,t=0,walk=None,run=0,arms=None,expr='calm',talk=0,lean=0,look=0,tilt=0,hold=None,hold2=None,seed=0,jump=0,sq=0,sit=False,rich=False,legs=None):
    k=Cv(c);L=LOOK[kind];c.save();c.scale(d,1);c.translate(0,jump);c.scale(1+sq*.5,1-sq)
    br=.010*math.sin(t*2.6+seed);hip=.60;sh=1.10;bobv=0
    if walk is not None:bobv=.035*abs(math.sin(walk))*(1+run);
    HY=hip+bobv
    # legs
    ft=[]
    if sit:
        c.translate(0,-.18)
        ft=[(.50,.24),(.42,.22)]
    elif legs:ft=list(legs)
    else:
        for o in(math.pi,0):
            if walk is None:ft.append((.10 if o else -.09,.035))
            else:
                p=walk+o;ft.append((math.sin(p)*(.23+.12*run),.035+max(0,math.cos(p))*(.13+.18*run)))
    def legd(i):
        a=(.055 if i==0 else -.055,HY+.02);f=limb(k,a,ft[i],.31,.31,1,.105,.095,L['leg'],L['leg'])
        if L['shoe']:k.path([(f[0]-.07,f[1]+.07),(f[0]+.05,f[1]+.07),(f[0]+.155,f[1]+.01),(f[0]+.14,f[1]-.04),(f[0]-.08,f[1]-.04)],L['shoe'],.022)
        else:k.oval(f[0]+.045,f[1]-.002,.088,.038,SK,.022)
    legd(0)
    c.save();c.rotate(-math.degrees(lean)*.7,0,HY);sh+=bobv+br
    aw=math.sin(walk)*(.22+.14*run) if walk is not None else 0
    if arms is None:
        y=.70 if not run else .88;arms=((.10-aw,y+abs(aw)*.3+bobv),(-.06+aw,y+abs(aw)*.3+bobv))
    S0=(.11,sh-.05);S1=(-.11,sh-.05)
    def arm(s,h,bend):return limb(k,s,h,.24,.24,bend,.088,.078,L['arm'],L['arm'])
    b0=arm(S0,arms[0],-1 if arms[0][1]<sh+.1 else 1);hand(k,*b0)
    if hold2:hold2(k,*b0)
    # body
    bl=.23 if kind in('sahib','seth') else .20
    p=k.path([(-.16,sh+.02),(-.05,sh+.06),(.08,sh+.06),(.17,sh+.02),(bl,sh-.24),(bl+.01,HY+.0),(.12,HY-.045),(-.12,HY-.045),(-bl+.01,HY+.0),(-bl+.02,sh-.24)],L['shirt'],.028)
    k.shade(p,.075,.0,40)
    if kind=='sahib':
        k.line([(.05,sh+.04),(.075,HY-.03)],.012,'#b9ab8c')
        for q in(.12,.23,.34,.45):k.oval(.085,sh-q,.016,.016,'#e2b33a',.008)
        k.path([(-.21,HY+.13),(.23,HY+.13),(.23,HY+.06),(-.21,HY+.06)],'#6b3f24',.018,True,False);k.path([(.05,HY+.14),(.13,HY+.14),(.13,HY+.05),(.05,HY+.05)],'#e2b33a',.014,True,False)
        for i,cc in enumerate(('#d23a34','#2f7ad0','#e2b33a')):k.path([(-.13+i*.05,sh-.10),(-.09+i*.05,sh-.10),(-.09+i*.05,sh-.16),(-.13+i*.05,sh-.16)],cc,.008,True,False)
    elif kind=='clerk':
        k.path([(.0,sh+.05),(.06,sh-.03),(.12,sh+.05)],'#ffffff',.014,True,False);k.path([(.05,sh-.02),(.08,sh-.03),(.085,sh-.2),(.06,sh-.24),(.04,sh-.2)],'#c8402f',.012)
    else:
        k.line([(.03,sh+.05),(.09,sh-.12),(.07,HY-.02)],.013,'#1d1615')
        for q in(.14,.26,.38):k.line([(.05,sh-q),(.12,sh-q)],.014,'#e8d9b0')
        k.path([(-.21,HY+.10),(.22,HY+.10),(.22,HY+.045),(-.21,HY+.045)],'#d99a2b' if kind!='seth' else '#e2b33a',.014,True,False)
    if rich or kind=='seth':
        k.line([(-.09,sh+.03),(.03,sh-.22),(.13,sh+.03)],.042);k.line([(-.09,sh+.03),(.03,sh-.22),(.13,sh+.03)],.024,'#ffd23f');k.oval(.03,sh-.25,.055,.055,'#ffd23f',.016);
    c.restore();legd(1);c.save();c.rotate(-math.degrees(lean)*.7,0,HY)
    p=k.path([(-bl+.03,HY+.05),(bl-.02,HY+.05),(.12,HY-.05),(-.12,HY-.05)],L['shirt'] if kind!='sahib' else '#fbf6ea',0)
    f0=arm(S1,arms[1],-1 if arms[1][1]<sh+.1 else 1)
    # head
    c.save();c.translate(.045+lean*.10,sh+.285+.4*br);c.rotate(-math.degrees(lean)*.25+tilt+look*7);R=.24;hr=L['hair']
    h=skia.Path();h.addOval(skia.Rect.MakeLTRB(-R,-R,R,R));c.drawPath(h,skia.Paint(Color=0xFFFFFFFF,AntiAlias=True))
    c.save();c.clipPath(h,True);c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((-.07*d,.09),.37,[0x00ffffff,0x00ffffff,0x5a6a5a78],[0,.62,1])))
    if expr in('happy','smug','laugh'):
        for x in(-.02,.20):k.oval(x,-.055,.04,.024,'#ffb0a8',0)
    c.restore();c.drawPath(h,skia.Paint(Color=INK,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.03))
    k.oval(-.135,-.02,.034,.048,SK,.02)
    ex=(.05,.168);ey=.02;bk=((t+seed*1.7)%2.9)<.11;big=1.55 if expr=='shock' else 1.12
    dx=.012+look*.0
    if rich:
        for x in ex:k.path([(x-.062,ey+.045),(x+.056,ey+.045),(x+.048,ey-.035),(x-.05,ey-.035)],'#17120f',.012,True,False);k.line([(x-.03,ey+.03),(x-.005,ey-.01)],.012,'#7fa8d8')
        k.line([(-.13,ey+.03),(.05,ey+.035)],.02)
    else:
        for i,x in enumerate(ex):
            if expr in('happy','laugh') or bk:
                s_=1 if expr in('happy','laugh') else -.4;k.line([(x-.034,ey-.01*s_),(x,ey+.024*s_),(x+.034,ey-.01*s_)],.02)
            else:
                k.oval(x,ey,.035*big*.9,.045*big,'#ffffff',.015);k.oval(x+dx,ey+(.0 if expr!='sad' else -.012),.017 if expr!='shock' else .011,.021 if expr!='shock' else .013,'#17120f',0)
                if expr in('smug','sly'):k.path([(x-.045,ey+.055),(x+.045,ey+.055),(x+.045,ey+.012),(x-.045,ey+.012)],SK,0,True,False);k.line([(x-.045,ey+.012),(x+.045,ey+.012)],.018)
            b={'calm':(.09,.09),'smug':(.10,.085),'sly':(.075,.11),'shock':(.155,.155),'happy':(.10,.10),'laugh':(.11,.10),'sad':(.08,.12),'angry':(.115,.055),'think':(.12,.10) if i else (.08,.08)}[expr];a,b=(b if i==0 else b[::-1])
            k.line([(x-.042,ey+a),(x+.04,ey+b)],.027,hr)
    mx,my=.112,-.108;tk=abs(math.sin(t*14+seed))*(.6+.4*math.sin(t*5.7))*talk
    if expr=='shock':k.oval(mx,my-.03,.048,.075+.008*math.sin(t*30),'#5a1f22',.018);k.oval(mx,my-.075,.028,.02,'#e2707a',0)
    elif expr=='laugh' or tk>.12:
        o=.075+.035*abs(math.sin(t*12)) if expr=='laugh' else .02+.07*tk
        k.path([(mx-.075,my+.012),(mx,my+.0),(mx+.075,my+.014),(mx+.036,my-o),(mx-.036,my-o)],'#5a1f22',.017);k.path([(mx-.05,my+.004),(mx+.05,my+.006),(mx+.044,my-.014),(mx-.044,my-.014)],'#ffffff',0,True,False)
    elif expr in('happy','smug','sly'):k.line([(mx-.062,my+.006),(mx,my-.022),(mx+.062,my+.022)],.02)
    elif expr=='sad':k.line([(mx-.045,my-.03),(mx,my+.0),(mx+.045,my-.03)],.02)
    elif expr=='angry':k.line([(mx-.045,my-.01),(mx+.05,my-.01)],.022)
    else:k.line([(mx-.035,my),(mx+.04,my)],.018)
    m=L['must']
    if m:
        w=.012*math.sin(t*9)*(talk or expr=='laugh')
        k.path([(mx,my+.062),(mx+.07*m+.02,my+.075),(mx+.135*m+.01,my+.05+w),(mx+.18*m,my+.10+w),(mx+.13*m,my+.012+w),(mx+.05*m,my+.012),(mx,my+.028),(mx-.05*m,my+.012),(mx-.13*m,my+.012+w),(mx-.18*m,my+.10+w),(mx-.135*m-.01,my+.05+w),(mx-.07*m-.02,my+.075)],hr,.014)
    if expr=='shock':
        for i,(x,y) in enumerate(((-.17,.10),(-.20,.0))):
            q=(t*1.6+i*.5)%1;k.oval(x-.12-.08*q,y+.05-.12*q,.016,.025,'#69c3f2',.009)
    # hats
    hop=.0 if expr!='shock' else .035+.02*math.sin(t*22)
    c.save();c.translate(0,hop)
    if kind=='sahib':
        k.path([(-.225,.0),(-.255,.10),(-.17,.13),(-.17,.0)],hr,.018)
        p=k.path([(-.225,.13),(-.215,.27),(-.09,.375),(.09,.375),(.205,.28),(.225,.13)],'#efe2bd',.028);k.shade(p,.06,.0,36)
        k.path([(-.225,.185),(.0,.165),(.225,.185),(.225,.13),(0,.11),(-.225,.13)],'#8a5a34',.016)
        p=k.path([(-.36,.085),(-.23,.15),(0,.125),(.24,.15),(.385,.07),(.24,.075),(0,.07),(-.23,.085)],'#efe2bd',.026);k.oval(0,.385,.03,.02,'#d9c48e',.016)
    elif kind=='clerk':
        k.path([(-.225,.0),(-.255,.10),(-.17,.13),(-.17,.0)],hr,.018)
        p=k.path([(-.23,.10),(-.215,.32),(.19,.32),(.225,.10)],'#c8402f',.028,True,False);k.path([(-.23,.155),(.225,.155),(.225,.10),(-.23,.10)],'#26375f',.016,True,False);k.path([(.05,.125),(.23,.13),(.34,.075),(.26,.07)],'#1d1615',.018);k.oval(.12,.22,.03,.035,'#e2b33a',.012)
    elif kind=='aunty':
        k.path([(-.245,-.02),(-.25,.14),(-.12,.27),(.06,.29),(.21,.17),(.235,.09),(.10,.17),(-.06,.15),(-.165,.05),(-.18,-.05)],hr,.024);k.oval(-.20,.24,.10,.095,hr,.024);k.oval(-.16,.20,.03,.03,'#ff6f91',.012)
    else:
        if kind!='seth':k.path([(-.235,-.03),(-.255,.10),(-.17,.12),(-.17,-.01)],hr,.018)
        p=k.path([(-.43,.055),(-.22,.20),(.0,.405),(.02,.405),(.24,.20),(.45,.055),(.2,.09),(0,.075),(-.2,.09)],'#e6c878',.028);k.shade(p,.05,.03,36)
        for a,b in((-.3,-.02),(-.12,.0),(.12,.02),(.32,.02)):k.line([(b,.385),(a,.095)],.009,'#b8924a',False)
        k.line([(-.33,.105),(-.11,.135),(.12,.135),(.35,.105)],.009,'#b8924a')
        if kind=='seth':k.path([(-.27,.165),(-.13,.185),(.14,.185),(.29,.165),(.22,.215),(-.20,.215)],'#e2b33a',.012)
    c.restore();c.restore()
    hand(k,*f0)
    if hold:hold(k,*f0)
    c.restore();c.restore()
# ---- props
def stick(k,x,y):k.line([(x-.12,y-.30),(x+.16,y+.62)],.06);k.line([(x-.12,y-.30),(x+.16,y+.62)],.034,'#a9743a')
def lantern(k,x,y):
    k.line([(x,y),(x,y-.10)],.018);k.path([(x-.07,y-.10),(x+.07,y-.10),(x+.09,y-.32),(x-.09,y-.32)],'#ffe08a',.022,True,False);k.oval(x,y-.23,.03,.055,'#ff9a2e',0);k.path([(x-.10,y-.08),(x+.10,y-.08),(x+.07,y-.12),(x-.07,y-.12)],'#4a3a2c',.016,True,False);k.path([(x-.10,y-.31),(x+.10,y-.31),(x+.10,y-.36),(x-.10,y-.36)],'#4a3a2c',.016,True,False)
def tailp(k,x,y,t=0):
    P=[(x,y),(x+.02,y-.12),(x+.09+.03*math.sin(t*6),y-.24),(x+.02+.05*math.sin(t*6),y-.38)];k.line(P,.062);k.line(P,.036,'#efa0a0')
def coin(k,x,y,r=.075,t=0):
    q=max(.15,abs(math.cos(t*7)));k.oval(x,y,r*q,r,'#ffd23f',.02);k.oval(x,y,r*.6*q,r*.6,'#ffe88a',.0)
def scissors(k,x,y,op):
    for s in(-1,1):
        a=s*op;ca,sa=math.cos(a),math.sin(a);k.path([(x,y+.012*s),(x+.27*ca,y+.27*sa),(x+.02,y-.014*s)],'#cfd8dc',.014,True,False);k.oval(x-.075*ca,y-.075*sa*1.6-.0,.042,.034,None,.024,col('#c8402f'))
def newsp(k,x,y):
    k.path([(x-.05,y-.20),(x+.26,y-.16),(x+.25,y+.24),(x-.05,y+.20)],'#f4efe2',.02,True,False)
    for i in range(5):k.line([(x+.0,y+.12-i*.065),(x+.21,y+.15-i*.065)],.012,'#8a8478',False)
def poster(c,lines,w=1.25,h=.95,bg='#fff3d0',fg='#b0281e',stamp=None,sr=0,torn=0):
    k=Cv(c)
    if torn:
        for s in(-1,1):
            c.save();c.translate(s*torn*.5,-torn*torn*1.2);c.rotate(-s*torn*50);z=[(0,h/2),(s*w/2,h/2),(s*w/2,-h/2),(.06*s,-h/2),(-.05,-h*.25),(.05,0),(-.04,h*.25)];k.path(z,bg,.026,True,False);c.restore()
        return
    k.path([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],bg,.03,True,False);k.path([(-w/2+.05,-h/2+.05),(w/2-.05,-h/2+.05),(w/2-.05,h/2-.05),(-w/2+.05,h/2-.05)],None,.014,True,False,col(fg))
    n=len(lines);
    for i,(tx,sz) in enumerate(lines):text(c,tx,0,h/2-h*(i+.5)/n*.86-.07,sz,fg)
    if stamp:
        c.save();c.rotate(14);s=stamp[1];c.scale(s,s);k.path([(-.56,-.15),(.56,-.15),(.56,.15),(-.56,.15)],'#ffffff',.045,True,False,col('#d01f1f'));text(c,stamp[0],0,0,.19,'#d01f1f');c.restore()
# ---- rat : origin at feet, facing +x, body ~.62 long
def rat(c,d=1,t=0,ph=None,tail=True,expr='calm',dead=False,stand=False,arms=None,scale=1,look=0,seed=0,hat=None,band=False,jump=0,cl=0,hold=None,preg=0,bow=False):
    k=Cv(c);G=['#8d8794','#9c8672','#75707f'][cl%3];G2=['#6f6a77','#7d6957','#5a5664'][cl%3];P='#f2a7a7';c.save();c.scale(d*scale,scale);c.translate(0,jump)
    if dead:c.scale(1,-1);c.translate(0,-.36)
    run=ph is not None
    def feet(xs,yb,c2):
        for x,o in xs:
            if run:a=ph+o;fx=x+.10*math.sin(a);fy=.02+.07*max(0,math.cos(a))
            else:fx,fy=x,.02
            k.line([(x,yb),(fx,fy+.03)],.075);k.line([(x,yb),(fx,fy+.03)],.042,c2);k.oval(fx+.03,fy,.05,.026,P,.016)
    if stand:
        w=.015*math.sin(t*3+seed)
        if tail:T=[(-.10,.08),(-.26,.03),(-.38,.10),(-.45+.04*math.sin(t*4),.24)];k.line(T,.062);k.line(T,.036,P)
        for x in(.09,-.07):k.oval(x+.03,.025,.085,.034,P,.018)
        p=k.path([(-.15,.06),(-.17-.03*preg,.26),(-.10,.50+w),(.07,.50+w),(.14+.05*preg,.28),(.13,.06)],G,.028);k.path([(-.03,.10),(-.04,.28),(.0,.42),(.09,.40),(.12+.05*preg,.26),(.10,.09)],'#e9dfe0',0);k.shade(p,.06,0,34)
        if not tail and band:k.path([(-.20,.16),(-.12,.18),(-.12,.07),(-.20,.09)],'#ffffff',.018);k.line([(-.19,.125),(-.13,.125)],.016,'#d23a34')
        ar=arms or ((.16,.26),(.12,.25))
        for (x0,y0),(x,y) in zip(((.07,.38),(-.07,.38)),ar):k.line([(x0,y0),((x0+x)/2+.02,(y0+y)/2-.04),(x,y)],.066);k.line([(x0,y0),((x0+x)/2+.02,(y0+y)/2-.04),(x,y)],.036,G);k.oval(x,y,.034,.034,P,.016)
        if hold:hold(k,ar)
        hx,hy=.0,.60+w
    else:
        g=.035*math.sin((ph or 0)*2) if run else .006*math.sin(t*3+seed);
        if tail:
            q=t*(14 if run else 3);T=[(-.30,.20+g),(-.45,.20+.04*math.sin(q)),(-.58,.27+.06*math.sin(q-1)),(-.74,.24+.09*math.sin(q-2))];k.line(T,.066);k.line(T,.038,P)
        feet(((.20,1.2),(-.20,4.0)),.16,G2)
        p=k.path([(-.33,.17+g),(-.27,.33+g),(-.06,.39+g*.4),(.16,.33-g),(.26,.22-g),(.16,.10),(-.20,.09)],G,.028);k.shade(p,0,.06,38);feet(((.12,0),(-.24,2.7)),.15,G)
        if not tail:
            k.oval(-.345,.20+g,.045,.04,P,.02)
            if band:k.path([(-.43,.27+g),(-.32,.28+g),(-.32,.13+g),(-.43,.14+g)],'#ffffff',.018);k.line([(-.42,.205+g),(-.33,.205+g)],.02,'#d23a34');k.line([(-.375,.255+g),(-.375,.155+g)],.02,'#d23a34')
        hx,hy=.24,.30-g*1.2
    c.save();c.translate(hx,hy);c.rotate(look*10+(6*math.sin((ph or 0)*2) if run else 0))
    k.oval(-.05,.145,.085,.09,G2,.024);k.oval(-.045,.145,.05,.055,P,0)
    p=k.path([(-.12,-.04),(-.10,.10),(.02,.15),(.14,.08),(.27,-.01),(.26,-.06),(.12,-.10),(-.04,-.11)],G,.026);k.shade(p,0,.04,30)
    k.oval(-.005,.155,.085,.09,G,.024);k.oval(.0,.155,.052,.058,P,0)
    k.oval(.275,-.018,.032,.028,'#ff8f9a',.016)
    for a in(-.03,.0,.03):k.line([(.21,-.03+a*.4),(.33,-.055+a*1.8)],.007)
    e={'shock':1.4,'happy':1,'calm':1,'sly':1,'angry':1}.get(expr,1);bk=((t*1.1+seed)%2.6)<.1
    if dead:
        for a in(-1,1):k.line([(.075,.045-.03*a),(.135,.045+.03*a)],.017)
    elif expr=='happy' or bk:k.line([(.07,.035),(.105,.065),(.14,.035)],.02)
    else:
        k.oval(.105,.05,.044*e,.052*e,'#ffffff',.015);k.oval(.12,.048,.02,.025,'#17120f',0);k.oval(.126,.058,.007,.008,'#ffffff',0)
        if expr=='sly':k.path([(.066,.062),(.078,.092),(.105,.103),(.132,.092),(.146,.062)],G,.014,True,False)
        if expr=='angry':k.line([(.05,.12),(.15,.085)],.024)
    if expr=='shock':k.oval(.17,-.075,.028,.036,'#5a1f22',.013)
    elif expr in('happy','sly'):k.line([(.12,-.06),(.18,-.075),(.235,-.05)],.016);k.path([(.185,-.062),(.215,-.06),(.205,-.10),(.19,-.10)],'#ffffff',.010,True,False)
    else:k.path([(.19,-.055),(.225,-.05),(.215,-.095),(.195,-.095)],'#ffffff',.010,True,False)
    if hat=='top':k.path([(-.09,.20),(.10,.19),(.08,.39),(-.08,.40)],'#1d1a22',.022,True,False);k.path([(-.09,.25),(.10,.24),(.10,.205),(-.09,.21)],'#d23a34',.012,True,False);k.line([(-.15,.20),(.16,.185)],.04)
    if bow or hat=='bow':
        for s in(-1,1):k.path([(-.05,.235),(-.05+s*.10,.29),(-.05+s*.10,.18)],'#ff5f8f',.016)
        k.oval(-.05,.235,.025,.025,'#ff8fb3',.012)
    c.restore();c.restore()
# ---- fx
def bang(c,s='!',colr='#ffd23f',size=.5):text(c,s,0,0,size,colr,.045)
def puff(c,q,r=.3,cc='#e9dcc0'):
    k=Cv(c)
    for i in range(7):
        a=i*.9;x=math.cos(a)*r*q;y=abs(math.sin(a))*r*q*.8;s=.10*(1-q)*(1+.4*(i%3))
        if s>.012:k.oval(x,y,s,s,cc,.012)
def heart(c,s=1):
    k=Cv(c);c.scale(s,s);k.path([(0,-.11),(-.12,.02),(-.10,.10),(-.03,.10),(0,.05),(.03,.10),(.10,.10),(.12,.02)],'#ff4f6d',.018)
def bulb(c,on):
    k=Cv(c)
    if on:
        for i in range(8):a=i*math.pi/4;k.line([(math.cos(a)*.24,math.sin(a)*.24+.06),(math.cos(a)*.34,math.sin(a)*.34+.06)],.03,'#ffd23f')
    k.path([(-.12,.08),(-.08,.19),(.0,.225),(.08,.19),(.12,.08),(.05,-.05),(-.05,-.05)],'#fff27a' if on else '#d8dde0',.024);k.path([(-.05,-.05),(.05,-.05),(.04,-.15),(-.04,-.15)],'#8a8f94',.018,True,False)
def splash(c,q):
    k=Cv(c)
    for i in range(12):
        a=.5+i*.19;v=1.1+.5*((i*7)%5)/5;x=math.cos(a)*v*q*.8;y=math.sin(a)*v*q*1.3-1.6*q*q
        if y>-.05:k.oval(x,y,.035,.045,'#8fdcf2',.012)
if __name__=='__main__':
    s=skia.Surface(1500,1500);c=s.getCanvas();c.clear(0xFFd9c9a0)
    def at(x,y,z,f):
        c.save();c.translate(x,y);c.scale(z,-z);f();c.restore()
    A=[dict(kind='sahib',expr='smug',arms=((.33,.95),(-.30,.78))),dict(kind='sahib',expr='shock',arms=((.42,1.35),(-.42,1.35)),d=-1),dict(kind='clerk',expr='calm',walk=.8),dict(kind='hunter',expr='angry',walk=1.2,run=1,hold=stick),dict(kind='farmer',expr='sly',arms=((.36,.95),(.24,.9)),hold=lambda k,x,y:scissors(k,x,y,.3)),dict(kind='aunty',expr='happy',arms=((.35,1.0),(-.06,.7)),hold2=lambda k,x,y:tailp(k,x,y)),dict(kind='seth',expr='happy',rich=True,sit=True)]
    for i,a in enumerate(A):at(110+i*208,430,205,lambda:man(c,t=.5+i,**a))
    B=[dict(ph=.6),dict(ph=2,tail=False,band=True,expr='shock'),dict(stand=True,expr='happy',tail=False,band=True,arms=((.25,.5),(-.2,.5))),dict(stand=True,expr='sly',hat='top',cl=1),dict(stand=True,bow=True,preg=1,cl=2,expr='happy'),dict(dead=True)]
    for i,b in enumerate(B):at(150+i*240,760,300,lambda:rat(c,1,.7,**b))
    at(250,1050,220,lambda:poster(c,[('POONCH LAO,',.17),('INAAM PAO!',.17),('1 POONCH = 1 CENT',.115)]));at(700,1050,220,lambda:poster(c,[('POONCH LAO,',.17),('INAAM PAO!',.17),('1 POONCH = 1 CENT',.115)],stamp=('INAAM BAND',1)));at(1050,1050,220,lambda:bulb(c,True));at(1200,1050,220,lambda:bang(c));at(1350,1050,220,lambda:heart(c))
    s.makeImageSnapshot().save('cast.png')
