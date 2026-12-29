"""E-510: 75 mm Mars aerogel with half the freeze water. Usage: python3 run_E510.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
import model_E507 as M
from model_E507 import *
ROOMS = ("G1", "G2", "G3", "G4"); BARE, PAINT, WORN = (.10, .10, .20), (.85, .85, .85), (.60, .60, .60); K = dict(loop=2.); out = {}
TODAY = {r: R6[r]["added_L"] for r in ROOMS}; HALF = {r: round(TODAY[r] / 2) for r in ROOMS}
def panels(n, deep):                                                      # set the panels under the floor
    M.PN, M.PT = n, deep; M.AP = n * (PA - .006) * (PB - .006); M.PE = n * 2 * (PA + PB) * deep
def slip(parts, x):
    up, dn = parts; cov = sum(p[0] for p in up + dn if p[4]); q = []
    for side in (up, dn): q.append([(p[0] * (1 - x / cov), *p[1:]) if p[4] else p for p in side] + [(sum(p[0] for p in side if p[4]) * x / cov, side[0][1], 0, 0, 0)])
    return q
class Cold(M.Soil):
    def __init__(s, U, k, rc, L, sink, dt, n=40):
        a = Plain(U, k, rc, L, sink, 3600., n); a.T = np.full(n, float(sink))
        for _ in range(24 * 14): a.pre(); a.step(20.)
        Plain.__init__(s, U, k, rc, L, sink, dt, n); s.T = a.T
Plain = M.Soil
class Fine(M.Soil):
    def __init__(s, U, k, rc, L, sink, dt, n=80): Plain.__init__(s, U, k, rc, L, sink, dt, n)
def sp(r, soil=True, corner="pess", mm=75): return split("mars", soil, corner, r, mm)
def H(parts, r, w, eps=PAINT, lim="h5", kw=K, cls=None, **more):
    keep = M.Soil; M.Soil = cls or keep
    try: return min(float(hold("mars", *parts, r, eps, water=float(w), Rl=x, **kw, **more)[lim]) for x in (0., .5))      # E-507 A1: the shorter of a bare and an insulating liner
    finally: M.Soil = keep
def leak(parts): return [parts[0] + [(9.2 / A, 1., 0, 0, 0)], parts[1]]
def table(mm, water, eps=PAINT, kw=K):
    o = {}
    for r in ROOMS:
        S = sp(r, True, "pess", mm); w = water[r]
        o[r] = dict(settled=H(S, r, w, eps, kw=kw), freeze=H(S, r, w, eps, "h0", kw=kw), day14=H(S, r, w, eps, kw=kw, cls=Cold), tenth_gone=H(slip(S, .1), r, w, eps, kw=kw), before_soil=H(sp(r, False, "pess", mm), r, w, eps, kw=kw), middle=H(sp(r, True, "mid", mm), r, w, eps, kw=kw))
    return o
two = lambda mm, water, eps=PAINT, kw=K, f=lambda p: p: [min(H(f(sp(r, s, "pess", mm)), r, water[r], eps, kw=kw) for r in ROOMS) for s in (True, False)]
ok = lambda v: v[0] >= 11.51 and v[1] >= 6.12
panels(91, .10); out["today_50mm_all_water"] = T0 = table(50, TODAY); print("today", T0)
out["screen_E507"] = two(75, HALF); out["decoy_50mm_half_water"] = two(50, HALF); print(out["screen_E507"], out["decoy_50mm_half_water"])
out["today_closed_bare"] = two(50, TODAY, BARE, {}); out["today_leak"] = two(50, TODAY, f=leak); out["today_worn"] = two(50, TODAY, WORN)
D = {}
for nm, n, dp in (("a: 91 panels, 50 mm deep", 91, .05), ("b: 46 panels, 100 mm deep", 46, .10)):
    panels(n, dp); t = table(75, HALF); c = two(75, HALF, BARE, {}); m = [min(t[r][k] for r in ROOMS) for k in ("settled", "before_soil")]
    D[nm] = dict(table=t, coldest=m, closed_bare=c, worn=two(75, HALF, WORN), leak=two(75, HALF, f=leak), R1=ok(m), R2=ok(c), R3=all(t[r][k] >= T0[r][k] - .1 for r in ROOMS for k in t[r])); print(nm, D[nm])
a, b = D.values(); pick = (list(D)[0] if a["R1"] and (not b["R1"] or min(x - y for x, y in zip(a["coldest"], b["coldest"])) >= 1.) else list(D)[1] if b["R1"] else None); out["layouts"], out["pick"] = D, pick; print("pick", pick)
panels(*((91, .05) if pick and pick[0] == "a" else (46, .10)))
def least(r):
    for w in range(0, HALF[r] + 1, 100):
        if H(sp(r), r, w) >= 11.51 and H(sp(r, False), r, w) >= 6.12: return w
out["least_L"] = L = {r: least(r) for r in ROOMS}; out["reserve_t"] = round(sum(HALF[r] - L[r] for r in ROOMS) / 1000, 2); print(L, out["reserve_t"])
sm = lambda dt, cls: [H(sp("G2", s), "G2", HALF["G2"], dt=dt, cls=cls) for s in (True, False)]
g = [sm(60., None), sm(30., None), sm(60., Fine)]; out["grid_G2"] = g
# part 3: E-375's published figures
E5 = json.load(open(EV + "/E375/P/e069_heat_out.json"))["results"]["mars_cons_100h"]["options"]["combustion"]["all"]; C5 = json.load(open(EV + "/E375/P/e069_amend_a1_out.json"))["mars_cons_100h"]
h50, h75 = E5[0], E5[1]; g50 = h50["ch4_kg"] + h50["o2_kg"]; kb, ka = [(C5[k] * 1000 - 80) / g50 for k in ("copv_best_earth_gas_t", "copv_average_earth_gas_t")]
gas = h75["P_hold_kW_max_module"] * 4 * 100 * 3600 / 50000 / .85 * 5
out["heater"] = dict(kW_a_room=[round(x["P_hold_kW_max_module"], 2) for x in (h50, h75)], gas_t=[round(g50 / 1000, 3), round(gas / 1000, 3)], composite_t=[[round((80 + k * q) / 1000, 2) for k in (kb, ka)] for q in (g50, gas)], steel_t=[round((80 + 4 * q) / 1000, 2) for q in (g50, gas)], todays_banks_h=round(g50 / gas * 100), check_E375_steel_kg=[round(80 + 4 * g50 - h50["source_kg"], 3), round(80 + 4 * (h75["ch4_kg"] + h75["o2_kg"]) - h75["source_kg"], 3)])
print(out["heater"])
# part 4: E-489's lines
I = json.load(open(EV + "/E489/inputs_E489.json")); R9 = json.load(open(EV + "/E489/results_E489.json"))["totals"]["mars"]["lines"]; p = I["panels"]; new = sum(HALF.values()) / 1000; keep_ = I["added_freeze_t"]
sc = (new / p["for_water_t"]) if pick and pick[0] == "b" else (keep_ / p["for_water_t"]); W_ = "Crop and freeze-protection water beyond NASA's root-zone allowance"
lines = {"M-21 water": (R9[W_], [round(x - (keep_ - new), 2) for x in R9[W_]]), "M-22 panels and UV loop": (R9["Freeze-water panels and UV loop"], [round(p[k] * sc + p["uv_loop_t"], 2) for k in ("film_bag_t", "HDPE_t")]),
         "M-32 heater": (R9["Power-free heater"], [out["heater"]["composite_t"][1][0], out["heater"]["steel_t"][1]]), "M-33 insulation": (R9["Shell insulation"], [round(x + .025 * d * 1836.8 / 1000, 2) for x, d in zip(R9["Shell insulation"], I["insulation"]["aerogel_kg_m3"])])}
net = [round(sum(v[1][i] - v[0][i] for v in lines.values()), 2) for i in (0, 1)]; out["mass"] = dict(lines=lines, water_t=[keep_, round(new, 2)], net_t=net, base_mars_t=[round(251.2 + net[0], 1), round(327.9 + net[1], 1)]); print(out["mass"])
ro, rn = 3.90, 3.925; out["fit"] = dict(outside_m=[2 * ro, 2 * rn], gap_between_rooms_m=[round(1 - .1, 3), round(1 - .15, 3)], soil_ring_pct=round((((rn + .5) ** 2 - rn ** 2) / ((ro + .5) ** 2 - ro ** 2) - 1) * 100, 2), aerogel_m3=[round(1836.8 * .05, 1), round(1836.8 * .075, 1)])
soilface = lambda mm: round(min(-100 + (120.) * (q[4] / q[2]) / (1 / q[1] + q[4] / q[2]) for q in sp("G2", True, "mid", mm)[0] if q[4]), 1); out["soil_against_insulation_C"] = [soilface(50), soilface(75)]; print(out["fit"], out["soil_against_insulation_C"])
out["controls"] = dict(today=abs(min(T0[r]["settled"] for r in ROOMS) - 12.9) <= .1 and abs(min(T0[r]["before_soil"] for r in ROOMS) - 6.2) <= .1, screen=abs(out["screen_E507"][0] - 14.7) <= .1 and abs(out["screen_E507"][1] - 9.1) <= .1, decoy_fails=not ok(out["decoy_50mm_half_water"]), grid=all(abs(x - y) <= .1 for q in g[1:] for x, y in zip(q, g[0])), heater=max(map(abs, out["heater"]["check_E375_steel_kg"])) < 1.)
out["controls"]["all_pass"] = all(out["controls"].values()); print(out["controls"]); json.dump(out, open(sys.argv[1], "w"), indent=1, default=lambda o: o.item())
