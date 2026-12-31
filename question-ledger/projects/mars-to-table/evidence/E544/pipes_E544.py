# pipes and cables: through the wall beside each door and on to the machine they serve. Run inside layout_E544.py
from scipy.ndimage import distance_transform_edt as edt
from lib544 import vox
import re
DL, DD = "dl0", "doors0"; LOG = {}
def Q(id): return CK.shape({t["id"]: t for t in T}[id]).surf(.02)
TT = lambda: {t["id"]: t for t in T}
def snap(p, a=None, b=None):   # let the first and last leg end exactly on a point; every leg stays straight along an axis
    p = [list(map(float, q)) for q in p]
    if len(p) == 1: p = [p[0], p[0][:]]
    for t, o in ((a, p), (b, p[::-1])):
        if t is None: continue
        k = int(np.argmax(np.abs(np.subtract(o[1], o[0]))))
        for i in range(3):
            if i == k: continue
            old = o[0][i]
            for q in o:
                if abs(q[i] - old) > 1e-9: break
                q[i] = t[i]
    return p
def clean(p):
    o = [p[0]]
    for q in p[1:]:
        if np.linalg.norm(np.subtract(q, o[-1])) > .004: o.append(q)
    i = 1
    while i < len(o) - 1:
        u, v = np.subtract(o[i], o[i - 1]), np.subtract(o[i + 1], o[i])
        if np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v) > .9999: o.pop(i)
        else: i += 1
    return o
SPO = {k: v for k, v in load(DL, "SP").items() if k not in ("A-SP", "WM-SP", "SHL-SP") and not k.startswith("HT")}
SPP = np.concatenate([pts(v, .02) for v in SPO.values()])
def tube_pts():
    a = np.arange(0, 2 * math.pi, .012); x = np.arange(0, 26.1, .02); A, X = np.meshgrid(a, x); P = np.stack([X.ravel(), 1.275 + 1.62 * np.sin(A).ravel(), 1.62 * np.cos(A).ravel()], 1); k = np.ones(len(P), bool)
    for r in DX: k &= ~((np.hypot(P[:, 0] - DX[r], P[:, 1] - 1.275) < 1.27) & (P[:, 2] * SG[r] > .9))
    return P[k]
TP = tube_pts()
def neck_pts(r):
    a = np.arange(0, 2 * math.pi, .015); z = np.arange(1.0, 2.04, .02); A, Z = np.meshgrid(a, z); y = 1.27 * np.sin(A).ravel(); P = np.stack([DX[r] + 1.27 * np.cos(A).ravel(), 1.275 + y, SG[r] * Z.ravel()], 1); return P[abs(P[:, 2]) >= np.sqrt(1.62 ** 2 - y ** 2) - .01]
