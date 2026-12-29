# 2D cut-out characters drawn as vectors. Units: metres, origin at feet, y up. Facing +x (d=1) or -x.
import skia, math
INK=0xFF17120F
def col(h,a=255):h=h.lstrip('#');return (a<<24)|int(h,16)
class Cv:
    def __init__(s,c):s.c=c
    def path(s,pts,fill=None,lw=.028,closed=True,smooth=True,ink=INK):
        p=skia.Path()
        n=len(pts)
        if smooth and n>2:
            if closed:
                p.moveTo(*pts[0])
                for i in range(n):
                    a,b,c,d=pts[(i-1)%n],pts[i],pts[(i+1)%n],pts[(i+2)%n];k=.17
                    p.cubicTo(b[0]+(c[0]-a[0])*k,b[1]+(c[1]-a[1])*k,c[0]-(d[0]-b[0])*k,c[1]-(d[1]-b[1])*k,*c)
            else:
                p.moveTo(*pts[0])
                for i in range(n-1):
                    a,b,c,d=pts[max(i-1,0)],pts[i],pts[i+1],pts[min(i+2,n-1)];k=.17
                    p.cubicTo(b[0]+(c[0]-a[0])*k,b[1]+(c[1]-a[1])*k,c[0]-(d[0]-b[0])*k,c[1]-(d[1]-b[1])*k,*c)
        else:
            p.moveTo(*pts[0]);[p.lineTo(*q) for q in pts[1:]]
        if closed:p.close()
        if fill:s.c.drawPath(p,skia.Paint(Color=col(fill),AntiAlias=True))
        if lw:s.c.drawPath(p,skia.Paint(Color=ink,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=lw,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap))
        return p
    def line(s,pts,w,c=INK,smooth=True):
        s.path(pts,None,w,False,smooth,c if isinstance(c,int) else col(c))
    def oval(s,x,y,rx,ry,fill,lw=.028,ink=INK):
        r=skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry)
        if fill:s.c.drawOval(r,skia.Paint(Color=col(fill),AntiAlias=True))
        if lw:s.c.drawOval(r,skia.Paint(Color=ink,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=lw))
    def shade(s,path,x,y,a=46):
        s.c.save();s.c.clipPath(path,True);s.c.translate(x,y);q=skia.Path(path);q.setFillType(skia.PathFillType.kInverseWinding);s.c.drawPath(q,skia.Paint(Color=(a<<24)|0x241040,AntiAlias=True));s.c.restore()
def limb(k,a,b,bend,w=.075,c=INK):
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2;dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy)+1e-6
    k.line([a,(mx-dy/L*bend,my+dx/L*bend),b],w,c)
