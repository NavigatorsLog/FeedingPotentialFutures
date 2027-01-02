"""E-565 A5: the light with the robot in EVERY place of a 10 cm grid (bridge and carriage slide as in setArm), both sides, two heights. python3 fine.py DUMP LAMPSPOTS.js [OUT.json]   AI safety gate not yet passed; human review required (DR-25)."""
import sys; exec(open("pose_light.py").read())
import os; HELD = os.environ.get("HELD") == "1"   # A7: the places the search never sees
XS, ZS = (np.arange(-30, 30) / 10 + .05, np.arange(-11, 11) / 10 + .05) if HELD else (np.arange(-30, 31) / 10, np.arange(-11, 12) / 10)
CAR = np.load("carried.npz"); CROPS = True; RAW = {}
P2 = np.load("poses2.npz"); PX = {**{k: PO[k] for k in PO.files}, **{k: P2[k] for k in P2.files if k.startswith("robot")}}; HEIGHTS = ("1.05", "1.38") if HELD else ("0.91", "1.0", "1.15", "1.3", "1.45", "1.62")
for y in HEIGHTS:
    for z0, side in ((-1.0, 1), (1.0, -1)):
        a, b = PX[f"robot 0.0 {y} {z0}"], PX[f"robot 1.1 {y} {z0}"]; RAW[(y, side)] = (a - np.array([0, 0, z0]), abs(a - b).max((1, 2)) < 1e-4)
def shapes(g):   # bridge and carriage at x 0, z 0, for (height, side); the plant of this room on the tray (A6)
    global SH; SH = {k: (small(c[m]), small(np.concatenate([c[~m], CAR[f"{g} {k[1]}"] + np.array([0, float(k[0]) - 1, 0])]))) for k, (c, m) in RAW.items()}
def pose(g, i):   # triangles of a fine place (shape, x, z)
    k = list(RAW)[i[0]]; c, m = RAW[k]; z = np.array([0, 0, ZS[i[2]]]); x = z + np.array([XS[i[1]], 0, 0]); return np.concatenate([c[m] + z, c[~m] + x, CAR[f"{g} {k[1]}"] + np.array([0, float(k[0]) - 1, 0]) + x, PO["rest lifts"]])
def shade(l, q, v, n):   # v: which points the lamp sees without the robot. -> blocked (4, X, Z, points)
    o = np.array([l[1], l[2] - .05, l[3]]); k = np.where(v)[0]; d = ((q[k] - o) / n[k][:, None]).astype(np.float32); far = (n[k] - .002).astype(np.float32); B = np.zeros((len(RAW), len(XS), len(ZS), len(q)), bool); m = len(k)
    if not m: return B
    for a, (b_, c_) in enumerate(SH.values()):
        oz = np.repeat(np.c_[np.full(len(ZS), o[0]), np.full(len(ZS), o[1]), o[2] - ZS], m, 0).astype(np.float32); hb = b_.run(oz, np.tile(d, (len(ZS), 1)), dists=np.tile(far, len(ZS)), query="INTERSECT").reshape(len(ZS), m) >= 0
        X, Z = np.meshgrid(XS, ZS, indexing="ij"); oo = np.repeat(np.c_[o[0] - X.ravel(), np.full(X.size, o[1]), o[2] - Z.ravel()], m, 0).astype(np.float32); hc = c_.run(oo, np.tile(d, (X.size, 1)), dists=np.tile(far, X.size), query="INTERSECT").reshape(len(XS), len(ZS), m) >= 0
        B[a][:, :, k] = hc | hb[None]
    return B
def under(q, b):   # E-547's rule: a point with something above it lower than 1.88 m is no standing place -> (4, X, Z, points)
    U = np.zeros((len(RAW), len(XS), len(ZS), len(q)), bool); m = len(q); up = np.array([0., 1, 0], np.float32)
    for a, (b_, c_) in enumerate(SH.values()):
        oz = np.c_[np.tile(q[:, 0], len(ZS)), np.full(m * len(ZS), b + .03), np.tile(q[:, 2], len(ZS)) - np.repeat(ZS, m)].astype(np.float32); hb = b_.run(oz, np.tile(up, (len(oz), 1)), dists=np.full(len(oz), 1.85, np.float32), query="INTERSECT").reshape(len(ZS), m) >= 0
        X, Z = np.meshgrid(XS, ZS, indexing="ij"); oo = np.c_[np.tile(q[:, 0], X.size) - np.repeat(X.ravel(), m), np.full(m * X.size, b + .03), np.tile(q[:, 2], X.size) - np.repeat(Z.ravel(), m)].astype(np.float32); hc = c_.run(oo, np.tile(up, (len(oo), 1)), dists=np.full(len(oo), 1.85, np.float32), query="INTERSECT").reshape(len(XS), len(ZS), m) >= 0; U[a] = hc | hb[None]
    return U
def full(SF, L, q, b):   # lux (lamps, 4, X, Z, points) is too big to keep: give sum and strongest
    E = np.zeros((len(RAW), len(XS), len(ZS), len(q)), np.float32); M = E.copy()
    for l in L: v, n = sees(SF, l, q); h = l[2] - .05 - b; e = np.where(v, h * h / np.maximum(n, .1) ** 4, 0) * I["lamp_lm"] / np.pi; R = np.where(shade(l, q, v, n), 0, e).astype(np.float32); E += R; M = np.maximum(M, R)
    return E, M
if __name__ == "__main__":
    DL, f = sys.argv[1:3]; L0 = lamps(f); OUTR = {}
    for g in ("G1", "G2", "G3", "G4"):
        shapes(g); SF, T, W = fixed(DL, g); lift = PO["rest lifts"]; SF = small(np.concatenate([T, lift])); q, b = points(PP, g); E, M = full(SF, [l for l in L0 if l[0] == g], q, b); D = E - M; U = under(q, b); E = np.where(U, 99, E); D = np.where(U, 99, D); bad = (E.min(-1) < I["least_lux"]) | (D.min(-1) < I["one_lamp_out_lux"]); i = np.unravel_index(E.argmin(), E.shape); j = np.unravel_index(D.argmin(), D.shape); nm = lambda i: [list(SH)[i[0]], XS[i[1]].item(), ZS[i[2]].item(), q[i[3]].round(2)[[0, 2]].tolist()]
        OUTR[g] = dict(places=int(bad.size), places_failing=int(bad.sum()), least=round(float(E.min()), 2), at=str(nm(i)), one_dead=round(float(D.min()), 2), at2=str(nm(j)), average=round(float(np.where(U, np.nan, E).__array__()[~U].reshape(-1).mean()), 1), points_failing=int(((E.min((0, 1, 2)) < I["least_lux"]) | (D.min((0, 1, 2)) < I["one_lamp_out_lux"])).sum())); print(g, OUTR[g], flush=True)
    if len(sys.argv) > 3: json.dump(OUTR, open(sys.argv[3], "w"), indent=1)
