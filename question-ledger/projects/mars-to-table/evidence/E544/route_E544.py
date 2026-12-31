"""E-544, E-545: a router on a grid. It proposes; check_E544.py decides. Fewest metres, each bend costs as much as BEND metres. AI safety gate not yet passed; human review required (DR-25)."""
import numpy as np, numba as nb
from scipy.ndimage import distance_transform_edt as edt
@nb.njit(cache=True)
def _go(free, src, goal, c, bend, near, hx, hy, hz):
    nx, ny, nz = free.shape; N = nx * ny * nz; D = np.full((N, 7), np.float32(1e9)); PR = np.full((N, 7), np.int8(-1)); st = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]])
    cap = 1 << 16; hk = np.empty(cap, np.float32); hv = np.empty(cap, np.int64); n = 0
    def h(i, j, k): return c * (max(hx[0] - i, 0, i - hx[1]) + max(hy[0] - j, 0, j - hy[1]) + max(hz[0] - k, 0, k - hz[1]))
    for q in range(len(src)):
        i, j, k = src[q]; u = (i * ny + j) * nz + k; D[u, 6] = 0; f = h(i, j, k)
        if n == cap: hk = np.concatenate((hk, np.empty(cap, np.float32))); hv = np.concatenate((hv, np.empty(cap, np.int64))); cap *= 2
        p = n; n += 1
        while p > 0 and hk[(p - 1) >> 1] > f: hk[p] = hk[(p - 1) >> 1]; hv[p] = hv[(p - 1) >> 1]; p = (p - 1) >> 1
        hk[p] = f; hv[p] = u * 7 + 6
    while n > 0:
        v = hv[0]; f0 = hk[0]; n -= 1; a = hk[n]; b = hv[n]; p = 0
        while True:
            q = 2 * p + 1
            if q >= n: break
            if q + 1 < n and hk[q + 1] < hk[q]: q += 1
            if hk[q] >= a: break
            hk[p] = hk[q]; hv[p] = hv[q]; p = q
        hk[p] = a; hv[p] = b
        u = v // 7; d = v % 7; i = u // (ny * nz); j = (u // nz) % ny; k = u % nz; g = D[u, d]
        if f0 > g + h(i, j, k) + 1e-4: continue
        if goal[i, j, k]: return D, PR, v
        for e in range(6):
            if d < 6 and (e ^ 1) == d: continue
            x, y, z = i + st[e, 0], j + st[e, 1], k + st[e, 2]
            if x < 0 or y < 0 or z < 0 or x >= nx or y >= ny or z >= nz or not free[x, y, z]: continue
            w = g + c * (1 + near[x, y, z]) + (bend if d < 6 and e != d else 0.0); r = (x * ny + y) * nz + z
            if w < D[r, e] - 1e-6:
                D[r, e] = w; PR[r, e] = d; f = w + h(x, y, z)
                if n == cap: hk = np.concatenate((hk, np.empty(cap, np.float32))); hv = np.concatenate((hv, np.empty(cap, np.int64))); cap *= 2
                p = n; n += 1
                while p > 0 and hk[(p - 1) >> 1] > f: hk[p] = hk[(p - 1) >> 1]; hv[p] = hv[(p - 1) >> 1]; p = (p - 1) >> 1
                hk[p] = f; hv[p] = r * 7 + e
    return D, PR, np.int64(-1)
class Grid:
    def __init__(s, lo, hi, c, P, keep=()):   # P: points of everything that is there; keep: functions that say where nothing may go
        s.lo = np.array(lo, float); s.c = c; s.n = np.ceil((np.array(hi) - s.lo) / c).astype(int) + 1; s.occ = np.zeros(s.n, bool); s.add(P); g = [s.lo[a] + np.arange(s.n[a]) * c for a in range(3)]; s.X = np.meshgrid(*g, indexing="ij"); s.wall = np.zeros(s.n, bool)
        for f in keep: s.wall |= f(*s.X)
        s.e = None; s.slow = None
    def add(s, P): i = np.rint((P - s.lo) / s.c).astype(int); k = ((i >= 0) & (i < s.n)).all(1); s.occ[tuple(i[k].T)] = True; s.e = None
    def cell(s, p): return np.rint((np.array(p) - s.lo) / s.c).astype(int)
    def route(s, src, goal, R, gap=.012, bend=.25, clear=()):
        """src: list of points; goal: list of points; R: radius; clear: [(point, radius)] places where the pipe may touch, at its two ends"""
        if s.e is None: s.e = edt(~s.occ) * s.c
        ok = (s.e >= R + gap + .3 * s.c) & ~s.wall
        for p, r in clear: ok |= (sum((s.X[a] - p[a]) ** 2 for a in range(3)) < r * r)
        G = np.zeros(s.n, bool)
        for p in goal:
            q = s.cell(p)
            if ((q >= 0) & (q < s.n)).all(): G[tuple(q)] = True
        S = [tuple(q) for q in (s.cell(p) for p in src) if ((q >= 0) & (q < s.n)).all() and ok[tuple(q)]]
        if not S or not (G & ok).any(): return None, ("start shut" if not S else "end shut")
        k = np.argwhere(G & ok); near = (np.where(s.e < R + gap + .05, .15, 0.) + (0 if s.slow is None else 6. * s.slow)).astype(np.float32); D, PR, v = _go(ok, np.array(S, np.int64), G & ok, s.c, bend, near, *[np.array([k[:, a].min(), k[:, a].max()]) for a in range(3)])
        if v < 0: return None, "no way"
        st = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]; ny, nz = s.n[1], s.n[2]; o = []; u, d = int(v) // 7, int(v) % 7
        while True:
            i, j, k = u // (ny * nz), (u // nz) % ny, u % nz; o.append((i, j, k))
            if d == 6: break
            pd = int(PR[u, d]); i -= st[d][0]; j -= st[d][1]; k -= st[d][2]; u = (i * ny + j) * nz + k; d = pd
        o = o[::-1]; q = [o[0]] + [b for a, b, e in zip(o, o[1:], o[2:]) if tuple(np.subtract(b, a)) != tuple(np.subtract(e, b))] + ([o[-1]] if len(o) > 1 else []); return (s.lo + np.array(q) * s.c), "ok"