def person(c,kind='jadav',d=1,t=0,walk=None,arms=None,expr='calm',talk=0,sit=False,lean=0,look=0,hold=None,seed=0,medal=False,bob=0):
    """arms: ((lx,ly),(rx,ry)) hand positions; back arm, front arm"""
    k=Cv(c);c.save();c.scale(d,1);blink=((t*1.0+seed*1.7)%3.1)<.1
    J=kind in('jadav','old');y0=0
    hip=.62;sh=1.13;HX,HY=.05+lean*.25,1.45
    if sit:c.translate(0,-.40)
    breathe=.008*math.sin(t*2.3+seed);HY+=breathe*1.5+bob
    # legs
    if sit:
        k.line([(0,.5),(.30,.66),(.42,.42)],.085);k.line([(-.02,.5),(.22,.70),(.30,.42)],.085)
        for x in(.44,.32):k.oval(x+.05,.43,.075,.035,'#ffffff' if J else '#2a221e',.022)
    else:
        ph=0 if walk is None else walk;st=0 if walk is None else .17
        for o in(math.pi,0):
            f=(math.sin(ph+o)*st+(.07 if o else -.05),max(0,math.cos(ph+o))*(.09 if walk is not None else 0)+.04)
            limb(k,(.03 if o else -.03,hip),f,.03 if walk is not None else .0,.085)
            if J:k.oval(f[0]+.045,f[1]-.005,.085,.037,'#ffffff',.022)
            else:k.path([(f[0]-.06,f[1]+.09),(f[0]+.05,f[1]+.09),(f[0]+.14,f[1]),(f[0]+.12,f[1]-.04),(f[0]-.07,f[1]-.04)],'#3a2a22',.022)
    aw=math.sin(walk)*.16 if walk is not None else 0
    if arms is None:arms=((.13-aw,.66),(-.10+aw,.65))
    (bx,by),(fx,fy)=arms
    if sit and arms==((.13-aw,.66),(-.10+aw,.65)):bx,by,fx,fy=.33,.62,.36,.70
    c.save();c.rotate(-math.degrees(lean)*.55,0,hip)
    limb(k,(.12,sh-.06),(bx,by),.05,.07);k.oval(bx,by,.052,.052,'#ffffff',.022)
    if hold and hold[0]=='back':hold[1](k,bx,by)
    # torso
    if J:
        shirt='#f6f1e4' if kind=='jadav' else '#4d9a57'
        p=k.path([(-.17,sh),(-.06,sh+.05),(.09,sh+.05),(.18,sh),(.20,.86),(.20,hip+.02),(-.20,hip+.02),(-.20,.86)],shirt,.028);k.shade(p,.07,.0,40)
        # lungi
        sw=.03*math.sin((walk or 0)) if walk is not None else 0
        if not sit:
            p=k.path([(-.205,.72),(.205,.72),(.235+sw,.45),(.24+sw,.27),(-.24+sw,.27),(-.235+sw,.45)],'#3f6fb5' if kind=='jadav' else '#8a4b34',.028)
            c.save();c.clipPath(p,True)
            for i in range(-3,4):k.line([(i*.085,.73),(i*.095+sw,.25)],.014,'#e8d9a0',False)
            for y in(.34,.46,.58):k.line([(-.3,y),(.3,y)],.014,'#e8d9a0',False)
            c.restore();k.shade(p,.07,0,40)
        else:
            p=k.path([(-.2,.72),(.2,.74),(.36,.74),(.38,.58),(.2,.46),(-.2,.44)],'#3f6fb5' if kind=='jadav' else '#8a4b34',.028);k.shade(p,-.02,.06,40)
        # gamosa: white cloth, red woven ends
        g=k.path([(-.13,sh+.07),(.12,sh+.07),(.17,sh-.02),(.13,.80),(.05,.80),(.075,sh-.04),(-.10,sh-.03)],'#fffdf6',.024)
        k.path([(.125,.86),(.05,.86),(.05,.80),(.13,.80)],'#d3262e',.018,True,False);k.line([(.055,.90),(.132,.90)],.016,'#d3262e')
    else:
        p=k.path([(-.18,sh),(-.06,sh+.05),(.09,sh+.05),(.19,sh),(.21,.86),(.21,hip-.02),(-.21,hip-.02),(-.21,.86)],'#c7a764',.028);k.shade(p,.07,0,42)
        k.path([(-.2,.69),(.2,.69),(.2,.62),(-.2,.62)],'#4a3222',.02,True,False);k.path([(.03,.70),(.11,.70),(.11,.61),(.03,.61)],'#e4b93c',.016,True,False)
        if not sit:
            pass
        k.line([(.05,sh+.03),(.055,.72)],.014,'#7d6536');k.path([(.09,.99),(.17,.99),(.17,.89),(.09,.89)],None,.014,True,False)
        k.path([(-.18,sh+.01),(-.07,sh+.04),(-.08,sh-.01),(-.19,sh-.03)],'#2f6b3b',.016)
    if medal:
        k.line([(-.07,sh+.03),(.03,.90),(.11,sh+.03)],.032,'#e8752b');k.oval(.03,.86,.055,.055,'#f3c33c',.02);k.oval(.03,.86,.026,.026,'#fff0a8',.0)
    limb(k,(-.12,sh-.06),(fx,fy),-.05,.07);k.oval(fx,fy,.055,.055,'#ffffff',.022)
    if hold and hold[0]=='front':hold[1](k,fx,fy)
    c.restore()
    # head
    c.save();c.translate(HX,HY);c.rotate(-math.degrees(lean)*.5+look*8);R=.235
    hair={'jadav':'#231a17','old':'#a9a6a2','officer':'#2b1d16','officer2':'#59341d','boss':'#77716b'}[kind]
    if J:k.path([(-.235,-.09),(-.275,.05),(-.23,.19),(-.10,.285),(.06,.28),(.17,.21),(.0,.1),(-.12,-.1)],hair,.026)
    h=skia.Path();h.addOval(skia.Rect.MakeLTRB(-R,-R,R,R));c.drawPath(h,skia.Paint(Color=0xFFFFFFFF,AntiAlias=True))
    # soft ball shading
    c.save();c.clipPath(h,True);c.drawPaint(skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((-.07*d,.08),.37,[0x00ffffff,0x00ffffff,0x5a6a5a78],[0,.62,1])));c.restore()
    c.drawPath(h,skia.Paint(Color=INK,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.03))
    k.oval(-.13,-.02,.032,.045,'#ffffff',.02)
    ex=(.045,.165);ey=.015
    big={'shock':1.45,'happy':1,'sad':.95}.get(expr,1.0)
    for i,x in enumerate(ex):
        if expr in('happy','laugh') or blink:
            s_=1 if expr in('happy','laugh') else -.4
            k.line([(x-.03,ey-.008*s_),(x,ey+.02*s_),(x+.03,ey-.008*s_)],.018)
        else:
            k.oval(x,ey,.034*big*.9,.043*big,'#ffffff',.015);k.oval(x+.010+look*.01,ey-(.012 if expr=='sad' else 0),.016,.02,'#17120f',0)
            if expr in('calm','smug','det'):k.line([(x-.034,ey+.018),(x+.034,ey+.018)],.02)
        br={'sad':(.075,.105),'det':(.10,.068),'smug':(.09,.085),'shock':(.135,.135),'happy':(.095,.1),'laugh':(.105,.1),'calm':(.085,.085),'angry':(.11,.06)}[expr]
        a,b=(br if i==0 else br[::-1]);k.line([(x-.038,ey+a-(.0)),(x+.036,ey+b)],.024,hair if kind!='old' else '#8b8884')
    if expr=='sad':
        for x,o in((.03,0),(.18,.5)):
            q=(t*1.1+o)%1;k.oval(x-.005,ey-.05-.17*q,.017,.026,'#69c3f2',.010)
    # mouth
    mx,my=.105,-.105;tk=abs(math.sin(t*13+seed))*(.6+.4*math.sin(t*5.3))*talk
    if expr=='shock':k.oval(mx,my-.02,.04,.066,'#5a1f22',.018)
    elif expr=='laugh' or (tk>.16 and expr!='sad'):
        o=.05+.03*abs(math.sin(t*11)) if expr=='laugh' else .015+.05*tk
        k.path([(mx-.062,my+.018),(mx,my+.008),(mx+.062,my+.018),(mx+.03,my-o),(mx-.03,my-o)],'#5a1f22',.017)
    elif expr=='happy':k.line([(mx-.055,my+.016),(mx,my-.014),(mx+.055,my+.018)],.018)
    elif expr=='sad':k.line([(mx-.04,my-.022),(mx,my+.004),(mx+.04,my-.022)],.018)
    else:k.line([(mx-.035,my),(mx+.04,my+(.012 if expr=='smug' else 0))],.018)
    if kind in('officer','boss','old'):
        k.path([(mx-.085,my+.022),(mx-.03,my+.055),(mx,my+.045),(mx+.03,my+.055),(mx+.085,my+.022),(mx+.03,my+.026),(mx,my+.022),(mx-.03,my+.026)],hair,.010)
    if kind=='old':
        k.path([(-.10,-.20),(.0,-.165),(.105,-.175),(.18,-.13),(.215,-.08),(.17,-.225),(.08,-.285),(-.02,-.26)],'#c9c6c1',.018)
    # hair / hats
    if J:
        w=.012*math.sin(t*2)
        k.path([(-.242,.03),(-.225,.17),(-.12,.27+w),(.03,.292+w),(.16,.235),(.222,.12),(.13,.155),(.05,.125),(-.03,.165),(-.10,.10),(-.165,.09),(-.19,.0)],hair,.026)
    else:
        cc='#8f7440'
        k.path([(-.235,.0),(-.25,.10),(-.17,.12),(-.17,.0)],hair,.018)
        p=k.path([(-.27,.12),(-.28,.23),(-.13,.33),(.10,.335),(.27,.25),(.245,.12),(0,.105)],cc,.028);k.shade(p,.06,.02,40)
        k.path([(-.262,.10),(-.262,.155),(.0,.14),(.25,.155),(.25,.10),(0,.085)],'#3a2a1c',.02);k.path([(.05,.11),(.25,.125),(.345,.075),(.28,.065),(.08,.075)],'#241a13',.02);k.oval(.10,.21,.035,.042,'#e4b93c',.014)
    c.restore();c.restore()
