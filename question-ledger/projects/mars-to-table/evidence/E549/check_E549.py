"""E-549: judges the new pipes with the ruler of E-544, unchanged, and rule 2 (inside). python3 check_E549.py LAYOUT.json DUMP_DIR DOORS_DIR OUT.json     AI safety gate not yet passed; human review required (DR-25)."""
import json, os, sys, numpy as np
a = [os.path.abspath(x) for x in sys.argv[1:5]]; os.chdir("/home/claude/e544w"); sys.path[:0] = ["/home/claude/e544w", "/home/claude/e549w"]; sys.argv = ["x"]
import check_E544 as CK; import water_E549 as W
P = json.load(open(a[0])); trays = P["trays"]; bad = {}; near = []; new = [t for t in P["things"] if not t.get("as_before")]
for r in ("G1", "G2", "G3", "G4", "C1"):   # room by room, so that it fits in memory. The deck and the trays are judged as the page draws them
    q = dict(P, things=[t for t in new if t["room"] == r], trays=[]); x = CK.run(q, a[1], a[2])
    for k, v in x["bad"].items(): bad.setdefault(k, []).extend([w for w in v if w not in bad.get(k, []) and w[0] != "not in a tray"])
    near += [w for w in x["report"]["within 30 mm"]]; print(r, "done", flush=True)
B = {t["id"]: CK.shape(t) for t in P["things"] if t["id"] in {tr["id"] for tr in trays}}
for t in new:   # the tray rule of E-544, the same sum
    p = CK.shape(t).surf()
    for k, s in B.items():
        i = (p[:, 0] > s.lo[0]) & (p[:, 0] < s.hi[0]) & (p[:, 2] > s.lo[2]) & (p[:, 2] < s.hi[2]) & (p[:, 1] > s.hi[1]) & (p[:, 1] < .195)
        if i.any(): bad["8 power"].append([t["id"], "above " + k, p[i][0].round(2).tolist()])
bad["2 inside (E-549)"] = []
for t in new:
    q = W.fine(np.array(t["pts"])); k = W.inside(q, t["space"])
    if not k.all(): bad["2 inside (E-549)"].append([t["id"], q[~k][0].round(2).tolist()])
ok = not any(bad.values()); json.dump(dict(passes=ok, bad=bad, within_30_mm=sorted(near, key=lambda q: q[2])), open(a[3], "w"), indent=1); print("PASS" if ok else "FAIL"); [print(" ", k, v) for k, v in bad.items() if v]; print("within 30 mm", sorted(near, key=lambda q: q[2])[:16])
