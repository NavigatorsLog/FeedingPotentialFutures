"""Compare sheet records (manifest_D-*.json) between two build folders; title block (rev, date and its text items) ignored. Usage: cmp_manifests.py A B"""
import json, glob, os, sys
A, B = sys.argv[1:3]; out = {}
for f in sorted(glob.glob(os.path.join(A, "manifest_D-*.json"))):
    a = json.load(open(f)); g = os.path.join(B, os.path.basename(f))
    if not os.path.exists(g): out[a["sheet"]] = ["missing in B"]; continue
    b = json.load(open(g)); diff = []
    for k in sorted(set(a) | set(b)):
        if k in ("file",): continue
        va, vb = a.get(k), b.get(k)
        if k == "texts": va = [t for t in va if t.get("role") != "titleblock"]; vb = [t for t in vb if t.get("role") != "titleblock"]
        if k == "title_block": va = {x: y for x, y in (va or {}).items() if x not in ("date", "rev")}; vb = {x: y for x, y in (vb or {}).items() if x not in ("date", "rev")}
        if va != vb: diff.append(k)
    if diff: out[a["sheet"]] = diff
extra = sorted(set(os.path.basename(p) for p in glob.glob(os.path.join(B, "manifest_D-*.json"))) - set(os.path.basename(p) for p in glob.glob(os.path.join(A, "manifest_D-*.json"))))
print(json.dumps({"differing_sheets": out, "only_in_B": extra}, indent=1))
