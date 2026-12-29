# runs stage() and every draw call for sampled frames, no background; prints errors
import comp,sys,traceback
from comp import *
sf=skia.Surface(W,H);err={}
for s in SH:
    for f in sorted(set(list(range(s.f0,s.f1,4))+[s.f1-1])):
        try:
            C,R,ft=basis(s,f);CFG[s.id]
            for it in stage(s,f):
                c=sf.getCanvas();n=c.save()
                it.fn(c,Pr(C,R,ft,(it.x,it.y,it.z or 0.))) if it.p3 else it.fn(c)
                c.restoreToCount(n)
        except Exception as e:
            err.setdefault((s.id,repr(e)[:120]),[]).append((f,traceback.format_exc().splitlines()[-3:-1]))
for k,v in err.items():print('ERR',k,len(v),'first',v[0])
print('CHK',sys.argv[1:],len(err))
