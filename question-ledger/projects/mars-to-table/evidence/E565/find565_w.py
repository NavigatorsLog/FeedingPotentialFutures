"""E-565: places for the lamps that have to move, and for added ones. Keeps every lamp that works. python3 find565.py DUMP LAMPSPOTS.js OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import sys; exec(open("pose_light.py").read()); ar = sys.argv
src = open("/home/claude/e563w/judge563.py").read(); exec(src[src.index("def dist("):src.index("def near(")])
HX, HY, HZ = .085, .047, .045; NEED, DEAD = I["least_lux"] * 1.05, I["one_lamp_out_lux"] * 1.05
def cast(S, o, d, far=3.5): return S.run(np.asarray(o, np.float32), np.asarray(d, np.float32), dists=np.full(len(o), far, np.float32), query="INTERSECT"), S.run(np.asarray(o, np.float32), np.asarray(d, np.float32), dists=np.full(len(o), far, np.float32), query="DISTANCE")
def box_free(c, T, W, host, gap=.0098):   # the head as a box: exact distance to all but what holds it
    lo, hi = c - [HX, HY, HZ], c + [HX, 0, HZ]; k = ((T.min(1) < hi + .03) & (T.max(1) > lo - .03)).all(1); k &= np.array([w.split("|")[0] != host for w in W]) if host else True
    if not k.any(): return True
    u = [np.linspace(a, b, max(2, int((b - a) / .012) + 1)) for a, b in zip(lo, hi)]; G = np.stack(np.meshgrid(*u, indexing="ij"), -1).reshape(-1, 3); return float(dist(G, T[k].astype(float)).min()) >= gap
def candidates(g, SF, T, W, q):
    C = []; xs, zs = np.arange(-2.56, 2.57, .08), np.arange(-6.80, 6.81, .085); X, Z = [a.ravel() for a in np.meshgrid(xs, zs)]; k = np.array([np.hypot(q[:, 0] - x, q[:, 2] - z).min() < .5 for x, z in zip(X, Z)]); X, Z = X[k], Z[k]; up = np.tile([0., 1, 0], (len(X), 1)); base = [np.c_[X + a, np.full(len(X), 1.95), Z + b] for a, b in ((0, 0), (HX, HZ), (HX, -HZ), (-HX, HZ), (-HX, -HZ))]; R = [cast(SF, o, up) for o in base]; who = [np.where(r[0] >= 0, W[np.maximum(r[0], 0)], "") for r in R]; H = np.array([1.95 + r[1] for r in R])
    for i in range(len(X)):
        p = {str(w[i]).split("|")[0] for w in who}; h = H[:, i]
        if h.max() > 2.85 or len(p) != 1 or p & {""} or not p <= {"A-Gn", "SHL-Gn"} or np.ptp(h) > .004 or h.min() - HY < I["head_room_m"]: continue
        c = np.array([X[i], h.min(), Z[i]])
        if abs(Z[i]) < 1.345 and h.min() - .046 < 2.77: continue   # over the robot
        if box_free(c, T, W, next(iter(p))): C.append([g, round(float(X[i]), 3), round(float(h.min()), 3), round(float(Z[i]), 3), "on"])
    for x, post in [(e * (1.08 + a), e * 1.08) for e in (-1, 1) for a in (0, -.15, .15)]:
        for z in (-6.375, 6.375):   # on an arm at the end of a rack, as the ones that hang there now
            c = np.array([x, 2.32, z]); arm = np.array([x, 2.3025, z - np.sign(z) * .0955]); o = np.array([[post, 2.3025, z]]); hit, d = cast(SF, o, [[0, 0, -np.sign(z)]], .3)
            if hit[0] >= 0 and W[hit[0]].split("|")[0] == "RK-Gn" and .10 < d[0] < .16 and box_free(c, T, W, None): C.append([g, round(float(x), 3), 2.32, z, "end"])
    return C
def score(E, M):   # shortfall: E light with all lamps, M the strongest lamp, at every place of the robot and every point (one or many choices)
    return np.maximum(0, NEED - E).sum((-1, -2)) + np.maximum(0, DEAD - (E - M)).sum((-1, -2)) + 50 * np.maximum(0, I["average_lux"] - E.mean(-1)).sum(-1)
def em(A): return A.sum(0), A.max(0) if len(A) else A.sum(0)
def scan(E, M, AC, ch=120): return np.concatenate([score(E[None] + AC[a:a + ch], np.maximum(M[None], AC[a:a + ch])) for a in range(0, len(AC), ch)])
def search(K, AC, n, no, tries=5, S0=None):   # no[c, d]: places c and d are less than 0.30 m apart
    bar = lambda v, S: np.where(no[:, S].any(1), np.inf, v) if S else v
    best = None; E0, M0 = (K.sum(0), K.max(0))
    for start in range(tries):
        rng = np.random.default_rng(start); S = []; E, M = E0.copy(), M0.copy()
        if start == 0 and S0 is not None and len(S0) == n: S = list(S0)
        for _ in range(n - len(S)): v = bar(scan(E, M, AC) * (1 + .15 * rng.random(len(AC)) * (start > 0)), S); c = int(v.argmin()); S.append(c); E = E + AC[c]; M = np.maximum(M, AC[c])
        cur = float(score(E, M)); go = True
        while go and cur > 1e-6:
            go = False
            for a in range(n):
                R = S[:a] + S[a + 1:]; B = np.concatenate([K, AC[R]]); v = bar(scan(B.sum(0), B.max(0), AC), R); m = int(v.argmin())
                if v[m] < cur - 1e-4: S = R + [m]; cur = float(v[m]); go = True; break
        if best is None or cur < best[0]: best = (cur, S)
        if cur <= 1e-6: break
    return best
if __name__ == "__main__":
    DL, f, out = ar[1:4]; L0 = lamps(f); H = {tuple(h["lamp"][:4]): h for h in json.load(open("heads_GV.json"))}; RES = {}; NEW = [l for l in L0 if l[0] not in ("G1", "G2", "G3", "G4")]
    for g in ar[4:] or ("G1", "G2", "G3", "G4"):
        SF, T, W = fixed(DL, g); q, b = points(PP, g); L = [l for l in L0 if l[0] == g]; A = np.array([rows(SF, l, q, b) for l in L]).astype(np.float32); go = [i for i, l in enumerate(L) if A[i, 0].sum() < 50 or H[tuple(l[:4])]["near"] or H[tuple(l[:4])]["in_robot_space"]]; keep = [i for i in range(len(L)) if i not in go]
        C = candidates(g, SF, T, W, q); C = [c for c in C if all(np.hypot(c[1] - L[i][1], c[3] - L[i][3]) >= .30 for i in keep)]; AC = np.array([rows(SF, l, q, b) for l in C]).astype(np.float32); u = AC[:, 1].sum(1) > 150; C = [c for c, k in zip(C, u) if k]; AC = AC[u]; K = A[keep]; XZ = np.array([[c[1], c[3]] for c in C]); no = np.hypot(*(XZ[:, None] - XZ[None]).transpose(2, 0, 1)) < .30; print(g, "has", len(L), "must move", len(go), "places to choose from", len(C), flush=True)
        for n in range(max(0, len(go) - 1), len(go) + 5):
            r = search(K, AC, n, no); print("   with", n, "shortfall", round(r[0], 2), flush=True)
            if r[0] <= 1e-6: break
        S = r[1]; J = judge(np.concatenate([K, AC[S]])); NEW += [L[i] for i in keep] + [C[i] for i in S]; RES[g] = dict(before=len(L), moved_away=[L[i] for i in go], after=len(keep) + len(S), new=[C[i] for i in S], ok=r[0] <= 1e-6, least=round(float(J["least"].min()), 2), one_dead=round(float(J["dead"].min()), 2), average=round(float(J["average"]), 1), ratio=round(float(J["ratio"]), 1)); print("  ", RES[g], flush=True)
    json.dump(dict(rooms=RES, lamps=NEW), open(out, "w"), indent=1)
