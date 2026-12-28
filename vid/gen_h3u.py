import json,sys,shutil,os,time
from gradio_client import Client,handle_file
i=int(sys.argv[1]); P=json.load(open("vid/prompts.json"))
os.makedirs("out",exist_ok=True)
for steps,dur in [(8,5),(6,4),(4,4)]:
    try:
        c=Client("mrfakename/minimax-h3-ultra-fast")
        r=c.predict(P[i],handle_file(f"vid/s{i+1:02d}.jpg"),None,"960x544 · 16:9 fast",dur,steps,42,False,api_name="/generate")
        print("RES",str(r)[:400])
        v=r[0] if isinstance(r,(list,tuple)) else r
        if isinstance(v,dict): v=v.get("video") or v.get("value") or v.get("path")
        shutil.copy(v,f"out/u{i:02d}.mp4"); print("ok",i,steps,dur); break
    except Exception as e:
        print("err",steps,dur,str(e)[:300]); time.sleep(10)
