# lists frames where a recorded arm target changes by >.22 in one frame
import comp,numpy as np
from comp import *
for i,s in enumerate(SH):
    C,R,ft=basis(s,s.f0);b=[]
    p=None
    for g in range(s.f0,s.f1):
        comp._hc.clear();rec=comp.hist(s,g+1,C,R,ft)[-1] if g+1>s.f0 else []
        if p:
            for r in rec:
                for q in p:
                    if q[0]==r[0] and math.hypot(q[1]-r[1],q[2]-r[2])<.45:
                        for n in 'lr':
                            a=r[3][n] or r[4][n];c=q[3][n] or q[4][n]
                            if math.dist(a,c)>.22:b.append((g-s.f0,r[0][0],n))
        p=rec
    print(i,s.id,b[:12],len(b))
