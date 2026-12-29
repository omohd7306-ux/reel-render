import numpy as np,subprocess,soundfile as sf,sys,os
sys.path.insert(0,os.getcwd());sys.path.insert(0,os.path.join(os.getcwd(),'..','eng'))
from shots import SP,SH,NF
import synth
SR=48000;D=NF/30;N=int(D*SR);SN='../snd/'
def rd(f,af=None):
    c=['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def db(x):return 10**(x/20)
out=np.zeros((N,2),np.float32)
def add(x,t,g=0,a=.02,r=.1):
    x=x.copy();na,nr=int(a*SR),int(min(r*SR,len(x)));x[:na]*=np.linspace(0,1,na)[:,None];x[-nr:]*=np.linspace(1,0,nr)[:,None]
    i=int(t*SR);n=min(len(x),N-i);
    if n>0:out[i:i+n]+=x[:n]*db(g)
def loop(x,L):
    n=int(L*SR);k=int(.5*SR);y=x.copy()
    while len(y)<n:f=np.linspace(0,1,k)[:,None];y=np.vstack([y[:-k],y[-k:]*(1-f)+x[:k]*f,x[k:]])
    return y[:n]
def norm(x,r=-20):return x*db(r-20*np.log10(np.sqrt((x**2).mean())+1e-9))
vo=norm(rd('vo.mp3',f'atempo={SP},highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120'),-17)
e=np.abs(vo[:,0]);w=int(.05*SR);env=np.convolve(e,np.ones(w)/w,'same')[::w//4];env=np.interp(np.arange(N),np.arange(len(env))*(w//4),env);duck=1-.45*np.clip(env/.06,0,1);k=int(.18*SR);cs=np.cumsum(np.pad(duck,(k,k),'edge'));duck=(cs[2*k:]-cs[:-2*k])/(2*k);duck=duck[:N]
def music(f='fun',g=-25,seed=1):
    """f: an mp3 in ../snd, or a built-in bed: fun | sneaky | sad | grand (nothing to download)"""
    x=norm(rd(SN+f) if os.path.exists(SN+f) else synth.bed(f.split('.')[0],D,seed),g)[:N];add(x*duck[:len(x),None],0,0,.05,1.4)
v=lambda t:t/SP
def seg(x,a,b,g,off=0,f=.2):add(loop(x,v(b)-v(a)+f+off)[int(off*SR):],v(a),g,.08,f)
r=np.random.RandomState(1)
def whoosh(L=.6):
    n=int(L*SR);x=r.randn(n);y=np.zeros(n);a=0
    t=np.linspace(0,1,n);c=.02+.16*np.sin(np.pi*t)**2;b=0
    for i in range(n):a+=c[i]*(x[i]-a);b+=.02*(a-b);y[i]=a-b
    y*=np.sin(np.pi*t)**1.5;return norm(np.stack([y*(1-.4*t),y*(.6+.4*t)],1).astype(np.float32),-22)
def tone(fs,L,dec,g=.2):
    t=np.arange(int(L*SR))/SR;y=sum(np.sin(2*np.pi*f*t)*a for f,a in fs)*np.exp(-t*dec)*g;return np.stack([y,y],1).astype(np.float32)
def pop(f=420):
    t=np.arange(int(.12*SR))/SR;y=np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*34)*.33;return np.stack([y,y],1).astype(np.float32)
def thud(f=64,g=.6):
    t=np.arange(int(.5*SR))/SR;y=np.sin(2*np.pi*(f*t+30*np.exp(-t*30)/30))*np.exp(-t*9)*g;n=np.random.RandomState(4).randn(len(t))*np.exp(-t*60)*.25;y=y+n;return np.stack([y,y],1).astype(np.float32)
bell=lambda f=1318:tone([(f,1),(f*1.5,.6),(f*2,.4)],1.4,3.2)

class _Lib(dict):
    """S_['meadow'] = ../snd/meadow.mp3 when you have one, else the built-in synthetic sound of that name"""
    def __missing__(s,k):s[k]=norm(rd(SN+k+'.mp3') if os.path.exists(SN+k+'.mp3') else synth.amb(k),-24);return s[k]
S_=_Lib()
def cut(k,t,L,g,off=0,f=.25):x=S_[k][int(off*SR):int((off+L)*SR)];add(x,v(t),g,.03,min(f,L*.5))
def swish(L=.32,g=1):
    n=int(L*SR);t=np.linspace(0,1,n);x=np.random.RandomState(int(L*1000)).randn(n);y=np.diff(np.concatenate([[0],x]))*np.sin(np.pi*t)**2;y=np.convolve(y,np.ones(5)/5,'same');return norm(np.stack([y*(1-t*.6),y*(.4+t*.6)],1).astype(np.float32),-26)
def puffs():
    n=int(.35*SR);t=np.arange(n)/SR;x=np.random.RandomState(3).randn(n);y=np.convolve(x,np.ones(24)/24,'same')*np.exp(-t*13)*np.clip(t/.01,0,1);return norm(np.stack([y,y],1).astype(np.float32),-22)
def clank(f=900):return tone([(f,1),(f*2.76,.6),(f*5.4,.35)],.5,13,.16)
def step(sd,soft=True):
    n=int(.10*SR);t=np.arange(n)/SR;r_=np.random.RandomState(sd);y=np.sin(2*np.pi*(120+20*(sd%3))*t)*np.exp(-t*60)*(.25 if soft else .5)+np.convolve(r_.randn(n),np.ones(3)/3,'same')*np.exp(-t*(38 if soft else 90))*.2;return np.stack([y,y],1).astype(np.float32)
def steps(LEAD):
    import comp
    for s in SH:
        for f in range(s.f0,s.f1,5):comp.stage(s,f)
    sh={s.id:s for s in SH};c=0
    for k,(i,g) in LEAD.items():
        w=comp.W_.get(k)
        if w is None:print('no',k);continue
        P=w.p;L=P.L;s0,s1=sh[i].f0/30,sh[i].f1/30
        for m_ in range(-2,400):
            for j in(0,1):
                dd=(m_-j*.5)*2*L
                if dd<=0 or dd>=P.S[-1]-.05:continue
                t=float(np.interp(dd,P.S,P.T))
                if s0<=t<s1:add(step(c,sh[i].set!='mill'),t,g,.001,.02);c+=1
    print('steps',c)
def finish():
    n=min(N,len(vo));out[:n]+=vo[:n];sf.write('mix0.wav',out*.5,SR,subtype='FLOAT')
    subprocess.run('ffmpeg -v error -y -i mix0.wav -af "volume=4dB,alimiter=limit=0.85:level=0,loudnorm=I=-14:TP=-1.2:LRA=9" -ar 48000 mix.wav',shell=True)
