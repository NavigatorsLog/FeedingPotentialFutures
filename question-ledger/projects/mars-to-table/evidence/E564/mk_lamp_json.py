"""E-564: the pipes of the lamps, as lay564.py puts them, as one list for the walkthrough. mm. AI safety gate not yet passed; human review required (DR-25)."""
import json
G = ["G1", "G2", "G3", "G4"]; COL = dict(cyan="teal", blue="orange", teal="teal", dark="dark", steel="steel", orange="steel", yellow="yellow", alu="alu"); mm = lambda p: [round(q * 1000, 1) for q in p]
O = {k: {} for k in ("pipes", "boxes", "rods", "unions")}
def put(kind, key, i): k = json.dumps(key); O[kind][k] = O[kind].get(k, 0) | 1 << i
for i, g in enumerate(G):
    Y = json.load(open(f"lay_{g}.json"))
    for t in Y["tubes"]: put("pipes", [t["part"], COL[t["mat"]], round(t["r"] * 1000, 3), [mm(p) for p in t["P"]]], i)
    for h in Y["holds"]: put("boxes", ["CLP-Gn", "alu", mm(h["c"]), mm(h["h"])], i)
    for b in Y["blocks"]: put("boxes", ["LED-Gn", "alu", mm(b["c"]), mm(b["h"])], i)
    for p in Y["parts"]:
        if "a" in p: put("rods", [p["part"], "orange" if p["id"].endswith("link") else COL[p["mat"]] if not (p["id"] in ("A valve", "B valve")) else "blue", round(p["r"] * 1000, 2), mm(p["a"]), mm(p["b"])], i)
        else: put("boxes", [p["part"], COL[p["mat"]], mm(p["c"]), mm(p["h"])], i)
    for j in Y["joints"]: put("unions", [("CW-Gn-15" if j["id"][0] == "A" else "CW-Gn-17"), mm(j["c"]), j["ax"], round(j["r"] * 1000, 1), round(j["l"] * 1000, 1)], i)
R = {"_about": "E-564, sheet D-427: cooling water of the lamps. First number of each line: the rooms it stands in (1 G1, 2 G2, 4 G3, 8 G4). AI safety gate not yet passed; human review required (DR-25)."}
for k, d in O.items(): R[k] = [[b] + json.loads(q) for q, b in d.items()]; print(k, len(R[k]))
json.dump(R, open("/home/claude/e502_walk/src/lampwater.json", "w"), separators=(",", ":"))
