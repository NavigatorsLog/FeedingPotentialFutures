"""Is the way to every escape door free of plant food pipes? The space: tunnel width (0.90 m), floor to 2.0 m, from the lane to the wall. And does every tray still have a drip and a drain?
python3 door_clear.py ROUTES.py   AI safety gate not yet passed; human review required (DR-25)."""
import importlib.util, json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sp = importlib.util.spec_from_file_location("rt", sys.argv[1]); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M); out = {}
for r in ("G1", "G2", "G3", "G4"):
    P = M.routes(r); bad = []; dry = []
    for p in P:
        for a, b in zip(p["pts"], p["pts"][1:]):
            for k in range(41):
                q = [a[i] + (b[i] - a[i]) * k / 40 for i in range(3)]; R = p["od"] / 2000 if p["kind"] != "gutter" else .04
                if any(q[0] * s > 2.1 and abs(q[2] - z) < .45 + R and -.0 < q[1] < 2.0 for s, z in M.XO[r]): bad.append(p["what"]); break
    dr = [p["pts"][-1] for p in P if p["kind"] == "drip"]; gu = [p["pts"] for p in P if p["kind"] == "gutter"]
    for t in M.trays(r):
        if not any(math.hypot(d[0] - t[0], d[2] - t[2]) < .32 and 0 < d[1] - M.LEV[t[1]] < .2 for d in dr): dry.append(["no drip", *t])
        if not any(min(abs(g[0][0] - t[0]), abs(g[1][0] - t[0])) < .36 and min(g[0][2], g[1][2]) - .30 < t[2] < max(g[0][2], g[1][2]) + .30 and abs(g[0][1] - M.LEV[t[1]] + .135) < .05 for g in gu) and t[3] != 8: dry.append(["no gutter", *t])
    out[r] = dict(in_the_way=sorted(set(bad)), trays_without_water=dry)
print(json.dumps(out))
