"""Final judge (A4): the pipes as drawn in the new model, no assumed moves.
E-564 rules 7 and 8: every new pipe, joint and clamp against everything else in the room, by exact distance. python3 judge564.py DUMP OUT.json [LAYOUT_PREFIX] [ROOM ...]   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, numpy as np
src = open("/home/claude/e563w/judge563.py").read(); exec(src[src.index("def dist("):src.index("def near(")])
DL, OUT = sys.argv[1:3]; PRE = sys.argv[3] if len(sys.argv) > 3 else "lay_"; ROOMS = sys.argv[4:] or ["G1", "G2", "G3", "G4"]
NEW = {"CW-Gn-15", "CW-Gn-17", "TCV-Gn-119", "TCV-Gn-129"}
def tris(g, Y=None):
    J = json.load(open(f"{DL}/{g}.json")); A = np.load(f"{DL}/{g}.npy", mmap_mode="r"); i = 0; T = []; N = []
    for m in J["meshes"]:
        t = np.asarray(A[i:i + m["n"]], np.float64); i += m["n"]; p = m["part"] or "?"
        if p in ("CREW", "AIR") or p in NEW or p.startswith("TSD"): continue
        if p in ("CLP-Gn", "LED-Gn") and m["mat"] == "alu" and Y:   # the new clamps and end blocks are judged as what they are, not as something in the way
            c0 = np.array([h["c"] for h in Y["holds" if p == "CLP-Gn" else "blocks"]]); h0 = np.array([h["h"] for h in Y["holds" if p == "CLP-Gn" else "blocks"]]); own = np.zeros(len(t), bool)
            for c, h in zip(c0, h0): own |= (np.abs(t - c) <= h + 2e-4).all((1, 2))
            t = t[~own]
        if False and p == "ESCL": c = t.mean(1); k = (abs(abs(c[:, 2]) - 6.3) < .15) & (abs(c[:, 0]) < 1.3); t = t.copy(); t[k, :, 2] += np.sign(c[k, 2])[:, None] * .075 * (abs(t[k, :, 2]) > 6.24)        # the escape lamps at the rack ends hang 75 mm further out, on a longer arm
        if False and p == "STEP-Gn" and m["mat"] == "steel": c = t.mean(1); t = t.copy(); k = c[:, 2] > 6.9; t[k, :, 1] += np.where(c[k, 1] < .8, -.285, .14)[:, None]; t[k, :, 2] -= .2525   # their hooks hang on the two lower shelves
        if False and p == "STEP-Gn": c = t.mean(1); t = t.copy(); k = c[:, 2] < 6.9; t[k, :, 2] += .022 * (t[k, :, 2] > 6.24); t[k, :, 0] -= np.sign(c[k, 0])[:, None] * .010; t[~k, :, 0] += np.sign(c[~k, 0])[:, None] * .065   # the stored steps hang 22 mm further out, the two halves of the high step 35 mm nearer to the wall
        T.append(t); N += [p + "|" + str(m["mat"])] * len(t)
    return np.concatenate(T), np.array(N)
def unused(): pass
def line(P, st=.01):
    q = []; P = np.array(P, float)
    for a, b in zip(P, P[1:]): n = max(2, int(np.linalg.norm(b - a) / st) + 1); q.append(a + (b - a) * np.linspace(0, 1, n)[:, None])
    return np.concatenate(q)
def keepout(p):
    """where people, robot and lifts go (as route561.people), and the way to the escape doors only on the side that has one"""
    x, y, z = p.T; a = (y > 0) & (y < 2.06); ax, az = abs(x), abs(z)
    return (a & (ax < .50) & (z > -7.3) & (z < 6.7)) | (a & (ax > 1.74) & (ax < 2.60) & (z > -6.9) & (z < 6.85)) | (a & (ax < 3.2) & (az < 1.36)) | (a & (ax < 2.6) & (z > -7.38) & (z < -6.35)) | ((ax < 3.45) & (y > 1.5) & (y < 2.8) & (az < 1.3))
DOOR = dict(G1=[(1, 6)], G2=[(1, 5), (-1, 6)], G3=[(-1, 6)], G4=[(1, 6)])
if __name__ == "__main__":
    res = {}
    for g in ROOMS:
        Y = json.load(open(f"{PRE}{g}.json")); T, N = tris(g, Y); D0 = [l for l in json.load(open(f"{DL}/{g}.json"))["lines"] if l["part"] in NEW and l["pipe"]]; miss = []
        for t in Y["tubes"]:   # the drawn pipe with its bends in place of the planned one
            z = [l for l in D0 if abs(l["r"] - t["r"]) < 2e-4 and min(np.abs(np.array(l["pts"][0]) - t["P"][0]).max() + np.abs(np.array(l["pts"][-1]) - t["P"][-1]).max(), 9) < .003]
            if not z: miss.append(t["id"])
            else: t["P"] = [list(map(float, p)) for p in z[0]["pts"]]
        print(g, "drawn", len(D0), "planned", len(Y["tubes"]), "not found", miss); lo, hi = T.min(1), T.max(1); bad = []; least = {}
        for t in Y["tubes"]:
            q = line(t["P"]); r = t["r"]; ends = np.array([t["P"][0], t["P"][-1]]); k = ((lo < q.max(0) + .06) & (hi > q.min(0) - .06)).all(1); TT, NN = T[k], N[k]
            fam = np.array([n.split("|")[0] for n in NN]); lamp = fam == "LED-Gn"; skip = np.zeros(len(q), bool)
            atend = np.linalg.norm(q - ends[1], axis=1) < .05
            hole = (q[:, 1] > -.10) & (q[:, 1] < .03)                                                     # through the floor plate: a hole with a collar
            own = (fam == "P-CW-Gn") if ("drive" in t["id"] or "main back" in t["id"] or "hose" in t["id"]) else np.zeros(len(NN), bool); cab = (fam == "PNL-Gn") if "cabinet" in t["id"] else np.zeros(len(NN), bool)
            d = np.full(len(q), 9.); rest = ~(lamp | own | cab); floor = rest & (fam == "SHL-Gn") & np.array([n.endswith("|floor") for n in NN], bool)
            if (rest & ~floor).any(): d = dist(q, TT[rest & ~floor])
            if floor.any(): f = dist(q, TT[floor]); f[hole & (np.abs(np.gradient(q[:, 1])) > .001)] = 9; d = np.minimum(d, f)
            if lamp.any(): f = dist(q, TT[lamp]); f[atend] = 9; d = np.minimum(d, f)
            if own.any(): f = dist(q, TT[own]); f[(np.linalg.norm(q - ends[0], axis=1) < .12) | (np.linalg.norm(q - ends[1], axis=1) < .14)] = 9; d = np.minimum(d, f)
            if cab.any(): f = dist(q, TT[cab]); f[q[:, 1] > -.10] = 9; d = np.minimum(d, f)
            d -= r; i = int(d.argmin()); who = sorted({str(n) for n, a, b in zip(NN, TT.min(1), TT.max(1)) if (a < q[i] + r + d[i] + .003).all() and (b > q[i] - r - d[i] - .003).all()}) if d[i] < 1 else []
            least[t["id"]] = round(float(d[i]) * 1000, 1)
            if d[i] < .0098: bad.append([t["id"], round(float(d[i]) * 1000, 1), q[i].round(3).tolist(), who[:3], int((d < .0098).sum())])
            ko = keepout(q)
            for e, zd in DOOR[g]: ko |= (np.sign(q[:, 0]) == e) & (abs(q[:, 0]) > 2.2) & (q[:, 1] > 0) & (q[:, 1] < 1.72) & (abs(q[:, 2] - zd) < .50)
            if ko.any(): bad.append([t["id"], "in the way of people or machines", q[ko][0].round(2).tolist(), [], int(ko.sum())])
        Q = [(t["id"], line(t["P"], .008), t["r"], np.array(t["P"])) for t in Y["tubes"]]
        for a in range(len(Q)):
            for b in range(a):
                A, B = Q[a], Q[b]
                if (A[1].min(0) - A[2] > B[1].max(0) + B[2] + .01).any() or (B[1].min(0) - B[2] > A[1].max(0) + A[2] + .01).any(): continue
                D = np.sqrt(((A[1][:, None] - B[1][None]) ** 2).sum(-1)); join = [p for p in (A[3][0], A[3][-1]) if D.shape and np.sqrt(((B[1] - p) ** 2).sum(1)).min() < .006] + [p for p in (B[3][0], B[3][-1]) if np.sqrt(((A[1] - p) ** 2).sum(1)).min() < .006]
                mA = np.zeros(len(A[1]), bool); mB = np.zeros(len(B[1]), bool)
                for p in join: w = A[2] + B[2] + .012; mA |= np.linalg.norm(A[1] - p, axis=1) < w; mB |= np.linalg.norm(B[1] - p, axis=1) < w
                D = np.where(mA[:, None] & mB[None], 9, D); m = D.min() - A[2] - B[2]
                if m < .0048: i = np.unravel_index(D.argmin(), D.shape); bad.append([A[0], "too near to " + B[0], round(float(m) * 1000, 1), A[1][i[0]].round(3).tolist(), []])
        for h in Y["holds"]:
            c, e = np.array(h["c"]), np.array(h["h"]); k = ((lo < c + e + .012) & (hi > c - e - .012)).all(1); fam = np.array([n.split("|")[0] for n in N[k]]); TT = T[k]
            def inside(m, grow):   # does a triangle come within grow of the box? sampled points of the box against the triangles
                if not m.any(): return 9.
                u = [np.linspace(-1, 1, max(2, int(2 * s / .008) + 1)) for s in e]; G = np.stack(np.meshgrid(*u, indexing="ij"), -1).reshape(-1, 3); G = G[(abs(G) > .999).any(1)] * e + c
                if len(G) > 4000: G = G[::len(G) // 4000 + 1]
                return float(dist(G, TT[m]).min())
            firm = fam == h["on"]; t1 = inside(firm, 0); own = [q for q in Q if (np.abs(q[1] - c) <= e + q[2] + .001).all(1).any()]
            if t1 > .0015: bad.append(["clamp " + h["id"], "touches nothing firm", round(t1 * 1000, 1), c.round(3).tolist(), sorted(set(fam))[:3]])
            o = ~firm & ~np.isin(fam, ["SHL-Gn"]); t2 = inside(o, 0)
            if t2 < .0045: bad.append(["clamp " + h["id"], "too near", round(t2 * 1000, 1), c.round(3).tolist(), sorted({f for f, a, b in zip(fam[o], TT[o].min(1), TT[o].max(1)) if (a < c + e + .006).all() and (b > c - e - .006).all()})])
            if len(own) < 1: bad.append(["clamp " + h["id"], "holds no pipe", 0, c.round(3).tolist(), []])
        for j in Y["joints"]:
            a = np.array(j["ax"], float); q = np.array(j["c"]) + a * np.linspace(-.5, .5, 6)[:, None] * j["l"]; k = ((lo < q.max(0) + .05) & (hi > q.min(0) - .05)).all(1); d = float(dist(q, T[k]).min()) - j["r"] if k.any() else 9.
            if d < .0098: bad.append(["joint " + j["id"], round(d * 1000, 1), q[2].round(3).tolist(), sorted(set(N[k]))[:3]])
        for p in Y["parts"]:
            if "a" in p: q = line([p["a"], p["b"]], .01); rad = p["r"]
            else: c, e = np.array(p["c"]), np.array(p["h"]); u = [np.linspace(-1, 1, max(2, int(2 * x / .008) + 1)) for x in e]; q = np.stack(np.meshgrid(*u, indexing="ij"), -1).reshape(-1, 3); q = q[(abs(q) > .999).any(1)] * e + c; rad = 0.
            fam = np.array([n.split("|")[0] for n in N]); k = ((lo < q.max(0) + .05) & (hi > q.min(0) - .05)).all(1)
            if k.any():
                dd = dist(q, T[k]) - rad; i = int(dd.argmin())
                if dd[i] < .0098: bad.append(["part " + p["id"], round(float(dd[i]) * 1000, 1), q[i].round(3).tolist(), sorted(set(N[k]))[:4], 0])
            for n2, l2, r2, _ in Q:
                if n2.startswith(p["on"].replace(" feed valve", " feed").replace(" back valve", " back")) or n2.startswith(p["on"].replace(" feed valve", " way feed").replace(" back valve", " way back")) or p["on"].startswith(n2): continue
                m = float(np.sqrt(((q[:, None] - l2[None]) ** 2).sum(-1)).min()) - rad - r2
                if m < .0048: bad.append(["part " + p["id"], "too near to " + n2, round(m * 1000, 1), q[0].round(3).tolist(), []])
        res[g] = dict(bad=bad, least_mm=least); print(g, len(Y["tubes"]), "pipes", "refused", len(bad), "lowest", sorted((v, k) for k, v in least.items())[:3], flush=True)
        from collections import Counter
        C = Counter(); E = {}
        for b in bad: k = (b[0].split(" ")[0] + " " + " ".join(q for q in b[0].split(" ")[1:] if not q.replace(".", "").replace("-", "").isdigit()), str(b[-2] if isinstance(b[1], float) else b[1])); C[k] += 1; E.setdefault(k, b)
        for k, n in C.most_common(60): print("   ", n, str(E[k])[:210])
    json.dump(res, open(OUT, "w"), indent=1)