def pot(k,x,y):
    k.path([(x-.15,y+.10),(x-.19,y-.03),(x-.10,y-.17),(x+.10,y-.17),(x+.19,y-.03),(x+.15,y+.10)],'#b9592f',.026);k.path([(x-.17,y+.14),(x+.17,y+.14),(x+.16,y+.08),(x-.16,y+.08)],'#d3713f',.022,True,False)
def can(k,x,y):
    k.line([(x-.02,y),(x+.05,y-.13)],.02);k.path([(x-.10,y-.12),(x+.12,y-.12),(x+.10,y-.33),(x-.08,y-.33)],'#8fa0a8',.024,True,False)
def sapling(k,x,y):
    k.line([(x,y-.12),(x+.01,y+.28)],.022,'#5f8f2a')
    for a,h in((.5,.1),(2.4,.16),(.9,.22),(2.1,.28)):
        q=(x+math.cos(a)*.16,y+h+math.sin(a)*.08);k.path([(x,y+h),((x+q[0])/2,q[1]+.02),q,((x+q[0])/2,q[1]-.03)],'#6cbb2f',.014)
def snake(c,dead=True,col_='#6d8a3a',t=0,d=1):
    k=Cv(c);c.save();c.scale(d,1)
    n=26;P=[]
    for i in range(n):
        u=i/(n-1);x=-.62+1.05*u;y=.10+.085*math.sin(u*11+(0 if dead else -t*5))*(1-.35*u);P.append((x,y))
    k.line(P,.135);k.line(P,.085,col_)
    for i in range(2,n-3,3):x,y=P[i];k.oval(x,y+.005,.026,.018,'#c9b04a',0)
    k.line([(P[0][0]-.10,P[0][1]-.015),P[0]],.06);x,y=P[-1]
    if dead:
        k.path([(x-.03,y+.075),(x+.10,y+.085),(x+.21,y+.02),(x+.10,y-.055),(x-.03,y-.05)],col_,.024)
        for a in(-1,1):k.line([(x+.075-.028,y+.028-.028*a),(x+.075+.028,y+.028+.028*a)],.016)
        k.line([(x+.205,y+.005),(x+.27,y-.05),(x+.30,y-.045)],.016,'#d8283a')
    else:
        k.path([(x-.03,y+.075),(x+.05,y+.17),(x+.17,y+.16),(x+.24,y+.09),(x+.12,y+.045),(x+.03,y-.05)],col_,.024);k.oval(x+.10,y+.12,.02,.024,'#ffffff',.012);k.oval(x+.106,y+.12,.009,.012,'#17120f',0)
        if (t*1.7)%1<.35:k.line([(x+.24,y+.085),(x+.31,y+.075),(x+.34,y+.09)],.013,'#d8283a')
    c.restore()
