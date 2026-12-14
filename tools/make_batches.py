"""Write compact recipe batches for the Blender-rating agents -> cache/rate/batch_XX.txt
usage: python -I tools/make_batches.py [batch_size] [only numbers comma-separated -> sample.txt]
"""
import glob, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "cache", "rate")
os.makedirs(OUT, exist_ok=True)
R = sorted((json.load(open(f, encoding="utf-8")) for f in glob.glob(os.path.join(ROOT, "cache", "recipes", "*.json"))),
           key=lambda r: r["number"])

def block(r):
    rc = r.get("recipe", {})
    lines = [f"### #{r['number']} {r['style']}",
             f"camera: {rc.get('camera')} | movement: {rc.get('movement')} | light: {rc.get('light')} | scale: {rc.get('scale')} | family: {rc.get('family')}",
             f"action: {r.get('action') or r.get('description')}",
             f"look: {r.get('mechanism')}"]
    for k in ("form", "surface", "optics", "timing", "bypass"):
        if rc.get(k):
            lines.append(f"{k}: {rc[k]}")
    lines.append("tags: " + ", ".join(rc.get("tags", [])))
    return "\n".join(lines)

size = int(sys.argv[1]) if len(sys.argv) > 1 else 90
if len(sys.argv) > 2:
    want = {int(x) for x in sys.argv[2].split(",")}
    open(os.path.join(OUT, "sample.txt"), "w", encoding="utf-8").write("\n\n".join(block(r) for r in R if r["number"] in want))
    print("sample of", len(want))
else:
    for k in range(0, len(R), size):
        part = R[k:k + size]
        open(os.path.join(OUT, f"batch_{k // size + 1:02}.txt"), "w", encoding="utf-8").write("\n\n".join(block(r) for r in part))
    print((len(R) + size - 1) // size, "batches")
