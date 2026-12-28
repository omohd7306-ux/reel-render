import json,sys,os,torch,torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
L=json.load(open("tts/lines.json")); sh,n=int(sys.argv[1]),int(sys.argv[2])
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu")
os.makedirs("out",exist_ok=True)
for i,t in enumerate(L):
    if i%n!=sh: continue
    torch.manual_seed(42)
    w=m.generate(t,language_id="hi",audio_prompt_path="tts/ref.wav",exaggeration=0.55,cfg_weight=0.5,temperature=0.8)
    ta.save(f"out/l{i:02d}.wav",w,m.sr); print("ok",i,flush=True)
