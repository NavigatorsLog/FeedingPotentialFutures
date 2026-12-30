"""E-523 (from E-519 S2 and S3): the upper trays ride on their runners along the row to the lift, then come down with it: can every tray leave its place? Usage: python3 sweep_E519.py DUMP_DIR OUT.json [rows as drawn before]
Reads the triangles that dump_model.py (E-513) took out of the page. A tray is a box; a clash is a triangle of anything but trays that enters it.
AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
import numpy as np
LIFTY = .002; D, OUT = sys.argv[1:3]; STEP, SLACK, RISE, HW = .010, .005, .020, 1.3665; LANES = (0., 2.21) if len(sys.argv) < 4 else (0., 2.15)
def hit(T, lo, hi):
    """triangles that enter the box: exact, by the separating-axis test"""
    m = (T.min(1) < hi).all(1) & (T.max(1) > lo).all(1); I = np.nonzero(m)[0]
    if not len(I): return I
    c, h = (lo + hi) / 2, (hi - lo) / 2; t = T[I] - c; e = [t[:, 1] - t[:, 0], t[:, 2] - t[:, 1], t[:, 0] - t[:, 2]]; ok = np.ones(len(I), bool); n = np.cross(e[0], e[1]); ok &= np.abs((n * t[:, 0]).sum(1)) <= (np.abs(n) * h).sum(1)
    for q in e:
        for k in range(3):
            a = np.zeros((len(I), 3)); a[:, (k + 1) % 3] = -q[:, (k + 2) % 3]; a[:, (k + 2) % 3] = q[:, (k + 1) % 3]; p = np.einsum("ijk,ik->ij", t, a); r = (np.abs(a) * h).sum(1); ok &= ~((p.min(1) > r) | (p.max(1) < -r))
    return I[ok]
def path(a, b): n = max(1, int(np.ceil(np.abs(np.array(b) - a).max() / STEP))); return [np.array(a) + (np.array(b) - a) * i / n for i in range(n + 1)]
out = {}
for w in ("G1", "G2", "G3", "G4"):
    J = json.load(open(f"{D}/{w}.json"))["meshes"]; T = np.load(f"{D}/{w}.npy").astype(float); own = np.repeat(np.arange(len(J)), [m["n"] for m in J]); part = np.array([m["part"] for m in J]); mv = np.array([m["move"] != "" for m in J]); boxes = []
    for i, m in enumerate(J):
        if m["part"] == "TRY-Gn" and not m["move"] and m["mat"].startswith("tray"):
            t = T[own == i].reshape(m["inst"], -1, 3); boxes += [(q.min(0), q.max(0)) for q in t]
    keep = (part[own] != "TRY-Gn") & ~mv[own] & (T[:, :, 1].max(1) > -.05); S, so = T[keep], own[keep]; res = dict(places=len(boxes), lower=0, upper=0, stuck=[], hits={}); lane_ok = []
    for lo, hi in boxes:
        c, h = (lo + hi) / 2, (hi - lo) / 2 - [SLACK, 0, SLACK]; x, y, z = c; sx, sz = np.sign(x), np.sign(z); up = y > 2.5; mine = np.zeros(len(S), bool)
        if up:
            res["upper"] += 1; zc = sz * (HW - .315 if len(sys.argv) < 4 else HW - .15 - .0); P = path([x, y + LIFTY, z], [x, y + LIFTY, zc]) + path([x, y + LIFTY, zc], [x, .915 + .04 + h[1] + LIFTY, zc])
            q = S[:, :, 0]; mine = (part[so] == "TEL-Gn") & (np.abs(q - x).max(1) < .30 - .0) & (np.abs(S[:, :, 2] - zc).max(1) < .3152) & (np.abs(q - x).max(1) < .2905)   # its own platform moves with it
        else:
            res["lower"] += 1
            if abs(z) > 6.5: P = path([x, y + RISE, z], [x, y + RISE, z - .56]) + path([x, y + RISE, z - .56], [sx * LANES[1], y + RISE, z - .56])
            else: tx = 0. if abs(x) < 1 else sx * LANES[1]; P = path([x, y + RISE, z], [tx, y + RISE, z])
        A = np.array(P); lo_, hi_ = A.min(0) - h, A.max(0) + h; near = np.nonzero((S.min(1) < hi_).all(1) & (S.max(1) > lo_).all(1) & ~mine)[0]; bad = {}
        for p in P:
            for i in near[hit(S[near], p - h, p + h)]: k = J[so[i]]; bad.setdefault((k["part"], k["mat"]), [round(float(v), 3) for v in p])
        if bad:
            res["stuck"].append([round(float(v), 3) for v in c])
            for k, v in bad.items(): e = res["hits"].setdefault(" ".join(k), [0, v]); e[0] += 1
    # lanes: a person-high box, 1.0 m wide, through racks and cell
    for xc in (-LANES[1], 0., LANES[1]):
        b = hit(S, np.array([xc - .4999, .02, -5.6]), np.array([xc + .4999, 2.0, 6.2])); lane_ok.append([xc, sorted({" ".join((J[so[i]]["part"], J[so[i]]["mat"])) for i in b})])
    res["lanes_1m"] = lane_ok
    if len(sys.argv) < 4:                                                 # the wrist turned at the far lift, and the half turn over the middle lane
        zt, x0 = HW - .315, .7875; za = zt - .345; low = (part[so] == "TEL-Gn") & (np.abs(S[:, :, 0] - x0).max(1) < .2905) & (np.abs(S[:, :, 2] - zt).max(1) < .3152); Q = S[~low]; qo = so[~low]; w1 = {}
        def see(nm, idx):
            for i in idx: w1.setdefault(nm, set()).add(" ".join((J[qo[i]]["part"], J[qo[i]]["mat"])))
        for yb in np.arange(.94, 1.63, .01): see("arm at the far lift", hit(Q, np.array([x0 - .065, yb, za - .065]), np.array([x0 + .065, 2.76, za + .065]))); see("tray at the far lift", hit(Q, np.array([x0 - .27, yb, zt - .295]), np.array([x0 + .27, yb + .12, zt + .295])))
        see("carriage at the far lift", hit(Q, np.array([x0 - .17, 2.33, za - .18]), np.array([x0 + .17, 2.76, za + .18])))
        for x in np.arange(x0, -.001, -.02): see("way to the middle lane", hit(Q, np.array([x - .27, 1.60, zt - .295 - (x0 - x) / x0 * .70]), np.array([x + .27, 1.75, zt + .295 - (x0 - x) / x0 * .70])))
        zr = za - .70; r = np.hypot(.27, .345 + .295); m = hit(Q, np.array([-r, 1.60, zr - r]), np.array([r, 1.75, zr + r])); t = Q[m]; lam = np.linspace(0, 1, 9); pts = np.stack([t[:, 0] * (1 - a) + (t[:, 1] * (1 - b) + t[:, 2] * b) * a for a in lam for b in lam], 1); see("half turn", m[(np.hypot(pts[:, :, 0], pts[:, :, 2] - zr).min(1) < r)] if len(m) else [])
        res["wrist"] = {k: sorted(v) for k, v in w1.items()}
    out[w] = res; print(w, res["places"], "places,", len(res["stuck"]), "stuck;", {k: v[0] for k, v in res["hits"].items()}, "lanes", [[a, b] for a, b in lane_ok if b], "wrist", res.get("wrist"))
json.dump(out, open(OUT, "w"), indent=1)
