"""look before rendering. run inside the project folder:
python3 ../scripts/sheet.py draft out.jpg [scene ids]   characters on a flat floor (seconds per scene, no 3D needed)
python3 ../scripts/sheet.py world out.jpg [scene ids]   quick 3D pictures of the empty sets through the real cameras (python3 world.py SET prev first)"""
import sys,subprocess,os,glob
sys.path[:0]=['.','../eng'];m,o,ids=sys.argv[1],sys.argv[2],sys.argv[3:]
if m=='draft':
    from shots import *
    fr=[str(int(s.f0+(s.f1-s.f0)*q)) for s in SH if not ids or s.id in ids for q in((.15,.55,.92) if s.f1-s.f0<80 else (.05,.35,.65,.95))]
    subprocess.run([sys.executable,'../eng/draft.py',o,'-g']+fr)
else:
    import cv2,numpy as np
    f=sorted(sum([glob.glob(f'prev/{g}_*.png') for g in(ids or ['*'])],[]));I=[]
    for p in f:a=cv2.imread(p,-1);b=np.full(a.shape[:2]+(3,),(235,190,140),np.float32);al=a[...,3:]/255. if a.shape[2]==4 else 1;I.append(cv2.resize((a[...,:3]*al+b*(1-al)).astype(np.uint8),(216,384)))
    n=9;cv2.imwrite(o,np.vstack([np.hstack(I[i:i+n]+[np.zeros_like(I[0])]*(n-len(I[i:i+n]))) for i in range(0,len(I),n)]));print([p[5:-4] for p in f])
