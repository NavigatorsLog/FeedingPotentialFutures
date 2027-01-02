"""E-565 A5: new places again, now with the robot in every place of the fine grid. Worst places are added until none fails. python3 find2.py DUMP LAMPSPOTS_BEFORE.js OUT.json [ROOMS]   AI safety gate not yet passed; human review required (DR-25)."""
import sys; ar = sys.argv[:]; sys.argv = ["x"]; exec(open("fine.py").read().split('if __name__')[0]); _a = ar; exec(open("find565.py").read().split('if __name__')[0].replace('exec(open("pose_light.py").read()); ar = sys.argv', 'pass')); ar = _a
RAW = {}
for y in ("1.0", "1.62"):
    for z0, side in ((-1.0, 1), (1.0, -1)): a, b = PO[f"robot 0.0 {y} {z0}"], PO[f"robot 1.1 {y} {z0}"]; RAW[(y, side)] = (a - np.array([0, 0, z0]), abs(a - b).max((1, 2)) < 1e-4)
def pose(i):   # triangles of fine place (shape, x, z)
    s, k = RAW[list(SH)[i[0]]]; t = s + np.array([0, 0, ZS[i[2]]]); t[~k] += np.array([XS[i[1]], 0, 0]); return np.concatenate([t, PO["rest lifts"]])
def worst(E, D, U, n=14):   # for every failing point its worst place, then the worst overall
    E = np.where(U, 99, E); D = np.where(U, 99, D); s = np.minimum(E / NEED, D / DEAD); w = s.reshape(-1, s.shape[-1]); o = []
    for p in np.argsort(w.min(0)):
        if w[:, p].min() >= 1: break
        i = np.unravel_index(int(w[:, p].argmin()), s.shape[:3]); o.append(tuple(int(v) for v in i))
    return list(dict.fromkeys(o))[:n], float(s.min())
DL, f, out = ar[1:4]; L0 = lamps(f); H = {tuple(h["lamp"][:4]): h for h in json.load(open("heads_GV.json"))}; RES = {}; NEW = {}
for g in ar[4:] or ("G1", "G2", "G3", "G4"):
    SF, T, W = fixed(DL, g); SL = small(np.concatenate([T, PO["rest lifts"]])); q, b = points(PP, g); SC = {k: small(v) for k, v in POS.items()}; L = [l for l in L0 if l[0] == g]; A = np.array([rows(SF, l, q, b) for l in L]).astype(np.float32); go = [i for i, l in enumerate(L) if A[i, 0].sum() < 50 or H[tuple(l[:4])]["near"] or H[tuple(l[:4])]["in_robot_space"]]; keep = [i for i in range(len(L)) if i not in go]
    C = [c for c in candidates(g, SF, T, W, q) if (c[4] == "on" or abs(abs(c[1]) - 1.08) < .01) and all(np.hypot(c[1] - L[i][1], c[3] - L[i][3]) >= .30 for i in keep)]; LK = [L[i] for i in keep]; U = under(q, b); K = A[keep]; AC = np.array([rows(SF, l, q, b) for l in C]).astype(np.float32); u = AC[:, 1].sum(1) > 150; C = [c for c, k in zip(C, u) if k]; AC = AC[u]; XZ = np.array([[c[1], c[3]] for c in C]); no = np.hypot(*(XZ[:, None] - XZ[None]).transpose(2, 0, 1)) < .30; print(g, "has", len(L), "must move", len(go), "places", len(C), flush=True); have = set(); n = len(go); hist = []
    for it in range(40):
        r = search(K, AC, n, no, 4)
        if r[0] > 1e-6:
            hist.append((n, len(have), round(r[0], 2))); print("   with", n, "and", len(have), "robot places: short", round(r[0], 2), flush=True); n += 1
            if n > len(go) + 4 : break
            continue
        LN = LK + [C[i] for i in r[1]]; E, M = full(SL, LN, q, b); bad, s = worst(E, E - M, U); bad = [p for p in bad if p not in have]; print("   with", n, "set", it, "fine grid worst", round(s, 3), "adds", len(bad), flush=True)
        if not bad: break
        have |= set(bad); SC = {str(p): small(pose(p)) for p in bad}; K = np.concatenate([K, np.array([rows(SF, l, q, b) for l in LK]).astype(np.float32)], 1); AC = np.concatenate([AC, np.array([rows(SF, l, q, b) for l in C]).astype(np.float32)], 1)
    ok = r[0] <= 1e-6 and not bad; NEW[g] = LN; RES[g] = dict(before=len(L), after=len(LN), moved_away=[L[i] for i in go], new=[C[i] for i in r[1]], ok=bool(ok), robot_places_used=len(have), history=hist, least=round(float(np.where(U, 99, E).min()), 2), one_dead=round(float(np.where(U, 99, E - M).min()), 2)); print("  ", RES[g], flush=True); json.dump(dict(rooms=RES, lamps=NEW), open(out, "w"), indent=1)
