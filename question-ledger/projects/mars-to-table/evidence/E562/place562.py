"""E-562: places a hold on every pipe and duct of a growth room. It proposes; judge562.py decides.
python3 place562.py ROOM OUT.json [REFUSED.json]   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, time, numpy as np
from scipy.spatial import cKDTree
import lines562 as LN, firm562 as FM
sys.path.insert(0, "/home/claude/e561w"); import importlib.util as U
_s = U.spec_from_file_location("j561", "/home/claude/e561w/judge561.py"); J = U.module_from_spec(_s); _s.loader.exec_module(J)
I = LN.I; GAP = .0075; EY = np.eye(3); STEP = .05
def ring(c, d, r0, r1, w): return dict(kind="ring", c=np.array(c, float), d=np.array(d, float) / np.linalg.norm(d), r0=r0, r1=r1, w=w)
def box(c, h, ax, role): return dict(kind="box", c=np.array(c, float), h=np.array(h, float), ax=None if ax is None else np.array(ax, float), role=role)
def sd(s, P):
    if s["kind"] == "ring":
        q = P - s["c"]; a = np.abs(q @ s["d"]) - s["w"] / 2; r = np.linalg.norm(q - np.outer(q @ s["d"], s["d"]), axis=1); b = np.maximum(r - s["r1"], s["r0"] - r); m = np.stack([a, b], 1); return np.linalg.norm(np.maximum(m, 0), axis=1) + np.minimum(m.max(1), 0)
    return J.sd(s["c"], s["h"], s["ax"], P)
def aabb(s):
    if s["kind"] == "ring": m = s["r1"] * np.sqrt(np.maximum(1 - s["d"] ** 2, 0)) + abs(s["d"]) * s["w"] / 2
    else: m = s["h"] if s["ax"] is None else np.abs(s["ax"].T) @ s["h"]
    return s["c"] - m, s["c"] + m
def surf(s, c=.012):
    if s["kind"] == "ring":
        d = s["d"]; u = np.cross(d, [0, 1, 0] if abs(d[1]) < .9 else [1, 0, 0]); u /= np.linalg.norm(u); w = np.cross(d, u); t = np.linspace(0, 2 * math.pi, 24, False); o = []
        for k in (-.5, 0, .5): o.append(s["c"] + d * k * s["w"] + s["r1"] * (np.cos(t)[:, None] * u + np.sin(t)[:, None] * w))
        return np.concatenate(o)
    g = [np.linspace(-h, h, max(2, int(2 * h / c) + 1)) for h in s["h"]]; q = np.stack(np.meshgrid(*g, indexing="ij"), -1).reshape(-1, 3); q = q[(np.abs(np.abs(q) - s["h"]) < 1e-9).any(1)]; return s["c"] + (q if s["ax"] is None else q @ s["ax"])
RAILS = [dict(box([0, 2.73, -6.335], [2.14, .015, .015], None, "rail"), id="front rail")] + [dict(box([x, 2.73, -6.27675], [.015, .015, .04325], None, "rail"), id="front rail") for x in (-1.105, 1.105)] + [dict(box([1.70, -.438, 1.0], [.015, .015, .42], None, "rail"), id="collector rail 1"), dict(box([2.62, -.236, 1.0], [.015, .015, .515], None, "rail"), id="collector rail 2")] + [dict(box([2.62, -.1855, z], [.015, .0355, .015], None, "rail"), id="collector rail 2") for z in (.5, 1.5)]   # A2: nothing firm is near the fire pipes' header in front of the racks
OUT_OF = [("pump " + n, np.array((x - .13, -1.18, -.45)), np.array((x + .13, -.16, .10))) for n, x in (("P-CW-A", 1.0), ("P-CW-B", 1.4))] + [("pump " + n, np.array((x - .13, -1.18, .50)), np.array((x + .13, -.16, 1.05))) for n, x in (("P-NS-A", -.85), ("P-NS-B", -.45))] + [("filter F-NS", np.array((-2.40, -.44, .77)), np.array((-2.10, -.16, 1.07)))]   # rule 8
RT = lambda a: .005 if a.kind == 'half loop' and a.true_r > .04 else .006   # the four big cooling pipes of G3 and G4 lie 12 mm apart
LINER_D = lambda q: FM.LINER - np.hypot(q[:, 0], q[:, 1] - FM.AX)
class Room:
    def __init__(s, g):
        s.g = g; z = np.load(f"pts_{g}.npz"); s.names = json.load(open(f"pts_{g}.json")); fl, dm = [], []
        for m, t in FM.meshes(g):   # the floor plate itself, and the inside of the rounded ends as they really are
            if m["part"] == "SHL-Gn" and m["mat"] == "floor": fl.append(FM.thin(t, .03, .025))
            elif m["part"] == "SHL-Gn": t = t[(np.abs(t[:, :, 2]).max(1) > FM.HALF - .1)]; dm += [FM.thin(t, .02, .015)] if len(t) else []
        dr = np.concatenate([FM.thin(t, .02, .016) for t in FM.door_tris(g).values()]); fl = np.concatenate(fl); s.dome = cKDTree(np.concatenate(dm)); s.names += ["SHL-Gn|floor", "HT|door"]; s.P = np.concatenate([z["P"].astype(float), fl, dr]); s.N = np.concatenate([z["N"], np.full(len(fl), len(s.names) - 2, np.int16), np.full(len(dr), len(s.names) - 1, np.int16)]); s.T = cKDTree(s.P); s.F = FM.firm(g) + [('own rail', RAILS[k]['c'] - RAILS[k]['h'], RAILS[k]['c'] + RAILS[k]['h']) for k in (0, 3, 4)] + FM.plates() + FM.more_frames(g); s.lo = np.array([f[1] for f in s.F]); s.hi = np.array([f[2] for f in s.F]); s.isduct = np.array([f[0] == 'duct frame' for f in s.F]); s.elo = s.lo - np.array([[0, .121 * (f[0] == 'floor frame'), 0] for f in s.F]); s.ehi = s.hi + np.array([[0, .121 * (f[0] == 'floor frame'), .032 * (f[0] == 'end plate')] for f in s.F]); s.mv = [(n, np.array(a), np.array(b)) for n, a, b in J.moving(g) if not n.startswith('way out')] + [(f'way out at {x * 3.06:.1f}, {z}', np.array([min(2.7 * x, 3.42 * x), .05, z - .55]), np.array([max(2.7 * x, 3.42 * x), 1.72, z + .55])) for x, z in {'G1': [(1, 6)], 'G2': [(1, 5), (-1, 6)], 'G3': [(-1, 6)], 'G4': [(1, 6)]}[g]] + OUT_OF; s.new = []
        s.duct = [k for k, n in enumerate(s.names) if n.startswith('A-Gn')]; s.L = LN.room(g); s.Q = [(*aabb(x), surf(x)) for x in RAILS]; s.nrail = len(s.Q)   # Q: points of holds already placed
    def ray(s, p, d, far, r, duct=False):
        """first firm box, or the shell, that a 20 mm wide foot meets going from p along d; the distance from the pipe's skin"""
        t0 = np.full(len(s.F), -9.); t1 = np.full(len(s.F), 9.); pad = np.where(np.abs(d) > .9, 0, -.006)   # a foot has to stand with at least 12 of its 20 mm on it
        for k in range(3):
            lo, hi = s.lo[:, k] - pad[k] * 0 + (.006 if abs(d[k]) < .9 else 0), s.hi[:, k] - (.006 if abs(d[k]) < .9 else 0); thin = hi < lo; m = (s.lo[:, k] + s.hi[:, k]) / 2; lo = np.where(thin, m - .002, lo); hi = np.where(thin, m + .002, hi)
            if abs(d[k]) < 1e-6: bad = (p[k] < lo) | (p[k] > hi); t0 = np.where(bad, 99, t0)
            else: a, b = (lo - p[k]) / d[k], (hi - p[k]) / d[k]; t0 = np.maximum(t0, np.minimum(a, b)); t1 = np.minimum(t1, np.maximum(a, b))
        ok = (t0 <= t1) & (t0 >= r - .004) & (t0 < far + r) & (s.isduct == duct if not duct else True); best = None
        if ok.any(): i = int(np.where(ok, t0, 99).argmin()); best = (float(t0[i]) - r, i)
        lim = min(far, best[0]) if best else far; t = np.arange(r, lim + r, .004)   # the shell
        if len(t):
            q = p + d * t[:, None]; ins = np.abs(q[:, 2]) < FM.HALF; hit = np.zeros(len(t), bool); hit[ins] = LINER_D(q[ins]) < .003
            if (~ins).any() and np.linalg.norm(np.maximum(np.abs(q[~ins]).max(0) - 0, 0)) > 0: hit[~ins] = s.dome.query(q[~ins], distance_upper_bound=.011)[0] < .011
            if hit.any():
                i = int(hit.argmax())
                if min(abs(q[i, 2] - z) for z in FM.RIBS) < .045 or abs(q[i, 2]) > FM.HALF: best = (float(t[i]) - r, -1)
        return best
    def clear(s, ss, a, to, gap=GAP):
        for x in ss:
            lo, hi = aabb(x)
            for n, mlo, mhi in s.mv if to < 0 or not s.isduct[to] else ():
                if (lo < mhi + .005).all() and (hi > mlo - .005).all(): return False
            c = (lo + hi) / 2; i = s.T.query_ball_point(c, float(np.linalg.norm(hi - lo)) / 2 + .03)
            if i:
                i = np.array(i); p = s.P[i]; k = ((p > lo - .03) & (p < hi + .03)).all(1); p = p[k]
                if len(p):
                    k = a.dist(p) > a.true_r + .004
                    if to >= 0 and s.isduct[to]: k &= ~np.isin(s.N[i][((s.P[i] > lo - .03) & (s.P[i] < hi + .03)).all(1)], s.duct)
                    if to >= 0: k &= ~((p > s.elo[to] - .004) & (p < s.ehi[to] + .004)).all(1)
                    p = p[k]
                    if len(p) and sd(x, p).min() < gap + .0008: return False
            for qlo, qhi, q in (s.Q[s.nrail:] if to >= 0 and s.F[to][0] == 'own rail' else s.Q):
                if (lo < qhi + .01).all() and (hi > qlo - .01).all():
                    if sd(x, q).min() < gap: return False
        return True
    def why(s, ss, a, to):
        o = (9., "")
        for x in ss:
            lo, hi = aabb(x)
            for n, ml, mh in s.mv:
                if (lo < mh + .005).all() and (hi > ml - .005).all(): o = min(o, (-1., "room for " + n))
            k = ((s.P > lo - .03) & (s.P < hi + .03)).all(1); q = s.P[k]; nn = s.N[k]
            if len(q):
                m = a.dist(q) > a.true_r + .004
                if to >= 0: m &= ~((q > s.elo[to] - .004) & (q < s.ehi[to] + .004)).all(1)
                q, nn = q[m], nn[m]
                if len(q): w = sd(x, q); j = w.argmin(); o = min(o, (round(float(w[j]), 4), x["role"] + " near " + s.names[nn[j]] + " " + str(q[j].round(3))))
        return o
    def foot(s, a, p, d, out, g, to):
        """ring, arm, and a plate where it stands on the shell"""
        r = a.true_r; out = out / np.linalg.norm(out); side = np.cross(d, out); ss = [dict(ring(p, d, r, r + RT(a), .025), role="clamp")]; w = .010 if g > .06 else .0125; t = .010 if g > .06 else .0015
        if g > .006: ss.append(dict(box(p + out * (r + g / 2), [w, g / 2, t], [d, out, side], "arm")))
        if to == -1 and g > .012: ss.append(box(p + out * (r + g - .002), [.03, .002, .03], [d, out, side], "plate"))
        return ss
    def strip(s, a, p, d, o1, g1, o2, g2, to):
        """a flat strip, 20 x 3 mm on edge: out from the ring, then along to what is firm"""
        r = a.true_r; w3 = np.cross(o1, o2); e = p + o1 * (r + g1); ss = [dict(ring(p, d, r, r + RT(a), .025), role="clamp"), box(p + o1 * (r + g1 / 2), [g1 / 2, .010, .010], [o1, o2, w3], "arm"), box(e + o2 * (g2 / 2 - .005) - o1 * .0015, [.0015, g2 / 2 + .005, .010], [o1, o2, w3], "arm")]
        if to == -1: ss.append(box(e + o2 * (g2 - .002), [.03, .002, .03], [o1, o2, w3], "plate"))
        return ss
    def beside(s, a, p, d):
        """a flat strip along the pipe, bolted to the side of a rack post: for pipes that run in line with the posts"""
        if abs(d[2]) < .9 and abs(d[1]) < .9: return []
        o = []; w = s.hi - s.lo; k = np.flatnonzero((abs(w[:, 0] - .06) < .004) & (abs(w[:, 2] - .06) < .004) & (w[:, 1] > .5) & (s.lo[:, 1] < p[1] - .02) & (s.hi[:, 1] > p[1] + .02) & (abs((s.lo[:, 0] + s.hi[:, 0]) / 2 - p[0]) < .10) & (abs((s.lo[:, 2] + s.hi[:, 2]) / 2 - p[2]) < .75))
        for i in k:
            zc = (s.lo[i, 2] + s.hi[i, 2]) / 2; sg = math.copysign(1, zc - p[2]); ze = (s.lo[i, 2] if sg > 0 else s.hi[i, 2]) + sg * .022
            for x in (s.lo[i, 0] - .0025, s.hi[i, 0] + .0025):
                off = abs(x - p[0]); o1 = np.array([math.copysign(1, x - p[0]), 0, 0]); g = off - a.true_r
                if g < .002 or abs(zc - p[2]) < .05: continue
                for dy in (.0, .022, -.022):
                    ss = [dict(ring(p, d, a.true_r, a.true_r + RT(a), .025), role="clamp"), box([p[0] + o1[0] * (a.true_r + g / 2), p[1] + dy / 2, p[2]], [g / 2, .010 + abs(dy) / 2, .003], None, "arm"), box([x, p[1] + dy, (p[2] + ze) / 2], [.0015, .010, abs(ze - p[2]) / 2], None, "arm")]
                    o.append((2.0 + abs(dy) + 4 * (g + abs(ze - p[2])), ss, int(i), g + abs(ze - p[2]), "beside"))
        return sorted(o, key=lambda q: q[0])
    def bent(s, a, p, d, o1, g1, o2, g2, to):
        r = a.true_r; ss = [dict(ring(p, d, r, r + RT(a), .025), role="clamp")]; e = p + o1 * (r + g1); w3 = np.cross(o1, o2); ss.append(box(p + o1 * (r + g1 / 2), [g1 / 2, .010, .010], [o1, o2, w3], "arm")); ss.append(box(e + o2 * (g2 / 2 - .005) + o1 * .010 * 0, [.010, g2 / 2 + .005, .010], [o1, o2, w3], "arm"))
        if to == -1: ss.append(box(e + o2 * (g2 - .002), [.03, .002, .03], [o1, o2, w3], "plate"))
        return ss
    def cands(s, a, refuse=(), step=STEP, only=None):
        C = []; DIR = [np.array(q, float) for q in ((0, 1, 0), (0, -1, 0), (1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1))]; U = set(np.round(np.arange(.03, a.len - .02, step), 3))
        for i in range(len(a.P) - 1):   # also where the line crosses a frame of the shell
            z0, z1 = a.P[i, 2], a.P[i + 1, 2]
            for z in FM.RIBS + FM.ENDS:
                if abs(z1 - z0) > .05 and min(z0, z1) < z < max(z0, z1): U |= {round(float(a.S[i] + (z - z0) / (z1 - z0) * (a.S[i + 1] - a.S[i])) + k, 3) for k in (-.012, 0, .012)}
        if a.kind == "fire":
            U = {u for u in U if u < 2.4 or a.len < 4 or min(abs(a.at(min(u, a.len - .001))[2] - z) for z in FM.RIBS) < .02}   # elsewhere nothing but the frames of the duct is near
            for i in range(len(a.P) - 1):
                z0, z1 = a.P[i, 2], a.P[i + 1, 2]
                for z in {round(float(q), 3) for q in (s.lo[s.isduct, 2] + s.hi[s.isduct, 2]) / 2}:
                    if abs(z1 - z0) > .05 and min(z0, z1) < z < max(z0, z1): U |= {round(float(a.S[i] + (z - z0) / (z1 - z0) * (a.S[i + 1] - a.S[i])) + k, 3) for k in (-.006, 0, .006)}
        for u in sorted(U):
            if only is not None and not any(x < u < y for x, y in only): continue
            if not .02 < u < a.len - .015 or any(abs(u - q) < .004 for q in refuse): continue
            d = a.dirn(u); p = a.at(u); w = .03
            if u - w > 0 and a.dirn(max(u - w, 0)) @ d < .995 or u + w < a.len and a.dirn(u + w) @ d < .995: continue
            best = None; rad = np.array([p[0], p[1] - FM.AX, 0]); rad /= max(np.linalg.norm(rad), 1e-9); opt = []
            for o in DIR + [rad]:
                if abs(o @ d) > .30: continue
                o = o - (o @ d) * d; o /= np.linalg.norm(o); h = s.ray(p, o, .70, a.true_r, a.kind == 'fire')
                if h: opt.append((max(h[0], 0.), h[1], o))
            for g, to, o in sorted(opt, key=lambda q: q[0]):
                if a.true_r + g < .004: continue
                ss = s.foot(a, p, d, o, g, to)
                if s.clear(ss, a, to): best = (1 + 3 * g, ss, to, g, "straight"); break
            if best is None or best[3] > .2:
                top = None; close = np.linalg.norm(np.maximum(np.maximum(s.lo - p, p - s.hi), 0), axis=1) < .6
                for o1 in DIR:
                    if abs(o1 @ d) > .3: continue
                    o1 = o1 - (o1 @ d) * d; o1 /= np.linalg.norm(o1); k = int(np.abs(o1).argmax()); mid = (s.lo[close, k] + s.hi[close, k]) / 2; flat = (s.hi - s.lo)[close, k] < .07
                    for g1 in sorted({.03, .05, .08, .12, .16, .21, .27, .33} | {round(float(q), 4) for q in (mid[flat] - p[k]) * o1[k] - a.true_r if .012 < q < .45}):
                        e = p + o1 * (a.true_r + g1)
                        for o2 in DIR:
                            if abs(o2 @ o1) > .3: continue
                            o2_ = o2 - (o2 @ o1) * o1; o2_ /= np.linalg.norm(o2_); h = s.ray(e, o2_, .70 if a.part[:2] == 'SV' and abs(p[2]) > 7.5 else .55, .0)
                            if h and h[0] > .004 and (top is None or 1.6 + 4 * (g1 + h[0]) < top[0]):
                                ss = s.bent(a, p, d, o1, g1, o2_, h[0], h[1])
                                if s.clear(ss, a, h[1]): top = (1.6 + 4 * (g1 + h[0]), ss, h[1], g1 + h[0], "bent")
                if top is None and (a.od < 30 or abs(d[1]) > .9 and a.od < 55):
                    for q in s.beside(a, p, d):
                        if s.clear(q[1], a, q[2], .005): top = q; break
                if top is None and a.od < 30:
                    for o1 in DIR:
                        if abs(o1 @ d) > .3: continue
                        o1 = o1 - (o1 @ d) * d; o1 /= np.linalg.norm(o1)
                        for g1 in (.010, .014, .018, .022, .026, .030):
                            for o2 in DIR:
                                if abs(o2 @ o1) > .3: continue
                                o2_ = o2 - (o2 @ o1) * o1; o2_ /= np.linalg.norm(o2_); h = s.ray(p + o1 * (a.true_r + g1 - .0015), o2_, .45, .0)
                                if h and h[0] > .004 and (top is None or 2.2 + 4 * (g1 + h[0]) < top[0]):
                                    ss = s.strip(a, p, d, o1, g1, o2_, h[0], h[1])
                                    if s.clear(ss, a, h[1], .005): top = (2.2 + 4 * (g1 + h[0]), ss, h[1], g1 + h[0], "strip")
                if top and (best is None or top[0] < best[0]): best = top
            if best: C.append((u, *best))
        return C
    def joined(s, a, e):
        """what the end of a line meets: 'machine', another line, or nothing"""
        p = a.P[e]; d = a.P[e] - a.P[e + (1 if e == 0 else -1)]; d = d / np.linalg.norm(d)
        for b in s.L:
            if b is not a and b.part[:5] == a.part[:5] or b is not a and {a.part, b.part} <= {"P-CW-Gn", "HX-CW-Gn", "SV-CW", "WM-Gn", "TK-WM", "SV-W", "TK-CD-Gn"}:
                if b.dist(p[None])[0] < b.r + .02: return b
        i = s.T.query_ball_point(p + d * .01, a.r + .03); own = {a.part}
        near = {s.names[s.N[k]].split("|")[0] for k in i[::3]} - own if i else set()
        if FM.shell_dist(p) < .06: return "machine"
        return "machine" if near & {"HX-Gn", "HX-CW-Gn", "P-CW-Gn", "P-NS-Gn", "TK-NS-Gn", "TK-CD-Gn", "TK-WM", "F-NS-Gn", "PNL-Gn", "PNL-HV-Gn", "XV", "TK-TM-Gn", "ESP-Gn", "TK-STK-Gn", "GJ", "PBA"} | ({"A-Gn"} if a.kind == "air" else set()) or a.part in ("P-CW-Gn", "HX-CW-Gn", "TK-CD-Gn", "NS-Gn-01", "TK-WM") else None
    def choose(s, a, C):
        sp = I["drain_span_m"]["v"] if a.drain else LN.span(a.od) if a.kind != "air" else I.get('duct_span_m', {'v': 1.5})['v']; half = .5 * sp; A, B = s.joined(a, 0), s.joined(a, -1); a.ends = (A, B); e0 = sp if A == "machine" else half; e1 = sp if B == "machine" else half; a.sp = sp
        if a.len <= half and (A is not None or B is not None) or a.len <= .5 and "machine" in (A, B) and A is not None and B is not None: return [], 0.
        if A == 'machine' and B == 'machine' and a.len <= sp or 'machine' in (A, B) and A is not None and B is not None and a.len <= .75 * sp: return [], 0.
        INF = 1e9; n = len(C); f = [INF] * n; bk = [-1] * n; over = lambda x, lim: 0 if x <= lim + 1e-6 else 60 * (x - lim) + 20
        for i in range(n):
            f[i] = C[i][1] + over(C[i][0], e0)
            for j in range(i):
                v = f[j] + C[i][1] + over(C[i][0] - C[j][0], sp)
                if v < f[i] - 1e-9: f[i] = v; bk[i] = j
        if not n: return [], a.len
        end = [f[i] + over(a.len - C[i][0], e1) for i in range(n)]; i = int(np.argmin(end)); o = []
        while i >= 0: o.append(i); i = bk[i]
        o = [C[i] for i in reversed(o)]; us = [c[0] for c in o]; g = max([us[0] - e0, a.len - us[-1] - e1] + [b - c - sp for b, c in zip(us[1:], us)]); return o, max(0., g)