def leg(k,x,y0,y1,w,f,ph,amp,foot=None):
    s=math.sin(ph)*amp;l=max(0,math.cos(ph))*amp*.3;k.path([(x-w,y0),(x+w,y0),(x+w*.85+s,y1+l),(x-w*.85+s,y1+l)],f,0,True,False);k.line([(x-w,y0-.12),(x-w*.85+s,y1+l),(x+w*.85+s,y1+l),(x+w,y0-.12)],.03,INK,False)
    if foot:k.path([(x-w*.85+s,y1+l+.09),(x+w*.85+s,y1+l+.09),(x+w*.95+s,y1+l),(x-w*.95+s,y1+l)],foot,.02,True,False)
def elephant(c,d=1,t=0,ph=None,calf=False,trunk=0,lie=False,eye='open'):
    k=Cv(c);c.save();c.scale(d,1)
    G,G2='#8d93a1','#767c8b'
    if calf:c.scale(.5,.5)
    b=.02*math.sin(t*1.6)
    if lie:c.translate(0,-.78)
    k.line([(-1.42,1.75),(-1.62,1.35),(-1.58+.06*math.sin(t*2.4),1.0)],.06);k.line([(-1.58+.06*math.sin(t*2.4),1.0),(-1.60,.86)],.11)
    p0=ph if ph is not None else 0;am=.24 if ph is not None else 0
    if not lie:
        leg(k,-.80,1.1,.0,.21,G2,p0+math.pi,am,'#e8dfc8');leg(k,.72,1.1,.0,.20,G2,p0,am,'#e8dfc8')
    bd=k.path([(-1.42,1.55),(-1.25,2.25),(-.55,2.62+b),(.30,2.52+b),(.95,2.45),(1.05,1.6),(.75,.98),(-.2,.82),(-1.10,.95)],G,.04);k.shade(bd,.02,.30,46)
    if not lie:
        leg(k,-1.02,1.15,.0,.23,G,p0,am,'#f3ead2');leg(k,.42,1.10,.0,.22,G,p0+math.pi,am,'#f3ead2')
    else:
        k.path([(-1.2,1.0),(-.4,1.05),(-.35,.80),(-1.25,.78)],G,.035);k.path([(.2,1.05),(1.25,1.02),(1.35,.80),(.2,.78)],G,.035)
    # head
    c.save();c.translate(1.15,2.15);c.rotate(3*math.sin(t*1.2))
    s=.10*math.sin(t*1.8);T=[(.42,.05),(.62,-.45),(.60+s*.5,-1.0),(.62+s,-1.45),(.80+s,-1.62)] if not trunk else [(.42,.05),(.72,-.35),(.95,-.55),(1.25,-.35+s*.6),(1.38,.05+s)]
    if lie and not trunk:T=[(.42,.05),(.66,-.4),(.72,-.8),(.95+s*.4,-1.12),(1.25+s*.4,-1.12)]
    for w,cc in((.36,INK),(.29,G)):
        k.line(T,w*.85,cc)
    k.line(T[:3],.36,INK);k.line(T[:3],.285,G)
    hd=k.path([(-.45,.25),(-.20,.62),(.15,.66),(.50,.40),(.62,.0),(.42,-.38),(.05,-.50),(-.35,-.35)],G,.04);k.shade(hd,.0,.14,40)
    k.path([(.36,-.28),(.62,-.52),(.92,-.50),(.62,-.36),(.46,-.18)],'#fff6e0',.026)
    if eye=='open' and (t%2.7)>.12:k.oval(.30,.10,.055,.065,'#ffffff',.022);k.oval(.325,.095,.026,.034,'#17120f',0)
    else:k.line([(.23,.10),(.30,.07),(.37,.10)],.03)
    k.line([(.20,.22),(.38,.24)],.03)
    c.save();c.translate(-.12,.12);c.scale(1+.16*math.sin(t*2.6),1);p=k.path([(.05,.35),(-.35,.46),(-.72,.20),(-.70,-.35),(-.38,-.72),(-.02,-.42),(.10,-.05)],G2,.04)
    k.path([(-.05,.2),(-.35,.28),(-.55,.08),(-.52,-.30),(-.34,-.50),(-.10,-.28)],'#a98f96',0);c.restore()
    c.restore();c.restore()
