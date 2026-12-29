import sys,subprocess,os,glob,numpy as np,cv2
out=sys.argv[1];W,H=1080,1920
r=subprocess.Popen(['ffmpeg','-v','error','-f','concat','-safe','0','-i','l.txt','-vf','scale=in_color_matrix=bt709:in_range=tv','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','18','-maxrate','16M','-bufsize','24M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
n=u=0
while 1:
    b=r.stdout.read(W*H*3)
    if len(b)<W*H*3:break
    p=f'patch/{n:05d}.png'
    if os.path.exists(p):b=cv2.imread(p)[...,::-1].tobytes();u+=1
    w.stdin.write(b);n+=1
w.stdin.close();w.wait();print('frames',n,'patched',u)
