# render_chunk.py START END  -> out_chunks/m_START.mp4 (1080p master crf19) + t_START.mp4 (1080p ~700k for Telegram)
import sys, os, subprocess, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
cv2.setNumThreads(1)
import film3 as whole
a,b=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('out_chunks',exist_ok=True)
W,H=1280,720
def to8(im):
    import toon as t
    return (np.clip(t.over(t.flat('#FFFFFF'),im)[...,:3],0,1)*255+.5).astype(np.uint8)
enc=lambda: None
common=['-vf','scale=1920:1080:flags=lanczos','-pix_fmt','yuv420p','-r','24','-g','48','-bf','2']
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-',
   *common,'-c:v','libx264','-preset','medium','-crf','19',f'out_chunks/m_{a:05d}.mp4',
   *common,'-c:v','libx264','-preset','medium','-b:v','700k','-maxrate','1400k','-bufsize','2800k','-x264-params','nal-hrd=none',f'out_chunks/t_{a:05d}.mp4'],stdin=subprocess.PIPE)
t0=time.time(); n=os.cpu_count() or 2
with ThreadPoolExecutor(n) as pool:
    for k in range(a,b,24):
        for pic in pool.map(lambda f: to8(whole.frame(f)), range(k,min(k+24,b))): p.stdin.write(pic.tobytes())
p.stdin.close(); p.wait(); print('done',a,b,round(time.time()-t0,1),'s')
