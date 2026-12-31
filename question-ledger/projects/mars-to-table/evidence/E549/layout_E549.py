"""E-549: lays the missing fire water pipes: from the corridor through the plate of each door and on to the nozzle lines, and from each set of bottles to the corridor. It proposes; check_E549.py and water_E549.py decide.
python3 layout_E549.py OUT.json     AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, time, os, numpy as np
sys.path.insert(0, "/home/claude/e544w"); os.chdir("/home/claude/e544w")
from lib544 import load, door, pts, vox, FL, VES
from route_E544 import Grid
import check_E544 as CK
DX, SG, PZ = CK.DX, CK.SG, 1.929; DL, DD = "/tmp/dl_e547", "/home/claude/e549w/doors"; T = []; HO = []; BIG, SML = .0254, .01905
P0 = json.load(open("places_E544.json")); AX = 1.275
rnd = lambda p: [[round(float(c), 4) for c in q] for q in p]
def loc(r, x, y, z): X, Z = VES[r]; s = 1 if Z > 0 else -1; return [X + s * x, y, Z + s * z]
def clean(p):
    o = [list(map(float, p[0]))]
    for q in p[1:]:
        if np.linalg.norm(np.subtract(q, o[-1])) > .004: o.append(list(map(float, q)))
    i = 1
    while i < len(o) - 1:
        u, v = np.subtract(o[i], o[i - 1]), np.subtract(o[i + 1], o[i])
        if np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v) > .9999: o.pop(i)
        else: i += 1
    return o
def snap(p, a, b):
    p = [list(map(float, q)) for q in p]
    if len(p) == 1: p = [p[0], p[0][:]]
    for t, o in ((a, p), (b, p[::-1])):
        k = int(np.argmax(np.abs(np.subtract(o[1], o[0]))))
        for i in range(3):
            if i == k: continue
            old = o[0][i]
            for q in o:
                if abs(q[i] - old) > 1e-9: break
                q[i] = t[i]
    return clean([a] + p + [b])
# places in the plate: nearest to where the pipe is wanted, 25 mm of metal to everything
FIX = [dict(id="air valve bore", dx=-.87, h=1.15, r=.125), dict(id="door opening", dx=0, h=1.046, w=1.02, hh=2.032)]
def hole(r, id, want, d, lim=lambda x, h: True):
    R = d / 2 + .008; g = .025; l = [h for h in P0["holes"] + HO if h["door"] == r] + FIX; best = None
    for x in np.arange(-1.2, 1.2001, .01):
        for h in np.arange(-.05, 2.3, .01):
            if not lim(x, h) or math.hypot(x, h - 1.08) + R > 1.27 - g - .003: continue
            ok = True
            for q in l:
                m = math.hypot(x - q["dx"], h - q["h"]) - q["r"] if "r" in q else math.hypot(max(0, abs(x - q["dx"]) - q["w"] / 2), max(0, abs(h - q["h"]) - q["hh"] / 2))
                if m - R < g + .004: ok = False; break
            if ok:
                c = math.hypot(x - want[0], h - want[1])
                if best is None or c < best[0]: best = (c, round(float(x), 3), round(float(h), 3))
    HO.append(dict(door=r, id=id, dx=best[1], h=best[2], r=round(R, 4))); return best[1], best[2]
SPD = load(DL, "SP"); SP = np.concatenate([pts(v, .02) for k, v in SPD.items() if not k.startswith(("HT", "SHL-SP", "WM-SP")) and not k.endswith("*")]); WMSP = pts(SPD["WM-SP"], .012)
def tube_pts():
    a = np.arange(0, 2 * math.pi, .012); x = np.arange(0, 26.1, .02); A, X = np.meshgrid(a, x); Q = np.stack([X.ravel(), AX + 1.62 * np.sin(A).ravel(), 1.62 * np.cos(A).ravel()], 1); k = np.ones(len(Q), bool)
    for r in DX: k &= ~((np.hypot(Q[:, 0] - DX[r], Q[:, 1] - AX) < 1.27) & (Q[:, 2] * SG[r] > .9))
    return Q[k]
TP = tube_pts()
def neck(r):
    a = np.arange(0, 2 * math.pi, .015); z = np.arange(1.0, 2.3, .02); A, Z = np.meshgrid(a, z); y = 1.27 * np.sin(A).ravel(); Q = np.stack([DX[r] + 1.27 * np.cos(A).ravel(), AX + y, SG[r] * Z.ravel()], 1); return Q[(abs(Q[:, 2]) >= np.sqrt(1.62 ** 2 - y ** 2) - .01)]
def add(id, p, d, **k): t = dict(id=id, shape="round", pts=rnd(p), d=d, kind="fire", liquid=True, joins=[], **k); T.append(t); print("  ", id, round(sum(np.linalg.norm(np.subtract(a, b)) for a, b in zip(p, p[1:])), 2), "m", len(p) - 1, "legs", flush=True); return t
def branch(g, main, goal, R, clear=.05):
    B = []
    for u, v in zip(main, main[1:]):
        u, v = np.array(u), np.array(v); L = np.linalg.norm(v - u)
        if L < .16: continue
        for f in np.arange(.08, L - .07, .10): B.append((u + (v - u) * f / L, (v - u) / L))
    src, own = [], []
    for t, d in B:
        for n in np.vstack([np.eye(3), -np.eye(3)]):
            if abs(n @ d) < .1: src.append(t + n * .06); own.append(t)
    m = "none"
    for gp in (.025, .015):
        p, m = g.route([list(q) for q in src], [goal], R, gap=gp, bend=.25, clear=[(q, .035) for q in src] + [(goal, clear)])
        if p is not None:
            k = int(np.argmin([np.linalg.norm(np.array(p[0]) - q) for q in src])); return clean([list(own[k])] + snap(p, list(src[k]), goal)), gp
    return None, m
def way(g, a, b, R, bend=.25, clear=.06):
    for gp in (.030, .022, .015):
        p, m = g.route([a], [b], R, gap=gp, bend=bend, clear=[(a, clear), (b, clear)])
        if p is not None: return snap(p, a, b), gp
    return None, m
STN = {"G1": 2.985, "C1": 5.725, "G2": 11.685, "G3": 11.685, "G4": 20.385}   # where the last corridor piece, behind the hand valve, now stands
Wz = lambda h: math.sqrt((1.62 - .048) ** 2 - (h - 1.08) ** 2)
def room_grid(r, zfar, ylo, yhi, c=.03, drop=("WM", )):
    s, X = SG[r], DX[r]; D = load(DL, r); O = []
    za, zb = sorted((s * 1.96, s * zfar)); lo, hi = np.array([VES[r][0] - 3.5, ylo, za]), np.array([VES[r][0] + 3.5, yhi, zb])
    for k, t in D.items():
        if k.endswith("*") or k.startswith(("HT", "?", "MPEV", "PDT", "SBA", "crop", "CREW")) or k.startswith(drop): continue
        a, b = t.min(1), t.max(1); m = (a < hi + .1).all(1) & (b > lo - .1).all(1)
        if not m.any(): continue
        q = vox(t[m], .03, .015); q = q[((q > lo - .1) & (q < hi + .1)).all(1)]
        if k.startswith(("FLR", "SHL")):   # the floor plates may be cut beside the door, where E-544 already cut them for its own pipes
            zl = s * (q[:, 2] - VES[r][1]); xl = abs(q[:, 0] - X); q = q[~((abs(q[:, 1]) < .07) & (zl < (-7.70 if r == "C1" else -7.93)) & (xl > .72) & (xl < 1.30))]
        O.append(q)
    dr = door(DD, f"HT-{r}-01"); O += [pts(dr["frame"], .02), pts(dr["leaf"], .025), neck(r)]
    half = 6.8335 if r != "C1" else 6.335
    def shell(x, y, z): zl = s * (z - VES[r][1]); rr = np.where(abs(zl) < half, 3.62, 3.66 * np.sqrt(np.maximum(0, 1 - ((abs(zl) - half) / 1.825) ** 2)) - .03); return (np.hypot(x - VES[r][0], y - AX) > rr) & ~((np.hypot(x - X, y - AX) < 1.25) & (s * z < 2.6))
    def people(x, y, z): w = s * z; return (abs(x - X) < .62) & (y > -.06) & (y < FL + 2.12) & (w < 4.4) | (np.hypot(x - X + .87, y - FL - 1.15) < .25) & (w < 2.47) | (y > -.09) & (y < 2.30) & (w > 2.95)
    for t in T:
        if t.get("space") == r: O.append(CK.shape(t).surf(.02))
    g = Grid(lo, hi, c, np.concatenate(O), [shell, people]); g.slow = 2. * (abs(g.X[1]) < .10); return g
def corridor_grid(r, x0, x1, c=.025):
    lo, hi = np.array([x0, FL - .56, -1.95]), np.array([x1, FL + 2.0, 1.95]); f = lambda Q: Q[((Q > lo - .1) & (Q < hi + .1)).all(1)]; dr = door(DD, f"HT-{r}-01"); s, X = SG[r], DX[r]
    keep = [lambda x, y, z: (abs(z) < .80) & (y > FL - .055), lambda x, y, z: (abs(x - X) < .62) & (z * s > .5) & (y > FL - .055), lambda x, y, z: (np.hypot(x - X + .87, y - FL - 1.15) < .25) & (z * s > 1.54), lambda x, y, z: (z * s < -.6)]
    O = [f(SP), f(TP), f(neck(r)), pts(dr["frame"], .02), pts(dr["leaf"], .025)] + [f(CK.shape(t).surf(.02)) for t in T if t.get("space") == "SP"]; return Grid(lo, hi, c, np.concatenate(O), keep)
GONE = []
ONLY = sys.argv[2:] or ["G1", "G3", "G2", "G4", "C1"]
for r in ONLY:
    s, X = SG[r], DX[r]; print(r, time.strftime("%H:%M:%S")); B = STN[r]; dxB = B - X; side = math.copysign(1, dxB)
    # 1 corridor: from the elbow behind the hand valve to the plate
    dx, h = hole(r, f"WM-{r}-01", (side * 1.14, 1.50), BIG); y = FL + h; a = [B, FL + 1.50, s * Wz(1.50)]; b = [X + dx, y, s * PZ]
    old = [a, [X + math.copysign(1.19, dxB), FL + 1.50, s * (Wz(1.50) + .01)]]; GONE.append([rnd(old), .0127])
    cor = clean([a, [X + dx, FL + 1.50, a[2]], [X + dx, y, a[2]], b]) if abs(h - 1.5) > .004 else clean([a, [X + dx, y, a[2]], b])
    # 2 room: from the plate to the nozzle lines
    st = [X + dx, y, s * (PZ + .20)]
    if r != "C1":
        g = room_grid(r, 5.4, -1.3, 3.35); hd = loc(r, 2.30, 2.830, -6.52); p, gp = way(g, st, hd, BIG / 2)
        if p is None: print("   no way overhead:", gp); continue
        add(f"WM-{r}-01", clean(cor + p), BIG, space=r, room=r, plate=len(cor) - 1, through_plate=True); print("   gap", gp)
        g = room_grid(r, 6.2, -1.3, 3.35); lw = loc(r, .80, -.52, -6.40);   # 3 a smaller pipe leaves it for the two nozzles under the floor
        best, gg = branch(room_grid(r, 6.2, -1.3, 3.35), p, lw, SML / 2)
        if best is None: print("   no way down", gg); continue
        add(f"WM-{r}-02", best, SML, space=r); print("   gap", gg)
    else:
        g = room_grid(r, 9.2, -.60, 4.62); hd = loc(r, -1.66, 4.48, -5.95); p, gp = way(g, st, hd, BIG / 2)
        if p is None: print("   no way overhead:", gp); continue
        add("WM-C1-01", clean(cor + p), BIG, space=r, room=r, plate=len(cor) - 1, through_plate=True); print("   gap", gp); lw = loc(r, 0, -.163, -4.66); best, gg = branch(room_grid(r, 9.2, -.60, 4.62), p, lw, SML / 2)
        if best is None: print("   no way to the cellar", gg); continue
        add("WM-C1-04", best, SML, space=r); print("   gap", gg)
    # 4 the pipe of a set: from its manifold to the corridor
    if r in ("G1", "G4"):
        x1, y1, z1 = (3.60, -.06, .72) if r == "G1" else (22.50, -.11, -.76); dx, h = hole(r, f"WM-{r}-03", (x1 - X, .30), BIG, lambda q, k: q * (x1 - X) > 0 and k > .12); b = [X + dx, FL + h, s * PZ]; g = corridor_grid(r, x1 - 1.0, x1 + 1.0); p, gp = way(g, [X + dx, FL + h, s * (PZ - .12)], [x1, y1, z1], BIG / 2, bend=.12)
        if p is None: print("   no way in the corridor:", gp); continue
        cor = clean([b] + p); g = room_grid(r, 5.4, -1.3, 1.2); mf = loc(r, .30, -.64, -6.62); q, gq = way(g, [X + dx, FL + h, s * (PZ + .20)], mf, BIG / 2)
        if q is None: print("   no way to the set:", gq); continue
        add(f"WM-{r}-03", clean(cor[::-1] + q), BIG, space=r, room=r, plate=len(cor) - 1, through_plate=True); print("   gaps", gp, gq); GONE.append([rnd([[x1, FL - .30, s * (math.sqrt(1.62 ** 2 - 1.38 ** 2) + .01)], [x1, y1, z1]]), .0127])
json.dump(dict(things=T, holes=HO, gone=GONE), open(sys.argv[1], "w"), indent=1); print(len(T), "pipes", [h for h in HO])
