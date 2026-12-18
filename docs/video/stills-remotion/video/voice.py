# Draft narration with Kokoro (same model and settings as Isaac's demo-kit voice.py).
import json, sys, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
import numpy as np, soundfile as sf
from kokoro import KModel, KPipeline
M = Path("/mnt/user-data/uploads/video/demo-kit/.cache/kokoro")
S = json.load(open("script.json")); voice = S["voice"]
OUT = Path("../public/voice"); OUT.mkdir(parents=True, exist_ok=True)
model = KModel(repo_id="hexgrad/Kokoro-82M", config=str(M / "config.json"), model=str(M / "kokoro-v1_0.pth")).eval()
pipe = KPipeline(lang_code=voice[0], repo_id="hexgrad/Kokoro-82M", model=model)
index = json.load(open(OUT / "voice.json")) if (OUT / "voice.json").exists() else {}
for sc in S["scenes"]:
    if not sc["say"] or (sc["id"] in index and (OUT / f"{sc['id']}.wav").exists()): continue
    chunks, words, off = [], [], 0.0
    for r in pipe(sc["say"], voice=str(M / f"voices/{voice}.pt"), speed=S["speed"]):
        a = r.audio.numpy(); glue = False
        for t in r.tokens:
            if glue and words:
                words[-1]["text"] += t.text
                if t.end_ts is not None: words[-1]["end"] = round(off + t.end_ts, 3)
            elif t.start_ts is not None and t.end_ts is not None:
                words.append({"text": t.text, "start": round(off + t.start_ts, 3), "end": round(off + t.end_ts, 3)})
            glue = not t.whitespace
        chunks.append(a); off += len(a) / 24000
    a = np.concatenate(chunks)
    a *= min(0.09 / max(float(np.sqrt((a**2).mean())), 1e-6), 0.95 / float(np.abs(a).max()))
    sf.write(OUT / f"{sc['id']}.wav", a, 24000)
    index[sc["id"]] = {"duration": round(off, 3), "words": words}
    print(sc["id"], round(off, 1))
json.dump(index, open(OUT / "voice.json", "w"), indent=1)
print("total", round(sum(v["duration"] for v in index.values()), 1))
