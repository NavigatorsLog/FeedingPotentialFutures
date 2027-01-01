"""E-562 rule 2: a hook under each end of every gutter, from the edge of the shelf beside it. python3 hooks562.py ROOM   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, math, numpy as np, lines562 as LN, place562 as P
def hooks(R):
    o, lack = [], []
    for nm, p in LN.gutters(R.g):
        d = p[1] - p[0]; L = float(np.linalg.norm(d)); d = d / L; side = np.array([d[2], 0, -d[0]]); side /= np.linalg.norm(side)
        for e, us in ((0, np.arange(.05, .30, .01)), (1, L - np.arange(.05, .30, .01))):
            got = None
            for u in us:
                c = p[0] + d * u; yb = c[1] - .0190; arms = []
                for sg in (1, -1):
                    for dy in (.0, .010, .018, .026, .034, -.012):
                        q = np.array([c[0], yb + dy, c[2]]); h = R.ray(q, side * sg, .12, .040)
                        if h and h[1] >= 0 and not R.isduct[h[1]]: arms.append((sg, h[0] + .040, dy, h[1])); break
                if not arms: continue
                hi = max([a[1] for a in arms if a[0] > 0] + [.041]); lo = -max([a[1] for a in arms if a[0] < 0] + [.041]); ss = [P.box([c[0], yb, c[2]] + side * (hi + lo) / 2, [(hi - lo) / 2, .0015, .010], [side, [0, 1, 0], np.cross(side, [0, 1, 0])], "arm")]
                for sg, x, dy, to in arms:
                    if abs(dy) > .002: a, b = sorted((yb, yb + dy + math.copysign(.006, dy))); ss.append(P.box([c[0], (a + b) / 2, c[2]] + side * sg * (x - .0015), [.0015, (b - a) / 2, .010], [side, [0, 1, 0], np.cross(side, [0, 1, 0])], "arm"))
                ok = True
                for x in ss:
                    a, b = P.aabb(x); k = ((R.P > a - .02) & (R.P < b + .02)).all(1); q = R.P[k]; n = R.N[k]
                    if len(q):
                        t = np.clip((q - p[0]) @ d, 0, L); near = np.linalg.norm((q - p[0] - t[:, None] * d), axis=1) < .052; own = np.array([R.names[i].startswith("NS-Gn-02|alu") or R.names[i].startswith("NS-Gn-02|moss") for i in n]) & near
                        for _, _, _, to in arms: own |= ((q > R.lo[to] - .004) & (q < R.hi[to] + .004)).all(1)
                        q = q[~own]
                        if len(q) and P.sd(x, q).min() < .0058: ok = False; break
                    if any((a < mh + .0005).all() and (b > ml - .0005).all() for _, ml, mh in R.mv): ok = False; break
                if ok: got = (u, ss, [a[3] for a in arms]); break
            if got: o.append(dict(line=nm, u=round(float(got[0]), 3), on=[R.F[i][0] for i in got[2]], boxes=[[R.F[i][1].round(4).tolist(), R.F[i][2].round(4).tolist()] for i in got[2]], solids=[{k: (q.round(5).tolist() if isinstance(q, np.ndarray) else q) for k, q in x.items()} for x in got[1]]))
            else: lack.append([nm, e, (p[0] + d * us[0]).round(3).tolist()])
    return o, lack
if __name__ == "__main__":
    for g in sys.argv[1:]: R = P.Room(g); o, l = hooks(R); json.dump(o, open(f"hooks_{g}.json", "w")); print(g, "gutters", len(LN.gutters(g)), "hooks", len(o), "lack", len(l), l[:12], flush=True)
