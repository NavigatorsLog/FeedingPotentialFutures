"""E-562 rules 2, 3, 7 and 8: every hold as a solid against the triangles of the model, against the other holds, and against what moves or must come out.
python3 judge562.py OUT.json LAYOUT_G1.json ... [plant=NAME]   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, math, numpy as np
sys.path.insert(0, "/home/claude/e544w"); from lib544 import pts, halve
import lines562 as LN, firm562 as FM, place562 as PL, pick562 as PK
GAP = LN.v("gap_mm") / 1000; END = LN.v("reach_end_mm") / 1000; FIRM = {"RK-Gn", "RKU-Gn", "FLR", "SHL-Gn", "HT"}
def out_of(g):
    """what must come out, as the box it needs on its way up to the floor: pumps and filter; the water panels between the frames"""
    o = [("pump " + n, (x - .13, -1.18, -.45), (x + .13, -.16, .10)) for n, x in (("P-CW-A", 1.0), ("P-CW-B", 1.4))] + [("pump " + n, (x - .13, -1.18, .50), (x + .13, -.16, 1.05)) for n, x in (("P-NS-A", -.85), ("P-NS-B", -.45))] + [("filter F-NS", (-2.40, -.44, .77), (-2.10, -.16, 1.07))]
    return [(n, np.array(a), np.array(b)) for n, a, b in o]
def panels(g):
    o = []
    for m, t in FM.meshes(g):
        if m["part"] == "TK-TM-Gn" and m["n"] % 12 == 0:
            for lo, hi in FM.boxes(t):
                if (hi - lo)[0] > .4 and (hi - lo)[2] > .6: o.append((lo, hi))
    return o
def solids(Y):
    o = []
    for r in Y.get("rails", []): o.append(dict(s=sol(r), line="", hold=-1, role="rail", on="", box=None, name=r["id"]))
    for l in Y["lines"]:
        for k, h in enumerate(l["holds"]):
            for x in h["solids"]: o.append(dict(s=sol(x), line=l["line"], hold=k, role=x["role"], on=h["on"], box=h["box"], name=f"{l['line']} @ {h['u']:.2f}"))
    return o
def sol(x): return {k: np.array(v) if isinstance(v, list) else v for k, v in x.items()}
def run(path, plant=""):
    Y = json.load(open(path)); g = Y["room"]; L = {a.name: a for a in LN.room(g)}; S = solids(Y); bad = []; n = len(S); A = [PL.aabb(o["s"]) for o in S]; lo = np.array([a for a, _ in A]) - .03; hi = np.array([b for _, b in A]) + .03; best = np.full(n, 9.); who = [""] * n; at = [None] * n; firm = {}
    last = {}
    for i, o in enumerate(S): last[(o["line"], o["hold"])] = i if o["role"] != "plate" else last.get((o["line"], o["hold"]), i)   # the piece that ends at the firm thing
    duct = [i for i, o in enumerate(S) if o["on"] == "duct frame"]
    import itertools
    for m, t in itertools.chain(FM.meshes(g), ((dict(part="HT", mat=k), q) for k, q in FM.door_tris(g).items())):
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
            p = np.concatenate([pts(c, .004) for c in np.array_split(u, max(1, len(u) // 20000))]); p = p[((p < hi[j]) & (p > lo[j])).all(1)]
            if not len(p): continue
            o = S[j]; d = PL.sd(o["s"], p)
            if part in FIRM and j == last.get((o["line"], o["hold"])) or part == "A-Gn" and m["mat"] == "alu" and o["on"] == "duct frame": firm[j] = min(firm.get(j, 9.), float(d.min()))
            k = np.ones(len(p), bool)
            if o["line"]: k &= L[o["line"]].dist(p) > L[o["line"]].true_r + .0025
            if o["box"] is not None: k &= ~((p > np.array(o["box"][0]) - .002) & (p < np.array(o["box"][1]) + .002)).all(1)
            if o["on"] == "end plate" and part == "HT": k &= ~((p > np.array(o["box"][0]) - .002) & (p < np.array(o["box"][1]) + np.array([.002, .002, .034]))).all(1)   # the arm ends on a rib of the same plate, 30 mm high
            if o["on"] == "floor frame" and part == "FLR": k &= ~((p > np.array(o["box"][0]) - np.array([.002, .125, .002])) & (p < np.array(o["box"][1]) + np.array([.002, .125, .002]))).all(1)   # web and other flange of the same beam
            if o["on"] == "shell" and part == "SHL-Gn" or o["on"] == "duct frame" and part == "A-Gn": continue
            if o["role"] == "rail" and part in ("RK-Gn", "FLR"): firm[j] = min(firm.get(j, 9.), float(d.min())); continue
            if k.any():
                d = np.where(k, d, 9.); i = int(d.argmin())
                if d[i] < best[j]: best[j] = d[i]; who[j] = part + "|" + str(m["mat"]); at[j] = p[i].round(3).tolist()
    Q = [PL.surf(o["s"], .008) for o in S]
    for i in range(n):   # holds against each other and against rails that are not theirs
        for k in range(i):
            if S[i]["line"] == S[k]["line"] and S[i]["hold"] == S[k]["hold"] or S[i]["role"] == S[k]["role"] == "rail" or (A[i][0] > A[k][1] + .01).any() or (A[k][0] > A[i][1] + .01).any(): continue
            if "rail" in (S[i]["role"], S[k]["role"]) and "own rail" in (S[i]["on"], S[k]["on"]): continue
            d = min(float(PL.sd(S[i]["s"], Q[k]).min()), float(PL.sd(S[k]["s"], Q[i]).min()))
            if d < best[i]: best[i] = d; who[i] = "hold " + S[k]["name"]; at[i] = S[i]["s"]["c"].round(3).tolist()
    mv = PL_moving(g); pn = panels(g)
    for i, o in enumerate(S):
        if o["on"] == "duct frame": continue
        for nm, a, b in mv + [("way out of " + q[0], q[1], q[2]) for q in PL.OUT_OF]:
            if (A[i][0] < b - .0005).all() and (A[i][1] > a + .0005).all(): best[i] = -1.; who[i] = nm; at[i] = o["s"]["c"].round(3).tolist()
        for a, b in pn:   # straight above a panel, unless the pipe itself already lies there
            if o["role"] != "rail" and A[i][0][1] > b[1] - .005 and A[i][1][1] < 0 and A[i][0][0] < b[0] - .005 and A[i][1][0] > a[0] + .005 and A[i][0][2] < b[2] - .005 and A[i][1][2] > a[2] + .005:
                l = L[o["line"]]; c = o["s"]["c"]; e = l.dist(np.array([[c[0], l.at(next(h["u"] for k, h in enumerate(next(q for q in Y["lines"] if q["line"] == o["line"])["holds"]) if k == o["hold"]))[1], c[2]]]))[0]
                if e > l.true_r + .035: best[i] = min(best[i], -.5); who[i] = "above a water panel"; at[i] = c.round(3).tolist()
    for i in range(n):
        if best[i] < GAP - 1e-4: bad.append([S[i]["name"], S[i]["role"], who[i], round(1000 * float(best[i]), 1), at[i]])
    loose = [[S[i]["name"], round(1000 * firm.get(i, 9.), 1)] for k, i in last.items() if k[1] >= 0 and firm.get(i, 9.) > END and S[i]["on"] != "own rail"]
    far = []; by = {l["line"]: l for l in Y["lines"]}
    for a in LN.room(g):   # rule 2, worked out afresh
        r = by.get(a.name); us = [h["u"] for h in r["holds"]]; sp = LN.v("drain_span_m") if a.drain else LN.v("duct_span_m") if a.kind == "air" else LN.span(a.od); E = r["ends"]; f = [sp if e == "machine" else sp / 2 for e in E]
        bend = PK.corners(a); red = lambda x, y: .75 if any(x < q[0] < y for q in bend) else 1.
        if not us: lim = sp if E == ["machine", "machine"] else .75 * sp if "machine" in E and None not in E and "hose" not in E else sp / 2; ok = a.len <= lim + .010 and (E[0] is not None or E[1] is not None); w = a.len
        else: g_ = [us[0] - f[0] * red(0, us[0]), a.len - us[-1] - f[1] * red(us[-1], a.len)] + [y - x - sp * red(x, y) for x, y in zip(us, us[1:])]; w = max(g_); ok = w <= .010
        if not ok: far.append([a.name, round(float(w), 3), round(a.len, 2), E])
    k = best >= GAP - 1e-4; rep = dict(room=g, pieces=n, holds=sum(len(l["holds"]) for l in Y["lines"]), bad=sorted(bad, key=lambda x: x[3]), nearest_mm=round(1000 * float(best[k].min()), 1), not_on_something_firm=loose, too_far_apart=far); rep["pass"] = not (bad or loose or far); return rep
def PL_moving(g): return PL_mv[g] if g in PL_mv else PL_mv.setdefault(g, [(n, np.array(a), np.array(b)) for n, a, b in PL.J.moving(g) if not n.startswith("way out")] + [(f"way out at {x * 3.06:.1f}, {z}", np.array([min(2.7 * x, 3.42 * x), .05, z - .55]), np.array([max(2.7 * x, 3.42 * x), 1.72, z + .55])) for x, z in {"G1": [(1, 6)], "G2": [(1, 5), (-1, 6)], "G3": [(-1, 6)], "G4": [(1, 6)]}[g]])
PL_mv = {}
if __name__ == "__main__":
    o = {"_about": "E-562 rules 2, 3, 7, 8. AI safety gate not yet passed; human review required (DR-25)."}
    for p in sys.argv[2:]:
        r = run(p); o[r["room"]] = r; print(r["room"], "pieces", r["pieces"], "holds", r["holds"], "nearest", r["nearest_mm"], "bad", len(r["bad"]), "loose", len(r["not_on_something_firm"]), "far", len(r["too_far_apart"]), "PASS" if r["pass"] else "FAIL", flush=True)
        for k in ("bad", "not_on_something_firm", "too_far_apart"): [print("   ", k[:4], x) for x in r[k][:25]]
    json.dump(o, open(sys.argv[1], "w"), indent=1)