OD = I["cables"]["OD_mm"][0]; F = I["cables"]["feeders"][0]
def bundle(r, g): a = sum(2 * n * math.pi / 4 * OD[s] ** 2 for i, f, t, n, s, q in F if t == r and q in g); return round(math.sqrt(a / .55 / (math.pi / 4)) / 1000, 3)
kg = I["pipes"]["habitat_water_kg_s_each_half"][0]; SZ = [12.7, 19.05, 25.4, 31.75, 38.1, 50.8, 63.5, 76.2]
def size(m): return next(s for s in SZ if m / 1000 / (math.pi / 4 * ((s - 1.78) / 1000) ** 2) <= 1.5)
FO = {12.7: .010, 19.05: .010, 25.4: .013, 31.75: .013, 38.1: .013, 50.8: .013, 63.5: .013, 76.2: .014}
COIL = I["pipes"]["commons_coil_kW"][0] / 4.19 / 6
def lines(r):   # id, trunk, d, foam, place in the plate, hole radius, end
    if r != "C1":
        m = 2 * kg[r]; d = size(m) / 1000; f = FO[d * 1000]; wide = (LATCHC if SG[r] < 0 else HINGEC); small = (HINGEC if SG[r] < 0 else LATCHC)
        return [dict(id=f"CW-{r}-03", tr="CW-SP-01", d=d, foam=f, kg_s=m, at=(.85, .62), end="HX1"), dict(id=f"CW-{r}-04", tr="CW-SP-02", d=d, foam=f, kg_s=m, at=(-.80, .70), end="HX2"),
                dict(id=f"CW-{r}-13", tr="CW-EM-01", d=.0254, foam=.013, at=(1.02, .66), end="COIL"), dict(id=f"CW-{r}-14", tr="CW-EM-02", d=.0254, foam=.013, at=(1.02, .52), end="COIL"),
                dict(id=f"E-{r}-NA", tr="TR-A", d=bundle(r, "NA"), foam=0, at=wide, end="PNLw", cable=1, group="A"), dict(id=f"E-{r}-B", tr="TR-C" if r == "G4" else "TR-B", d=bundle(r, "B"), foam=0, at=small, end="PNLs", cable=1, group="B"),
                dict(id=f"W-{r}-01", tr="W-SP-01", d=.0127, foam=0, at=(.80, .82), end="NS"), dict(id=f"NS-{r}-06", tr="NS-C1-01", d=.0127, foam=0, at=(.88, .82), end="NS"), dict(id=f"CO2-{r}-01", tr="CO2-SP-01", d=.0127, foam=0, at=(.96, .82), end="AIR", gas=1)]
    d = size(COIL) / 1000; f = FO[d * 1000]
    return [dict(id="CW-C1-03", tr="CW-SP-01", d=d, foam=f, kg_s=COIL, at=(.84, .62), end="FCU-C1"), dict(id="CW-C1-04", tr="CW-SP-02", d=d, foam=f, kg_s=COIL, at=(.84, .47), end="FCU-C1"),
            dict(id="E-C1-NA", tr="TR-A", d=bundle(r, "NA"), foam=0, at=LATCHC, end="PNLw", cable=1, group="A"), dict(id="E-C1-B", tr="TR-B", d=bundle(r, "B"), foam=0, at=(.84, 1.06), end="PNLs", cable=1, group="B"),
            dict(id="WW-C1-01", tr="WW-SP-01", d=.0254, foam=0, at=(.98, .60), end="TK-WW-C1"), dict(id="W-C1-01", tr="W-SP-01", d=.0127, foam=0, at=(.80, .76), end="SAN-C1"), dict(id="NS-C1-02", tr="NS-C1-01", d=.0127, foam=0, at=(.88, .76), end="NIT-C1"), dict(id="CO2-C1-01", tr="CO2-SP-01", d=.0127, foam=0, at=(.96, .76), end="BR-C1", gas=1)]
HINGEC, LATCHC = (.92, 1.08), (-.93, .42)
OLD = {}
def oldpts(r):
    D = load(DL, r); o = {}
    for k, t in D.items():
        if k.endswith("*") or k.startswith(("HT", "?", "MPEV", "PDT", "SBA")): continue
        o[k] = vox(t)
    return o
