"""E-561 rule 7: does every piece of tray, cable and hanger keep 10 mm from everything else in the 3D model? python3 judge561.py LAYOUT.json OUT.json [plant] [rooms]   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, numpy as np
sys.path.insert(0, "/home/claude/e544w"); from lib544 import pts, halve
GAP = .010; DL = "/tmp/dl_s7"
def sd(c, h, ax, P):
    q = P - c; q = np.abs(q if ax is None else q @ ax.T) - h; return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0)
def tube(W, r, P):
    d = np.full(len(P), 9.)
    for a, b in zip(W, W[1:]): e = b - a; t = np.clip((P - a) @ e / max(e @ e, 1e-12), 0, 1); d = np.minimum(d, np.linalg.norm(P - a - t[:, None] * e, axis=1))
    return d - r
def moving(s):
    """the bridge stays between the rack posts at z = 1.40; a top row slides on its own rails, 0.52 wide. What moves, as boxes that it sweeps: robot bridge along the work area, lifts, rows of trays drawn to the lifts, doors of the cabinets, people"""
    return [("robot", (-3.43, 1.55, -1.37), (3.43, 2.80, 1.37)), ("lift and trays, right", (.50, .0, -1.40), (1.72, 3.085, 1.40)), ("lift and trays, left", (-1.72, .0, -1.40), (-.50, 3.085, 1.40)), ("cabinet doors", (.60, .02, -7.40), (2.23, 1.90, -6.95)), ("cabinet doors left", (-1.41, .02, -7.40), (-.60, 1.90, -6.95)),
            ("aisle middle", (-.48, 0.03, -7.3), (.48, 2.03, 6.7)), ("aisle right", (1.76, .03, -6.5), (2.67, 2.03, 6.85)), ("aisle left", (-2.67, .03, -6.5), (-1.76, 2.03, 6.85)), ("work area", (-2.7, .03, -1.36), (2.7, 2.03, 1.36)), *[(f"row of trays on top at {c}", (c - .258, 2.66, -6.3), (c + .258, 2.98, 6.3)) for c in (-1.42, -.787, .787, 1.42)], ("way out right", (2.7, .05, 5.45), (3.42, 1.72, 6.55)), ("way out left", (-3.42, .05, 4.45), (-2.7, 1.72, 6.55))]
def own(B, T):
    """A7: cables against each other and against trays and hangers that are not theirs; the first 0.25 m, still in the tray, left out"""
    bad = []; S = []
    for t in T:
        W = t["P"]; z = np.concatenate([p + (q - p) * np.linspace(0, 1, max(2, int(np.linalg.norm(q - p) / .008)))[:, None] for p, q in zip(W, W[1:])]); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(z, axis=0), axis=1))]); S.append(z[d > .25] if d[-1] > .3 else z[-3:])
    for i in range(len(T)):
        for k in range(i):
            d = tube(T[k]["P"], T[k]["r"], S[i]).min() - T[i]["r"]
            if d < .002 and np.linalg.norm(T[i]["P"][-1] - T[k]["P"][-1]) > .25: bad.append([T[i]["id"], T[k]["id"], round(1000 * float(d), 1)])
        for b in B:
            if (T[i]["id"], b["id"]) in (("harvest cables to the left tray", "LU"), ("harvest panel", "PNL-HV-Gn")): continue   # it ends in that tray
            d = sd(b["c"], b["h"], b["ax"], S[i]); m = int(d.argmin())
            if d[m] - T[i]["r"] < .001: bad.append([T[i]["id"], b["id"] + " " + b["role"], round(1000 * float(d[m] - T[i]["r"]), 1), S[i][m].round(2).tolist()])
    return bad
def room(s, B, T):
    J = json.load(open(f"{DL}/{s}.json")); A = np.load(f"{DL}/{s}.npy", mmap_mode="r"); i = 0; out = []; n = len(B) + len(T); best = np.full(n, 9.); who = [None] * n; pt = [None] * n; lo, hi = [], []
    for b in B: m = np.abs(b["ax"].T if b["ax"] is not None else np.eye(3)) @ b["h"] + .03; lo.append(b["c"] - m); hi.append(b["c"] + m)
    for t in T: lo.append(t["P"].min(0) - t["r"] - .03); hi.append(t["P"].max(0) + t["r"] + .03)
    lo, hi = np.array(lo), np.array(hi)
    for m in J["meshes"]:
        t = np.asarray(A[i:i + m["n"]], float); i += m["n"]; part = m["part"] or "?"
        if part.startswith("TSD"): t = t[(abs(t[:, :, 1]) < 6).all(1)]
        if not len(t) or part in ("CREW",): continue
        a, b = t.min(1), t.max(1); c = np.flatnonzero((a.min(0) < hi).all(1) & (b.max(0) > lo).all(1))
        for j in c:
            k = ((a < hi[j]) & (b > lo[j])).all(1); u = t[k]
            if not len(u): continue
            touch = B[j]["touch"] if j < len(B) else T[j - len(B)].get("touch", [])
            if part in touch: continue
            for cs in (.5, .2, .08, .03):
                u = halve(u, cs); x, y = u.min(1), u.max(1); u = u[((x < hi[j]) & (y > lo[j])).all(1)]
                if not len(u): break
            if not len(u): continue
            p = np.concatenate([pts(ch, .004) for ch in np.array_split(u, max(1, len(u) // 20000))]); p = p[((p < hi[j]) & (p > lo[j])).all(1)]
            if not len(p): continue
            if j < len(B): d = sd(B[j]["c"], B[j]["h"], B[j]["ax"], p)
            else:
                q = T[j - len(B)]; d = tube(q["P"], q["r"], p); e = np.linalg.norm(p - q["P"][-1], axis=1); d = d[e > q["end_r"]]; p = p[e > q["end_r"]]
                if not len(d): continue
            x = int(d.argmin())
            if d[x] < best[j]: best[j] = d[x]; who[j] = part; pt[j] = p[x].round(3).tolist()
    for nm, a, b in moving(s):
        if "way out right" == nm and s == "G3" or "way out left" == nm and s in ("G1", "G4"): continue
        a, b = np.array(a), np.array(b)
        for j in range(n):
            if j < len(B):
                x = B[j]; m = np.abs(x["ax"].T if x["ax"] is not None else np.eye(3)) @ x["h"]; g = np.maximum(np.maximum(a - (x["c"] + m), (x["c"] - m) - b), 0); d = float(np.linalg.norm(g)) or -1.
            else:
                q = T[j - len(B)]; W = q["P"]; z = np.concatenate([p0 + (p1 - p0) * np.linspace(0, 1, max(2, int(np.linalg.norm(p1 - p0) / .01)))[:, None] for p0, p1 in zip(W, W[1:])]); z = z[np.linalg.norm(z - W[-1], axis=1) > q["end_r"]]
                if not len(z): continue
                d = float(np.linalg.norm(np.maximum(np.maximum(a - z, z - b), 0), axis=1).min()) - q["r"]
            if d < best[j] and d < .0: best[j] = d; who[j] = "room for: " + nm; pt[j] = None
    ids = [b["id"] + " " + b["role"] for b in B] + [t["id"] for t in T]; bad = [[ids[j], who[j], round(1000 * float(best[j]), 1), pt[j], (B[j]["c"].round(3).tolist() if j < len(B) else None)] for j in range(n) if best[j] < GAP - 1e-4]
    return {"pieces": n, "bad": sorted(bad, key=lambda x: x[2]), "nearest_mm": round(1000 * float(best[best >= GAP - 1e-4].min()), 1)}
if __name__ == "__main__":
    L = json.load(open(sys.argv[1])); B = [dict(b, c=np.array(b["c"]), h=np.array(b["h"]), ax=None if b["ax"] is None else np.array(b["ax"])) for b in L["boxes"]]; T = [dict(t, P=np.array(t["P"])) for t in L["tubes"]]; o = {"_about": "E-561 rule 7. AI safety gate not yet passed; human review required (DR-25)."}
    if "plant" in sys.argv: B.append(dict(id="PLANTED", c=np.array([0., 2.5, .3]), h=np.array([2., .025, .05]), ax=None, role="tray", touch=[]))
    o["cables among themselves"] = own(B, T); print("own", len(o["cables among themselves"])); [print("   ", b) for b in o["cables among themselves"][:40]]
    for s in (sys.argv[-1].split(",") if sys.argv[-1].startswith("G") else ("G1", "G2", "G3", "G4")): o[s] = room(s, B, T); print(s, o[s]["pieces"], "nearest", o[s]["nearest_mm"], "bad", len(o[s]["bad"]), flush=True); [print("   ", b) for b in o[s]["bad"][:60]]
    o["pass"] = not o["cables among themselves"] and all(not o[s]["bad"] for s in o if s.startswith("G")); json.dump(o, open(sys.argv[2], "w"), indent=1); print("PASS" if o["pass"] else "FAIL")
