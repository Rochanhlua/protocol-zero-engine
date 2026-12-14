import json, glob
new = {"Security Lead": "am_onyx", "Broker": "bm_lewis",
       "Tactical Officer": "am_fenrir", "Security Guard": "am_puck"}
for f in glob.glob("script/scenes/*.json"):
    s = json.load(open(f))
    for d in s.get("dialogue", []):
        d["voice_id"] = new.get(d.get("speaker"), d.get("voice_id"))
    json.dump(s, open(f, "w"), indent=2)
