"""python3 scripts/render.py PROJECT OUT.mp4     (run inside the studio folder, in the background)
Renders missing 3D pictures set by set, composes each scene as soon as its pictures exist, adds mix.wav, checks the file.
Resumable: run the same line again after any stop, finished work is kept. --status prints progress and leaves."""
import sys,os,subprocess as sp,time,glob,threading
ST=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));P=os.path.join(ST,sys.argv[1]);os.chdir(P);sys.path[:0]=[P,ST+'/eng']
from shots import SH,keys,NF
F=[(s,f'keys/{s.id}_{k:05d}.exr') for s in SH for k in keys(s)];seg=lambda:len(glob.glob('seg/[0-9][0-9].mp4'));have=lambda:sum(os.path.exists(f) for _,f in F)
if '--status' in sys.argv:print(f'3D pictures {have()}/{len(F)}, scenes {seg()}/{len(SH)}, finished {os.path.exists("FIN")}');sys.exit()
O=os.path.abspath(os.path.join(ST,sys.argv[2]));os.makedirs(os.path.dirname(O),exist_ok=True)
[os.remove(f) for f in glob.glob('keys/*.tmp.exr')+glob.glob('seg/*.lock')+glob.glob('seg/t*.mp4')+glob.glob('FIN')]
for d in('keys','seg'):os.makedirs(d,exist_ok=True)
if not os.path.exists('mix.wav'):sys.exit('no mix.wav yet: run python3 mix.py in the project first')
open('l.txt','w').write(''.join(f"file 'seg/{i:02d}.mp4'\n" for i in range(len(SH))))
def render():
    for st in dict.fromkeys(s.set for s in SH):
        if all(os.path.exists(f) for s,f in F if s.set==st):continue
        sp.run([sys.executable,'world.py',st,'full'],stdout=open('r.log','a'),stderr=sp.STDOUT)
T=threading.Thread(target=render,daemon=True);t0=time.time();h0=have();T.start();bad=0;last=0;p=None
while seg()<len(SH):
    if p is None or p.poll() is not None:
        if p is not None:
            bad+=1
            if bad>2:sys.exit('compositor stops with an error, see the end of a.log')
        [os.remove(f) for f in glob.glob('seg/*.lock')];p=sp.Popen([sys.executable,ST+'/eng/auto.py'],stdout=open('a.log','a'),stderr=sp.STDOUT)
    time.sleep(3)
    if not T.is_alive() and have()<len(F):p.kill();sys.exit(f'STOPPED: only {have()} of {len(F)} 3D pictures were made, see the end of r.log')
    if time.time()-last>300:last=time.time();print(time.strftime('%H:%M'),f'3D {have()}/{len(F)} scenes {seg()}/{len(SH)}',flush=True)
sp.run([sys.executable,ST+'/eng/enc.py',O]);sp.run([sys.executable,ST+'/eng/jump.py',O])
r=sp.run(['ffmpeg','-hide_banner','-i',O,'-vf','blackdetect=d=0.05','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
print('\n'.join([l.strip() for l in r.splitlines() if 'black_start' in l or ' I:' in l and 'Parsed' not in l or 'Peak:' in l][-6:]))
sp.run(['ffmpeg','-v','error','-y','-i',O,'-vf','fps=1,scale=216:-1,tile=9x5','sheet%d.jpg']);open('FIN','w').close();print('FIN',O,round((time.time()-t0)/60),'min; look at',P+'/sheet1.jpg (and sheet2.jpg)')
