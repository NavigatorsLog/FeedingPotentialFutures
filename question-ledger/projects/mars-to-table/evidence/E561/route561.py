"""E-561: ways of the trays and cables in a growth room, on a 3 cm grid of the 3D model (G1 and G4 laid over each other). python3 route561.py OUT.json   It proposes; judge561.py decides. AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, time, numpy as np
sys.path.insert(0, "/home/claude/e544w"); from route_E544 import Grid
C = .03; LO, HI = np.array([-3.75, -1.75, -8.1]), np.array([3.75, 4.75, 7.9]); t0 = time.time()
def fill(occ):
    sys.path.insert(0, "/home/claude/e560w"); from occ import load; from lib544 import pts
    for s in ("G1", "G4"):
        for k, t in load(s):
            if k.startswith("TSD"): t = t[(abs(t[:, :, 1]) < 6).all(1)]
            t = t[np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1) > 1e-10]
            for ch in np.array_split(t, max(1, len(t) // 15000)):
                if len(ch): i = np.rint((pts(ch, .02) - LO) / C).astype(np.int32); i = i[((i >= 0) & (i < occ.shape)).all(1)]; occ[i[:, 0], i[:, 1], i[:, 2]] = True
def people(x, y, z):
    """places that must stay free: the aisles and the work area to 2.03 m, the way from the hatch, the sweep of robot, lifts and tray rows, the way to the escape doors, hands in front of the cabinets, the floor covers"""
    a = (y > 0) & (y < 2.06); ax = np.abs(x); az = np.abs(z)
    return (a & (ax < .50) & (z > -7.3) & (z < 6.7)) | (a & (ax > 1.74) & (ax < 2.69) & (z > -6.9) & (z < 6.85)) | (a & (ax < 3.2) & (az < 1.36)) | (a & (ax < 2.7) & (z > -7.38) & (z < -6.35)) | (a & (ax > 2.2) & (y < 1.72) & (z > 5.4) & (z < 6.6)) | (a & (ax < .5) & (z < -7.3)) | ((ax < 3.45) & (y > 1.5) & (y < 2.8) & (az < 1.6)) | ((ax < 1.75) & (ax > .5) & (y > 0) & (y < 3.12) & (az < 1.40)) | ((ax < 1.7) & (y > 2.64) & (y < 3.0) & (az < 6.3)) | ((y > -.10) & (y <= .03) & (ax < 3.3) & (z > -6.9) & (z < 6.85))
g = Grid(LO, HI, C, np.zeros((0, 3)), keep=[people]); out = {}; fill(g.occ); print("filled", round(time.time() - t0), float(g.occ.mean()), flush=True)
def box(w, r):   # points of a laid way, so that the next one keeps off
    o = []
    for a, b in zip(w, w[1:]):
        n = max(2, int(np.linalg.norm(b - a) / C) + 1); c = a + (b - a) * np.linspace(0, 1, n)[:, None]; k = np.arange(-r, r + C / 2, C) if r > C else np.array([0.]); o.append((c[:, None, None, None] + np.stack(np.meshgrid(k, k, k, indexing="ij"), -1)).reshape(-1, 3))
    return np.concatenate(o)
def go(name, src, dst, R, clear=(), bend=.25, lay=True):
    t = time.time(); w, why = g.route([np.array(p, float) for p in src], [np.array(p, float) for p in dst], R, .010, bend, clear=[(np.array(p, float), r) for p, r in clear])
    out[name] = {"ok": why == "ok", "why": why, "R": R, "way": None if w is None else w.round(3).tolist(), "m": None if w is None else round(float(np.abs(np.diff(w, axis=0)).sum()), 2)}; print(name, why, out[name]["m"], out[name]["way"] if w is not None and len(w) < 12 else "", round(time.time() - t, 1), flush=True)
    if w is not None and lay: g.add(box(w, max(0, R - .01)))
# main trays as found in the scouting; laid as solids
TR = {"RO": [(.75, 1.92, -7.5), (.75, 4.33, -7.5), (.75, 4.33, 6.55)], "LO": [(-.75, 1.92, -7.5), (-.75, 4.33, -7.5), (-.75, 4.33, 6.55)]}
if __name__ == "__main__":
    for k, w in TR.items(): out[k] = {"ok": True, "R": .08 if k == "RO" else .055, "way": w, "m": 16.5}; g.add(box(np.array(w, float), .06 if k == "RO" else .04))
    top = lambda xs: [(x, 1.95, z) for x in xs for z in (-7.8, -7.68, -7.5)]; cl = lambda xs: [((x, 1.95, z), .10) for x in xs for z in (-7.8, -7.68, -7.5)]; bot = lambda xs: [(x, -.12, z) for x in xs for z in (-7.8, -7.68, -7.5)]; cb = lambda xs: [((x, -.10, z), .14) for x in xs for z in (-7.8, -7.68, -7.5)]
    R1, L1 = np.arange(1.0, 2.15, .06), np.arange(-1.3, -1.0, .06)
    go("RU", bot(np.arange(1.5, 2.15, .06)), [(1.90, -1.35, .55)], .035, cb(np.arange(1.5, 2.15, .06)))
    go("LU", bot(L1), [(-1.61, -1.26, 2.6)], .035, cb(L1))
    go("RW feed", top(R1), [(3.56, 2.0, -6.5)], .032, cl(R1)); go("RW", [(3.56, 2.0, -6.5)], [(3.56, 2.0, 6.9)], .030)
    go("LW feed", [(.60, 4.33, -7.4), (.6, 4.45, -7.5)], [(-3.56, 2.0, -6.5)], .032, [((.64, 4.38, -7.45), .12)]); go("LW", [(-3.56, 2.0, -6.5)], [(-3.56, 2.0, 6.9)], .030)
    go("RO to LO", [(.62, 4.24, -6.9)], [(-.66, 4.24, -6.9)], .035, [((.66, 4.27, -6.9), .10), ((-.69, 4.27, -6.9), .10)])
    json.dump(out, open(sys.argv[1], "w"), indent=1); np.save("occ_after_trays.npy", g.occ); print(round(time.time() - t0))
