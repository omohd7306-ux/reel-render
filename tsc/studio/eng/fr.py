import sys;sys.path.insert(0,'.')
from shots import *
print(*[s.f0+int((s.f1-s.f0)*q) for s in SH for q in((.3,.85) if s.f1-s.f0<140 else (.2,.55,.9))])
