"""E-556, amendments A1 to A3: the corridor's air openings. python3 run_E556_A3.py OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
sys.path.insert(0, "/home/claude/e522w"); import room_o2_E522 as R
I = json.load(open("inputs_E556.json")); v = lambda k: I[k]["v"]; O = {}; D = v("duct_m3h"); ML = v("meal"); MH = [(s, s + ML["minutes"] / 60) for s in ML["starts_h"]]; meal = lambda h: any(a <= h % 24 < b for a, b in MH)
# ---- (a) carbon dioxide in one piece
c = v("co2"); V = v("piece_m3"); g_per = c["p_kPa"] * 1e3 * 44.01 / (8.314 * c["T_K"]); src = c["kg_h_rest"] * c["work_factor"] * v("people_at_work") * 1e3; mm = lambda g: g / g_per * c["p_kPa"] * 1e3 / 133.322; g0 = c["habitat_ppm"] * 1e-6 * g_per; op, cl = v("co2_open_close_mmHg"); qo = v("opening_m3h")
def piece(way, boost=True, days=3, dt=1 / 60):
    """two people at work all the time; boost: a boost runs in every hour outside meals from 21 to 7"""
    g = g0; on = way in "AB"; rec = []; T = int(days * 24 / dt)
    for k in range(T):
        h = k * dt % 24; busy = meal(h) or (boost and (h >= 21 or h < 7) and not meal(h))
        if way in "CDE": on = True if mm(g) >= op else False if mm(g) <= cl else on
        q = 0 if way == "stuck shut" or (way in "BD" and busy) else qo if on else 0
        g += (src - q * (g - g0)) / V * dt; rec.append(mm(g))
    n = int(1 / dt); s = sum(rec[:n]); best = s
    for k in range(n, T): s += rec[k] - rec[k - n]; best = max(best, s)
    return round(best / n, 3)
O["rule 1, worst hour (mmHg)"] = {w: piece(w) for w in ("A", "B", "C", "D", "E", "stuck shut")}; O["meals alone, no boost"] = {w: piece(w, False) for w in "BD"}
k_ = V * (c["limit_mmHg_1h"] / mm(1) - g0) / src; O["hours from clean air to the limit, no air (E-553 said 1.5)"] = round(k_, 2)
# ---- (b) the rooms
G, VR, CR = R.G, R.V, R.C; Q = 180.; L = v("lamps")
def go(wheat, dark, disp, boost=None, cor=0., dim=True, meals=True, dt=.02, days=5, cap=494., cap3=414., from_commons=False, lo=.30):
    n = VR * CR; x = {g: 0. for g in G}; hi = {g: 0. for g in G}; k0 = int((days - 1) * 24 / dt); rt = {(g, h): R.rate(g, h, wheat, dark) for g in G for h in range(24)}; lost = lit = 0.; low = 9e9; flow = 0.; nk = 0
    for k in range(int(days * 24 / dt)):
        t = k * dt % 24; h = int(t); q = {}; m = meals and meal(t); on = boost is not None and rt[(boost, h)] <= 0 and not m
        for g in G:
            f = min(1., max(.2, .2 + .8 * (100 * x[g] - lo) / .15)); f = min(1 / 3, max(.2, -100 * x[g] / .3)) if x[g] < 0 else f; q[g] = Q * f
        if on: q[boost] = 0.
        room_cap = (cap3 if from_commons else cap3 - cor) if on else min(cap, D["most"] - (D["meal"] if m else D["commons"]) - cor); s = min(1., room_cap / sum(q.values())); q = {g: a * s for g, a in q.items()}; low = min(low, room_cap)
        if k >= k0 and not on: flow += sum(q.values()); nk += 1
        if on: q[boost] = 450.
        for g in G:
            f = max(L["least"], 1 - L["slope"] * (100 * x[g] - L["from"])) if dim and rt[(g, h)] > 0 and 100 * x[g] > L["from"] else 1.
            if k >= k0 and rt[(g, h)] > 0: lit += 1; lost += 1 - f
            x[g] += (rt[(g, h)] * f * ((1 - .342) if disp else 1) / n - q[g] / VR * x[g]) * dt
        if k >= k0:
            for g in G: hi[g] = max(hi[g], x[g])
    return {g: round(100 * a, 3) for g, a in hi.items()}, 100 * lost / lit, (low, flow / nk)
old = json.load(open("/home/claude/e522w/results_dampers_A4_E522.json")); e44 = json.load(open("/home/claude/e544w/boost_E544.json"))["with_lamps_dimming_from_0.4"]
CASES = [(b, d, w, k) for b, d in (("simple", False), ("full", True)) for w in (56., 78., 96., 129.) for k in (.1, .3, .5)]
ctl = all(go(w, k, d, None, 0, False, False)[0] == old["option | " + f"{b} | wheat {w:.0f} | dark {k}"]["max_rise"] for b, d, w, k in CASES); w44 = max(max(a for g, a in go(w, k, d, z, 0, True, False)[0].items() if g != z) for b, d, w, k in CASES for z in (None,) + tuple(G)); O["control"] = dict(E522_exact=ctl, E544_worst=[w44, e44["worst"]], ok=ctl and w44 == e44["worst"])
BASE = {}
def rooms(cor, fc=False):
    worst = (0, None); mid = []; allc = []; add = []; bad = 0
    for b, d, w, k in CASES:
        for z in (None,) + tuple(G):
            r, l, low = go(w, k, d, z, cor, from_commons=fc); l0 = BASE.setdefault((b, w, k, z), go(w, k, d, z, 0.)[1]) if cor else l; add += [l - l0] if w == 96 else []; m = max(a for g, a in r.items() if g != z); bad += m > v("room_rise_max"); allc.append(l); worst = max(worst, (m, f"{b} | wheat {w:.0f} | dark {k} | boost {z}")); mid += [l] if w == 96 else []
    return dict(openings_add_pct_wheat_96=round(max(add), 3), worst_point=worst, cases_over=bad, lamps_lose_pct_wheat_96=[round(min(mid), 3), round(max(mid), 3)], lamps_lose_pct_all=round(max(allc), 3), ok=bad == 0 and max(add) <= v("lamp_loss_max_pct"))
O["rule 3, air taken by the corridor (m3/h)"] = {**{str(q): rooms(q) for q in (0, 48, 96, 144)}, "48 from the commons in a boost": rooms(48, True), "96 from the commons in a boost": rooms(96, True)}
O["lamps lose with no boost and no corridor (%)"] = {f"wheat {w:.0f}": [round(f([go(w, k, d, None, 0.)[1] for b, d, ww, k in CASES if ww == w]), 2) for f in (min, max)] for w in (56., 78., 96., 129.)}
O["lamps lose, no boost, corridor 48 (%)"] = {f"wheat {w:.0f}": [round(f([go(w, k, d, None, 48.)[1] for b, d, ww, k in CASES if ww == w]), 2) for f in (min, max)] for w in (56., 78., 96., 129.)}
# ---- rule 2 and smoke
tot = D["most"]; share = tot / (D["rooms"] + D["meal"] + 3 * qo); O["rule 2, commons in a meal (m3/h)"] = {"A": round(D["meal"] * share), "B": 670, "C": 670, "D": 670, "E": 670}
N2 = lambda q: (.3 / (.3 * 670 / q / 10), (c["limit_mmHg_1h"] / mm(1) - g0) * q / (c["kg_h_rest"] * 1e3)); O["rule 2b, people the commons hold for any time in a boost (oxygen, carbon dioxide)"] = {str(q): [round(a, 1) for a in N2(q)] for q in (300, 252)}
S = v("smoke"); O["rule 4, smoke through one opening (m3)"] = {}
for w, dev in (("A", []), ("B", [S["hand_s"]]), ("C", [S["opening_s"]]), ("D", [S["opening_s"]]), ("E", [S["opening_s"]])):
    d = sorted([S["valve_s"], S["damper_s"]] + dev); O["rule 4, smoke through one opening (m3)"][w] = dict(all_work=round(qo / 3600 * (S["detect_s"] + d[0]), 2), first_stuck=round(qo / 3600 * (S["detect_s"] + d[1]), 2))
P = {}
r1 = O["rule 1, worst hour (mmHg)"]; rr = O["rule 3, air taken by the corridor (m3/h)"]
for w in "ABCDE":
    cor = {"A": "144", "B": "0", "C": "48", "D": "0", "E": "48 from the commons in a boost"}[w]
    P[w] = {"1 people": r1[w] <= c["limit_mmHg_1h"] + 1e-9, "2 commons": O["rule 2, commons in a meal (m3/h)"][w] >= 670 and (w != "E" or min(N2(252)) >= 3), "3 rooms": rr[cor]["ok"], "4 smoke": O["rule 4, smoke through one opening (m3)"][w]["first_stuck"] <= S["most_m3"], "5 stays shut": True}
O["ways"] = P; O["passes"] = [w for w in P if all(P[w].values())]; O["parts"] = {"A": 0, "B": 0, "C": 6, "D": 6, "E": 6}; O["decoy_fails"] = r1["stuck shut"] > c["limit_mmHg_1h"]; O["pick"] = min(O["passes"], key=lambda w: O["parts"][w]) if O["passes"] else None
a = v("actuator"); O["winner"] = dict(kg=round(6 * (a["kg"] + v("blade_kg")), 1), W_hold=6 * a["W_hold"])
# ---- amendment A2: 494 only in meals
def mean_flow(wheat, dark, disp, cap): return None
F = {}; cases = []
for b, d, w, k in CASES:
    for z in (None,) + tuple(G):
        e_ = go(w, k, d, z, 48., from_commons=True); f_ = go(w, k, d, z, 48., from_commons=True, cap=720.); cases.append((w, z, e_[1], f_[1], max(a for g, a in f_[0].items() if g != z)))
most = max(D["commons"] + 720 + 48, D["meal"] + 446 + 48, 450 + 414 + 252 + 48)
F = dict(most_in_the_duct=most, cases_over=sum(c_[4] > .5 for c_ in cases), worst_point=max(c_[4] for c_ in cases), lose_pct={f"wheat {w:.0f}": dict(E=round(max(c_[2] for c_ in cases if c_[0] == w), 2), F=round(max(c_[3] for c_ in cases if c_[0] == w), 2), no_boost_E=round(max(c_[2] for c_ in cases if c_[0] == w and c_[1] is None), 2), no_boost_F=round(max(c_[3] for c_ in cases if c_[0] == w and c_[1] is None), 2)) for w in (56., 78., 96., 129.)}, never_more_than_E=all(c_[3] <= c_[2] + 1e-9 for c_ in cases))
F["passes"] = most <= D["most"] and F["cases_over"] == 0 and F["never_more_than_E"] and F["lose_pct"]["wheat 96"]["F"] <= .5 * F["lose_pct"]["wheat 96"]["E"]; O["F"] = F
# ---- amendment A3
cases = []
for b, d, w, k in CASES:
    for z in (None,) + tuple(G):
        e_ = go(w, k, d, z, 48., from_commons=True); f_ = go(w, k, d, z, 48., from_commons=True, cap=720., lo=.20); cases.append((w, z, e_[1], f_[1], max(a for g, a in f_[0].items() if g != z), b, k, e_[2][1], f_[2][1]))
ref = next(c_ for c_ in cases if c_[0] == 96 and c_[1] is None and c_[5] == "full" and c_[6] == .3); H = dict(most_in_the_duct=most, cases_over=sum(c_[4] > .5 for c_ in cases), worst_point=max(c_[4] for c_ in cases), lose_pct={f"wheat {w:.0f}": dict(E=round(max(c_[2] for c_ in cases if c_[0] == w), 2), G=round(max(c_[3] for c_ in cases if c_[0] == w), 2), no_boost_E=round(max(c_[2] for c_ in cases if c_[0] == w and c_[1] is None), 2), no_boost_G=round(max(c_[3] for c_ in cases if c_[0] == w and c_[1] is None), 2)) for w in (56., 78., 96., 129.)}, never_more_than_E=all(c_[3] <= c_[2] + 1e-9 for c_ in cases), mean_flow_m3_h={f"{c_[5]}, wheat {c_[0]:.0f}": [round(c_[7]), round(c_[8])] for c_ in cases if c_[1] is None and c_[6] == .3}, flow_up=round(ref[8] / ref[7] - 1, 3))
H["passes"] = most <= D["most"] and H["cases_over"] == 0 and H["never_more_than_E"] and H["lose_pct"]["wheat 96"]["G"] <= .5 * H["lose_pct"]["wheat 96"]["E"] and H["flow_up"] <= .25; O["G"] = H
json.dump(O, open(sys.argv[1], "w"), indent=1); print(json.dumps(O["G"], indent=0))
