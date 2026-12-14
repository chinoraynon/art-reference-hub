"""Fetch every style recipe JSON from petergpt/cpp-3d-styles into ../cache/recipes."""
import json, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "cache", "recipes")
RAW = "https://raw.githubusercontent.com/petergpt/cpp-3d-styles/main/"
os.makedirs(OUT, exist_ok=True)

tree = json.load(open(sys.argv[1]))["tree"]
paths = [x["path"] for x in tree if x["path"].startswith("skills/code-to-video-cpp/library/recipes/") and x["path"].endswith(".json")]

def get(p):
    dst = os.path.join(OUT, os.path.basename(p))
    if os.path.exists(dst):
        return
    with urllib.request.urlopen(RAW + p, timeout=60) as r:
        data = r.read()
    open(dst, "wb").write(data)

with ThreadPoolExecutor(16) as ex:
    list(ex.map(get, paths))
print(len(paths), "recipes;", len(os.listdir(OUT)), "on disk")
