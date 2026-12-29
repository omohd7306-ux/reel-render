# free built-in sound: ambiences and music beds made by code, 48 kHz stereo float32. no downloads, no licences
import numpy as np
SR=48000
def _st(y,w=.15):
    k=int(.011*SR);z=np.roll(y,k);return np.stack([y*(1-w)+z*w,y*w+z*(1-w)],1).astype(np.float32)
def _lp(x,f):# one-pole twice through fft, fast
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(q/f)**2),len(x))
def _bp(x,a,b):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X*np.exp(-(np.log((q+1)/np.sqrt(a*b))/np.log(b/a+1e-9)*1.7)**2),len(x))
def amb(k,L=12.,seed=3):
    """meadow night sea river wind rain crowd laugh street engine rocket mill flies chew brass birds hens pig crows moo dog baa"""
    n=int(L*SR);t=np.arange(n)/SR;r=np.random.RandomState(seed);N=r.randn(n);y=np.zeros(n)
    def chirps(m,f0,f1,d,g):
        for _ in range(m):
            a=r.uniform(0,L-.5);f=r.uniform(f0,f1);q=int(r.randint(2,6))
            for j in range(q):
                i=int((a+j*d*1.4)*SR);e=int(d*SR)
                if i+e<n:u=np.arange(e)/e;y[i:i+e]+=g*np.sin(2*np.pi*(f*u*d+f*.18*d*u*u*(1 if j%2 else -1)))*np.sin(np.pi*u)**2
    if k in('meadow','birds'):
        y+=_bp(N,200,700)*.25*(1+.4*np.sin(t*.7));chirps(15,2400,4600,.07,.35)
    elif k=='night':
        y+=_bp(N,150,500)*.15
        for f,p in((4200,2.1),(4650,1.7),(3900,2.6)):y+=.12*np.sin(2*np.pi*f*t)*np.clip(np.sin(2*np.pi*22*t),0,1)*(np.sin(2*np.pi*t*p/2+p)>.1)
    elif k in('sea','river','rain','wind'):
        if k=='sea':y=_lp(N,900)*(.35+.65*np.clip(np.sin(2*np.pi*t/5.5),-.2,1)**2)
        elif k=='river':y=_bp(N,500,2600)*(1+.3*np.sin(t*7+np.sin(t*3)))
        elif k=='rain':y=N*.5+_bp(N,2000,8000)
        else:y=_bp(N,180,650)*(1+.6*np.sin(t*.9)+.3*np.sin(t*2.3))
    elif k in('crowd','street'):
        for j in range(26):
            f=r.uniform(105,260);p=r.uniform(0,9);w=f*(1+.05*np.sin(t*r.uniform(2,5)+p));ph=2*np.pi*np.cumsum(w)/SR;e=np.clip(np.sin(t*r.uniform(8,17)+p)*np.sin(t*r.uniform(1,3)+p),0,1);y+=e*(np.sin(ph)+.6*np.sin(2*ph)+.7*np.sin(4*ph)+.4*np.sin(7*ph))
        y=_bp(y,350,1800)
        if k=='street':y=y*.6+_lp(N,220)*2
    elif k=='laugh':
        for j in range(7):
            f=r.uniform(170,330);a=r.uniform(0,.6);d=r.uniform(.15,.21)
            while a<L-.3:
                m=r.randint(4,9);q=f*r.uniform(.95,1.15)
                for i in range(m):
                    s0=int((a+i*d)*SR);e=int(d*.62*SR)
                    if s0+e<n:u=np.arange(e)/SR;ph=2*np.pi*q*(1.12-.03*i)*u;y[s0:s0+e]+=(np.sin(ph)+.7*np.sin(2*ph)+.8*np.sin(3*ph)+.5*np.sin(5*ph)+.25*r.randn(e))*np.sin(np.pi*np.arange(e)/e)**.7*(1-.07*i)
                a+=m*d+r.uniform(.3,1.1)
        y=_bp(y,500,2200)
    elif k in('engine','loco','mower','mill'):
        f={'engine':42,'loco':9,'mower':55,'mill':16}[k];ph=2*np.pi*f*t;y=_lp(np.sign(np.sin(ph))+.5*np.sign(np.sin(ph*2.01))+.5*N*(np.sin(ph)>0),500)
    elif k=='rocket':y=_lp(N,300)*2+_bp(N,300,1500)*.5
    elif k in('flies','bee','bugs'):
        for f in(178,203,231):w=f*(1+.08*np.sin(t*3.1+f)+.03*np.sin(t*11));ph=2*np.pi*np.cumsum(w)/SR;y+=(np.sin(ph)+.6*np.sin(2*ph)+.4*np.sin(3*ph))*(.6+.4*np.sin(t*1.3+f))
    elif k=='chew':
        for a in np.arange(0,L-.3,.24):
            i=int((a+r.uniform(-.02,.02))*SR);e=int(.11*SR)
            if i>=0:y[i:i+e]+=r.randn(e)*np.exp(-np.arange(e)/SR*38)
        y=_bp(y,500,3000)
    elif k=='brass':
        a=0;S=[(392,.18),(392,.18),(392,.18),(523,.5),(392,.25),(523,.8)]
        while a<L-1:
            for f,d in S:
                i=int(a*SR);e=min(int(d*SR),n-i);u=np.arange(e)/SR;v=sum(np.sin(2*np.pi*f*h*u*(1+.002*np.sin(u*34)))/h**.8 for h in range(1,9));y[i:i+e]+=v*np.clip(u/.03,0,1)*np.clip((e/SR-u)/.05,0,1);a+=d+.03
            a+=.5
    elif k in('hens','pig','crows','moo','dog','baa'):
        f,d,gap,nz,a,b={'hens':(520,.09,.24,.15,700,3000),'pig':(130,.28,.6,.9,300,1600),'crows':(430,.34,.75,.9,700,2600),'moo':(125,1.3,2.4,.1,150,900),'dog':(300,.16,.5,.5,400,1800),'baa':(330,.7,1.5,.2,500,2200)}[k];x=.1
        while x<L-d-.1:
            i=int(x*SR);e=int(d*r.uniform(.8,1.2)*SR);u=np.arange(e)/SR;q=u/d;w=f*r.uniform(.92,1.1)*(1+.25*np.sin(np.pi*np.clip(q,0,1))-.15*q)*(1+(.06*np.sin(2*np.pi*(9 if k=='baa' else 27)*u) if k in('baa','crows','pig') else 0));ph=2*np.pi*np.cumsum(w)/SR;z=sum(np.sin(h*ph)/h**.6 for h in range(1,9))+nz*r.randn(e)*2;y[i:i+e]+=(z*np.sin(np.pi*np.arange(e)/e)**.5)[:max(0,n-i)];x+=d+gap*r.uniform(.4,1.5)
        y=_bp(y,a,b)
    else:
        print('synth: no recipe for',k,'- soft wind used; put a real file in snd/%s.mp3'%k);return amb('wind',L,seed)
    y=y/(np.abs(y).max()+1e-9)*.5;return _st(y)
