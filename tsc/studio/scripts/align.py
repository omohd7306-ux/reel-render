"""word times without a transcription service.
python3 align.py PROJECT            reads script.txt + vo.mp3, writes words.json (estimated from pauses and word length)
python3 align.py PROJECT --scratch  no voice yet: also makes a robot placeholder vo.mp3 so that timing, lips and sound can be previewed for free
script.txt: the narration exactly as spoken; one sentence or phrase per line helps; [tags] are ignored.
exact times from a speech-to-text tool are always better: words.json = [{"text","start","end"}, ...] in seconds of vo.mp3"""
import sys,re,json,subprocess,numpy as np,os
P=sys.argv[1];T=re.sub(r'\[[^\]]*\]',' ',open(P+'/script.txt',encoding='utf8').read());W=[w for w in T.split() if re.search(r'\w',w)]
def wt(w):
    c=re.sub(r'[^\w]','',w);v=len(re.findall(r'[aeiouyAEIOUY]+',c)) if c.isascii() else len(re.findall(r'[\u0904-\u0939\u0958-\u0961]',c))*.75
    return max(1.,v)+(.35 if c.isdigit() else 0)*len(c)
stop=lambda w:.42 if re.search(r'[.।!?…]["”\']*$',w) else .20 if re.search(r'[,;:—-]["”\']*$',w) else 0
if '--scratch' in sys.argv:
    import soundfile as sf
    SR=24000;t=.12;O=[];Y=[np.zeros(int(.12*SR))]
    for w in W:
        d=.08+.095*wt(w);n=int(d*SR);u=np.arange(n)/SR;f=150+25*np.sin(len(O)*1.7);a=700 if len(O)%2 else 480;y=np.sign(np.sin(2*np.pi*f*u))*.4*(np.sin(2*np.pi*a*u)*.5+.5)*(.45+.55*np.abs(np.sin(np.pi*u/d*max(1,round(wt(w)))))) *np.sin(np.pi*u/d)**.4
        O.append(dict(text=w,start=round(t,3),end=round(t+d,3)));g=.05+stop(w);Y+=[y,np.zeros(int(g*SR))];t+=d+int(g*SR)/SR
    sf.write(P+'/vo.wav',np.concatenate(Y)*.5,SR);subprocess.run(['ffmpeg','-v','error','-y','-i',P+'/vo.wav',P+'/vo.mp3']);os.remove(P+'/vo.wav');json.dump(O,open(P+'/words.json','w'),ensure_ascii=False)
    print('scratch voice',round(t,1),'s',len(O),'words')
else:
    SR=16000;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',P+'/vo.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32);h=160;n=len(x)//h;e=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1));th=max(np.percentile(e,95)*.07,1e-4);v=e>th
    seg=[];i=0
    while i<n:
        if v[i]:
            j=i
            while j<n and (v[j] or v[j:j+6].any()):j+=1
            if j-i>4:seg.append([i/100,j/100])
            i=j
        else:i+=1
    ph=[];c=[]
    for w in W:
        c.append(w)
        if stop(w):ph.append(c);c=[]
    if c:ph.append(c)
    # monotone match: phrases -> runs of voiced segments, by expected length (dynamic programming)
    A=[sum(wt(w) for w in p) for p in ph];tot=sum(b-a for a,b in seg);r=tot/sum(A);m,k=len(ph),len(seg)
    pen=lambda z,p:max(0,(.34 if cur[p]>.3 else .16)-gp[z])*3
    if k>=m:
        INF=1e9;C=np.full((m+1,k+1),INF);B=np.zeros((m+1,k+1),int);C[0,0]=0;L=np.cumsum([0]+[b-a for a,b in seg]);gp=[seg[i][0]-seg[i-1][1] for i in range(1,k)]+[1.];cur=[stop(p[-1]) for p in ph]
        for p in range(1,m+1):
            for q in range(p,k+1):
                for s in range(max(p-1,q-22),q):
                    y=C[p-1,s]+(L[q]-L[s]-A[p-1]*r)**2/(A[p-1]*r)*1.2+pen(q-1,p-1)+sum(max(0,gp[z]-.22)*1.5 for z in range(s,q-1))
                    if y<C[p,q]:C[p,q]=y;B[p,q]=s
        q=k;G=[]
        for p in range(m,0,-1):s=B[p,q];G.append((s,q));q=s
        G=G[::-1]
    else:G=None
    O=[]
    def lay(ws,S):
        d=sum(b-a for a,b in S);z=sum(wt(w) for w in ws);pos=0
        def at(q):
            for a,b in S:
                if q<=b-a+1e-6:return a+q
                q-=b-a
            return S[-1][1]
        for w in ws:a=pos;pos+=wt(w)/z*d;O.append(dict(text=w,start=round(at(a+.001),3),end=round(at(pos),3)))
    if G:[lay(p,seg[a:b]) for p,(a,b) in zip(ph,G)]
    else:lay(W,seg)
    json.dump(O,open(P+'/words.json','w'),ensure_ascii=False);print('aligned',len(O),'words over',len(seg),'voiced parts (ESTIMATE: listen and check a few)')
print(' | '.join(f"{w['text']} {w['start']:.2f}" for w in O))
