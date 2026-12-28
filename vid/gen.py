import json,sys,shutil,os,time
from gradio_client import Client,handle_file
i=int(sys.argv[1]); P=json.load(open("vid/prompts.json"))
os.makedirs("out",exist_ok=True)
for att in range(3):
    try:
        c=Client("zerogpu-aoti/wan2-2-fp8da-aoti-faster")
        v,seed=c.predict(handle_file(f"vid/s{i+1:02d}.jpg"),P[i],6,"static, blurry, deformed, extra limbs, text, watermark",5,1,1,42,False,api_name="/generate_video")
        p=v["video"] if isinstance(v,dict) else v
        shutil.copy(p,f"out/v{i:02d}.mp4"); print("ok",i); break
    except Exception as e:
        print("err",att,str(e)[:300]); time.sleep(20)
