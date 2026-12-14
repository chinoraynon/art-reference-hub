"""Scene groups, look families and derivative flags -> cache/groups.json

- scene: the shared C++ program (id without its a-d letter); 158 scenes x 4 variants
- family (look family): Louvain communities on the author's mutual-nearest-look graph
- derivative: style made "after" a named tradition (recipe.classic)
usage: python -I tools/build_groups.py
"""
import collections, glob, json, math, os, random, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = {}
for f in glob.glob(os.path.join(ROOT, "cache", "recipes", "*.json")):
    r = json.load(open(f, encoding="utf-8"))
    R[r["id"]] = r
ids = sorted(R, key=lambda i: R[i]["number"])

# ---- weighted graph: mutual near = 2, one-way near = 1 (rank-weighted) ----
W = collections.defaultdict(float)
for i in ids:
    for k, j in enumerate(R[i]["visual"]["near"]):
        if j in R and j != i:
            a, b = sorted((i, j))
            W[(a, b)] += 1.0 - k * 0.06
adj = collections.defaultdict(dict)
for (a, b), w in W.items():
    adj[a][b] = adj[b][a] = w

def louvain(nodes, adj, res=1.0, seed=7):
    """Plain one-level-at-a-time Louvain; returns node -> community."""
    rnd = random.Random(seed)
    part = {n: n for n in nodes}
    m2 = sum(sum(adj[n].values()) for n in nodes)
    deg = {n: sum(adj[n].values()) for n in nodes}
    # aggregate loop
    level_nodes, level_adj, members = list(nodes), {n: dict(adj[n]) for n in nodes}, {n: [n] for n in nodes}
    while True:
        com = {n: n for n in level_nodes}
        tot = {n: sum(level_adj[n].values()) + level_adj[n].get(n, 0) for n in level_nodes}
        kdeg = dict(tot)
        moved = True
        while moved:
            moved = False
            order = level_nodes[:]; rnd.shuffle(order)
            for n in order:
                c0 = com[n]
                links = collections.defaultdict(float)
                for v, w in level_adj[n].items():
                    if v != n:
                        links[com[v]] += w
                tot[c0] -= kdeg[n]
                best, gain = c0, links.get(c0, 0) - res * tot[c0] * kdeg[n] / m2
                for c, w in links.items():
                    g = w - res * tot[c] * kdeg[n] / m2
                    if g > gain + 1e-12:
                        best, gain = c, g
                tot[best] += kdeg[n]
                if best != c0:
                    com[n] = best; moved = True
        groups = collections.defaultdict(list)
        for n in level_nodes:
            groups[com[n]].append(n)
        if len(groups) == len(level_nodes):
            break
        new_adj = collections.defaultdict(lambda: collections.defaultdict(float))
        for n in level_nodes:
            for v, w in level_adj[n].items():
                new_adj[com[n]][com[v]] += w
        members = {c: sum((members[n] for n in g), []) for c, g in groups.items()}
        level_nodes = list(groups)
        level_adj = {c: dict(new_adj[c]) for c in level_nodes}
    out = {}
    for c, ms in members.items():
        for n in ms:
            out[n] = c
    return out

comm = louvain(ids, adj, res=float(os.environ.get("RES", "1.6")))
fams = collections.defaultdict(list)
for i in ids:
    fams[comm[i]].append(i)
fams = sorted(fams.values(), key=len, reverse=True)

# ---- name each family from its most distinctive tags ----
df = collections.Counter(t for i in ids for t in set(R[i]["recipe"].get("tags", [])))
def name(members):
    tf = collections.Counter(t for i in members for t in set(R[i]["recipe"].get("tags", [])))
    score = {t: c * math.log(len(ids) / df[t]) for t, c in tf.items() if c >= 2}
    top = sorted(score, key=score.get, reverse=True)[:3]
    lights = collections.Counter(R[i]["recipe"]["light"] for i in members).most_common(1)[0][0]
    return ", ".join(top) if top else lights

# human names, keyed by the family's auto-name (stable for RES=1.6, seed 7)
NAMES = {
    "miniature, masonry, city": "Architecture, relief & cityscapes",
    "watercolour, dry brush, pigment": "Watercolour & painted pigment",
    "wood, ceramics, splinters": "Wood, ceramics & breakage",
    "reflections, chiaroscuro, slow motion": "Night, reflections & chiaroscuro",
    "refraction, glass, reflection": "Glass & refraction",
    "relief, stone, clay": "Stone, clay & relief",
    "time lapse, erosion, sunset": "Time-lapse landscapes",
    "ink, intaglio, engraving": "Ink, engraving & print",
    "refraction, marching band, reflection": "Mirrors, mirages & optical tricks",
    "embroidery, silk, knitting": "Textiles & embroidery",
    "satin, typography, logo": "Satin, logos & type",
    "gravity, water, fur": "Surreal physics & creatures",
    "brass, copper, fracture": "Scientific imaging & false colour",
    "typography, retro, glyphs": "Retro type & glyphs",
    "puppet, stop motion, mouse": "Puppets & stop motion",
    "optical illusion, typography, figure and ground": "Optical illusions & figure-ground",
    "parallax, speed, taxi": "Speed, parallax & vehicles",
    "time lapse, blue ice, terraces": "Ice, water & terraces",
    "impasto, portrait, brushwork": "Impasto & painted portraits",
    "product photography, high key, packshot": "Product packshots",
    "volumetric lighting, volumetric light, fog": "Volumetric light & fog",
    "caustics, refraction, swimmer": "Caustics & underwater",
    "teeth, wire, gold": "Small crafted objects",
    "cutaway, pressure, transparent": "Cutaways & measurement diagrams",
    "dye, absorption, glaze": "Dyes, glazes & absorption",
    "origami, tissue, concertina": "Origami & paper folds",
    "Studio": "Mixed studio pieces",
}
families = []
fam_of = {}
for k, ms in enumerate(fams):
    nm = NAMES.get(name(ms), name(ms))
    cols = collections.Counter(R[i]["visual"]["colour"] for i in ms).most_common(2)
    lights = collections.Counter(R[i]["recipe"]["light"] for i in ms).most_common(2)
    families.append({"k": k + 1, "name": nm, "size": len(ms), "colours": [c for c, _ in cols],
                     "lights": [l for l, _ in lights], "members": [R[i]["number"] for i in ms]})
    for i in ms:
        fam_of[i] = k + 1

out = {"families": families, "styles": {}}
for i in ids:
    r = R[i]
    scene = re.sub(r"[a-z]+$", "", i)
    sib = [R[j]["number"] for j in ids if re.sub(r"[a-z]+$", "", j) == scene and j != i]
    cl = r.get("classic") or {}
    out["styles"][r["number"]] = {"scene": scene, "variant": i[len(scene):], "siblings": sib,
                                  "fam": fam_of[i], "derivative": cl.get("tradition", ""),
                                  "derivCat": cl.get("category", "")}
json.dump(out, open(os.path.join(ROOT, "cache", "groups.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(families), "look families; sizes", [f["size"] for f in families])
for f in families:
    print(f'{f["k"]:3} {f["size"]:3}  {f["name"][:60]:60} {"/".join(f["lights"])} {"/".join(f["colours"])}')
