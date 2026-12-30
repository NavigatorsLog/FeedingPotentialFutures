"""E-525 P1, P1b and P2. Usage: python3 ends.py DUMP_DIR OUT.json [decoy]. AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
import numpy as np
D, OUT = sys.argv[1:3]; DECOY = 'decoy' in sys.argv; TAPS = {'HW-C1', 'SAN-C1', 'HWS-C1'}; REACH = .030; COLS = ['teal', 'orange', 'green', 'blue', 'red', 'yellow', 'purple']; LOOSE = 'loose' in sys.argv; HEAD = 1.90; LAST = .15   # loose: the old model's bends were drawn coarsely, so a pipe's own skin is recognised with more room
SERVES = {'P-CW-Gn': {'P-CW-Gn', 'HX-Gn', 'HX-CW-Gn'}, 'HX-CW-Gn': {'HX-CW-Gn', 'SHL-Gn'}, 'TK-CD-Gn': {'TK-CD-Gn', 'HX-Gn', 'TK-NS-Gn'}, 'P-NS-Gn': {'P-NS-Gn', 'TK-NS-Gn', 'TRY-Gn'}, 'WM-Gn': {'WM-Gn', 'SHL-Gn'}}   # what each line may end at, from D-300, D-320 and D-620
def tri_dist(P, T):   # least distance from each point to any triangle
    a, b, c = T[:, 0], T[:, 1], T[:, 2]; out = np.full(len(P), 9.0)
    ab, ac = b - a, c - a; n = np.cross(ab, ac); nn = (n * n).sum(1)
    for i, p in enumerate(P):
        ap = p - a; d = 9.0
        with np.errstate(all='ignore'):
            v = (np.cross(ap, ac) * n).sum(1) / nn; w = (np.cross(ab, ap) * n).sum(1) / nn; ins = (nn > 1e-16) & (v >= 0) & (w >= 0) & (v + w <= 1)
            if ins.any(): d = min(d, (np.abs((ap * n).sum(1)) / np.sqrt(nn))[ins].min())
            for u, q in ((a, b), (b, c), (c, a)):
                e = q - u; t = np.clip(np.nan_to_num(((p - u) * e).sum(1) / (e * e).sum(1)), 0, 1); d = min(d, np.linalg.norm(p - u - t[:, None] * e, axis=1).min())
        out[i] = d
    return out
import re, os
APP = next((a.split('=')[1] for a in sys.argv if a.startswith('app=')), '/home/claude/e502_walk/src/app.js')   # the page's own list of places to walk
_a = re.search(r'^const AREA = (\{.*?\});', open(APP).read(), re.M)[1]; AREA = json.loads(re.sub(r'(?<=[\[ ,-])\.(?=\d)', '0.', re.sub(r'(\w+):', r'"\1":', _a)))
sys.path.insert(0, '/home/claude/e525w')
src = open('/home/claude/e524w/sound_E524.py').read().rstrip()[:-6]; sv = sys.argv; sys.argv = ['x', D, '/tmp/x.json']; S = {}; exec(src, S); sys.argv = sv
def dense(P): d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(8, int(d[-1] / .01)); return np.stack([np.interp(np.linspace(0, d[-1], n), d, P[:, i]) for i in range(3)], 1)
def own_skin(T, P, rr):   # triangles all of whose corners lie on this pipe's own rings
    a, b = P[:-1], P[1:]; e = b - a; w = np.clip(((T[:, None] - a[None]) * e[None]).sum(2) / np.maximum((e * e).sum(1), 1e-12)[None], 0, 1); dd = np.linalg.norm(T[:, None] - a[None] - w[..., None] * e[None], axis=2).min(1).reshape(-1, 3); return (dd < (rr * 1.25 + .02 if LOOSE else rr * 1.03 + .001)).all(1)
def clash(L, t, own, part, mat):
    global M   # added after the freeze: does a pipe run through anything on its way?
    out = []; lo, hi = t.min(1), t.max(1); y = t[:, :, 1]; plate = (np.ptp(y, axis=1) < .06) & (y.max(1) < .004) & (y.min(1) > -.06)
    for l in L:
        if not l['pipe']: continue
        P0 = np.array(l['pts']); P = dense(P0); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(2, int(d[-1] / .02)); Q = np.stack([np.interp(np.linspace(0, d[-1], n), d, P[:, i]) for i in range(3)], 1); e = np.linspace(0, d[-1], n); Q = Q[(e > .10) & (e < d[-1] - .10)]
        if not len(Q): continue
        k = np.nonzero(((lo < Q.max(0) + .05) & (hi > Q.min(0) - .05)).all(1) & ~plate)[0]; same = (part[own[k]] == l['part']) & (mat[own[k]] == l['mat']); T = t[k[same]].reshape(-1, 3); m = np.zeros(len(k), bool)
        if len(T): m[np.nonzero(same)[0]] = own_skin(T, P0, l['r'])
        k = k[~m]; seen = {}
        for q in Q:
            z = k[((lo[k] < q + l['r']) & (hi[k] > q - l['r'])).all(1)]
            if len(z):
                g = tri_dist(q[None], t[z])[0]
                if g < l['r'] - .002: c = z[np.argmin([tri_dist(q[None], t[[a]])[0] for a in z])]; seen.setdefault((M[own[c]]['part'], M[own[c]]['mat']), [round(float(v), 2) for v in q])
        out += [dict(pipe=l['part'], mat=l['mat'], through=a, at=v, joint=a[0] == l['part']) for a, v in seen.items()]
    return out
R = {}
for w in ('G1', 'G2', 'G3', 'G4', 'C1', 'SP', 'OUT'):
    J = json.load(open(f'{D}/{w}.json')); M = J['meshes']; t = np.load(f'{D}/{w}.npy').astype(float); own = np.repeat(np.arange(len(M)), [m['n'] for m in M]); part = np.array([m['part'] for m in M]); mat = np.array([m['mat'] for m in M]); fl = .195 if w == 'SP' else 0.
    y = t[:, :, 1]; plate = (np.ptp(y, axis=1) < .002) & (y.max(1) > fl - .06) & (y.max(1) < fl + .004) if w != 'OUT' else np.zeros(len(t), bool); lo, hi = t.min(1), t.max(1); L = J['lines']; r = R[w] = dict(pipes=0, rods=0, P1=[], P1b=[], P2=[])
    if DECOY and w == 'G1': q = next(l for l in L if l['pipe'] and l['part'] == 'WM-Gn'); q = json.loads(json.dumps(q)); q['pts'] = [[1.9, .9 + k * .01, -6.0] for k in range(60)]; q['part'] = 'DECOY'; q['mat'] = 'none'; L.append(q)
    for l in L:
        P0 = np.array(l['pts']); P = dense(P0); r['pipes' if l['pipe'] else 'rods'] += 1; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        for end in (0, 1):
            Q = P[s <= LAST] if end == 0 else P[s >= s[-1] - LAST]; e = P[0] if end == 0 else P[-1]; near = ((lo < Q.max(0) + l['r'] + .3) & (hi > Q.min(0) - l['r'] - .3)).all(1); same = (part[own] == l['part']) & (mat[own] == l['mat']); k = np.nonzero(near)[0]
            # its own skin: triangles of the same part and colour whose corners all lie on this piece
            z = same[k]; T = t[k[z]].reshape(-1, 3); m = np.zeros(len(k), bool)
            if len(T): m[np.nonzero(z)[0]] = own_skin(T, P0, l['r'])
            k = k[~m]
            if l['pipe']: k = k[~plate[k]]; k = k[np.isin(part[own[k]], list(SERVES[l['part']]))] if l['part'] in SERVES else k; k = k[~((part[own[k]] == l['part']) & (mat[own[k]] != l['mat']) & np.isin(mat[own[k]], COLS) & (l['mat'] in COLS))]   # a warm pipe against a cold one is no joint
            d = tri_dist(Q, t[k]) if len(k) else np.full(len(Q), 9.); tip = np.linalg.norm(Q - e, axis=1) <= .035; into = d.min() < .5 * l['r']   # E-525, second version: the very tip must be near a part, or the pipe must run into one; passing something on the way no longer counts
            i = int(np.where(tip, d, 9).argmin()); g = 0. if into else float(d[i] - l['r'])
            if g > REACH and not (l['part'] in TAPS): r['P1' if l['pipe'] else 'P1b'].append(dict(part=l['part'], mat=l['mat'], r=l['r'], end=[round(float(v), 2) for v in e], other=[round(float(v), 2) for v in (P[-1] if end == 0 else P[0])], gap_mm=round(g * 1000) if g < 5 else None))
    A = AREA.get('G' if w[0] == 'G' else w, []); st = np.array([not m['move'] and not m['part'].startswith(('HT', 'CREW', 'crop')) for m in M]); hit = {}
    for a in A:
        k = np.nonzero(st[own] & (hi[:, 0] > a[0]) & (lo[:, 0] < a[2]) & (hi[:, 2] > a[1]) & (lo[:, 2] < a[3]) & (hi[:, 1] > fl + .02) & (lo[:, 1] < fl + HEAD))[0]
        if not len(k): continue
        for p, i in S['chunks'](t[k], .02):
            z = (p[:, 0] > a[0] + .01) & (p[:, 0] < a[2] - .01) & (p[:, 2] > a[1] + .01) & (p[:, 2] < a[3] - .01) & (p[:, 1] > fl + .02) & (p[:, 1] < fl + HEAD) & (np.abs(p[:, 2]) < (7.95 if w == 'C1' else 8.5 if w[0] == 'G' else 99))   # not the hatch and the wall round it
            for m in np.unique(own[k[i[z]]]): h = p[z][own[k[i[z]]] == m]; key = (M[m]['part'], M[m]['mat']); b = hit.setdefault(key, [h.min(0), h.max(0)]); b[0] = np.minimum(b[0], h.min(0)); b[1] = np.maximum(b[1], h.max(0))
    r['clash'] = clash(L, t, own, part, mat) if w != 'OUT' else []; r['P2'] = [dict(hatch=bool(w != 'SP' and (b[1][2] < -7.95 or b[0][2] > 7.95)), part=k[0], mat=k[1], lo=[round(float(v), 2) for v in b[0]], hi=[round(float(v), 2) for v in b[1]]) for k, b in hit.items()]
    print(w, 'pipes', r['pipes'], 'open ends', len(r['P1']), '| rods', r['rods'], 'open', len(r['P1b']), '| in walkways', sum(not x['hatch'] for x in r['P2']), '| pipes through things', sum(not x['joint'] for x in r['clash']), flush=True)
json.dump(R, open(OUT, 'w'), indent=1)