def deer(c,d=1,t=0):
    k=Cv(c);c.save();c.scale(d,1);B='#c98a4b';D='#a86e38'
    for x,o in((-.36,1),(.30,2)):leg(k,x,.6,0,.045,D,0,0,'#3a2a20')
    p=k.path([(-.52,.95),(-.35,1.10),(.10,1.06),(.45,1.12),(.52,.85),(.35,.62),(-.15,.60),(-.48,.66)],B,.028);k.shade(p,0,.10,40)
    for x,y in((-.32,.97),(-.15,.90),(.02,.98),(.15,.86),(-.24,.82),(.28,.95)):k.oval(x,y,.026,.022,'#fff1d6',0)
    for x in(-.44,.40):leg(k,x,.68,0,.05,B,0,0,'#3a2a20')
    k.path([(-.52,.95),(-.62,1.05+.05*math.sin(t*9)),(-.60,.86)],'#fff6e6',.022)
    hy=.03*math.sin(t*1.7);k.path([(.36,1.10),(.52,1.42+hy),(.66,1.38+hy),(.54,.92)],B,.028)
    k.line([(.58,1.60+hy),(.50,1.85+hy),(.60,2.05+hy)],.03,'#6b4a2a');k.line([(.51,1.82+hy),(.40,1.95+hy)],.024,'#6b4a2a');k.line([(.66,1.60+hy),(.72,1.85+hy),(.68,2.03+hy)],.03,'#6b4a2a')
    e=.03*math.sin(t*6);k.path([(.52,1.55+hy),(.34,1.64+hy+e),(.40,1.50+hy)],B,.022)
    k.path([(.48,1.56+hy),(.62,1.64+hy),(.76,1.54+hy),(.96,1.42+hy),(.93,1.33+hy),(.70,1.33+hy),(.52,1.38+hy)],B,.028);k.oval(.94,1.39+hy,.03,.026,'#17120f',0)
    if (t%2.3)>.1:k.oval(.70,1.51+hy,.032,.038,'#ffffff',.014);k.oval(.712,1.51+hy,.016,.022,'#17120f',0)
    c.restore()
