# mouth openness + roundness from the real voice, 100 values per voice second: python3 env.py w6 w7
import subprocess,numpy as np,sys
for d in sys.argv[1:] or ["."]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',d+'/vo.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);h=160;n=len(x)//h;E=[]
    for i in range(n):
        q=x[max(0,i*h-200):i*h+360]*1.;q=q*np.hanning(len(q));S=np.abs(np.fft.rfft(q,1024));f=np.fft.rfftfreq(1024,1/16000);v=(f>150)&(f<4000);e=np.sqrt((q**2).mean());c=(S[v]*f[v]).sum()/(S[v].sum()+1e-9);E.append((e,c))
    E=np.array(E);r=np.percentile(E[:,0],93);o=np.clip(E[:,0]/r,0,1)**.7;o[o<.13]=0;k=np.hanning(9);k/=k.sum();o=np.convolve(o,k,'same');rd=np.clip((1150-E[:,1])/600,0,1);rd=np.convolve(rd,k,'same');np.save(d+'/env.npy',np.stack([o,rd],1));print(d,n/100,o.mean())
