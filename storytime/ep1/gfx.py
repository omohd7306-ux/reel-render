from eng import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json, wave
import os
FD=os.environ.get('FONTS','/workspace/work/fonts')+'/'
@lru_cache(maxsize=None)
def font(kind, size):
    if kind=='pf': f=ImageFont.truetype(FD+'PlayfairDisplay[wght].ttf',size); f.set_variation_by_name('SemiBold'); return f
    if kind=='pfi': f=ImageFont.truetype(FD+'PlayfairDisplay-Italic[wght].ttf',size); f.set_variation_by_name('SemiBold Italic'); return f
    if kind=='anton': return ImageFont.truetype(FD+'Anton-Regular.ttf',size)
    if kind=='mont': return ImageFont.truetype(FD+'Montserrat-Black.ttf',size)
    if kind=='montb': return ImageFont.truetype(FD+'Montserrat-Bold.ttf',size)
def to_arr(img):
    a=np.asarray(img).astype(np.float32)/255; a[...,:3]*=a[...,3:]; return a
def place(back, sprite, cx, cy, s=1.0, rot=0.0, op=1.0):
    """sprite: small premult RGBA array; put its centre at (cx,cy) scaled/rotated"""
    h,w=sprite.shape[:2]
    M=cv2.getRotationMatrix2D((w/2,h/2),-rot,s); M[:,2]+=[cx-w/2,cy-h/2]
    L=cv2.warpAffine(sprite,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    return t.over(back,L,op)

GOLD=(201,164,92)
@lru_cache(maxsize=64)
def caption_img(text):
    """'word *key* word' -> pill sprite. Playfair SemiBold white, key italic muted gold."""
    size=34; fr=font('pf',size); fi=font('pfi',size)
    toks=[]; key=False
    for part in text.split('*'):
        if part: toks.append((part,key))
        key=not key
    im=Image.new('RGBA',(10,10)); d=ImageDraw.Draw(im)
    widths=[d.textlength(s,font=fi if k else fr) for s,k in toks]
    tw=sum(widths); padx,pady=26,12; h=size+pady*2+6
    img=Image.new('RGBA',(int(tw+padx*2),int(h)),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.rounded_rectangle([0,0,img.width-1,img.height-1],radius=h//2,fill=(22,20,34,165))
    x=padx
    for (s,k),wd in zip(toks,widths):
        d.text((x,pady-4),s,font=fi if k else fr,fill=GOLD+(255,) if k else (255,255,255,255)); x+=wd
    return to_arr(img)

@lru_cache(maxsize=64)
def card(lines, bg=(255,255,255), fg=(20,20,28), pad=22, outline=6, fonts=None, rot=0):
    """flat comic card: lines = ((text, fontkind, size, rgb),...)"""
    im=Image.new('RGBA',(10,10)); d=ImageDraw.Draw(im)
    dims=[(d.textbbox((0,0),s,font=font(k,z)),k,z) for s,k,z,c in lines]
    wmax=max(b[2]-b[0] for b,_,_ in dims); htot=sum(b[3]-b[1]+8 for b,_,_ in dims)
    Wc,Hc=int(wmax+pad*2+outline*2),int(htot+pad*2+outline*2)
    img=Image.new('RGBA',(Wc+12,Hc+12),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.rounded_rectangle([8,10,Wc+8,Hc+10],radius=18,fill=(20,20,28,255))  # offset shadow-block (flat)
    d.rounded_rectangle([2,2,Wc,Hc],radius=18,fill=bg+(255,),outline=(0,0,0,255),width=outline)
    y=pad+outline
    for (s,k,z,c),(b,_,_) in zip(lines,dims):
        wd=b[2]-b[0]; d.text(((Wc-wd)/2-b[0]+2,y-b[1]+2),s,font=font(k,z),fill=c+(255,)); y+=b[3]-b[1]+8
    return to_arr(img)

def pop_scale(i):
    """scale for a card appearing: frames since start"""
    if i<0: return 0
    return float(np.interp(i,[0,3,6,9,12],[0.2,1.15,0.94,1.03,1.0]))

@lru_cache(maxsize=8)
def envelope(stamp=True):
    img=Image.new('RGBA',(150,100),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.rectangle([4,4,145,95],fill=(250,250,250,255),outline=(0,0,0,255),width=5)
    d.line([(6,6),(75,58),(143,6)],fill=(0,0,0,255),width=5)
    if stamp: d.ellipse([60,50,90,80],fill=(200,40,40,255),outline=(0,0,0,255),width=3)
    return to_arr(img)

@lru_cache(maxsize=4)
def stamp_img(text='NEELAAMI'):
    f=font('anton',70); im=Image.new('RGBA',(10,10)); d=ImageDraw.Draw(im); b=d.textbbox((0,0),text,font=f)
    w,h=b[2]-b[0]+60,b[3]-b[1]+40; img=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.rounded_rectangle([4,4,w-4,h-4],radius=10,outline=(205,35,45,235),width=8)
    d.text((30-b[0],20-b[1]),text,font=f,fill=(205,35,45,235))
    return to_arr(img)

def line_chunks(i, start):
    """caption chunks with times for line i starting at `start` seconds"""
    L=json.load(open('lines.json')); parts=L[i][2].split('|')
    w=wave.open(f'audio/L{i:02d}.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    dur=len(x)/sr
    if len(parts)==1: return [(start, start+dur, parts[0])]
    hop=sr//100; e=np.array([np.sqrt(np.mean(x[k:k+hop]**2)) for k in range(0,len(x)-hop,hop)]); sil=20*np.log10(e+1e-6)<-38
    gaps=[];s0=None
    for k,v in enumerate(list(sil)+[False]):
        if v and s0 is None: s0=k
        if not v and s0 is not None:
            if k-s0>=10 and s0>5 and k<len(sil)-5: gaps.append((s0+k)/200)
            s0=None
    lens=np.array([len(p.replace('*','')) for p in parts],float); prop=np.cumsum(lens)[:-1]/lens.sum()*dur
    cuts=[]
    for p in prop:
        c=min(gaps,key=lambda g:abs(g-p)) if gaps else p
        if abs(c-p)>0.9 or (cuts and c<=cuts[-1]): c=p
        cuts.append(c)
    b=[0]+cuts+[dur]
    return [(start+b[k], start+b[k+1], parts[k]) for k in range(len(parts))]

@lru_cache(maxsize=64)
def text_img(s,kind,size,rgb):
    f=font(kind,size); im=Image.new('RGBA',(10,10)); d=ImageDraw.Draw(im); b=d.textbbox((0,0),s,font=f)
    img=Image.new('RGBA',(b[2]-b[0]+8,b[3]-b[1]+8),(0,0,0,0)); ImageDraw.Draw(img).text((4-b[0],4-b[1]),s,font=f,fill=rgb+(255,))
    return to_arr(img)
