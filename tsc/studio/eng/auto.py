# resumable composer: takes any shot whose keys are all rendered; args: shots allowed (default all)
import comp
from comp import *
import sys,os,time,subprocess
todo=[int(x) for x in sys.argv[1:]] or list(range(len(SH)));os.makedirs('seg',exist_ok=True)
def ready(s):
    return all(os.path.exists(f'keys/{s.id}{c}_{k:05d}.exr') for k in keys(s) for c in(('','c') if s.cut else ('',)))
while 1:
    left=[i for i in todo if not os.path.exists(f'seg/{i:02d}.mp4') and not os.path.exists(f'seg/{i:02d}.lock')]
    if not left:break
    r=[i for i in left if ready(SH[i]) and (SH[i].id not in FADE or ready(SH[i-1]))]
    if not r:time.sleep(8);continue
    i=r[0];s=SH[i];open(f'seg/{i:02d}.lock','w').close();t=f'seg/t{i:02d}.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{OW}x{OH}','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','12','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',t],stdin=subprocess.PIPE)
    for f in range(s.f0,s.f1):p.stdin.write(final(f).tobytes())
    p.stdin.close();p.wait();os.replace(t,f'seg/{i:02d}.mp4');os.remove(f'seg/{i:02d}.lock');print('SEG',i,s.id,time.strftime('%H:%M'),flush=True)
print('ALLSEG')
