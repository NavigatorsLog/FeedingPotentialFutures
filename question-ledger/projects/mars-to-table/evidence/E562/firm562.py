"""E-562: what a hold may stand on, as boxes, and everything else as points. AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, math, numpy as np
sys.path.insert(0, "/home/claude/e544w"); from lib544 import vox, pts, halve
def thin(t, c, v):
    """points that really lie on the triangles, one for each little cube of side v"""
    o = []
    for ch in np.array_split(np.asarray(t, float), max(1, len(t) // 3000)):
        if len(ch): p = pts(ch, c); _, i = np.unique(np.floor(p / v).astype(np.int32), axis=0, return_index=True); o.append(p[i])
    p = np.concatenate(o); _, i = np.unique(np.floor(p / v).astype(np.int32), axis=0, return_index=True); return p[i]
AX, LINER, HALF, HEAD = 1.275, 3.699, 13.667 / 2, 1.925
RIBS = [s * (k + .5) for k in range(7) for s in (1, -1)]; ENDS = [s * (HALF + q) for q in (.667, 1.567) for s in (1, -1)]   # ENDS: the new beams under the floor of the rounded ends
def meshes(g, dl="/tmp/dl_562"):
    J = json.load(open(f"{dl}/{g}.json")); A = np.load(f"{dl}/{g}.npy", mmap_mode="r"); i = 0
    for m in J["meshes"]: yield m, np.asarray(A[i:i + m["n"]], float); i += m["n"]
def boxes(t):
    """boxes of 12 triangles each, as the page draws racks and beams"""
    o = []
    for k in range(0, len(t) - 11, 12):
        b = t[k:k + 12].reshape(-1, 3); lo, hi = b.min(0), b.max(0); on = ((abs(b - lo) < 1e-5) | (abs(b - hi) < 1e-5)).all()
        if on: o.append((lo, hi))
    return o
def firm(g, dl="/tmp/dl_562"):
    """[name, lo, hi]: rack posts, arms and shelf edges; floor beams, posts and the cross bars of the water panels"""
    F = []
    for m, t in meshes(g, dl):
        if m["part"] in ("RK-Gn", "RKU-Gn") and len(t) % 12 == 0: F += [("rack", lo, hi) for lo, hi in boxes(t)]
        if m["part"] == "FLR" and m["mat"] == "alu":
            for lo, hi in boxes(t):
                d = hi - lo
                if hi[1] > -.02 or min(abs((lo[2] + hi[2]) / 2 - z) for z in RIBS + ENDS) > .03: continue   # only what stands at a frame of the shell
                F.append(("floor frame", lo, hi))
        if m["part"] == "A-Gn" and m["mat"] == "alu":   # the flange frames of the two long air ducts, 50 mm wide, every 0.82 m: their lower bar. Only for the small fire pipes inside the ducts (A2)
            z = np.round((t.reshape(-1, 3)[:, 2]) / .01) * .01
            b = t.reshape(-1, 36 if len(t) % 12 == 0 else 3, 3) if len(t) % 12 == 0 else None
            if b is not None:
                for q in b: lo, hi = q.min(0), q.max(0); F.append(("duct frame", np.array([lo[0], lo[1], lo[2]]), np.array([hi[0], lo[1] + .006, hi[2]]))) if abs(hi[2] - lo[2] - .05) < .01 else None
    return F
def more_frames(g):
    """the flange frames of a duct with a bevelled corner (G4) are not boxes of 12 triangles; firm() lost every second one"""
    F = [(lo, hi) for n, lo, hi in firm(g) if n == "duct frame"]; o = []
    for m, t in meshes(g):
        if m["part"] == "A-Gn" and m["mat"] == "alu":
            b = t.reshape(-1, 3)
            for s in (-1, 1):
                q = b[b[:, 0] * s > 1.2]
                for z in sorted({round(float(x), 2) for x in q[:, 2]}):
                    c = q[abs(q[:, 2] - z - .025) < .03]
                    if not len(c) or abs(np.ptp(c[:, 2]) - .05) > .01: continue
                    zc = float(c[:, 2].min() + c[:, 2].max()) / 2
                    if any(abs((lo + hi)[2] / 2 - zc) < .2 and (lo + hi)[0] * s > 1 for lo, hi in F) or any(abs((lo + hi)[2] / 2 - zc) < .2 and (lo + hi)[0] * s > 1 for _, lo, hi in o): continue
                    d = c[c[:, 1] < c[:, 1].min() + .003]; o.append(("duct frame", np.array([d[:, 0].min(), c[:, 1].min(), c[:, 2].min()]), np.array([d[:, 0].max(), c[:, 1].min() + .006, c[:, 2].max()])))
    return o
def door_tris(g):
    """the door of a room with everything on it, its leaf in all positions, in the room's own frame (dump of E-549; the door has not changed since)"""
    from lib544 import door, VES
    x, z = VES[g]; s = 1 if z > 0 else -1; o = {}
    for k, t in door("/home/claude/e549w/doors", f"HT-{g}-01").items(): q = t.astype(float).copy(); q[..., 0] = s * (t[..., 0] - x); q[..., 2] = s * (t[..., 2] - z); o[k] = q
    return o
def plates():
    """the flat plate round the door, as strips, clear of its edge and of the opening"""
    o = []
    for y in np.arange(.15, 2.4, .1):
        w = math.sqrt(max(1.22 ** 2 - max(abs(y - AX), abs(y + .1 - AX)) ** 2, 0))
        if y > 2.3: o.append(("end plate", np.array([-w, y, -8.670]), np.array([w, y + .1, -8.6505]))) if w > .1 else None
        elif w > .68: o += [("end plate", np.array([.60, y, -8.670]), np.array([w, y + .1, -8.6505])), ("end plate", np.array([-w, y, -8.670]), np.array([-.60, y + .1, -8.6505]))]
    return o
def shell_dist(p):
    """how far inside the liner a point is; the end walls are half ellipsoids"""
    r = math.hypot(p[0], p[1] - AX); z = abs(p[2]) - HALF; return LINER - r if z <= 0 else (1 - math.sqrt((r / LINER) ** 2 + (z / (HEAD - .075)) ** 2)) * min(LINER, HEAD) if z < HEAD else -1.
def points(g, dl="/tmp/dl_562", c=.012, v=.008):
    """everything but the shell, crew and grating glow; with the number of its mesh"""
    P, N, names = [], [], []
    for m, t in meshes(g, dl):
        part = m["part"] or "?"
        if part in ("CREW", "SHL-Gn") or not len(t): continue
        if part.startswith("TSD"): t = t[(abs(t[:, :, 1]) < 6).all(1)]
        if not len(t): continue
        p = thin(t, c, v).astype(np.float32); names.append(part + "|" + str(m["mat"])); P.append(p); N.append(np.full(len(p), len(names) - 1, np.int16))
    return np.concatenate(P), np.concatenate(N), names
if __name__ == "__main__":
    import collections, time
    for g in ("G1",):
        F = firm(g); print(g, len(F), collections.Counter(f[0] for f in F)); t = time.time(); P, N, n = points(g); print(len(P), round(time.time() - t)); print(collections.Counter({n[i]: int(k) for i, k in enumerate(np.bincount(N))}).most_common(12))
        fl = [f for f in F if f[0] == "floor frame"]; print(sorted({tuple(np.round(hi - lo, 3)) for _, lo, hi in fl})[:20])
