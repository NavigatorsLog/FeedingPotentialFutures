"""E-558 A5: does everything in a space hang together? Points at most 6 mm apart, cells of 8 mm, pieces in cells that touch belong together. Lists what is not connected with the shell.
python3 floats.py DUMP SPACE OUT.json [skip a part, to plant a fault]   AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, numpy as np
sys.path.insert(0, "/home/claude/e544w"); from lib544 import pts, halve, world, VES
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
D, sp, outp = sys.argv[1:4]; skip = sys.argv[4:]; C = .008 if sp == "SP" else .016; T = np.load(f"{D}/{sp}.npy", mmap_mode="r"); J = json.load(open(f"{D}/{sp}.json")); i = 0; K = []; W = []; names = []
for m in J["meshes"]:
    t = np.asarray(T[i:i + m["n"]], float); i += m["n"]; k = (m["part"] or "?") + ("*" if m["move"] else "")
    if any(k.startswith(s) for s in skip): continue
    if sp == "SP": t = t[(abs(t[:, :, 2]).min(1) < 2.05) & (t[:, :, 0].max(1) > -1.8) & (t[:, :, 0].min(1) < 27.5)]
    if not len(t): continue
    if k not in names: names.append(k)
    for c in (.5, .15): t = halve(t, c)
    got = []
    for ch in np.array_split(t, max(1, len(t) // 6000)): q = np.floor((pts(ch, .75 * C) + 20) / C).astype(np.int64); got.append(np.unique((q[:, 0] * 8192 + q[:, 1]) * 8192 + q[:, 2]))
    q = np.unique(np.concatenate(got)); K.append(q); W.append(np.full(len(q), names.index(k), np.int16))
K = np.concatenate(K); W = np.concatenate(W); U, inv = np.unique(K, return_inverse=True); n = len(U); a = []; b = []
for dx in (0, 1):
    for dy in (-1, 0, 1):
        for dz in (-1, 0, 1):
            o = (dx * 8192 + dy) * 8192 + dz
            if o <= 0: continue
            j = np.searchsorted(U, U + o); j[j == n] = 0; h = np.where(U[j] == U + o)[0]; a.append(h.astype(np.int32)); b.append(j[h].astype(np.int32))
a = np.concatenate(a); b = np.concatenate(b); c, lab = connected_components(coo_matrix((np.ones(len(a), np.int8), (a, b)), shape=(n, n)), directed=False); cnt = np.bincount(lab); main = cnt.argmax(); P = np.stack([U // 8192 // 8192, U // 8192 % 8192, U % 8192], 1) * C - 20 + C / 2; out = []; L = lab[inv]
for l in np.argsort(-cnt):
    if l == main: continue
    m = lab == l; w = np.unique(W[L == l]); p = P[m]; out.append(dict(parts=[names[x] for x in w], cells=int(cnt[l]), lo=p.min(0).round(2).tolist(), hi=p.max(0).round(2).tolist()))
    if len(out) > 400: break
json.dump(dict(space=sp, cells=n, pieces=int(c), apart=out), open(outp, "w"), indent=0); mp = set(names[x] for x in np.unique(W[L == main])); print(sp, "cells", n, "groups", c, "| main group holds", sorted(mp)[:60]); [print("  ", o) for o in out[:int(40)]]