def rhino(c,d=1,t=0,ph=None):
    k=Cv(c);c.save();c.scale(d,1);G='#8b8a93';D='#73727d';p0=ph or 0;a=.14 if ph is not None else 0
    leg(k,-.62,.7,0,.15,D,p0+3.14,a,'#d8d0bd');leg(k,.60,.7,0,.15,D,p0,a,'#d8d0bd')
    p=k.path([(-1.05,1.05),(-.85,1.48),(-.2,1.60),(.45,1.62),(.88,1.40),(.95,.85),(.5,.52),(-.4,.48),(-.95,.62)],G,.036);k.shade(p,0,.16,44)
    k.line([(-.50,1.52),(-.58,1.1),(-.46,.56)],.026);k.line([(.40,1.58),(.28,1.1),(.42,.58)],.026)
    for x,y in((-.75,1.15),(-.72,.9),(-.1,1.2),(.02,.95),(-.2,.85),(.1,1.3)):k.oval(x,y,.022,.022,D,0)
    leg(k,-.80,.75,0,.17,G,p0,a,'#e8dfc8');leg(k,.42,.72,0,.16,G,p0+3.14,a,'#e8dfc8');k.line([(-1.04,1.1),(-1.14,.85),(-1.10,.72)],.05)
    b=.02*math.sin(t*2)
    p=k.path([(.70,1.45),(.98,1.48+b),(1.32,1.22+b),(1.66,1.02+b),(1.70,.78+b),(1.45,.68+b),(1.05,.74+b),(.78,.86)],G,.036);k.shade(p,0,.10,40)
    k.path([(1.46,1.12+b),(1.62,1.46+b),(1.68,1.02+b)],'#efe6d0',.028,True,False)
    e=.03*math.sin(t*5);k.path([(.94,1.45+b),(.90,1.70+e+b),(1.04,1.62+e+b),(1.08,1.42+b)],D,.026)
    k.oval(1.24,1.10+b,.036,.042,'#ffffff',.018);k.oval(1.255,1.095+b,.017,.022,'#17120f',0);k.line([(1.18,1.17+b),(1.31,1.15+b)],.026);k.line([(1.40,.80+b),(1.56,.82+b)],.02)
    c.restore()
