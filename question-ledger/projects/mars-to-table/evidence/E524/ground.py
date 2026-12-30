"""E-524: does everything outside stand on the drawn ground? Loose rocks one by one; reactors, landing pad and cable by the height of their lowest points. Usage: python3 ground.py DUMP_DIR OUT.json. AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, numpy as np
D, OUT = sys.argv[1:3]; sys.argv = ['x', D, '/tmp/x.json']; src = open('/home/claude/e524w/sound_E524.py').read(); assert src.rstrip().endswith('main()'); s = {}; exec(src.rstrip()[:-6], s)
M, poses, t, own = s['load']('OUT'); ids = [i for i, m in enumerate(M) if m['part'] in ('', 'GROUND') and m['mat'].startswith('own') and m['n'] > 3000]
far = {i: np.ptp(t[own == i].reshape(-1, 3), 0)[[0, 2]].min() for i in ids}; edge = {i: np.linalg.norm(t[own == i][:, 1] - t[own == i][:, 0], axis=1).max() for i in ids}; g = max(ids, key=lambda i: edge[i]); G = t[own == g]; A, B, C = G[:, 0], G[:, 1], G[:, 2]; d = (B[:, 2] - C[:, 2]) * (A[:, 0] - C[:, 0]) + (C[:, 0] - B[:, 0]) * (A[:, 2] - C[:, 2]); d[d == 0] = 1e-12
print('ground reaches', [round(float(v)) for v in (G[:, :, 0].min(), G[:, :, 0].max(), G[:, :, 2].min(), G[:, :, 2].max())])
def gap(P):
    o = np.full(len(P), np.nan)
    for k, p in enumerate(P):
        u = ((B[:, 2] - C[:, 2]) * (p[0] - C[:, 0]) + (C[:, 0] - B[:, 0]) * (p[2] - C[:, 2])) / d; v = ((C[:, 2] - A[:, 2]) * (p[0] - C[:, 0]) + (A[:, 0] - C[:, 0]) * (p[2] - C[:, 2])) / d; q = np.nonzero((u >= -1e-6) & (v >= -1e-6) & (u + v <= 1 + 1e-6))[0]
        if len(q): o[k] = p[1] - (u[q] * A[q, 1] + v[q] * B[q, 1] + (1 - u[q] - v[q]) * C[q, 1]).max()
    return o
R = {}
for i in ids:
    if i == g: continue
    P = t[own == i].reshape(-1, 108, 3); low = P[np.arange(len(P)), P[:, :, 1].argmin(1)]; q = gap(low); R['rocks'] = dict(n=len(P), in_the_air=int((q > 0).sum()), off_the_ground_sheet=int(np.isnan(q).sum()), worst_gap_m=round(float(np.nanmax(q)), 2))
for part in ('FSP', 'PAD', 'E-FSP'):
    P = t[np.isin(own, [i for i, m in enumerate(M) if m['part'] == part])].reshape(-1, 3)
    if part == 'FSP': c = np.stack([P[:, 0], P[:, 2]], 1); base = np.array([-1280, -2773]); L = []; [L.append(P[np.hypot(c[:, 0] - (base[0] + (k - 1.5) * 26), c[:, 1] - (base[1] + (k - 1.5) * 16)) < 1.2]) for k in range(4)]; low = np.array([x[x[:, 1].argmin()] for x in L])
    elif part == 'PAD': low = P[[P[:, 1].argmin()]]
    else: low = P[::7]
    q = gap(low); R[part] = dict(points=len(low), off_the_ground_sheet=int(np.isnan(q).sum()), highest_low_point_m=None if np.isnan(q).all() else round(float(np.nanmax(q)), 2), share_over_0p5_m=round(float(np.mean(np.nan_to_num(q, nan=9) > .5)), 3))
print(json.dumps(R, indent=1)); json.dump(R, open(OUT, 'w'), indent=1)
