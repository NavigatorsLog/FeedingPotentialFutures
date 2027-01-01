"""E-558: places for the metal bellows at the inner walls, the six small dampers of E-556 and the cocks of the fire pipes; each tried against the finely sampled model and the supports.
python3 small.py LAYOUT.json OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, numpy as np
import frame as F, fineq as Q, judge558 as JD
Y = json.load(open(sys.argv[1])); L = {a.id: a for a in F.load("services_RevGR.json")}; SUP = [(JD.surf(s, .008), s) for s in Y["solids"]]; lo = np.array([p.min(0) for p, _ in SUP]); hi = np.array([p.max(0) for p, _ in SUP]); out = []; miss = []
def dist(ss, own=None, skip=(), wall=None):
    a = np.min([JD.surf(s, .01).min(0) for s in ss], 0) - .03; b = np.max([JD.surf(s, .01).max(0) for s in ss], 0) + .03; P, n = Q.near(a, b); k = ~np.isin(n, [Q.ID[q] for q in skip])
    if own is not None: k &= Q.own_d(P, own) > own.r + .006
    if wall is not None: k &= abs(P[:, 0] - wall) > .032
    d = min([JD.sd(s, P[k]).min() for s in ss] + [9.]) if k.any() else 9.; w = Q.NM[n[k][np.argmin(np.min([JD.sd(s, P[k]) for s in ss], 0))]] if k.any() else None
    for i in np.where((lo < b).all(1) & (hi > a).all(1))[0]: e = min(JD.sd(s, SUP[i][0]).min() for s in ss); (d, w) = (e, SUP[i][1]["name"]) if e < d else (d, w)
    return float(d), w
for a in L.values():
    for i in range(len(a.P) - 1):
        for x in (0., 8.7, 17.4):
            x0, x1 = a.P[i, 0], a.P[i + 1, 0]
            if not (min(x0, x1) < x - .05 and max(x0, x1) > x + .05 and abs(x1 - x0) > 1): continue
            best = None
            for side in (1, -1):
                for ln in (.10, .08):
                    for t in (.010, .007, .005): p = a.P[i] + (x - x0) / (x1 - x0) * (a.P[i + 1] - a.P[i]) + [side * (.033 + ln / 2), 0, 0]; s = dict(kind="ring", role="bellows", name=f"BL-{a.id}-{x}", own=a.id, c=p.tolist(), d=[1, 0, 0], r0=a.r, r1=a.r + t, w=ln); d, w = dist([s], a, wall=x); best = max([best, (round(d, 4), t, ln, side, w, s)] if best else [(round(d, 4), t, ln, side, w, s)], key=lambda q: (q[0] >= .004, q[1] if q[0] >= .004 else q[0], q[2]))
            (out if best[0] >= .004 else miss).append(best[5]); best[0] < .006 and print(a.id, x, best[:5])
for e in json.load(open("services_RevGR.json"))["sp"]:
    if e[2] == "AO-SP" and e[4][0] == 250:
        c = np.array(e[5][0]) / 1000; best = None
        for sx in (1, -1): 
            s = dict(kind="box", role="damper", name="DMP-" + e[0], own=e[0], c=[c[0] + sx * (.125 + .045), c[1] - .004, c[2]], h=[.0375, .022, .045], ax=np.eye(3).tolist()); d, w = dist([s], skip=("SP:AO-SP", "SP:A-SP")); best = max([best, (round(d, 4), sx, w, s)] if best else [(round(d, 4), sx, w, s)], key=lambda q: q[0])
        (out if best[0] >= .004 else miss).append(best[3]); print(e[0], best[:3])
for k in ("WM-H2", "WM-4.35+e", "WM-13.05+e", "WM-21.75-e"):   # a drain cock in the middle of every dip, its handle hanging down to where a hand reaches
    a = L[k]
    for i in range(1, len(a.P) - 2):
        p, q = a.P[i], a.P[i + 1]
        if not (abs(p[1] - q[1]) < .01 and a.P[i - 1][1] > p[1] + .05 and a.P[i + 2][1] > q[1] + .05): continue
        best = None
        for w_ in np.linspace(.15, .85, 15):
            c = p + w_ * (q - p); low = 2.262; top = c[1] - a.r
            s = [dict(kind="box", role="cock", name=f"BC-{k}-{i}", own=k, c=(c - [0, a.r + .016, 0]).tolist(), h=[.014, .016, .014], ax=np.eye(3).tolist()), dict(kind="box", role="lever", name=f"BC-{k}-{i}l", own=k, c=[c[0], (top - .032 + low) / 2, c[2]], h=[.010, (top - .032 - low) / 2, .003], ax=np.eye(3).tolist())]; d, w = dist(s, a); best = max([best, (round(d, 3), round(float(w_), 2), w, s, low)] if best else [(round(d, 3), round(float(w_), 2), w, s, low)], key=lambda q: min(q[0], .03) - .01 * abs(q[1] - .5))
        (out if best[0] >= .004 else miss).extend(best[3]); print(k, i, [round(float(v), 2) for v in best[3][0]["c"]], best[:3], "handle ends", round(best[4] - .195, 2), "m above the floor")
json.dump(out, open(sys.argv[2], "w")); print(len(out), "placed", [m["name"] for m in miss], "not")
