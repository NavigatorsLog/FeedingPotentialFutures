"""E-524 (from E-513 F1 to F3): a loose piece no longer counts as fixed because it is named after the shell. floating lumps, faces in the same plane, and the robot's round. Usage: python3 sound.py DUMP_DIR OUT.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import ConvexHull, cKDTree
D, OUTF = sys.argv[1:3]; VX = .015; ONLY = sys.argv[3].split(',') if len(sys.argv) > 3 else None; SKIP = sys.argv[4:]
def load(w):
    j = json.load(open(f"{D}/{w}.json")); t = np.load(f"{D}/{w}.npy").astype(np.float64); own = np.repeat(np.arange(len(j["meshes"])), [m["n"] for m in j["meshes"]]); return j["meshes"], j["poses"], t, own
def chunks(t, h, cap=1_500_000):                                          # points on triangles, no further apart than h, a part at a time; rows along the longest side
    e = np.stack([np.linalg.norm(t[:, (i + 1) % 3] - t[:, i], axis=1) for i in range(3)], 1); m = e.argmax(1); r = np.arange(len(t)); a, b, c = t[r, m], t[r, (m + 1) % 3], t[r, (m + 2) % 3]; L = e[r, m]; H = np.linalg.norm(np.cross(b - a, c - a), axis=1) / np.maximum(L, 1e-9)
    up = lambda x: np.where(x > 12, np.ceil(x / 8) * 8, x).astype(int); n1, n2 = up(np.clip(np.ceil(L / h), 1, 1e5)), up(np.clip(np.ceil(H / h), 1, 1e5)); code = n1.astype(np.int64) * 1_000_003 + n2; o = np.argsort(code, kind="stable")
    for s in np.split(o, np.nonzero(np.diff(code[o]))[0] + 1):
        p, q = n1[s[0]], n2[s[0]]; u, v = [x.ravel() for x in np.meshgrid(np.arange(p + 1) / p, np.arange(q + 1) / q, indexing="ij")]
        for w in np.array_split(s, max(1, int(np.ceil(len(s) * len(u) / cap)))):
            for k in np.array_split(np.arange(len(u)), max(1, int(np.ceil(len(u) / cap)))): yield ((1 - v[k])[None, :, None] * (a[w][:, None] + (b - a)[w][:, None] * u[None, k, None]) + v[k][None, :, None] * c[w][:, None]).reshape(-1, 3), np.repeat(w, len(k))
def sample(t, h): X = list(chunks(t, h)); return np.concatenate([x[0] for x in X]), np.concatenate([x[1] for x in X])
def floating(w, M, t, own, anchor):
    VX = .08 if w == 'OUT' else .015                                       # outside: a coarser grid, over 190 m (bags have no underside drawn)
    lo = t.reshape(-1, 3).min(0) - VX; S = np.ceil((t.reshape(-1, 3).max(0) - lo) / VX).astype(np.int64) + 3; nm = len(M); acc = []; buf = 0
    for P, I in chunks(t, VX * .55):
        g = np.floor((P - lo) / VX).astype(np.int64); acc.append(np.unique(((g[:, 0] * S[1] + g[:, 1]) * S[2] + g[:, 2]) * nm + own[I])); buf += len(acc[-1])
        if buf > 30_000_000: acc = [np.unique(np.concatenate(acc))]; buf = len(acc[0])
    A = np.unique(np.concatenate(acc)); del acc; key, om = A // nm, (A % nm).astype(np.int32); U, inv = np.unique(key, return_inverse=True); lab = np.arange(len(U)); rows, cols = [], []
    for dx in (0, 1):
        for dy in (-1, 0, 1):
            for dz in (-1, 0, 1):
                k = (dx * S[1] + dy) * S[2] + dz
                if k <= 0: continue
                q = np.searchsorted(U, U + k); q[q == len(U)] = 0; ok = U[q] == U + k; rows.append(np.nonzero(ok)[0].astype(np.int32)); cols.append(q[ok].astype(np.int32))
    r, c = np.concatenate(rows), np.concatenate(cols); n, lab = connected_components(coo_matrix((np.ones(len(r), np.int8), (r, c)), shape=(len(U), len(U))), directed=False); del r, c, rows, cols; lp = lab[inv]
    am = np.array([anchor(m) for m in M]); anc = np.zeros(n, bool); anc[big_enough(lp, key, S, VX, np.unique(lp[am[om]]))] = True; z = ~anc[lp]; lp, om, key = lp[z], om[z], key[z]; out = []; o = np.argsort(lp, kind="stable"); cut = np.nonzero(np.diff(lp[o]))[0] + 1
    for s in np.split(o, cut) if len(o) else []:
        q = np.stack([key[s] // (S[1] * S[2]), key[s] // S[2] % S[1], key[s] % S[2]], 1) * VX + lo; a, b = q.min(0), q.max(0) + VX
        if (b - a).max() < .05: continue
        ms = np.unique(om[s]); out.append(dict(parts=sorted({M[i]["part"] for i in ms}), mats=sorted({M[i]["mat"] for i in ms}), moving=sorted({M[i]["move"] for i in ms if M[i]["move"]}), centre=[round(float(v), 2) for v in (a + b) / 2], size=[round(float(v), 2) for v in b - a]))
    return out
def big_enough(lp, key, S, VX, cand):                                     # E-524: a loose piece named after the shell is no anchor; only a lump at least 1 m long in two directions is
    o = np.argsort(lp, kind="stable"); st = np.nonzero(np.r_[True, np.diff(lp[o]) > 0])[0]; ids = lp[o][st]; k = key[o]; ext = []
    for q in (k // (S[1] * S[2]), k // S[2] % S[1], k % S[2]): ext.append((np.maximum.reduceat(q, st) - np.minimum.reduceat(q, st) + 1) * VX)
    ok = np.sort(np.stack(ext, 1), 1)[:, 1] >= 1.0; return np.intersect1d(ids[ok], cand)
def planes(M, t, own):
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); ln = np.linalg.norm(n, axis=1); ok = ln > 1e-9; n[ok] /= ln[ok, None]; res = {}; mats = [m["mat"] for m in M]; mid = {k: i for i, k in enumerate(sorted(set(mats)))}; mm = np.array([mid[m] for m in mats]); clear = np.array([m.endswith("~") for m in mats])
    for ax in range(3):
        s = np.nonzero(ok & (np.abs(n[:, ax]) > .9998) & ~clear[own])[0]
        if not len(s): continue
        o = [q for q in range(3) if q != ax]; T = t[s]; A, B, C = T[:, 0][:, o], T[:, 1][:, o], T[:, 2][:, o]; h = .02; lo = np.ceil(np.minimum(np.minimum(A, B), C) / h - .5).astype(int); hi = np.floor(np.maximum(np.maximum(A, B), C) / h - .5).astype(int); w = hi - lo + 1; good = (w > 0).all(1); E = []
        big = np.nonzero(good)[0]; num = w[:, 0] * w[:, 1]; cum = 0; batch = []
        def flush(bt):
            if not bt: return
            bt = np.array(bt); rep = np.repeat(bt, num[bt]); off = np.arange(len(rep)) - np.repeat(np.cumsum(num[bt]) - num[bt], num[bt]); iu, iv = lo[rep, 0] + off // w[rep, 1], lo[rep, 1] + off % w[rep, 1]; p = np.stack([(iu + .5) * h, (iv + .5) * h], 1); a, b, c = A[rep], B[rep], C[rep]
            cr = lambda p0, p1: (p1[:, 0] - p0[:, 0]) * (p[:, 1] - p0[:, 1]) - (p1[:, 1] - p0[:, 1]) * (p[:, 0] - p0[:, 0]); d0, d1, d2 = cr(a, b), cr(b, c), cr(c, a); q = ((d0 >= 0) & (d1 >= 0) & (d2 >= 0)) | ((d0 <= 0) & (d1 <= 0) & (d2 <= 0)); r = rep[q]; E.append(np.stack([iu[q].astype(np.int64) * 200003 + iv[q], r], 1))
        for i in big:
            batch.append(i); cum += num[i]
            if cum > 3_000_000: flush(batch); batch, cum = [], 0
        flush(batch); E = np.concatenate(E); cell, tr = E[:, 0], s[E[:, 1]]; pos = t[tr, 0, ax]; sg = np.sign(n[tr, ax]); od = np.lexsort((pos, cell)); cell, tr, pos, sg = cell[od], tr[od], pos[od], sg[od]
        N = len(cell)
        for step in range(1, 7):                                          # pairs in the same column, close in height
            i = np.arange(N - step); j = i + step; q = (cell[i] == cell[j]) & (pos[j] - pos[i] <= .003) & (sg[i] == sg[j]) & (mm[own[tr[i]]] != mm[own[tr[j]]]); i, j = i[q], j[q]
            for f in (1, -1):                                             # which way the pair looks, and what is in front of it
                z = sg[i] == f; a, b = (j[z], i[z]) if f > 0 else (i[z], j[z]); k = a + f; go = np.ones(len(a), bool); seen = np.ones(len(a), bool)
                for _ in range(8):
                    v = go & (k >= 0) & (k < N); v[v] &= cell[k[v]] == cell[a[v]]; near = v.copy(); near[near] = np.abs(pos[k[near]] - pos[a[near]]) <= .003; stop = v & ~near; seen[stop] &= ~((sg[k[stop]] == f) | (np.abs(pos[k[stop]] - pos[a[stop]]) < .02)); go = near; k = k + f
                for x, y in zip(a[seen], b[seen]): key = (M[own[tr[x]]]["part"], M[own[tr[x]]]["mat"], M[own[tr[y]]]["part"], M[own[tr[y]]]["mat"], "xyz"[ax] + ("+" if f > 0 else "-"), M[own[tr[x]]]["move"] or M[own[tr[y]]]["move"]); r = res.setdefault(key, [0, []]); r[0] += 1; len(r[1]) < 400 and r[1].append(t[tr[x], 0])
    return [dict(a=k[:2], b=k[2:4], faces=k[4], moving=k[5], cm2=int(v[0]) * 4, at=[round(float(q), 2) for q in np.median(np.array(v[1]), axis=0)]) for k, v in sorted(res.items(), key=lambda e: -e[1][0]) if v[0] >= 5]
def islands(t, tag=None):                                                            # groups of triangles that share corners
    v = np.round(t.reshape(-1, 3) * 1e4).astype(np.int64); v = v if tag is None else np.column_stack([v, np.repeat(tag, 3)]); _, iv = np.unique(v, axis=0, return_inverse=True); iv = iv.reshape(-1, 3); r = np.concatenate([iv[:, 0], iv[:, 1]]); c = np.concatenate([iv[:, 1], iv[:, 2]]); m = iv.max() + 1; _, lab = connected_components(coo_matrix((np.ones(len(r), np.int8), (r, c)), shape=(m, m)), directed=False); return lab[iv[:, 0]]
def hulls(t, tag=None):
    lab = islands(t, tag); o = np.argsort(lab, kind="stable"); cut = np.nonzero(np.diff(lab[o]))[0] + 1; H = []
    for g in np.split(o, cut):
        q = t[g].reshape(-1, 3); e = q.max(0) - q.min(0)
        if (e < 1e-5).any(): continue
        try: h = ConvexHull(q)
        except Exception: continue
        vol = abs(np.einsum("ij,ij->i", t[g][:, 0], np.cross(t[g][:, 1], t[g][:, 2])).sum() / 6); H.append((h.equations, q.min(0), q.max(0), vol > .93 * h.volume, g))
    return H
def robot(M, poses, t, own):
    mv = np.array([m["move"] for m in M]); area = (np.abs(t[:, :, 2]).min(1) < 1.7) & (t[:, :, 1].max(1) > -.02); st = (mv[own] == "") & area; ts, os_ = t[st], own[st]; X = []
    for p, i in chunks(ts, .012): z = (np.abs(p[:, 2]) < 1.65) & (p[:, 1] > .1) & (p[:, 1] < 3.4); X.append((p[z].astype(np.float32), i[z].astype(np.int32)))
    SP, SI = np.concatenate([x[0] for x in X]), np.concatenate([x[1] for x in X]); del X; pc = np.concatenate([np.arange(m['n']) // (m['n'] // m['inst']) for m in M]); SH = [h for h in hulls(ts, (own * 100000 + pc)[st]) if h[3]]; log("static points", len(SP), "solids", len(SH)); K = sorted(poses, key=int); A = lambda f: np.array([f(poses[k]) for k in K], float); hits = {}
    br = A(lambda p: p[0]); ca = br + A(lambda p: p[1]); ar = ca + A(lambda p: p[2]); ty = A(lambda p: p[3]); ns = len(poses["0"][4]); sg = [ca + A(lambda p: p[4][q]) for q in range(ns)]
    for i, m in enumerate(M):
        if not m["move"]: continue
        track = sg[m["stage"]] if m.get("stage") is not None else dict(bridge=br, carriage=ca, arm=ar, tray=ty)[m["move"]]; track = track - track[0]; u, first = np.unique(np.round(track, 4), axis=0, return_index=True); mt = t[own == i]
        for eq, lo, hi, cv, tri in hulls(mt):
            a0, b0 = lo + track.min(0), hi + track.max(0); sub = np.nonzero(((SP > a0) & (SP < b0)).all(1))[0]; near = [h for h in SH if (a0 < h[2] - .005).all() and (b0 > h[1] + .005).all()]
            if not len(sub) and not near: continue
            pts, _ = sample(mt[tri], .012); worst = {}
            for k in first:
                sh = track[k]; q = SP[sub] - sh; z = ((q > lo) & (q < hi)).all(1)
                if z.any():
                    dep = -(q[z] @ eq[:, :3].T + eq[:, 3]).max(1)
                    for e in np.nonzero(dep > .005)[0]: j = sub[np.nonzero(z)[0][e]]; kk = M[os_[SI[j]]]; key = (kk["part"], kk["mat"]); worst[key] = max(worst.get(key, (0,)), (round(float(dep[e]), 3), int(K[k]), [round(float(v), 2) for v in SP[j]]))
                for eq2, l2, h2, _, tr2 in near:
                    if (lo + sh < h2 - .005).all() and (hi + sh > l2 + .005).all():
                        dep = -((pts + sh) @ eq2[:, :3].T + eq2[:, 3]).max(1); x = dep.argmax()
                        if dep[x] > .005: kk = M[os_[tr2[0]]]; key = (kk["part"], kk["mat"]); worst[key] = max(worst.get(key, (0,)), (round(float(dep[x]), 3), int(K[k]), [round(float(v), 2) for v in (pts + sh)[x]]))
            for key, v in worst.items(): kk = (m["move"], m["mat"]) + key; hits[kk] = max(hits.get(kk, (0,)), v)
    return [dict(mover=k[0], mover_mat=k[1], hits=k[2], mat=k[3], deep_m=v[0], at_s=v[1] / 10, where=v[2]) for k, v in sorted(hits.items(), key=lambda e: -e[1][0])]
import time, resource
def log(*a): print(*a, round(time.time() - T0), 's', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024, 'MB', flush=True)
T0 = time.time()
def main():
    out = {}
    for w in ONLY or ("G1", "G2", "G3", "G4", "C1", "SP", "OUT"):
        M, poses, t, own = load(w); anchor = {"G": lambda m: m["part"] == "SHL-Gn", "C": lambda m: m["part"] == "SHL-C1", "S": lambda m: m["part"] == "SHL-SP", "O": lambda m: m["part"] in ("", "GROUND") and m["mat"].startswith("own") and m["n"] > 3000}[w[0]]
        if w == "OUT": far = np.maximum(np.abs(t[:, :, 0] - 13).max(1), np.abs(t[:, :, 2]).max(1)); gnd = np.isin(own, [i for i, m in enumerate(M) if anchor(m) and np.ptp(t[own == i].reshape(-1, 3), 0)[[0, 2]].min() > 1000 and np.linalg.norm(t[own == i][:, 1] - t[own == i][:, 0], axis=1).max() > 20]); z = (far < np.where(gnd, 115, 95)) & (np.abs(t[:, :, 1]).max(1) < 60); t, own = t[z], own[z]   # E-524: the ground is kept 20 m further out than what stands on it
        o = out[w] = dict(floating=floating(w, M, t, own, anchor) if 'nofloat' not in SKIP else []); log(w, 'floating', len(o['floating'])); o['planes'] = planes(M, t, own); log(w, 'planes', len(o['planes']))
        if poses: o["robot"] = robot(M, poses, t, own)
        log(w, "robot", len(o.get("robot", []))); json.dump(out, open(OUTF, "w"), indent=1)
main()
