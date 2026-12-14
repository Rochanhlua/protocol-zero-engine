import os, json, time, urllib.request, urllib.error

KEY = os.environ["GEMINI_API_KEY"]
URL = ("https://generativelanguage.googleapis.com/v1beta/"
       "models/gemini-flash-lite-latest:generateContent")
BIBLE = open("script/story_bible.md").read()
RULE = ("Any exploit or attack code shown on screen must be "
        "fictional and non-functional.")

def ask(prompt):
    body = json.dumps({
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseMimeType": "application/json"}
    }).encode()
    for attempt in range(6):
        try:
            req = urllib.request.Request(URL, body, {
                "Content-Type": "application/json",
                "x-goog-api-key": KEY})
            with urllib.request.urlopen(req, timeout=300) as r:
                d = json.load(r)
            parts = d["candidates"][0]["content"]["parts"]
            return json.loads("".join(p.get("text", "") for p in parts))
        except (urllib.error.URLError, TimeoutError,
                KeyError, ValueError) as e:
            print("Retry:", e)
            time.sleep(30 * (attempt + 1))
    raise SystemExit("A thei lo. A hnuah run leh rawh.")

def save(path, data):
    with open(path + ".tmp", "w") as f:
        json.dump(data, f, indent=2)
    os.replace(path + ".tmp", path)

os.makedirs("script/scenes", exist_ok=True)
op = "script/outline.json"
if not os.path.exists(op):
    save(op, ask(f"{BIBLE}\n{RULE}\nReturn a JSON array of exactly "
        "80 objects: scene, location, summary. Follow the act ranges."))
outline = json.load(open(op))

prev = None
for i, s in enumerate(outline, 1):
    path = f"script/scenes/{i:03d}.json"
    if not os.path.exists(path):
        save(path, ask(f"{BIBLE}\n{RULE}\nFull outline: "
            f"{json.dumps(outline)}\nPrevious scene: {json.dumps(prev)}\n"
            f"Write scene {i}, about 68 seconds. Return a JSON object: "
            "scene, location, shots (camera, action, duration), "
            "dialogue (speaker, voice_id, emotion, text)."))
        print("Zo:", i)
        time.sleep(10)
    prev = json.load(open(path))