def tiger(c,d=1,t=0,ph=None,roar=0):
    k=Cv(c);c.save();O='#f08a24'
    # front view walking toward camera
    p0=ph or 0
    k.line([(.20,.75),(.52,.95),(.50+.08*math.sin(t*3),1.28)],.105);k.line([(.20,.75),(.52,.95),(.50+.08*math.sin(t*3),1.28)],.06,O)
    p=k.path([(-.36,.55),(-.33,1.02),(0,1.12),(.33,1.02),(.36,.55),(.0,.42)],O,.034)
    for s in(-1,1):
        l=max(0,math.sin(p0+(0 if s<0 else math.pi)))*.10
        q=k.path([(s*.32,.85),(s*.09,.80),(s*.10,.05+l),(s*.33,.05+l)],O,.032);
        for y in(.35,.52,.68):k.line([(s*.32,y+l*.5),(s*.21,y-.03+l*.5)],.032)
        k.oval(s*.21,.06+l,.145,.07,'#fff6e6',.028)
    k.path([(-.12,.95),(.12,.95),(.10,.60),(0,.52),(-.10,.60)],'#fff6e6',0)
    c.save();c.translate(0,1.06+.02*math.sin(t*3));c.rotate(2*math.sin(t*1.5))
    for s in(-1,1):k.oval(s*.27,.30,.11,.11,O,.03);k.oval(s*.27,.30,.055,.055,'#3a2018',0)
    p=k.path([(-.36,.05),(-.32,.28),(0,.38),(.32,.28),(.36,.05),(.24,-.22),(0,-.30),(-.24,-.22)],O,.034);k.shade(p,0,.07,34)
    for s in(-1,1):
        k.path([(s*.36,-.0),(s*.22,-.02),(s*.20,-.18),(s*.27,-.2)],'#fff6e6',0);
        for y,l in((.12,.12),(.02,.14),(-.08,.10)):k.line([(s*.35,y),(s*(.35-l),y-.01)],.034)
        k.oval(s*.13,.10,.062,.055,'#fff3a8',.02);k.oval(s*.125,.095,.022,.034,'#17120f',0);k.line([(s*.22,.20),(s*.05,.135)],.036)
    for y,l in((.34,.05),(.27,.09),(.20,.05)):k.line([(-l,y),(0,y-.03),(l,y)],.03)
    k.path([(-.15,-.02),(0,.03),(.15,-.02),(.16,-.16),(0,-.22),(-.16,-.16)],'#fff6e6',.022);k.path([(-.055,.02),(.055,.02),(0,-.045)],'#d9637a',.018)
    if roar>.05:
        h=.20*roar;k.path([(-.11,-.10),(0,-.08),(.11,-.10),(.09,-.12-h),(0,-.15-h),(-.09,-.12-h)],'#5a1f22',.022)
        for s in(-1,1):k.path([(s*.075,-.10),(s*.035,-.10),(s*.055,-.10-h*.45)],'#ffffff',.012,True,False)
    else:k.line([(0,-.045),(0,-.09)],.016);k.line([(-.07,-.11),(0,-.09),(.07,-.11)],.018)
    c.restore();c.restore()