def go(r):
    X, s = DX[r], SG[r]; L = lines(r); R = {}; rank = lambda l: (0 if '-13' in l['id'] or '-14' in l['id'] else 1 if l.get('cable') else 2 if l['id'].startswith('CW') else 3); L.sort(key=rank)
    # corridor side
    xa, xb = (X - 3.7, X + 3.2) if 12 < X < 14 else (X - 1.6, X + 1.65); lo = [xa, FL - .56, -1.95]; hi = [xb, FL + 1.45, 1.95]; box_ = lambda P: P[((P > np.array(lo) - .1) & (P < np.array(hi) + .1)).all(1)]
    dr = door(DD, f"HT-{r}-01"); other = {"C1": "G1", "G1": "C1", "G2": "G3", "G3": "G2"}.get(r); D = [box_(SPP), box_(TP), neck_pts(r), pts(dr["frame"], .02), pts(dr["leaf"], .02)] + ([pts(door(DD, f"HT-{other}-01")["leaf"], .03)] if other else [])
    for t in T:
        if t.get("space", "SP") == "SP" or r in t.get("near", ""): D.append(box_(Q(t["id"])))
    keep = [lambda x, y, z: (abs(z) < .80) & (y > FL - .055), lambda x, y, z: (abs(x - X) < .62) & (z * s > .5) & (y > FL - .055), lambda x, y, z: (np.hypot(x - X + .87, y - FL - 1.15) < .25) & (z * s > 1.54), lambda x, y, z: (z * s < -.75) & (y > FL - .055)]
    g = Grid(lo, hi, .025, np.concatenate(D), keep)
    occ0 = g.occ.copy()
    for turn in range(1 if "dbg" in sys.argv else 14):
      g.occ = occ0.copy(); g.e = None; fail = []; [l.pop('cor', None) for l in L]
      for l in L:
        l["R"] = l["d"] / 2 + l["foam"]; tr = TT()[l["tr"]]; dx, h = l["at"]; goal = [(X + dx, FL + h, s * (PZ - .10))]
        if tr["shape"] == "round": Rt = tr["d"] / 2 + tr["foam"]; y0, z0 = tr["pts"][0][1:]; xs = [x for x in np.arange(xa + .15, xb - .15, .025) if tr["pts"][0][0] - .01 < x < tr["pts"][1][0] + .01]
        else: Rt = tr["s"][1] / 2; y0, z0 = tr["c"][1:]; z0 += 0; xs = [x for x in np.arange(xa + .15, xb - .15, .025) if tr["c"][0] - tr["s"][0] / 2 < x < tr["c"][0] + tr["s"][0] / 2]
        src = []; 
        for x in xs:
            for sg in ((-1,) if tr["shape"] == "round" and tr["d"] < .02 else (1, -1)): src.append((x, y0 + sg * (Rt + l["R"] + .036), z0))
            if tr["shape"] == "round" and tr["d"] < .02: continue   # the thin lines lie side by side: leave them downward
            if tr["shape"] != "round": 
                for q in (-1, 1): src.append((x, y0, z0 + q * (tr["s"][2] / 2 + l["R"] + .036)))
            else:
                for q in (-1, 1): src.append((x, y0, z0 + q * (Rt + l["R"] + .036)))
        if 'dbg' in sys.argv: dbg(g, src, goal, l)
        for gp in ((.030, .024, .017) if turn < 3 else (.024, .017) if turn < 7 else (.017,)):
            p, m = g.route(src, goal, l["R"], gap=gp, bend=.12)
            if p is not None: break; LOG[l["id"] + " corridor"] = m
        if p is None: fail.append(l); continue
        a = [p[0][0], y0, z0]
        if tr["shape"] != "round": a = [p[0][0], y0 if abs(p[0][1] - y0) < .03 else y0 + math.copysign(Rt - .005, p[0][1] - y0), z0 if abs(p[0][1] - y0) > .03 else z0 + math.copysign(tr["s"][2] / 2 - .005, p[0][2] - z0)]
        q = snap(p, None, (X + dx, FL + h, s * (PZ - .10))); first = [a, q[0]]; q[0][0] = q[0][0]; l["cor"] = clean([a] + ([[q[0][0], q[0][1], z0]] if abs(q[0][2] - z0) > .001 and abs(q[0][1] - y0) > .03 else []) + q + [[X + dx, FL + h, s * PZ]]); g.add(CK.Round(l["cor"], l["R"]).surf(.02))
      if not fail: break
      L = fail + [l for l in L if l not in fail]
    if fail: print(r, 'corridor, still stuck:', [l['id'] for l in fail])
    # room side
    zoom = {"C1": 13.2}.get(r, 18.45); ytop = {"C1": 4.4}.get(r, 2.45); c = .04; za, zb = sorted((s * 1.96, s * zoom)); lo = [X - 3.5, -2.45, za]; hi = [X + 3.5, ytop, zb]; o = oldpts(r); W0, Z0 = VES[r]; lc = lambda P: (s * (P[:, 0] - W0), P[:, 1], s * (P[:, 2] - Z0)); D = []
    if r != "C1":
        J = json.load(open(f"{DL}/{r}.json"))["lines"]; ho = [np.array(l["pts"]) for l in J if l["part"] == "HX-CW-Gn" and l["pipe"] and np.array(l["pts"])[:, 2].min() < -7]; ho.sort(key=lambda p: p[0][1]); hw = [np.array([loc(r, *q) for q in p]) for p in ho]
        for p in hw: GONE.append((rnd(p), .031))
    for k, P in o.items():
        x, y, z = lc(P)
        if k.startswith(("SHL", "FLR")):   # the floor may be cut beside the door and beside the coil
            strip = (abs(y) < .07) & ((z < -7.93) & (abs(x) > .72) & (abs(x) < 1.30) | (r != "C1") & (z > 6.85) & (z < 7.75) & (abs(x) > 1.22) & (abs(x) < 1.9) | (r == "C1") & ((abs(x - .66) < .30) & (abs(z - .1) < .45) | (abs(x + 1.2) < .33) & (abs(z - .98) < .36) | (abs(x + 1.8) < .9) & (z > .55) & (z < 2.2))); P = P[~strip]
        if r != "C1" and k == "HX-CW-Gn":
            for p in hw: P = P[CK.Round(p, .031).d(P) > .006]
        D.append(P)
    for t in T:
        if t.get("space") == r: D.append(Q(t["id"]))
    D += [pts(dr["frame"], .025), neck_pts(r)]; half = 6.8335 if r != "C1" else 6.335
    def shell(x, y, z): zl = s * (z - Z0); rr = np.where(abs(zl) < half, 3.62, 3.66 * np.sqrt(np.maximum(0, 1 - ((abs(zl) - half) / 1.825) ** 2)) - .03); return np.hypot(x - W0, y - 1.275) > rr
    def people(x, y, z):
        w = s * z; zl = s * (z - Z0); k = (abs(x - X) < .62) & (y > -.06) & (w < 4.4) | (np.hypot(x - X + .87, y - FL - 1.15) < .25) & (w < 2.47)
        if r != "C1": return k | (y > -.09) & (w > 3.3) & (zl < 6.86) | (y > -.09) & (zl >= 6.86) & (abs(x - W0) < 1.21) & (y < 0)
        xl = s * (x - W0); return k | (y > -.09) & (y < 2.35) & (w > 3.3) & ~((abs(xl - .66) < .33) & (abs(zl - .1) < .5) & (y < .7)) & ~((xl < -.55) & (xl > -2.7) & (zl > .5) & (zl < 2.25)) & ~((xl > 1.9) & (zl > -1.6) & (zl < -.4)) | (abs(xl) < .52) & (y < -.33) & (abs(zl) < 6.2)
    g = Grid(lo, hi, c, np.concatenate(D), [shell, people]); g.slow = 3. * (abs(g.X[1]) < .125)   # through the floor straight, never along in it
    if r == "C1":   # two lines that stay in the commons: the exhaust from the thermal step, and what drips from the fan coil
        L.append(dict(id="A-C1-01", R=.05, d=.10, foam=0, room_only=1, start=W("C1", HX_, HH_, 2.26), end="STACK", m3_h=70)); f0 = loc("C1", .60, 3.37, -3.25); L.append(dict(id="CD-C1-01", R=.0127, d=.0254, foam=0, room_only=1, start=(f0[0], f0[1] - .06, f0[2]), touch=f0, end="TK-WW-C1"))
    occ0 = g.occ.copy(); L.sort(key=lambda l: -l['R'])
    for turn in range(4):
      g.occ = occ0.copy(); g.e = None; fail = []; [l.pop('roo', None) for l in L]
      for l in L:
        if "cor" not in l and not l.get("room_only"): continue
        wall_ = g.wall; g.wall = wall_ | (g.X[1] < -.02) if r == 'C1' and l.get('gas') else wall_   # D-513: no gas line in the cellar
        keep_ = g.occ.copy(); [g.add(CK.Round([(X + m_["at"][0], FL + m_["at"][1], s * (PZ + .02)), (X + m_["at"][0], FL + m_["at"][1], s * (PZ + (.09 if m_.get("cable") else .20)))], m_["R"]).surf(.02)) for m_ in L if m_ is not l and "cor" in m_]
        a = l["start"] if l.get("room_only") else (X + l["at"][0], FL + l["at"][1], s * (PZ + (.09 if l.get("cable") else .20))); e = l["end"]; xl = lambda P: s * (P[:, 0] - W0); zl = lambda P: s * (P[:, 2] - Z0)
        if e in ("HX1", "HX2"): B = hw[int(e[2]) - 1][:1]; tgt = B; mode = "point"
        else:
            if e == "COIL": P = o["HX-Gn"]; B = P[(P[:, 1] < 1.2) & (P[:, 1] > .1)]
            elif e == "NS": P = o["TK-NS-Gn"]; B = P[(P[:, 1] > np.percentile(P[:, 1], 60))]; mx = np.median(xl(B)); B = B[(xl(B) > mx + .12) if l['id'].startswith('NS') else (xl(B) < mx - .12)]
            elif e == "AIR": P = o["A-Gn"]; B = P[(zl(P) > 6.9) & (P[:, 1] < 2.5)]; hx = __import__('scipy.spatial', fromlist=['cKDTree']).cKDTree(o['HX-Gn'][::7]); B = B[hx.query(B)[0] > .10]
            elif e == "PNLw": P = o["PNL-C1" if r == "C1" else "PNL-Gn"]; B = P[xl(P) > .55]
            elif e == "PNLs": P = o["PNL-C1" if r == "C1" else "PNL-Gn"]; B = P[xl(P) < -.55]
            elif e == "STACK": P = o["TOX-C1"]; B = P[(P[:, 1] > 2.75) & (P[:, 1] < 3.05)]
            elif e in o: B = o[e]
            else: B = Q(e)
            mode = "near"
        if mode == "near":
            M = np.zeros(g.n, bool); i = np.rint((B - g.lo) / c).astype(int); k = ((i >= 0) & (i < g.n)).all(1); M[tuple(i[k].T)] = True
            if not M.any(): print(r, l["id"], "no end in the grid"); continue
            eB = edt(~M) * c; p = None
            for gp in (.034, .026, .018):
                need_ = l["R"] + gp + .3 * c; go_ = np.argwhere((eB >= need_) & (eB < need_ + 1.3 * c)); goal = g.lo + go_ * c; p, m = g.route([a], goal, l["R"], gap=gp, bend=.30, clear=[(a, .05)])
                if p is not None: break
            if p is not None: b = B[np.linalg.norm(B - p[-1], axis=1).argmin()]
        else:
            b = B[0]
            for gp in (.034, .026, .018):
                p, m = g.route([a], [b], l["R"], gap=gp, bend=.30, clear=[(a, .05), (b, l["R"] + .10)])
                if p is not None: break
        g.occ = keep_; g.e = None
        g.wall = wall_
        LOG[l["id"] + " room"] = m
        if p is None: fail.append(l); continue
        q = snap(p, a, None); q = clean(q + [[float(v) for v in b]]); l["roo"] = q; g.add(CK.Round(q, l["R"]).surf(.02)); l["B"] = e
      if not fail: break
      L = fail + [l for l in L if l not in fail]
    if fail: print(r, 'room, still stuck:', [l['id'] for l in fail])
    for l in L:
        if "roo" not in l: continue
        if l.get("room_only"):
            e = l["B"]; p = clean(([list(l["touch"])] if "touch" in l else []) + l["roo"]); ex = l["id"] == "A-C1-01"
            round_(l["id"], p, l["d"], kind="duct" if ex else "pipe", liquid=not ex, room=r, plate=-1, space="C1", joins=["DMP-C1-01", "XV-C1-33d"] if ex else ["FCU-C1", "TK-WW-C1"], joins_old=["TOX-C1"] if ex else [], **({"m3_h": 70} if ex else {}), **{"from": {"thing": "DMP-C1-01" if ex else "FCU-C1"}, "to": {"part": "C1:TOX-C1"} if ex else {"thing": "TK-WW-C1"}})
            for u, v in zip(p, p[1:]):
                if abs(v[1] - u[1]) > .02 and min(u[1], v[1]) < .0 < max(u[1], v[1]) + .02: GONE.append((rnd([(u[0], -.10, u[2]), (u[0], .045, u[2])]), l["R"] + .014))
            if ex: NEED.append("commons exhaust"); CH.append(dict(need="commons exhaust", way=["A-C1-01", "DMP-C1-01", "XV-C1-33", "A-SP-03", "DMP-SP-07", "XV-SP-17"]))
            else: NEED.append("CD-C1-01"); CH.append(dict(need="CD-C1-01", way=["FCU-C1", "CD-C1-01", "TK-WW-C1"]))
            continue
        dx, h = l["at"]; p = clean(l["cor"] + l["roo"]); cab = l.get("cable"); e = l["B"]; ref = {"HX1": "HX-CW-Gn", "HX2": "HX-CW-Gn", "COIL": "HX-Gn", "NS": "TK-NS-Gn", "AIR": "A-Gn", "PNLw": "PNL-C1" if r == "C1" else "PNL-Gn", "PNLs": "PNL-C1" if r == "C1" else "PNL-Gn"}.get(e, e); thing = e in TT()
        k = dict(kind="cable" if cab else "pipe", joins=[l["tr"]] + ([e] if thing else []), joins_old=[] if thing else [ref], through_plate=True, **{"from": {"thing": l["tr"]}, "to": {"thing": e} if thing else {"part": f"{r}:{ref}"}})
        if "kg_s" in l: k["kg_s"] = l["kg_s"]
        round_(l["id"], p, l["d"], foam=l["foam"], liquid=not cab and not l.get("gas"), room=r, plate=len(l["cor"]) - 1, **k)
        HO.append(dict(door=r, id=l["id"], dx=dx, h=h, r=round(l["R"] + .008, 4), **({"group": l["group"]} if cab else {})))
        if not cab: NEED.append(l["id"]); CH.append(dict(need=l["id"], way=[l["tr"], l["id"]]))
        for u, v in zip(p, p[1:]):   # a sleeve where it goes through the floor
            if abs(v[1] - u[1]) > .02 and min(u[1], v[1]) < .0 < max(u[1], v[1]) + .02: GONE.append((rnd([(u[0], -.10, u[2]), (u[0], .045, u[2])]), l["R"] + .014))
    print(r, "done", {k: v for k, v in LOG.items() if v != "ok" and f"{r}" in k}, time.strftime("%H:%M:%S"))
