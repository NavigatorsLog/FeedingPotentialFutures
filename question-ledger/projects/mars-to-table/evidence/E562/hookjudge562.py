"""E-562 rules 2, 3 and 7 for the hooks under the gutters, and for hoses and sleeves: as solids against every triangle of the model, the holds and what moves.
python3 hookjudge562.py OUT.json ROOM ...   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, numpy as np, lines562 as LN, firm562 as FM, place562 as PL, judge562 as JD
from lib544 import pts, halve
def run(g, hooks=None):
    H = hooks if hooks is not None else json.load(open(f"hooks_{g}.json")); G = dict(LN.gutters(g)); Y = json.load(open(f"q_{g}.json")); S = []; E = json.load(open(f"extras_{g}.json")); L = {a.name: a for a in LN.room(g)}
    for h in H:
        for x in h["solids"]: S.append((h["line"] + f" @ {h['u']:.2f}", "hook", JD.sol(x), h["boxes"], G[h["line"]], h))
    nh = len(S)
    for e in E:
        for x in e["solids"]: S.append((e["line"] + " " + e["what"], e["what"], JD.sol(x), [], None, e))
    A = [PL.aabb(s[2]) for s in S]; lo = np.array([a for a, _ in A]) - .02; hi = np.array([b for _, b in A]) + .02; best = np.full(len(S), 9.); who = [""] * len(S); touch = {}
    for m, t in FM.meshes(g):
        part = m["part"] or "?"
        if part == "CREW" or not len(t): continue
        if part.startswith("TSD"): t = t[(abs(t[:, :, 1]) < 6).all(1)]
        if not len(t): continue
        a, b = t.min(1), t.max(1)
        for j in np.flatnonzero((a.min(0) < hi).all(1) & (b.max(0) > lo).all(1)):
            u = t[((a < hi[j]) & (b > lo[j])).all(1)]
            if not len(u): continue
            for cs in (.5, .2, .08, .03):
                u = halve(u, cs); x, y = u.min(1), u.max(1); u = u[((x < hi[j]) & (y > lo[j])).all(1)]
                if not len(u): break
            if not len(u): continue
            p = np.concatenate([pts(c, .003) for c in np.array_split(u, max(1, len(u) // 20000))]); p = p[((p < hi[j]) & (p > lo[j])).all(1)]
            if not len(p): continue
            n, kind, s, B, gt, h = S[j]; d = PL.sd(s, p); k = np.ones(len(p), bool)
            if kind == "hook":
                D = gt[1] - gt[0]; W = np.linalg.norm(D); D = D / W; q = np.clip((p - gt[0]) @ D, 0, W); near = np.linalg.norm(p - gt[0] - q[:, None] * D, axis=1) < .056
                if part == "NS-Gn-02" and near.any(): touch[(n, "gutter")] = min(touch.get((n, "gutter"), 9), float(d[near].min())); k &= ~near
                for bx in B:
                    i = ((p > np.array(bx[0]) - .002) & (p < np.array(bx[1]) + .002)).all(1); k &= ~i
                    if i.any(): touch[(n, "firm")] = min(touch.get((n, "firm"), 9), float(d[i].min()))
                if part in ("RK-Gn", "RKU-Gn"): k &= d < .005; k &= False   # the same rack: a hook may lie against it
            else: k &= L[h["line"]].dist(p) > L[h["line"]].true_r + .0025; k &= ~((m["mat"] in ("alu", "steel")) & (part == L[h["line"]].part) & (L[h["line"]].dist(p) < L[h["line"]].true_r + .032))   # the quick disconnects of the same pipe
            if kind != "hook":   # the thing it joins: pump, tank or the other pipe, within 30 mm of its end
                a_ = L[h["line"]]; e = a_.at(0.) if np.linalg.norm(a_.at(0.) - s["c"]) < np.linalg.norm(a_.at(a_.len) - s["c"]) else a_.at(a_.len); k &= np.linalg.norm(p - e, axis=1) > a_.true_r + .045
            if k.any():
                d = np.where(k, d, 9.); i = int(d.argmin())
                if d[i] < best[j]: best[j] = d[i]; who[j] = f"{part}|{m['mat']} {p[i].round(3).tolist()}"
    Q = [(x["name"], *PL.aabb(x["s"]), PL.surf(x["s"], .008), x["s"]) for x in JD.solids(Y)]
    for j, s in enumerate(S):
        for nm, a, b, q, o in Q:
            if (A[j][0] > b + .01).any() or (a > A[j][1] + .01).any(): continue
            d = float(PL.sd(s[2], q).min())
            if d < best[j]: best[j] = d; who[j] = "hold " + nm
        for nm, a, b in JD.PL_moving(g):
            if (A[j][0] < b - .0005).all() and (A[j][1] > a + .0005).all(): best[j] = -1.; who[j] = nm
    bad = sorted([[S[j][0], S[j][1], who[j], round(1000 * float(best[j]), 1)] for j in range(len(S)) if best[j] < JD.GAP - 1e-4], key=lambda q: q[3]); hk = {h["line"] + f" @ {h['u']:.2f}" for h in H}
    loose = [n for n in hk if touch.get((n, "gutter"), 9) > .004 or touch.get((n, "firm"), 9) > .006]; ends = {}
    for h in H: W = np.linalg.norm(G[h["line"]][1] - G[h["line"]][0]); ends.setdefault(h["line"], []).append(h["u"] if h["u"] < W / 2 else W - h["u"])
    lack = [n for n in G if len(ends.get(n, [])) < 2 or max(ends[n]) > .30]; rep = dict(room=g, gutters=len(G), hooks=len(H), hoses=sum(e["what"] == "hose" for e in E), sleeves=sum(e["what"] == "sleeve" for e in E), bad=bad, loose=loose, gutters_without_two_hooks=lack, nearest_mm=round(1000 * float(best[best >= JD.GAP - 1e-4].min()), 1)); rep["pass"] = not (bad or loose or lack); return rep
if __name__ == "__main__":
    o = {"_about": "E-562: hooks, hoses and sleeves. AI safety gate not yet passed; human review required (DR-25)."}
    for g in sys.argv[2:]: r = run(g); o[g] = r; print(g, {k: v if not isinstance(v, list) else len(v) for k, v in r.items()}, flush=True); [print("   ", x) for x in r["bad"][:25] + r["loose"][:5] + r["gutters_without_two_hooks"][:5]]
    json.dump(o, open(sys.argv[1], "w"), indent=1)
