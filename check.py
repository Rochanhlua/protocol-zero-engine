import json, glob
voices, total = {}, 0
files = sorted(glob.glob("script/scenes/*.json"))
for f in files:
    s = json.load(open(f))
    for sh in s.get("shots", []):
        total += float(str(sh.get("duration", 0)).rstrip("s ") or 0)
    for d in s.get("dialogue", []):
        voices.setdefault(d.get("speaker"), set()).add(d.get("voice_id"))
print("Scenes:", len(files))
print("Minutes:", round(total / 60, 1))
for k, v in voices.items():
    print(k, v)
