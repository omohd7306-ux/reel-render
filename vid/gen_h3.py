import json,sys,shutil,os,time
from gradio_client import Client,handle_file
i=int(sys.argv[1]); P=json.load(open("vid/prompts.json"))
os.makedirs("out",exist_ok=True)
for att in range(2):
    try:
        c=Client("multimodalart/minimax-h3")
        r=c.predict(P[i],handle_file(f"vid/s{i+1:02d}.jpg"),None,"1024x576 · 16:9 fast",5,28,42,False,api_name="/generate")
        v=r[0]; p=v["video"] if isinstance(v,dict) else v
        shutil.copy(p,f"out/h{i:02d}.mp4"); print("ok",i,r[1][:200]); break
    except Exception as e:
        print("err",att,str(e)[:400]); time.sleep(30)
