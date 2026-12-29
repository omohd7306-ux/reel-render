# sound: voice + music bed + effects on the exact voice seconds. writes mix.wav (about -14 LUFS). run: python3 mix.py
import sys,os;sys.path.insert(0,'../eng')
from mixlib import *
music('fun',-23.5)                                   # fun | sneaky | sad | grand, or 'file.mp3' lying in ../snd
for s in SH:s.set=='lawn' and seg(S_['meadow'],s.v0,s.v1,-20,2)
seg(S_['street'],7.25,12,-26)
for s in SH[1:]:add(whoosh(.5),v(s.v0)-.12,-10)      # soft swish at every cut
ding=lambda a,n=4,g=-4,b=1046:[add(bell(b+165*j),v(a+.08*j),g,.002,.4) for j in range(n)]
[add(pop(300+40*(j%2)),v(.1+.28*j),-8,.001,.04) for j in range(6)]   # waddle
ding(2.2,5,-5);add(thud(95,.9),v(5.9),3);add(thud(140,.6),v(6.45),-1);ding(6.65,3,-6)
seg(S_['crowd'],7.4,11.9,-23);seg(S_['brass'],7.3,9.2,-20);add(pop(600),v(9.8),-2,.001,.03);ding(9.85,2,-6,1568)
finish()
