"""E-562: all holds, hooks and rails of the four rooms as one small list for the walkthrough (src/holds.json), in mm; what is the same in several rooms stands once. AI safety gate not yet passed; human review required (DR-25)."""
import json, numpy as np, sys
ROLE = {"clamp": 0, "arm": 1, "plate": 1, "rail": 2}; K = {}
def num(x, k=1): y = round(1000 * float(x), k); return int(y) if y == int(y) else y
def put(x, bit):
    if x["kind"] == "ring": key = (0, tuple(num(q) for q in x["c"]), tuple(round(float(q), 3) + 0. for q in x["d"]), num(x["r1"]), num(x["w"]), {"hose": 1, "sleeve": 2}.get(x["role"], 0))
    else:
        ax = x.get("ax"); A = None
        if ax is not None and not all(abs(abs(q) - 1) < 4e-4 or abs(q) < 4e-4 for r in ax for q in r): A = tuple(round(float(q), 4) + 0. for r in ax[:2] for q in r)
        h = np.array(x["h"]); h = h if ax is None or A else np.abs(np.array(ax).T) @ h; key = (1, tuple(num(q) for q in x["c"]), tuple(num(q) for q in h), A, ROLE[x["role"]])
    K[key] = K.get(key, 0) | bit
for i, g in enumerate(("G1", "G2", "G3", "G4")):
    Y = json.load(open(f"q_{g}.json")); [put(x, 1 << i) for x in Y["rails"]]; [put(x, 1 << i) for l in Y["lines"] for h in l["holds"] for x in h["solids"]]; [put(x, 1 << i) for h in json.load(open(f"hooks_{g}.json")) + json.load(open(f"extras_{g}.json")) for x in h["solids"]]
R = [[b, *k[1:]] for k, b in K.items() if k[0] == 0]; B = [[b, *k[1:]] for k, b in K.items() if k[0] == 1]
json.dump(dict(_about="E-562, sheet D-425: what holds the pipes of a growth room. First number: rooms (1 G1, 2 G2, 4 G3, 8 G4). Judged by judge562.py. AI safety gate not yet passed; human review required (DR-25).", rings=R, boxes=B), open(sys.argv[1], "w"), separators=(",", ":")); import os; print("rings", len(R), "boxes", len(B), os.path.getsize(sys.argv[1]))
