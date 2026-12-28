import json,sys,shutil,os,time
from gradio_client import Client,handle_file
i=int(sys.argv[1]); P=json.load(open("vid/prompts.json"))
os.makedirs("out",exist_ok=True)
img=handle_file(f"vid/s{i+1:02d}.jpg")
for att in range(2):
    try:
        c=Client("alexnasa/ltx-2-TURBO")
        r=c.predict(img,None,P[i],None,"Image-to-Video",False,42,False,480,864,"No LoRA",None,api_name="/generate_video")
        v=r["video"] if isinstance(r,dict) else r
        shutil.copy(v,f"out/x{i:02d}.mp4"); print("ok",i); break
    except Exception as e:
        print("err",att,str(e)[:300]); time.sleep(15)
