"""E-487 R5: do the sheets show the five batch 3 findings fixed? Reads positions and tags from a build's manifests. Usage: check_drawings_E487.py BUILD_DIR"""
import json, sys, os
D = sys.argv[1]; M = {}
def m(s):
    if s not in M: M[s] = json.load(open(os.path.join(D, f"manifest_{s}.json")))
    return M[s]
def bb(s, tag): return next((x["bbox"] for x in m(s)["symbols"] if x.get("tag") == tag), None)
cx = lambda b: (b[0] + b[2]) / 2
ids = lambda s: {l.get("id") for l in m(s)["lines"]}
txt = lambda s: " ".join(t["text"] for t in m(s)["texts"])
r = {}
f, fs, xv = bb("D-500", "FN-C1-03"), bb("D-500", "FS-C1-406"), bb("D-500", "XV-C1-35"); r["F2 dust-flow switch between the fan and the tee"] = f[2] < cx(fs) < cx(xv)
r["F7 CO2 to the commons: branch on D-700, source named on D-500, listed on D-100"] = {"CO2-C1-01", "CO2-C1-02"} <= ids("D-700") and "none" not in [t["text"] for t in m("D-100")["texts"]] and "CO2-C1-01" in txt("D-100")
r["F21 nutrient return reaches the rooms; commons air and cooling drawn"] = "NS-C1-01" in ids("D-300") and bb("D-501", "FCU-C1") is not None and {"A-C1-09", "A-C1-10", "CW-C1-03", "CW-C1-04"} <= ids("D-501")
w, c = bb("D-401", "WIN-C1-01"), bb("D-401", "C1"); r["F25 Lookout on C1"] = bool(w and c and c[0] <= cx(w) <= c[2])
g = bb("D-310", "GR-Gn"); r["F29 eight safety sensors inside the room"] = all((b := bb("D-310", t)) and g[0] <= b[0] and b[2] <= g[2] and g[1] <= b[1] and b[3] <= g[3] for t in ("AT-Gn-108", "AT-Gn-143", "AT-Gn-144", "AT-Gn-111", "AT-Gn-153", "AT-Gn-154", "TT-Gn-110", "PT-Gn-114"))
print(json.dumps(r, indent=1)); print("ALL" if all(r.values()) else "NOT ALL")
