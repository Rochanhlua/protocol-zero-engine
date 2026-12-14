import glob, json, os, re

os.makedirs("ltx_prompts", exist_ok=True)
all_out = []

def add_crowd(loc):
    l = loc.lower()
    if any(k in l for k in ["metro", "station", "street", "alley", "exterior", "city"]):
        return " Crowded urban background with blurred commuters and pedestrians walking past, shallow depth of field."
    if any(k in l for k in ["lobby", "aegis", "tower", "office", "corridor", "hallway"]):
        return " Corporate employees and armored Aegis security guards patrolling in the out-of-focus background."
    if any(k in l for k in ["cable", "landing", "control", "facility", "server"]):
        return " Technicians monitoring screens and tactical guards standing watch in the blurred background."
    return ""

def tag_chars(text):
    for name in ["Kael", "Nyx", "Director Vance", "Vance", "Vex"]:
        text = re.sub(rf'\b{name}\b', f'@{name.replace("Director ", "")}', text)
    return text

for f in sorted(glob.glob("script/scenes/*.json")):
    d = json.load(open(f))
    sc = d["scene"]
    loc = d.get("location", "").strip()
    crowd = add_crowd(loc)
    
    lines = [f"=== SCENE {sc:03d}: {loc} ===", ""]
    for idx, shot in enumerate(d.get("shots", []), 1):
        cam = shot.get("camera", "").strip()
        act = tag_chars(shot.get("action", "").strip())
        prompt = f"Cinematic cyberpunk noir, 35mm film, photorealistic. {cam} {act}{crowd}"
        lines.append(f"[Shot {idx} | 5s]")
        lines.append(f"VISUAL PROMPT: {prompt}")
        lines.append("")
        
    if d.get("dialogue"):
        lines.append("--- DIALOGUE (Add in Voice / Lip-Sync Box) ---")
        for dlg in d["dialogue"]:
            spk = dlg.get("speaker", "").strip()
            emo = dlg.get("emotion", "").strip()
            txt = dlg.get("text", "").strip()
            lines.append(f"• {spk} ({emo}): \"{txt}\"")
        lines.append("")
        
    block = "\n".join(lines)
    all_out.append(block)
    with open(f"ltx_prompts/scene_{sc:03d}.txt", "w") as out_f:
        out_f.write(block)

with open("ALL_LTX_PROMPTS.txt", "w") as master:
    master.write("\n" + ("="*40 + "\n\n").join(all_out))

print("ZO FEL TA! File zawng zawng 'ltx_prompts/' folder leh 'ALL_LTX_PROMPTS.txt'-ah a awm ta e.")
