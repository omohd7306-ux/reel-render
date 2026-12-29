"""look at props before using them: python3 prop_sheet.py out.png "penguin(c,.5,t,medals=3)" "car60(c,.5,t)" ...
every expression is drawn once in a cell; c = canvas (metres, y up, origin at the bottom middle of the cell), k = Cv(c), t = time"""
import sys,os
for p in(os.path.join(os.getcwd(),'eng'),os.path.join(os.getcwd(),'..','eng'),os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng')):
    if os.path.isdir(p):sys.path.insert(0,p);break
import skia,glob,math
from chars import Cv
ns={'math':math,'Cv':Cv}
for i in ['']+list(range(2,40)):
    try:ns.update(vars(__import__('props%s'%i)))
    except ImportError:pass
ns.update({'Cv':Cv})
E=sys.argv[2:];n=min(6,len(E));rows=(len(E)+n-1)//n;Z=300;sf=skia.Surface(Z*n,Z*rows);c=sf.getCanvas();c.clear(0xFF9FD070);t=.37
for i,e in enumerate(E):
    c.save();c.clipRect(skia.Rect.MakeXYWH(Z*(i%n),Z*(i//n),Z,Z));c.translate(Z*(i%n)+Z/2,Z*(i//n)+Z*.86);c.scale(Z/2.4,-Z/2.4);s=c.save()
    try:eval(e,dict(ns,c=c,k=Cv(c),t=t))
    except Exception as x:print('ERR',e,repr(x))
    c.restoreToCount(s);c.restore()
sf.makeImageSnapshot().save(sys.argv[1],skia.kPNG);print('saved',sys.argv[1])
