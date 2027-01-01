"""E-558: a small rack beside every door: two posts on the deck with a bar across, two arms on the room's wall plate with a bar across. Proposes; judge558.py decides.
AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, numpy as np, time
sys.path.insert(0, "/home/claude/e544w"); from lib544 import load, pts
import frame as F, clash as C
from scipy.spatial import cKDTree
F.v("metal_of").setdefault("SV-E", "Ti-2"); H = .005; NEAR = 1   # cells of 5 mm; one free cell all round
S = json.load(open("services_RevGR.json"))["sp"]; J = json.load(open("/home/claude/e502_walk/src/services.json"))
LN_ = [F.Line(e) for e in S if e[1] == "pipe" and e[2] in ("SV-CW", "SV-EM", "SV-W", "WM-SP", "CD-SP", "SV-E")]
def region(a, b, sg):
    import fineq as Q
    lo = np.array([a - .40, .18, .78]); hi = np.array([b + .40, 1.55, 1.94]); l, h = (lo, hi) if sg > 0 else (np.array([lo[0], lo[1], -hi[2]]), np.array([hi[0], hi[1], -lo[2]])); p = Q.near(l, h)[0] * np.array([1, 1, sg])   # A3: with the doors in all their positions
    n = np.ceil((hi - lo) / H).astype(int); g = np.zeros(n + 1, np.int32); i = np.minimum(((p - lo) / H).astype(int), n - 1) + 1; g[tuple(i.T)] = 1; return lo, g.cumsum(0).cumsum(1).cumsum(2), cKDTree(p), p, n
def free(R, lo, hi):
    l0, g, _, _, n = R; i = np.clip(np.floor((np.asarray(lo) - l0) / H).astype(int) - NEAR, 0, n); j = np.clip(np.ceil((np.asarray(hi) - l0) / H).astype(int) + NEAR, 0, n); i, j = np.broadcast_arrays(i, j); s = 0
    for c in range(8): x = [(j if c >> k & 1 else i)[..., k] for k in range(3)]; s = s + (1 if bin(c).count("1") % 2 else -1) * g[tuple(x)]
    return s == 0
def clip(R, l, u, sg, out, g, own):
    """a cushion clip, 20 mm wide, 3 mm thick, and its foot to the bar"""
    p = l.at(u) * [1, 1, sg]; d = l.dirn(u) * [1, 1, sg]; s = np.cross(d, out); o = []
    for x in (-.01, .01):
        for t in np.linspace(0, 6.283, 16, endpoint=False): o.append(p + d * x + (l.r + .003) * (np.cos(t) * out + np.sin(t) * s))
        for h in np.linspace(l.r, l.r + g, max(2, int(g / .01) + 1)):
            for y in (-.008, .008): o.append(p + d * x + out * h + s * y)
    o = np.array(o); return R[2 + 3].query(o, distance_upper_bound=.05)[0].min()
if __name__ == "__main__":
    out = []; t0 = time.time()
    for a, b, sg in J["slots"]:
        R = list(region(a, b, sg)); m = np.array([1, 1, sg]); LN = [l for l in LN_ if ((l.P[:, 0] > a - .1) & (l.P[:, 0] < b + .1) & (l.P[:, 2] * sg > .84) & (l.P[:, 1] > .2)).any() and abs(l.P[:, 2]).max() > 1.9 and l.P[-1, 2] * sg > 0]; OW = {}
        for l in LN:
            p = R[3]; d = np.full(len(p), 9.)
            for i in range(len(l.P) - 1): q, e = l.P[i] * m, (l.P[i + 1] - l.P[i]) * m; t = np.clip((p - q) @ e / max(e @ e, 1e-12), 0, 1); d = np.minimum(d, np.linalg.norm(p - q - t[:, None] * e, axis=1))
            OW[l.id] = cKDTree(p[d > l.r + .004])
        pos = {l.id: [(round(float(u), 3), l.at(u) * m, l.dirn(u) * m) for u in np.arange(.04, l.S[-1] - .03, .01)] for l in LN}
        def holds(y, z, xa, xb, kind):
            n = {}
            for l in LN:
                best = None
                for u, p, d in pos[l.id]:
                    if kind == "front" and l.id == "NS-C1-02" and y < .71: break   # A3: its bar has to stand higher, or the way to the next hold is 8 cm too long
                    if kind == "front":
                        if abs(d[1]) < .9 or abs(p[1] - y) > .0051 or p[2] > 1.25 or p[2] < .8: continue
                        g = abs(p[2] - z) - .005 - l.r; o = np.array([0, 0, np.sign(z - p[2])])
                    else:
                        if abs(d[2]) < .9 or abs(p[2] - z) > .0051: continue
                        g = abs(p[1] - y) - .005 - l.r; o = np.array([0, np.sign(y - p[1]), 0.])
                    if p[0] < xa or p[0] > xb or g < .001 or g > .20 or best and best[1] < g: continue
                    best = (u, round(float(g), 4), (o * m).tolist(), p)
                if best: n[l.id] = best
            return n
        def check(n):
            o = {}
            for k, (u, g, dr, p) in n.items():
                l = next(l for l in LN if l.id == k); R_ = R + [OW[k]]
                if clip(R_, l, u, sg, np.array(dr) * m, g, None) >= .005: o[k] = (u, g, dr)
            return o
        # the bar in front of or behind the rising pipes, on two posts
        cand = []; X = np.arange(a - .22, b + .221, .01)
        for z in np.arange(.80, 1.18, .005):
            for y in np.arange(.36, 1.15, .01):
                pf = free(R, np.stack([X - .015, 0 * X + .206, 0 * X + z - .015], 1), np.stack([X + .015, 0 * X + y + .015, 0 * X + z + .015], 1)) & ((X < a - .018) | (X > b + .018) | (z < .826)); xs = X[pf]   # a post stands on the deck, not in the shaft
                if len(xs) < 2: continue
                n = holds(y, z, xs[0], xs[-1], "front")
                if not n: continue
                px = [v_[3][0] for v_ in n.values()]; la = xs[xs <= min(px) - .03]; lb = xs[xs >= max(px) + .03]
                if not len(la) or not len(lb): continue
                xa, xb = la[-1], lb[0]
                if free(R, [xa, y - .015, z - .005], [xb, y + .015, z + .005]): cand.append((len(n) - .3 * (xb - xa) - .5 * abs(y - (.74 if a > 13.7 and a < 14 else .62)) - .5 * np.mean([v_[1] for v_ in n.values()]) * 10, y, z, xa, xb, n))
        cand.sort(key=lambda c: -c[0]); fronts = []; got = set()
        for _ in range(3):
            b2 = None; cand.sort(key=lambda c: -(len(set(c[5]) - got) - .3 * (c[4] - c[3]) - .5 * abs(c[1] - (.74 if a > 13.7 and a < 14 else .62)) - 3 * np.mean([c[5][k][1] for k in set(c[5]) - got] or [0])))
            for c in cand[:500]:
                if not set(c[5]) - got or any(abs(c[2] - q[2]) < .05 and abs(c[1] - q[1]) < .05 for q in fronts) or any(min(abs(x - w) for x in c[3:5] for w in q[3:5]) < .04 and abs(c[2] - q[2]) < .04 for q in fronts): continue
                n = check({k: v_ for k, v_ in c[5].items() if k not in got}); s = len(n) - .3 * (c[4] - c[3]) - .5 * abs(c[1] - (.74 if a > 13.7 and a < 14 else .62))
                if n and (b2 is None or s > b2[0]): b2 = (s, *c[1:5], n)
            if not b2: break
            fronts.append(b2); got |= set(b2[5]); cand = [c for c in cand if set(c[5]) - got]
        # the bar under or over the pipes that run to the wall, on two arms fixed to the wall plate
        arm = []; 
        for y in np.arange(.38, 1.35, .01):
            for z in np.arange(1.22, 1.66, .02):
                pf = free(R, np.stack([X - .01, 0 * X + y - .015, 0 * X + z - .015], 1), np.stack([X + .01, 0 * X + y + .015, 0 * X + 1.905], 1)); xs = X[pf]
                if len(xs) < 2: continue
                n = holds(y, z, xs[0], xs[-1], "arm")
                if not n: continue
                px = [v_[3][0] for v_ in n.values()]; la = xs[xs <= min(px) - .02]; lb = xs[xs >= max(px) + .02]
                if not len(la) or not len(lb): continue
                xa, xb = la[-1], lb[0]
                if free(R, [xa, y - .005, z - .015], [xb, y + .005, z + .015]): arm.append((len(n) - .3 * (xb - xa) - abs(z - 1.33) - 5 * np.mean([v_[1] for v_ in n.values()]), y, z, xa, xb, n))
        arm.sort(key=lambda c: -c[0]); have = set(); arms = []
        for _ in range(3):
            b2 = None
            for c in arm[:400]:
                if not set(c[5]) - have: continue
                n = check({k: v_ for k, v_ in c[5].items() if k not in have}); s = len(n) - .3 * (c[4] - c[3]) - abs(c[2] - 1.33)
                if n and (b2 is None or s > b2[0]): b2 = (s, *c[1:5], n)
            if not b2: break
            arms.append(b2); have |= set(b2[5]); arm = [c for c in arm if set(c[5]) - have and not (abs(c[1] - b2[1]) < .05 and abs(c[2] - b2[2]) < .05)]
        # a line that no bar reaches: a small post of its own on the edge of the deck, in front of the line
        singles = []
        for l in LN:
            run = [q for q in pos[l.id] if abs(q[2][0]) > .9 and q[1][1] > .6 and q[1][2] < 1.25]
            if len(run) < 30: continue   # a level stretch of more than 30 cm beside the door
            for u, p, d in sorted(run, key=lambda q: abs(q[0] - run[len(run) // 2][0])):
                zc = .820; g = p[2] - l.r - zc - .015
                if g > 0 and free(R, [p[0] - .015, .206, zc - .015], [p[0] + .015, p[1] + .015, zc + .015]) and clip(R + [OW[l.id]], l, u, sg, np.array([0, 0, -1.]), g, None) >= .005 and all(abs(p[0] - q[3]) > .05 for q in singles): singles.append((1, p[1], zc, p[0], p[0], {l.id: (u, round(float(g), 4), [0, 0, -sg])})); break
        f = lambda c: dict(y=round(float(c[1]), 3), z=round(float(c[2]), 3), x=[round(float(c[3]), 3), round(float(c[4]), 3)], holds=c[5]); r = dict(slot=[a, b, sg], fronts=[f(c) for c in fronts], arms=[f(c) for c in arms], singles=[f(c) for c in singles]); out.append(r)
        print(r["slot"], round(time.time() - t0)); [print("  ", nm, [([round(float(x), 3) for x in c[1:5]], list(c[5])) for c in w], "no:", [l.id for l in LN if not any(l.id in c[5] for c in w)], flush=True) for nm, w in (("front", fronts), ("arms", arms), ("single", singles))]
    json.dump(out, open("racks.json", "w"), indent=1, default=float)