def _pluck(f,d=.5,br=.5,seed=0):
    n=int(d*SR);t=np.arange(n)/SR;y=sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(5+3.2*h))/h**(1.7-br) for h in(1,2,3,4,5));return y*np.clip(t/.003,0,1)
def _mar(f,d=.45):
    n=int(d*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*f*t)*np.exp(-t*8)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*26))*np.clip(t/.002,0,1)
BED={'fun':(116,[(0,4,7),(9,12,16),(5,9,12),(7,11,14)],60,[0,4,7,9,12,16],1.),'sneaky':(96,[(0,3,7),(0,3,8),(5,8,12),(7,11,14)],57,[0,3,5,7,8,12],.55),'sad':(72,[(0,3,7),(8,12,15),(3,7,10),(10,14,17)],57,[0,3,7,10,12],.5),'grand':(104,[(0,4,7),(5,9,12),(7,11,14),(0,4,7)],60,[0,4,7,12,16,19],.9)}
def bed(k,L,seed=1):
    """music bed of L seconds in the mood k: plucked chords, bass, marimba tune, shaker"""
    bpm,CH,root,SC,busy=BED.get(k,BED['fun']);r=np.random.RandomState(seed);n=int((L+3)*SR);y=np.zeros(n);b=60/bpm;m=lambda q:440*2**((q-69)/12)
    def put(x,a,g):
        i=int(a*SR)
        if i<n:e=min(len(x),n-i);y[i:i+e]+=x[:e]*g
    bars=int(L/(4*b))+1;R=[[(j*.5,r.randint(len(SC))) for j in range(8) if r.random()<busy*(.75 if j%2==0 else .45)] for _ in range(4)]
    for q in range(bars):
        c=CH[q%4];a=q*4*b;put(_pluck(m(root-24+c[0]),.6,.2),a,.9);put(_pluck(m(root-24+c[2]),.5,.2),a+2*b,.7)
        for j in(1,3):[put(_pluck(m(root+x),.32),a+j*b,.28) for x in c]
        if q>=2:# the tune enters after the hook
            for p,i in R[q%4] if q%8<6 else R[(q+1)%4]:put(_mar(m(root+12+SC[(i+(q//4)%2)%len(SC)])),a+p*b,.34)
        if k in('fun','grand'):
            for j in range(8):e=int(.05*SR);put(r.randn(e)*np.exp(-np.arange(e)/SR*(70 if j%2 else 110)),a+j*.5*b,.05 if j%2 else .03)
        if k=='grand':[put(np.random.RandomState(j).randn(int(.12*SR))*np.exp(-np.arange(int(.12*SR))/SR*30),a+p*b,.10) for j,p in enumerate((1,3,3.5))]
    y=y/(np.abs(y).max()+1e-9)*.6;return _st(y[:int(L*SR)],.3)
