import sys,os;sys.path.insert(0,'../eng')
from mixlib import *
import json as _js,re as _re
_W=_js.load(open('words.json',encoding='utf8'));_SL=[l for l in open('script.txt',encoding='utf8').read().splitlines() if l.strip()];_LW=[];_k=0
for _l in _SL:_n=len([w for w in _re.sub(r'\[[^\]]*\]',' ',_l).split() if _re.search(r'\w',w)]);_LW.append(_W[_k:_k+_n]);_k+=_n
wd=lambda i,j:_LW[i][j]['start'];Le=lambda i:_LW[i][-1]['end']
SC={s.id:s for s in SH}
T=v(SC['proof'].v0);ia=int(T*SR)
xs=norm(synth.bed('sneaky',D,1),-23.5)[:N]*duck[:,None];xg=norm(synth.bed('grand',D,2),-24.5)[:N]*duck[:,None]
add(xs[:ia+SR//2],0,0,.05,.9);add(xg[ia:],T,0,.5,1.4)
for s in SH:
    if s.set in('gaon','maidan','park','quad'):seg(S_['meadow'],s.v0,s.v1,-21,2)
    elif s.set in('air','nite'):seg(S_['wind'],s.v0,s.v1,-22,1)
for s in SH[1:]:add(whoosh(.5),v(s.v0)-.12,-11)
ding=lambda a,n=4,g=-4,b=1046:[add(bell(b+165*j),v(a+.08*j),g,.002,.4) for j in range(n)]
def shutter(a,g=-2):add(clank(3300),v(a),g-5,.001,.03);add(pop(1500),v(a)+.05,g-3,.001,.02);add(swish(.10),v(a),g-6)
def flaps(a,b,p=.12,g=-9):[add(swish(.09),v(q),g) for q in np.arange(a,b,p)]
def run(a,b,p=.32,g=-9):[add(thud(105+12*(j%2),.35),v(q),g) for j,q in enumerate(np.arange(a,b,p))]
laugh=lambda a,b,g=-14:seg(S_['laugh'],a,b,g)
# hook
flaps(.2,3.9,.16,-12);add(whoosh(1.2),v(2.7),-6);shutter(wd(0,9),0);ding(wd(0,9)+.05,3,-8,1318);shutter(wd(1,3),0);add(pop(700),v(wd(1,3)+.3),-3,.001,.04)
# shop
run(6.5,7.7);add(tone([(880,1),(1320,.4)],.25,6,.12),v(wd(2,6)),-6);add(pop(520),v(wd(3,3)),-2,.001,.04);add(pop(1100),v(wd(3,6)-.55),-6,.001,.03);flaps(wd(3,6),wd(3,6)+1.2,.11,-8);ding(wd(3,6)+1.1,3,-8,1568)
# fog
add(tone([(196,1),(185,.8)],1.0,2.0,.12),v(wd(4,4)),-3);add(pop(380),v(wd(4,6)),-1,.001,.05);flaps(13.3,16.1,.14,-13)
# weeks
[add(clank(2000 if j%2 else 1700),v(16.3+.25*j),-14,.001,.03) for j in range(14)];[add(pop(600+120*n),v(wd(5,k)),-3,.001,.04) for n,k in enumerate((0,2,4))];ding(wd(5,7),3,-5,1174)
# fat
add(whoosh(.9),v(Le(5)+.1),-4);add(thud(62,1.),v(wd(6,3)),5);add(thud(90,.7),v(wd(6,3)+.06),1);add(tone([(110,1),(82,.8)],.5,3,.10),v(wd(6,4)+.15),2)
# ask
add(tone([(330,1)],.3,5,.10),v(wd(7,0)),-8);[add(tone([(1568+200*(j%3),1)],.16,10,.10),v(wd(8,0)+.3+.3*j),-10,.01,.05) for j in range(5)];add(pop(300),v(wd(8,1)),-6,.001,.05)
# chef
seg(S_['chew'],26.2,29.3,-12);[add(pop(900+100*j),v(wd(9,3)+.15*j),-8,.001,.03) for j in range(3)]
# idea
add(pop(420),v(wd(10,5)),-3,.001,.05);ding(wd(11,2),4,-4,1318);add(swish(.3),v(wd(11,9)),-4)
# build
[add(clank(1400+260*j),v(SC['build'].v0+.12+.14*j),-6,.001,.04) for j in range(4)];add(thud(140,.5),v(wd(12,2)),0);ding(wd(12,2)+.05,3,-5,1568);[add(clank(2400),v(wd(12,4)+.3*j),-12,.001,.03) for j in range(5)];[shutter(wd(12,k),-1) for k in(7,8,9)]
# office
run(40.95,42.6,.33,-9);add(tone([(150,1),(147,.9)],.45,2,.14),v(wd(14,2)),0);laugh(wd(14,4),47.5,-13);[add(pop(500),v(wd(14,k)),-5,.001,.04) for k in(6,8)];add(thud(120,.3),v(wd(14,6)+.9),-6)
# proof
laugh(47.5,wd(16,2),-14);add(thud(85,1.),v(wd(16,2)),6);add(swish(.2),v(wd(16,2)),0);add(clank(900),v(wd(16,4)+.3),-2,.001,.05);add(thud(110,.6),v(wd(17,1)+.45),3);ding(wd(17,3),5,-3);seg(S_['brass'],wd(17,3),54.0,-14)
# fair
seg(S_['crowd'],54.1,60.5,-19);flaps(wd(19,3)-.6,wd(19,3),.1,-8);shutter(wd(19,3)+.1,-2);add(pop(800),v(wd(19,5)),-3,.001,.04);[add(clank(2300+130*(j%4)),v(wd(19,8)+.15*j),-10,.001,.05) for j in range(10)];ding(wd(19,8),3,-7)
# wings
flaps(wd(20,9)-.4,wd(20,11)+.1,.09,-6);shutter(wd(20,11)+.15,1);add(pop(360),v(wd(20,11)+.45),-2,.001,.05)
# selfie
add(pop(700),v(wd(21,1)),-4,.001,.04);add(tone([(523,1),(392,.6)],.35,4,.12),v(wd(21,3)),-3);laugh(wd(21,11),68.9,-14);flaps(wd(21,3)+.5,wd(21,3)+1.5,.25,-12)
# end
seg(S_['crowd'],69.0,73.8,-21);[shutter(wd(22,8)+.7*k,-2) for k in range(2)];add(pop(600),v(wd(22,8)-.3),-3,.001,.03);add(bell(1568),v(wd(22,8)-.25),-6,.002,.3)
finish()
