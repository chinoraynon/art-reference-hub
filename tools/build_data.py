"""Build docs/data.js (the viewer index) and copy the stills into docs/stills.

Reads:  cache/recipes/*.json   (630 style recipes)
        cache/films/*.json/md  (long-film edit lists + README heads)
        library/source          (to know which source folder each style uses)
usage:  python -I tools/build_data.py   (run from the project folder)
"""
import glob, json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
SITE = P("docs")
os.makedirs(P("docs", "stills"), exist_ok=True)

src_dirs = set(os.listdir(P("library", "source")))
recipes = [json.load(open(f, encoding="utf-8")) for f in glob.glob(P("cache", "recipes", "*.json"))]
recipes.sort(key=lambda r: r["number"])
id2num = {r["id"]: r["number"] for r in recipes}

styles = []
for r in recipes:
    rc, v, en = r.get("recipe", {}), r.get("visual", {}), r.get("entry", {})
    num = r["number"]
    sid = r["id"]
    src = sid if sid in src_dirs else re.sub(r"[a-z]+$", "", sid)
    still = P("library", "stills", f"{num}.webp")
    if os.path.exists(still):
        shutil.copyfile(still, P("docs", "stills", f"{num}.webp"))
    other = None
    if r.get("other") and os.path.exists(P("docs", "films", f"{num}-second.mp4")):
        o = r["other"]
        other = {"title": o.get("title", ""), "note": o.get("note", ""), "file": f"films/{num}-second.mp4",
                 "frames": o.get("frames", 144)}
    classic = r.get("classic") or {}
    styles.append({
        "n": num, "id": sid, "style": r.get("style", ""), "title": r.get("title", ""),
        "action": r.get("action") or r.get("description", ""), "mech": r.get("mechanism", ""),
        "col": r.get("collection", ""), "fam": rc.get("family", ""), "mood": rc.get("mood", ""),
        "scale": rc.get("scale", ""), "cam": rc.get("camera", ""), "move": rc.get("movement", ""),
        "light": rc.get("light", ""), "tags": rc.get("tags", []), "alias": r.get("styleAliases", []),
        "form": rc.get("form", ""), "surface": rc.get("surface", ""), "optics": rc.get("optics", ""),
        "timing": rc.get("timing", ""), "check": rc.get("check") or r.get("risk", ""),
        "bypass": rc.get("bypass", ""), "source": rc.get("source", ""), "srcdir": src,
        "start": en.get("start", ""), "main": en.get("main", ""),
        "poster": r.get("poster", rc.get("frame", 72)),
        "colour": v.get("colour", ""), "palette": v.get("palette", []),
        "bright": v.get("brightness"), "motion": v.get("motion"),
        "near": [id2num[x] for x in v.get("near", []) if x in id2num],
        "other": other,
        "control": r.get("control", ""),
        "tradition": classic.get("tradition", ""), "direction": classic.get("direction", ""),
    })

# ---- groups (tools/build_groups.py) + Blender ratings (cache/rate/batch_*.out.jsonl) ----
G = json.load(open(P("cache", "groups.json"), encoding="utf-8"))
rate = {}
for f in sorted(glob.glob(P("cache", "rate", "batch_*.out.jsonl"))):
    for line in open(f, encoding="utf-8"):
        line = line.strip()
        if line.startswith("{"):
            x = json.loads(line)
            rate[int(x["n"])] = x
missing = []
for s in styles:
    g = G["styles"][str(s["n"])]
    s.update({"scene": g["scene"], "variant": g["variant"], "sib": g["siblings"], "lf": g["fam"], "deriv": g["derivative"]})
    x = rate.get(s["n"])
    if x:
        s.update({"r": {"good": "Good", "okay": "Okay", "poor": "Poor"}.get(x.get("rating"), ""),
                  "meth": {"3d": "3D scene", "3d-shader": "3D + special shader", "npr": "Stylised (NPR)",
                           "sim": "Simulation", "2d": "2D / graphic"}.get(x.get("method"), x.get("method", "")),
                  "diff": x.get("difficulty"), "learn": x.get("learn", []), "how": x.get("blender", ""), "why": x.get("why", "")})
    else:
        missing.append(s["n"])
