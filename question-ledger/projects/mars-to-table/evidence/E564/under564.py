"""E-564 rule 9, under the floor: is there a free place to kneel beside each jet, valve, strainer and hose end? python3 under564.py CLOUDS OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, numpy as np
from scipy.spatial import cKDTree
cd, out = sys.argv[1:3]; res = {}
for g in ("G1", "G2", "G3", "G4"):
    z = np.load(f"{cd}/cloud_{g}.npz"); n = json.load(open(f"{cd}/cloud_{g}.json")); P = z["P"].astype(float); nm = np.array([s.split("|")[0] for s in n])[z["N"]]; P = P[(nm != "TSD-Gn") & (P[:, 1] > .03) & (P[:, 1] < 1.0)]; Y = json.load(open(f"lay_{g}.json"))
    T = [(p["id"], (np.array(p["a"]) + p["b"]) / 2) for p in Y["parts"] if "a" in p and p["a"][1] < -.2 and "link" not in p["id"]] + [(t["id"] + (" end 1" if i else " end 0"), np.array(t["P"][i])) for t in Y["tubes"] if "hose" in t["id"] for i in (0, -1)]; res[g] = {}
    for i, t in T:
        best = None
        PP = P[(abs(P[:, 0] - t[0]) < .95) & (abs(P[:, 2] - t[2]) < .95)]
        for x in np.arange(t[0] - .6, t[0] + .61, .02):
            for w in np.arange(t[2] - .6, t[2] + .61, .02):
                d = float(np.hypot(x - t[0], w - t[2]))
                if d > .6 or best and d >= best[0]: continue
                for a, b in ((.25, .30), (.30, .25)):
                    if not ((abs(PP[:, 0] - x) < a) & (abs(PP[:, 2] - w) < b)).any(): best = (round(d, 2), round(float(x), 2), round(float(w), 2)); break
        res[g][i] = dict(at=t.round(3).tolist(), depth_m=round(-float(t[1]), 2), kneel=best, ok=bool(best and -t[1] <= .65))
    print(g, {k: (v["depth_m"], v["kneel"], v["ok"]) for k, v in res[g].items()} if g == "G1" else [k for k, v in res[g].items() if not v["ok"]], flush=True)
json.dump(res, open(out, "w"), indent=1)
