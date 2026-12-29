"""E-503: floors, racks, door frames, necks, joints and tunnels. Usage: python3 run_E503.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, itertools, numpy as np
R, RC, A0 = 3.85, 3.70, 1.275; L0 = 13.667; EA, FY, F95, RHO = 68.9e9, 241e6, 538e6, 2700.; ESH, RSH = 76e9, 2700.; G0 = 9.81; G = dict(Mars=3.71, Moon=1.62, Earth=9.81); SF = 2.; PR = 73e3; WELD = .6 * 538e6
DRY, TRAY_W, TRAY_D, NTR, WAT = 10000., 20., 3., 260, 3970.; HC = math.sqrt(RC ** 2 - A0 ** 2)     # half the floor chord
ROWS = [-2.9375, -1.3625, -.7875, .7875, 1.3625, 2.9375]; W2 = .2875
def ring_sec(t, depth=.10, tw=.008, bf=.06, tf=.016):
    b = min(1., 1.56 * math.sqrt(R * t)); P = [(b * t, t / 2, b * t ** 3 / 12), (tw * (depth - tf), t + (depth - tf) / 2, tw * (depth - tf) ** 3 / 12), (bf * tf, t + depth - tf / 2, bf * tf ** 3 / 12)]; A = sum(p[0] for p in P); y = sum(p[0] * p[1] for p in P) / A
    return dict(E=ESH, A=A, I=sum(p[2] + p[0] * (p[1] - y) ** 2 for p in P), c=max(y, t + depth - y))
def ibeam(h, b, tf, tw): return dict(E=EA, A=2 * b * tf + (h - 2 * tf) * tw, I=(b * h ** 3 - (b - tw) * (h - 2 * tf) ** 3) / 12, c=h / 2, h=h, b=b, tf=tf, tw=tw)
def tube(a, t): return dict(E=EA, A=a * a - (a - 2 * t) ** 2, I=(a ** 4 - (a - 2 * t) ** 4) / 12, c=a / 2, a=a, t=t)
def frame(N, EL, F, fix):
    """plane frame. N nodes (x,y), EL (i,j,section,(wx,wy) load per m in global axes), F nodal loads"""
    n = 3 * len(N); K = np.zeros((n, n)); f = np.zeros(n); mem = []
    for nd, v in F.items(): f[3 * nd:3 * nd + 3] += v
    for i, j, S, w in EL:
        d = N[j] - N[i]; l = math.hypot(*d); c, s = d / l; e, a, I = S["E"], S["A"], S["I"]; k = np.zeros((6, 6)); k[0, 0] = k[3, 3] = e * a / l; k[0, 3] = k[3, 0] = -e * a / l; b = e * I / l ** 3
        for (p, q), v in {(1, 1): 12, (1, 2): 6 * l, (1, 4): -12, (1, 5): 6 * l, (2, 2): 4 * l * l, (2, 4): -6 * l, (2, 5): 2 * l * l, (4, 4): 12, (4, 5): -6 * l, (5, 5): 4 * l * l}.items(): k[p, q] = k[q, p] = v * b
        T = np.zeros((6, 6)); r = np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]]); T[:3, :3] = T[3:, 3:] = r; wl = r[:2, :2] @ np.array(w); fe = np.array([wl[0] * l / 2, wl[1] * l / 2, wl[1] * l * l / 12, wl[0] * l / 2, wl[1] * l / 2, -wl[1] * l * l / 12])
        ix = [3 * i, 3 * i + 1, 3 * i + 2, 3 * j, 3 * j + 1, 3 * j + 2]; K[np.ix_(ix, ix)] += T.T @ k @ T; f[ix] += T.T @ fe; mem.append((ix, k, T, fe, S))
    fr = [q for q in range(n) if q not in fix]; u = np.zeros(n); u[fr] = np.linalg.solve(K[np.ix_(fr, fr)], f[fr]); res = K @ u - f; out = []
    for ix, k, T, fe, S in mem: q = k @ (T @ u[ix]) - fe; out.append((max(abs(q[0]), abs(q[3])), max(abs(q[2]), abs(q[5])), q))
    return u, out, res[list(fix)]
def slice_model(ring, beam, post, xp, case, dist, NR=240):
    """1.0 m of room; load per m of room along its length"""
    g = {"arrive": 4 * G0, "up2g": -2 * G0, "down2g": 2 * G0}.get(case) or G[case]; fly = case in ("arrive", "up2g", "down2g"); a = math.asin(-A0 / RC); fl = math.degrees(math.acos(-A0 / RC))
    ang = set(np.round(np.arange(0, 360, 360 / NR), 6)) | {round(fl, 6), round(360 - fl, 6)}
    for x in xp: ang |= {round(180 - math.degrees(math.asin(x / RC)), 6) % 360}
    ang = sorted(ang); N = [np.array([RC * math.sin(math.radians(t)), RC * math.cos(math.radians(t))]) for t in ang]; at = {t: i for i, t in enumerate(ang)}; el = []; F = {}
    dry = DRY / L0; share = dict(mixed=(.6, .4, ROWS), spread=(0, 1., ROWS), middle=(1., 0, ROWS[1:5]))[dist]; tr = 0 if fly else NTR * (TRAY_W - TRAY_D) / L0; live = 0 if fly else 560 / 1.; wat = 0 if fly else WAT / L0
    xs = sorted(set([-HC, HC] + [round(v, 4) for r in ROWS for v in (r - W2, r + W2)] + [round(x, 4) for x in xp] + list(np.round(np.linspace(-3.4, 3.4, max(18, NR // 8) | 1), 4)))); xs = [x for x in xs if -HC <= x <= HC]
    ids = []
    for x in xs:
        if x in (-HC, HC): ids.append(at[round(fl, 6)] if x > 0 else at[round(360 - fl, 6)])
        else: ids.append(len(N)); N.append(np.array([x, -A0]))
    def near(x): return ids[int(np.argmin([abs(q - x) for q in xs]))]
    tot = 0.
    for r in share[2]:
        for v in (r - W2, r + W2): p = g * share[0] * dry / (2 * len(share[2])); F[near(v)] = F.get(near(v), np.zeros(3)) + [0, -p, 0]; tot += p
    for r in ROWS:
        for v in (r - W2, r + W2): p = g * tr / 12; F[near(v)] = F.get(near(v), np.zeros(3)) + [0, -p, 0]; tot += p
    if live: p = g * live; F[near(0.)] = F.get(near(0.), np.zeros(3)) + [0, -p, 0]; tot += p
    wu = g * (share[1] * dry + wat) / (2 * HC); tot += wu * 2 * HC
    for i, j in zip(ids, ids[1:]): el.append((i, j, beam, (0, -wu)))
    nb = len(el); V = tot; n = len(ang); bed = 3.0
    for i in range(n):
        j = (i + 1) % n; m = (N[i] + N[j]) / 2; d = N[j] - N[i]; l = math.hypot(*d); th = math.atan2(m[0], m[1])
        if fly: q = V * math.sin(th) / (math.pi * RC); tg = d / l; w = -q * tg          # shell shear, clockwise from the crown runs down the right side: push it up
        else: w = np.array([0, V / (2 * bed) * abs(d[0]) / l]) if m[1] < 0 and abs(m[0]) <= bed else np.zeros(2)
        el.append((i, j, ring, tuple(w)))
    if not fly:                                                       # exact balance over the discretised bed
        s = sum(e[3][1] * math.hypot(*(N[e[1]] - N[e[0]])) for e in el[nb:]); el = el[:nb] + [(i, j, S, (w[0] * V / s, w[1] * V / s)) for i, j, S, w in el[nb:]]
    npst = len(el)
    for x in xp: el.append((near(x), at[round(180 - math.degrees(math.asin(x / RC)), 6) % 360], post, (0, 0)))
    crown, base = at[0.0], min(range(n), key=lambda i: N[i][1]); u, q, res = frame([v.astype(float) for v in N], el, F, [3 * crown, 3 * base, 3 * base + 1])
    sg = lambda o, S: SF * (o[0] / S["A"] + o[1] * S["c"] / S["I"]); fb = u[[3 * i + 1 for i in ids]]; ends = [fb[0], fb[-1]] + [u[3 * near(x) + 1] for x in xp]
    pts = sorted([(-HC, fb[0]), (HC, fb[-1])] + [(x, u[3 * near(x) + 1]) for x in xp]); base_line = np.interp(xs, [p[0] for p in pts], [p[1] for p in pts]); sag = float(np.max(np.abs(fb - base_line))); span = max(b[0] - a[0] for a, b in zip(pts, pts[1:]))
    hoop = 0 if fly else PR * R / .0045; P = max([o[0] for o in q[npst:]], default=0.); LP = max([RC, *[math.sqrt(RC ** 2 - x * x) - A0 for x in xp]][1:], default=0.)
    return dict(beam_MPa=max(sg(o, beam) for o in q[:nb]) / 1e6, ring_MPa=(max(sg(o, ring) for o in q[nb:npst]) + hoop) / 1e6, post_N=P, post_L=LP, sag_mm=1000 * sag, span=span, load_kN=tot / 1000, off=float(np.max(np.abs(res))) / abs(tot), hz=round(.5 / math.pi * math.sqrt(abs(g) / max(sag, 1e-6)) * 1.13, 1))
def ok_beam(b): return b["b"] / 2 / b["tf"] <= 10.5 and (b["h"] - 2 * b["tf"]) / b["tw"] <= 78
def post_ok(S, P, L): return SF * P <= math.pi ** 2 * S["E"] * S["I"] / L ** 2 and SF * P / S["A"] <= FY
BEAMS = sorted([b for h in (.08, .1, .12, .15, .18, .2, .25, .3) for w in (.04, .05, .06, .08, .1, .12) for tf in (.003, .004, .005, .006, .008, .01, .012) for tw in (.0015, .002, .0025, .003, .004) for b in [ibeam(h, w, tf, tw)] if ok_beam(b)], key=lambda b: b["A"])
POSTS = sorted([tube(a, t) for a in (.03, .04, .05, .06, .08, .1) for t in (.0015, .002, .003, .004)], key=lambda s: s["A"])
FLY, USE = ("arrive", "up2g", "down2g"), ("Mars", "Moon", "Earth")
def judge(ring, b, p, xp, cases=FLY + USE, full=False):
    out = {}; good = True
    for c in cases:
        for d in ("mixed", "spread", "middle"):
            r = slice_model(ring, b, p, xp, c, d); f = []
            if r["beam_MPa"] > FY / 1e6: f.append("beam")
            if r["ring_MPa"] > WELD / 1e6: f.append("ring")
            if xp and not post_ok(p, r["post_N"], r["post_L"]): f.append("post")
            if c == "Mars" and r["sag_mm"] > 1000 * r["span"] / 360: f.append("sag")
            r["fails"] = f; out[c + " " + d] = r
            if f:
                good = False
                if not full: return False, out
    return good, out
def size_floor(ring, xp, cases=FLY + USE):
    p = POSTS[8]; lo, hi = 0, len(BEAMS) - 1; best = None
    for b in BEAMS:                                                     # quick look: arrival and Mars on the mixed load, then all
        if 2 * HC / (len(xp) + 1) / b["h"] > 45: continue
        q = [slice_model(ring, b, p, xp, c, d, 120) for c, d in (((cases[0], "middle"), (cases[0], "mixed")) if cases[0] in FLY else (("Earth" if "Earth" in cases else "Mars", "middle"), ("Mars", "mixed")))]
        if max(r["beam_MPa"] for r in q) > FY / 1e6: continue
        P = max(r["post_N"] for r in q); pp = next((s for s in POSTS if not xp or post_ok(s, 1.02 * P, q[0]["post_L"])), None)
        if pp is None: continue
        g, o = judge(ring, b, pp, xp, cases)
        if g: best = (b, pp, o); break
    return best
def lightest(M, L, fy, hmax=.2, wsh=0.):
    """lightest I beam with bending M (already factored)"""
    c = [b for b in (ibeam(h, w, tf, tw) for h in np.arange(.04, hmax + 1e-9, .01) for w in np.arange(.03, .161, .01) for tf in (.002, .003, .004, .006, .008, .01, .012, .015, .02) for tw in (.002, .003, .004, .006, .008)) if ok_beam(b) and M * b["c"] / b["I"] <= fy]; return min(c, key=lambda b: b["A"])
if __name__ == "__main__":
    out = {}; S45, S6 = ring_sec(.0045), ring_sec(.006); n = 240; t = [2 * math.pi * i / n for i in range(n)]; N = [np.array([RC * math.sin(a), RC * math.cos(a)]) for a in t]; P = 1000.
    u, _, r = frame(N, [(i, (i + 1) % n, dict(S45, A=1.), (0, 0)) for i in range(n)], {0: np.array([0, -P, 0]), n // 2: np.array([0, P, 0])}, [0, 3 * (n // 2), 3 * (n // 2) + 1]); C1 = abs(u[1] - u[3 * (n // 2) + 1]) / (.1488 * P * RC ** 3 / (S45["E"] * S45["I"]))
    b0 = ibeam(.12, .06, .006, .003); NB = [np.array([x, 0.]) for x in np.linspace(0, 4, 21)]; u, _, _ = frame(NB, [(i, i + 1, b0, (0, 0)) for i in range(20)], {10: np.array([0, -P, 0])}, [0, 1, 61]); C2 = -u[31] / (P * 64 / 48 / b0["E"] / b0["I"])
    LAY = {"no posts": [], "two posts": [-1.075, 1.075], "four posts": [-2.35, -1.075, 1.075, 2.35]}; fl = {}; keep = {}
    for nm, xp in LAY.items():
        s = size_floor(S45, xp)
        if not s: fl[nm] = None; continue
        b, p, o = s; mb = b["A"] * RHO * 2 * HC; mp = sum(p["A"] * RHO * (math.sqrt(RC ** 2 - x * x) - A0) for x in xp); keep[nm] = (b, p, xp)
        fl[nm] = dict(beam_mm=[round(1000 * b[k], 1) for k in ("h", "b", "tf", "tw")], post_mm=[1000 * p["a"], 1000 * p["t"]] if xp else None, kg_per_slice=round(1.15 * (mb + mp), 2), worst={k: max(o, key=lambda c: o[c][k]) for k in ("beam_MPa", "ring_MPa", "sag_mm")}, beam_MPa=round(max(r["beam_MPa"] for r in o.values()), 1), ring_MPa=round(max(r["ring_MPa"] for r in o.values()), 1), sag_Mars_mm=round(max(r["sag_mm"] for k, r in o.items() if k.startswith("Mars")), 2), hz_Mars=min(r["hz"] for k, r in o.items() if k.startswith("Mars")), post_kN=round(max(r["post_N"] for r in o.values()) / 1000, 2), balance=max(r["off"] for r in o.values()), loads_kN={k: round(r["load_kN"], 2) for k, r in o.items() if "mixed" in k})
    ok = {k: v["kg_per_slice"] for k, v in fl.items() if v}; m0 = min(ok.values()); pick = next(k for k in LAY if k in ok and ok[k] <= 1.1 * m0); b, p, xp = keep[pick]; out["floor_layouts"] = fl; out["pick"] = pick
    a, c = slice_model(S45, b, p, xp, "arrive", "middle", 240), slice_model(S45, b, p, xp, "arrive", "middle", 480); C4 = max(abs(c[k] / a[k] - 1) for k in ("beam_MPa", "ring_MPa")); C3 = max(v["balance"] for v in fl.values() if v)
    thin = ibeam(b["h"], b["b"], b["tf"] / 2, b["tw"]); d1 = not judge(S45, thin, p, xp)[0]; use = size_floor(S45, xp, USE); d2 = use and use[0]["A"] < b["A"]; ub = use[0] if use else None
    out["controls"] = dict(C1=round(C1, 4), C2=round(float(C2), 4), C3=C3, C4=round(C4, 4), decoy_half_flanges_fails=d1, decoy_no_flight_lighter=bool(d2), beam_if_never_flown_nor_on_Earth_mm=(lambda z: [round(1000 * z[0][k], 1) for k in ('h', 'b', 'tf', 'tw')] if z else None)(size_floor(S45, xp, ('Mars', 'Moon'))), beam_if_flown_but_not_on_Earth_mm=(lambda z: [round(1000 * z[0][k], 1) for k in ('h', 'b', 'tf', 'tw')] if z else None)(size_floor(S45, xp, FLY + ('Mars', 'Moon'))), beam_if_never_flown_mm=[round(1000 * ub[k], 1) for k in ("h", "b", "tf", "tw")] if ub else None); out["controls"]["all_pass"] = bool(abs(C1 - 1) <= .02 and abs(C2 - 1) <= .01 and C3 < 1e-3 and C4 <= .03 and d1)
    # panels, tracks
    foot = .6 * DRY * 4 * G0 / 120; Mt = SF * foot * 1. / 4; tk = lightest(Mt, 1., FY, .06); track = tk["A"] * RHO
    heel = 1.5 * 130 * G0; Mh = SF * heel * 1. / 4 / .5; face = Mh / .0257 / FY * 1000; q = SF * .4 * DRY * 4 * G0 / (2 * HC * L0); faceq = q / 8 / .0257 / FY * 1000; tf = max(.5, face, faceq)
    pan = [1.15 * ((.5 + max(.5, tf)) * 2.7 + 1.8 + .6), 11.8]; crush = SF * heel / .05 ** 2 / 1e6; out["panel"] = dict(face_needed_mm=round(max(face, faceq), 2), core_crush_MPa=round(crush, 2), kg_m2=[round(x, 2) for x in pan]); out["track"] = dict(foot_kN=round(foot / 1000, 2), kg_m=round(track, 2))
    head = math.pi * HC * 1.925 * math.sqrt(1 - (A0 / R) ** 2); area = dict(growth=2 * HC * L0 + head, commons=2 * HC * 12.67 + head, spine=2.4 * 26.1); beam_m2 = fl[pick]["kg_per_slice"] / (2 * HC)
    sp = SF * DRY / (2 * HC * L0) * 4 * G0 * 2.4 ** 2 / 8; sb = lightest(sp, 2.4, FY, .12); floor = {}
    for k, ar in area.items():
        bm = beam_m2 if k != "spine" else 1.15 * sb["A"] * RHO; tr = 1.15 * 12 * track * (L0 if k == "growth" else 12.67) / ar if k != "spine" else 0; floor[k] = [round(ar * (bm + tr + x) / 1000, 3) for x in pan]
    out["floor_kg_m2"] = [round(1000 * floor["growth"][i] / area["growth"], 2) for i in (0, 1)]; out["floor_t"] = floor; out["area_m2"] = {k: round(v, 1) for k, v in area.items()}
    # rack frames, one run of 4.867 m, 5 pairs of posts, two shelves and a lamp shelf
    runs = 12 + (4 + 64) / 16; dry = .6 * DRY / runs; wet = dry + 16 * (TRAY_W - TRAY_D); need = {}
    need["post, 2 g across"] = SF * dry * 2 * G0 / 10 * 2.25 / 8; ax = max(SF * dry * 4 * G0, SF * wet * G0) / 10 + SF * dry * 6 * G0 * 1.2 / 4.867 / 2
    ps = next(s for s in POSTS if need["post, 2 g across"] * s["c"] / s["I"] + ax / s["A"] <= FY and ax <= math.pi ** 2 * EA * s["I"] / 1.05 ** 2); rl = SF * max(dry * 4 * G0, wet * G0) / 3 / 2 / 4; Mr = rl * 1.217 / 8; al = SF * dry * 6 * G0 / 3 / 2
    rs = next(s for s in POSTS if Mr * s["c"] / s["I"] + al / s["A"] <= FY); dg = SF * dry * 6 * G0 / 2 / 2 * math.hypot(1.217, 1.05) / 1.217; ad = dg / FY; m = 22.5 * ps["A"] + 29.2 * rs["A"] + 27 * .575 * rs["A"] + 8 * math.hypot(1.217, 1.05) * max(ad, 30e-6) ; run = 1.2 * m * RHO
    out["rack"] = dict(runs_per_room=round(runs, 2), dry_kg=round(dry), wet_kg=round(wet), post_mm=[1000 * ps["a"], 1000 * ps["t"]], rail_mm=[1000 * rs["a"], 1000 * rs["t"]], brace_mm2=round(ad * 1e6, 1), run_kg=round(run, 1), room_t=round(run * runs / 1000, 3)); racks = [4 * run * runs / 1000, 4 * run * runs / 1000 * 1.3]
    # door frame closing a neck 1.27 m in radius round a door 1.08 x 2.09 m
    rn, bw, bh = 1.27, .54, 2.09; w = (bw + (rn - bw) / 2) * PR * SF; ch = 2 * math.sqrt(rn ** 2 - bw ** 2); M = w * ch ** 2 / 8; fr = []
    for fy in (F95, FY): j = lightest(M, ch, fy, .15); side = math.pi * rn ** 2 - 2 * bw * bh; fr.append(1.15 * (2.3 * j["A"] * RHO * ch + side * 37 * (rn - bw) / (2 * bw)))
    door = 84.; neck = [2 * math.pi * rn * 1.1 * .003 * RHO + 3 * 2 * math.pi * rn * .0012 * RHO, 2 * math.pi * rn * 1.4 * .004 * RHO + 3 * 2 * math.pi * rn * .0018 * RHO]
    def put_back(d, t, k): return max(0., k * (d * t / 2) * math.pi * d * RHO - math.pi * d * d / 4 * t * RHO)
    hole = [5 * put_back(2.54, .0045, 1.) * 2, 5 * put_back(2.54, .006, 1.) + 5 * put_back(2.54, .006, 2.)]
    line = SF * PR * R / 2; joint = [1.0 * 2 * 2 * math.pi * R * k * RHO + 30 * f for k, f in ((.0009, 1), (.0015, 1.5))]; out["girth_line_kN_m"] = round(line / 1000, 1); bolts = line / (math.pi * .006 ** 2 * .75) / 600e6; out["girth_M12_bolts_per_m"] = round(bolts, 1)
    sj = [2 * 2 * 2 * math.pi * 1.72 * k * RHO + 20 for k in (.0009, .0015)]; esc = []
    for i, fy in enumerate((F95, FY)):
        r2 = .8; w2 = (.41 + (r2 - .41) / 2) * PR * SF; c2 = 2 * math.sqrt(r2 ** 2 - .41 ** 2); j = lightest(w2 * c2 ** 2 / 8, c2, fy, .1); f1 = 1.15 * (2.3 * j["A"] * RHO * c2 + (math.pi * r2 ** 2 - .82 * 1.28) * 25); d1k = .82 * 1.28 * 37 * .82 / 1.08; tun = 2 * math.pi * r2 * 1.2 * (.003, .004)[i] * RHO + 2 * 2 * math.pi * r2 * (.0009, .0015)[i] * RHO; esc.append(6 * (f1 + d1k + put_back(1.6, (.0045, .006)[i], 1.)) + 3 * tun)
    base = {"floors": [4 * floor["growth"][i] + floor["commons"][i] + floor["spine"][i] for i in (0, 1)], "rack frames": racks, "ten doors": [.84, .84], "ten door frames": [10 * x / 1000 for x in fr], "five necks": [5 * x / 1000 for x in neck], "metal round ten holes": [x / 1000 for x in hole], "bolted joints, five rooms and the corridor": [(5 * joint[i] + sj[i]) / 1000 for i in (0, 1)], "escape tunnels, six hatches": [x / 1000 for x in esc]}
    s = [sum(v[i] for v in base.values()) for i in (0, 1)]; out["base_t"] = {k: [round(x, 2) for x in v] for k, v in base.items()}; out["sum_t"] = [round(x, 2) for x in s]; hi = 1.25 * s[1]; out["sum_with_25pct_t"] = [round(s[0], 2), round(hi, 2)]; out["door_frame_kg"] = [round(x) for x in fr]
    sh = [38.79, 47.99]; ov = [5.7 * 355.3 / 1000, .9]; net = [sh[0] + s[0] - ov[0], sh[1] + hi - ov[1]];  out["R3"] = dict(room_left_t=[4.01, 13.21], structure_total_t=[round(sh[0] + s[0], 1), round(sh[1] + hi, 1)], charge_t=52.0, already_counted_elsewhere_t=[round(x, 2) for x in ov], change_to_base_t=[round(x - 52.0, 1) for x in net], old_base_t=dict(Moon=[230.5, 259.7], Mars=[243.3, 281.0]), new_base_t=dict(Moon=[round(230.5 + net[0] - 52, 1), round(259.7 + net[1] - 52, 1)], Mars=[round(243.3 + net[0] - 52, 1), round(281.0 + net[1] - 52, 1)])); out["R4_in_band"] = bool(8 <= out["floor_kg_m2"][0] and out["floor_kg_m2"][1] <= 40)
    json.dump(out, open(sys.argv[1], "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
