import os, json, glob
import numpy as np, soundfile as sf
from kokoro import KPipeline

out = '/content/drive/MyDrive/protocolZero/assets/voices'
os.makedirs(out, exist_ok=True)
pipes = {c: KPipeline(lang_code=c) for c in 'ab'}
speeds = {'sad': 0.85, 'calm': 0.95, 'urgent': 1.15, 'angry': 1.1}

for f in sorted(glob.glob('/content/engine/script/scenes/*.json')):
    n = os.path.basename(f)[:-5]
    for i, d in enumerate(json.load(open(f)).get('dialogue', []), 1):
        path = f"{out}/{n}_{i:02d}_{d['speaker'].replace(' ', '_')}.wav"
        if os.path.exists(path):
            continue
        v = d['voice_id']
        speed = speeds.get(str(d.get('emotion', '')).lower(), 1.0)
        audio = [np.asarray(a) for _, _, a in
                 pipes[v[0]](d['text'], voice=v, speed=speed)]
        if audio:
            sf.write(path, np.concatenate(audio), 24000)
    print("Zo:", n, flush=True)