def dbg(g, src, goal, l):
    from scipy.ndimage import label
    e = edt(~g.occ) * g.c; ok = (e >= l["R"] + .012 + .3 * g.c) & ~g.wall; B, n = label(ok); f = lambda p: B[tuple(g.cell(p))] if ((g.cell(p) >= 0) & (g.cell(p) < g.n)).all() else -9
    if l['id'].endswith('NA'):
        for h, z in ((.10, .97), (0, .98), (-.05, .98), (-.09, .975), (-.1225, .97), (-.15, .93), (-.17, .88), (-.2, .83), (-.2175, .79), (-.24, .72), (-.24, .6), (-.24, .45)):
            q = g.cell((20.8, FL + h, -z)); print('   e at', h, z, round(float(e[tuple(q)]), 3), 'wall', bool(g.wall[tuple(q)]))
    print(l["id"], "R", round(l["R"], 3), "start parts", sorted({int(f(p)) for p in src}), "end part", [int(f(p)) for p in goal]); q = g.cell(goal[0]); k = B[q[0]]   # slice across the corridor at the hole
    f2 = lambda p: B[tuple(g.cell(p))]; big = [int(v) for v in np.argsort(-np.bincount(B[B > 0]))[:4]] if n else []; bs = np.bincount(B[B > 0]) if n else []
    print("   regions", [(v, int(bs[v]), [(round(float(g.X[a][B == v].min()), 2), round(float(g.X[a][B == v].max()), 2)) for a in range(3)]) for v in big])
