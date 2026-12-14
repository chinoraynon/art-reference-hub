"""Unpack the 630 style films (base64 inside clips/N.js) and the alternate takes
from the cpp-3d-styles release zip into docs/films/N.mp4 and docs/films/N-second.mp4.
Also copies the recipes and stills into library/ for the Blender analysis work.

usage: python -I extract_films.py <cpp-3d-styles.zip> <project dir>
"""
import base64, os, re, sys, zipfile

zpath, proj = sys.argv[1], sys.argv[2]
films = os.path.join(proj, "docs", "films")
lib = os.path.join(proj, "library")
os.makedirs(films, exist_ok=True)
z = zipfile.ZipFile(zpath)
CLIPS = "cpp-3d-styles/skills/code-to-video-cpp/assets/clips/"
LIB = "cpp-3d-styles/skills/code-to-video-cpp/library/"
n = alt = 0
for info in z.infolist():
    name = info.filename
    if name.startswith(CLIPS) and name.endswith(".js"):
        num = os.path.basename(name)[:-3]
        raw = z.read(info).decode("ascii")
        m = re.match(r'window\.atlasCloseUp\("([^"]+)","([A-Za-z0-9+/=]+)"\)', raw)
        if not m:
            print("unexpected format:", name); continue
        open(os.path.join(films, num + ".mp4"), "wb").write(base64.b64decode(m.group(2)))
        n += 1
    elif name.startswith(CLIPS) and name.endswith("-second.mp4"):
        open(os.path.join(films, os.path.basename(name)), "wb").write(z.read(info))
        alt += 1
    elif name.startswith(LIB) and not name.endswith("/"):
        dst = os.path.join(lib, name[len(LIB):])
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, "wb").write(z.read(info))
print(n, "films,", alt, "alternate takes")
