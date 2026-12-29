import cv2,sys,numpy as np
c=cv2.VideoCapture(sys.argv[1]);p=None;d=[]
while 1:
    ok,f=c.read()
    if not ok:break
    g=cv2.resize(f,(108,192),interpolation=cv2.INTER_AREA).astype(np.float32)
    if p is not None:d.append(np.abs(g-p).mean())
    p=g
d=np.array(d);m=np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))])
print(len(d)+1,'jumps',[(i+1,round(float(d[i]),1)) for i in range(len(d)) if d[i]>3*m[i]+2.5]);print('frozen',int((d<.02).sum()))
