"""E-537 A3: can people get past stair B? python3 way_E537.py INPUTS RESULTS_A1 OUT   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, heapq, numpy as np
from scipy.ndimage import distance_transform_edt as edt
I = json.load(open(sys.argv[1])); R1 = json.load(open(sys.argv[2])); W = .66; H = .01; ZE = I["shape"]["half_len"] - I["shape"]["end_gap"]; CA = I["aisle_m"]["v"] / 2; FD = I["rack"]["front_d"]; HEAD = 1.95; TOP = -I["shape"]["deck_y"]
xs = np.arange(-CA - FD, CA + FD + 1e-9, H); zs = np.arange(-ZE, ZE + 1e-9, H); X, Z = np.meshgrid(xs, zs, indexing="ij")
STAIR = {"A": (.65, -5.38, -4.56), "B": (-.12, 2.62, 3.44)}   # middle, foot, top
def layout(c1, c2): return [(-CA - FD, -CA, -ZE, 2.525), (-CA - FD, -CA, 3.475, ZE), (CA, CA + FD, -4.525, 2.525 - c1), (CA, CA + FD, 3.475 + c2, ZE)]
def study(c1, c2, paths=False):
    rk = layout(c1, c2); no = np.zeros(X.shape, bool)
    for a, b, c, d in rk: no |= (X > a) & (X < b) & (Z > c) & (Z < d)
    for m, f, t in STAIR.values(): no |= (abs(X - m) < .30) & (Z > f) & (Z < f + (t - f) * min(1, (HEAD + .12) / TOP))
    pad = np.pad(~no, 1, constant_values=False); d = edt(pad)[1:-1, 1:-1] * H; feet = {k: (int(np.argmin(abs(xs - m))), int(np.argmin(abs(zs - (f - .36))))) for k, (m, f, t) in STAIR.items()}
    # standing spots: middle of the aisle beside each bay
    spots = [(int(np.argmin(abs(xs - (0 if not (2.3 < z < 3.8) else .62)))), int(np.argmin(abs(zs - z)))) for z in np.arange(-ZE + .4, ZE - .39, .2)]
    out = {}
    for k, s in feet.items():   # widest way (bottleneck) and shortest way at 0.66 m
        w = np.zeros(X.shape); w[s] = d[s]; q = [(-d[s], s)]
        while q:
            v, (i, j) = heapq.heappop(q); v = -v
            if v < w[i, j]: continue
            for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                p, r = i + a, j + b
                if 0 <= p < d.shape[0] and 0 <= r < d.shape[1]:
                    n = min(v, d[p, r])
                    if n > w[p, r]: w[p, r] = n; heapq.heappush(q, (-n, (p, r)))
        out[k] = dict(narrowest_m=round(2 * min(float(w[p]) if d[p] >= 0 else 0 for p in spots), 3))
        if paths:
            L = np.full(X.shape, np.inf); L[s] = 0; q = [(0., s)]
            while q:
                v, (i, j) = heapq.heappop(q)
                if v > L[i, j]: continue
                for a in (-1, 0, 1):
                    for b in (-1, 0, 1):
                        p, r = i + a, j + b
                        if (a or b) and 0 <= p < d.shape[0] and 0 <= r < d.shape[1] and 2 * d[p, r] >= W - .02:
                            n = v + H * (a * a + b * b) ** .5
                            if n < L[p, r]: L[p, r] = n; heapq.heappush(q, (n, (p, r)))
            out[k]["len"] = [float(L[p]) for p in spots]
    return out
ok = lambda o: all(v["narrowest_m"] >= W - .015 for v in o.values())
O = dict(rule_m=W, decoy_A1_layout=study(0, 0)); O["decoy_fails"] = not ok(O["decoy_A1_layout"]); best = None
for tot in np.arange(.2, 2.01, .05):
    c = [(round(c1, 2), round(tot - c1, 2)) for c1 in np.arange(0, tot + 1e-9, .05)]; g = [(p, study(*p)) for p in c]; g = [(p, o) for p, o in g if ok(o)]
    if g: best = max(g, key=lambda q: min(v["narrowest_m"] for v in q[1].values())); break
(c1, c2), o = best; o = study(c1, c2, True); F = R1["food"]; vm = F["front_m3"] / F["front_len_m"]; bm = (F["needed_m3"] - F["front_m3"]) / F["back_used_m"]; front = F["front_m3"] - (c1 + c2) * vm; back = (F["needed_m3"] - front) / bm
near = [min(a, b) for a, b in zip(o["A"].pop("len"), o["B"].pop("len"))]; E = I["escape"]; far = max(near) + .36; toh = R1["way_out"]["stair_to_door_m"]
t = [E["react_s"][i] + far / E["speed_m_s"][i] + TOP / E["climb_m_s"][i] + toh / E["speed_m_s"][i] + E["hatch_s"][i] for i in (0, 1)]
O.update(cuts_m=[c1, c2], right_racks_z=[[-4.525, round(2.525 - c1, 3)], [round(3.475 + c2, 3), ZE]], ways=o, passes=ok(o), front_len_m=F["front_len_m"] - c1 - c2, front_m3=front, back_used_m=back, back_m3_free=F["back_m3"], food_pass=(back * bm <= F["back_m3"]), farthest_walk_m=far, way_out_min=[x / 60 for x in t], way_out_before_min=R1["way_out"]["minutes"], pass_25mm=t[1] / 60 < I["leak_min"]["25 mm"][0], pass_100mm=t[1] / 60 < I["leak_min"]["100 mm"][0])
json.dump(O, open(sys.argv[3], "w"), indent=1, default=float); print(json.dumps(O, default=float))