def run(g, out, refuse):
    t0 = time.time(); R = Room(g); print(g, "lines", len(R.L), round(time.time() - t0), flush=True); res = []; order = sorted(R.L, key=lambda a: (-a.od, a.name)); short = 0
    for a in order:
        C = R.cands(a, refuse.get(a.name, ())); H, lack = R.choose(a, C)
        if lack > .001: C = R.cands(a, refuse.get(a.name, ()), .016); H, lack = R.choose(a, C)   # look closer
        if not H and lack == 0: short += 1
        for c in H:
            for x in c[2]: lo, hi = aabb(x); R.Q.append((lo, hi, surf(x)))
        res.append(dict(line=a.name, od=a.od, r=a.true_r, len=round(a.len, 3), span=a.sp, ends=[e if e is None or isinstance(e, str) else e.name for e in a.ends], lack=round(float(lack), 3), places=len(C), holds=[dict(u=float(c[0]), how=c[5], arm=round(float(c[4]), 4), on="shell" if c[3] == -1 else R.F[c[3]][0], box=None if c[3] == -1 else [R.F[c[3]][1].round(4).tolist(), R.F[c[3]][2].round(4).tolist()], solids=[{k: (q.round(5).tolist() if isinstance(q, np.ndarray) else q) for k, q in x.items()} for x in c[2]]) for c in H]))
        if lack > .02: print("  lacks", round(lack, 2), a.name, "len", round(a.len, 2), "span", a.sp, "places", len(C), "ends", res[-1]["ends"], a.P[0].round(2).tolist(), a.P[-1].round(2).tolist(), flush=True)
    json.dump(dict(room=g, rails=[{k: (q.tolist() if isinstance(q, np.ndarray) else q) for k, q in x.items()} for x in RAILS], lines=res), open(out, "w")); n = sum(len(r["holds"]) for r in res); print(g, "holds", n, "lines without one", short, "lack", sum(r["lack"] > .02 for r in res), "seconds", round(time.time() - t0), flush=True)
if __name__ == "__main__": run(sys.argv[1], sys.argv[2], json.load(open(sys.argv[3])).get(sys.argv[1], {}) if len(sys.argv) > 3 else {})