if missing:
    print("NO RATING for", len(missing), missing[:20])
families_meta = [{"k": f["k"], "name": f["name"], "size": f["size"]} for f in G["families"]]

# ---- long films ----
REL = "https://github.com/petergpt/cpp-3d-styles/releases/download/night-shift-v1.0.0/"
RAW = "https://raw.githubusercontent.com/petergpt/cpp-3d-styles/main/films/"
mp4 = {"01": "01-borrowed-light", "02": "02-automatic", "03": "03-second-impression", "04": "04-a-room-of-ones-own",
       "06": "06-fifty-seventh", "08": "08-concerto-for-cellophane", "10": "10-right-of-way", "11": "11-bread",
       "12": "12-fetch", "15": "15-whale-fall", "16": "16-the-trespasser", "19": "19-the-battle-of-the-ford",
       "21": "21-the-flying-bellinis"}
films = []
for n, slug in mp4.items():
    cut = json.load(open(P("cache", "films", f"ns{n}.json"), encoding="utf-8"))
    md = open(P("cache", "films", f"ns{n}.md"), encoding="utf-8").read().splitlines()
    info = next((l for l in md if l.startswith("[Night Shift]")), "")
    info = re.sub(r"\[Night Shift\]\([^)]*\)\s*·\s*", "", info)
    logline = next((l for l in md[3:] if l.strip() and not l.startswith(("[", "#", "!"))), "")
    films.append({
        "key": "ns" + n, "series": "Night Shift", "no": n, "title": cut.get("title", slug),
        "info": info, "logline": logline, "fps": cut.get("fps", 24), "size": cut.get("size"),
        "grade": cut.get("grade"),
        "shots": [{"id": s.get("id"), "unit": s.get("unit", ""), "shot": s.get("shot", ""), "frames": s.get("frames", 0)}
                  for s in cut.get("shots", [])],
        "frame": RAW + f"night-shift/film{n}/frame.jpg", "mp4": REL + slug + ".mp4",
        "page": f"https://github.com/petergpt/cpp-3d-styles/tree/main/films/night-shift/film{n}",
    })
tw = json.load(open(P("cache", "films", "twelve.json"), encoding="utf-8"))
films.append({
    "key": "twelve", "series": "Twelve Steps from the Sea", "no": "", "title": tw["title"],
    "info": "2:02.75 · 2160 × 1080 · 20 shots · render it from the source",
    "logline": "Mei returns to Hong Kong at ninety with a map she drew at seven. She buried a tin twelve steps from the sea. The sea has moved.",
    "fps": tw["fps"], "size": [tw["width"], tw["height"]], "grade": None,
    "shots": [{"id": s["id"], "unit": s.get("unit", ""), "shot": s.get("shot", ""), "frames": s.get("frames", 0), "note": s.get("note", "")}
              for s in tw["scenes"]],
    "frame": "", "mp4": "", "page": "https://github.com/petergpt/cpp-3d-styles/tree/main/films/twelve-steps-from-the-sea",
})
films.append({
    "key": "parkour", "series": "Parkour", "no": "", "title": "Parkour",
    "info": "18.5 s · 554 frames · 29.97 fps · 5 shots · render it from the source",
    "logline": "A five-shot reconstruction of the WWDC24 parkour sequence. At frame 294 the glass stairwell turns into an architectural drawing while the runner and camera keep moving.",
    "fps": 29.97, "size": [3840, 2160], "grade": None, "shots": [],
    "frame": "", "mp4": "", "page": "https://github.com/petergpt/cpp-3d-styles/tree/main/films/parkour",
})

data = {"styles": styles, "films": films, "families": families_meta}
js = "window.STYLES=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
open(P("docs", "data.js"), "w", encoding="utf-8").write(js)
print(len(styles), "styles,", len(films), "films,", round(len(js) / 1e6, 2), "MB data.js;",
      len(os.listdir(P("docs", "stills"))), "stills")