RM = [a[6:] for a in sys.argv if a.startswith("rooms=")]; ST = sys.argv[1] + ".state"
done = []; GT = []
RD = [a[5:].split(",") for a in sys.argv if a.startswith("redo=")]
if "more" in sys.argv or RD: done, T[:], HO[:], NEED[:], CH[:], GONE[:], GT[:] = pickle.load(open(ST, "rb"))
for r in (RD[0] if RD else []):
    ids = {t["id"] for t in T if t.get("room") == r}; more_ = {c["need"] for c in CH if any(w in ids for w in c["way"])}; T[:] = [t for t in T if t["id"] not in ids]; HO[:] = [h for h in HO if h["id"] not in ids]; NEED[:] = [n for n in NEED if n not in more_]; CH[:] = [c for c in CH if c["need"] not in more_]; k = [i for i, g in enumerate(GT) if g != r]; GONE[:] = [GONE[i] for i in k]; GT[:] = [GT[i] for i in k]; done = [d for d in done if d != r]
for r in (RD[0] if RD else RM[0].split(",") if RM else ("C1", "G1", "G3", "G2", "G4")):
    if r in done: continue
    go(r); done.append(r); GT += [r] * (len(GONE) - len(GT)); pickle.dump((done, T, HO, NEED, CH, GONE, GT), open(ST, "wb"))