def bird(c,t,colr='#e2453c',d=1,perch=False):
    k=Cv(c);c.save();c.scale(d,1);f=math.sin(t*17)
    k.path([(-.10,.0),(-.27,.05),(-.26,-.03)],colr,.018)
    if not perch:k.path([(-.03,.03),(-.10,.05+.24*f),(.08,.03+.17*f),(.07,.0)],'#ffffff',.018)
    k.path([(-.13,.0),(-.02,.075),(.11,.075),(.17,.02),(.07,-.06),(-.05,-.055)],colr,.02);k.path([(.15,.045),(.235,.015),(.15,-.005)],'#f2b632',.013);k.oval(.105,.035,.017,.017,'#ffffff',.009);k.oval(.11,.035,.008,.008,'#17120f',0)
    if not perch:k.path([(-.02,.03),(-.12,.06+.28*f),(.05,.04+.24*f),(.08,.02)],colr,.018)
    else:k.path([(-.12,.01),(.0,.04),(.05,-.01),(-.04,-.03)],'#ffffff',.014)
    c.restore()
def ant(c,t,s=1):
    k=Cv(c);R='#c2281c'
    for i,x in enumerate((-.02,.012,.045)):
        for q in(-1,1):k.line([(x,.03),(x+q*.02+.012*math.sin(t*22+i*2+q),.045),(x+q*.045+.012*math.sin(t*22+i*2+q),.0)],.008)
    k.oval(-.062,.045,.040,.030,R,.010);k.oval(.0,.04,.022,.019,R,.009);k.oval(.052,.05,.030,.027,R,.010);k.line([(.07,.07),(.10,.10)],.007);k.line([(.06,.07),(.08,.105)],.007);k.oval(.062,.055,.007,.008,'#ffffff',0)
def sign(c,txt_img,w=1.3,h=.5):
    k=Cv(c);k.path([(-.05,0),(.05,0),(.05,1.0),(-.05,1.0)],'#7a4a2c',.026,True,False);k.path([(-w/2,.84),(w/2,.84),(w/2,.84+h),(-w/2,.84+h)],'#d8283a',.034,True,False)
    c.save();c.translate(0,.84+h/2);c.scale(1,-1);s=(w*.88)/txt_img.width();c.scale(s,s);c.drawImage(txt_img,-txt_img.width()/2,-txt_img.height()/2,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear));c.restore()
if __name__=='__main__':
    s=skia.Surface(1500,1500);c=s.getCanvas();c.clear(0xFF8fc47a)
    def at(x,y,z,f):
        c.save();c.translate(x,y);c.scale(z,-z);f();c.restore()
    P=person
    for i,a in enumerate([dict(kind='jadav',expr='calm'),dict(kind='jadav',walk=1.0,expr='det',hold=('front',can)),dict(kind='jadav',sit=True,expr='sad',lean=.3),dict(kind='officer',expr='laugh',arms=((.35,1.0),(-.1,.75))),dict(kind='officer2',expr='shock',d=-1),dict(kind='old',expr='happy',medal=True,arms=((.4,1.5),(-.12,.65))),dict(kind='jadav',expr='happy',arms=((.32,.9),(.30,.9)),hold=('front',pot))]):
        at(110+i*205,430,200,lambda:P(c,t=.5+i,**a))
    at(200,1000,170,lambda:elephant(c,1,.3,.8));at(560,1000,170,lambda:elephant(c,1,.3,.8,calf=True));at(1000,1000,170,lambda:elephant(c,1,.3,None,trunk=1,lie=True,eye='x'))
    at(110,1430,190,lambda:deer(c,1,.4));at(480,1430,170,lambda:rhino(c,1,.4));at(860,1430,220,lambda:tiger(c,1,.4,1,1));at(1100,1430,220,lambda:tiger(c,1,.4,1,0));at(1330,1430,190,lambda:snake(c,True,t=.3));at(1330,1330,190,lambda:snake(c,False,t=.3));at(1330,1230,190,lambda:bird(c,.3));at(1200,1130,900,lambda:ant(c,.3))
    s.makeImageSnapshot().save('chars.png')
