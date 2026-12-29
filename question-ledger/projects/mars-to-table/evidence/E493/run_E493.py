"""E-493: insulation over the soil. Usage: python3 run_E493.py out.json"""
import json, sys, os, math
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(H, "../E492")); s = open("run_E492.py", encoding="utf-8").read(); G = {"__file__": os.path.abspath("run_E492.py")}; exec(s[:s.index("gS = ")], G); I2 = G["I"]; os.chdir(H)
J, W, wl, sim, A, r0 = G["J"], G["W"], G["wl"], G["simP"], G["A"], G["r0"]; Ma, Mo = J["mars"], J["moon"]; c = "pess"; b = J["bare"][c]; L = J["soil_m"][c]; RU = J["rules"]; f = 1 - b; TOP, UND = .75, .25
def world(sink): G["SK"] = sink; G["dT"] = 20 - sink
U = lambda mm: Ma["k_ins"] / (mm / 1000) if mm else None
sR = lambda Ui, Uo, k: 1 / ((1 / Ui if Ui else 0) + r0 / k * math.log(1 + L / r0) + (1 / (Uo * (1 + L / r0)) if Uo else 0))
out = {"mars": {}, "moon": {}}; world(-100); k, rc = Ma["soil_k"][c], Ma["soil_rc"][c]; METAL = 3.75; base = A * 110 * U(50) / 1000
def mars(a, o, slip=0.):
    g = f - slip; p = [(b, U(50), 0, 0, 0, None), (g * TOP, U(a), k, rc, L, U(o)), (g * UND, U(a), k, rc, L, None)]
    return p + ([(slip, U(a) or METAL, 0, 0, 0, None)] if slip else [])
for a in (0, 5, 10, 20, 50):
    for o in (0, 10, 20, 30):
        q = A * 110 * (b * U(50) + f * TOP * sR(U(a), U(o), k) + f * UND * sR(U(a), None, k)) / 1000
        r = dict(hold_h=round(sim(W[wl], mars(a, o)), 1), heat_kW=round(q, 2), slip_h=round(sim(W[wl], mars(a, o, RU["slip_share"])), 1), aerogel_t=[round(d * x * (a + o * TOP * (1 + .5 / r0)) / 1e6, 1) for d, x in ((125, 1837), (130, 3069))])
        r["PASS"] = r["hold_h"] >= RU["hold_repair_h"] and q <= base and r["slip_h"] >= RU["slip_h"]; out["mars"][f"{a} in, {o} out"] = r
ok = [(v["aerogel_t"][1], -int(n.split()[0]), n) for n, v in out["mars"].items() if v["PASS"]]; out["mars_pick"] = min(ok)[2] if ok else None
world(-170); k, rc = Mo["soil_k"][c], Mo["soil_rc"][c]; U0 = G["U0"] if "U0" in G else G["U_mli"](0, .5); MET = .9 * 5.67e-8 * (293.15 ** 4 - 103.15 ** 4) / 190
gS = I2["rho"] * I2["g"]; P = dict(crown=gS * I2["crown_m"], side=I2["side_K"] * gS * I2["side_h_m"] / 2, under=(I2["room_t"] * 1000 + W[wl] + I2["rho"] * I2["crown_m"] * I2["width_m"] * I2["length_m"]) * I2["g"] / (I2["strip_m"] * I2["length_m"])); S = I2["share"]
def moon(inner, outer, slip=0.):
    g = f - slip; p = [(b, U0, 0, 0, 0, None)] + [(g * S[x], G["U_mli"](P[x], .5) if inner else None, k, rc, L, U0 if outer and x != "under" else None) for x in S]
    return p + ([(slip, U0 if inner else MET, 0, 0, 0, None)] if slip else [])
for n, i, o in (("under the bags (today)", 1, 0), ("over the bags", 0, 1), ("both", 1, 1)):
    r = dict(hold_h=round(sim(W[wl], moon(i, o)), 1), slip_h=round(sim(W[wl], moon(i, o, RU["slip_share"])), 1), blanket_t=[round(.937 * x * (i + o * TOP * (1 + .5 / r0)) / 1e3, 1) for x in (1837, 3069)]); r["PASS"] = r["hold_h"] >= 100 and r["slip_h"] >= RU["slip_h"]; out["moon"][n] = r
okm = [(v["blanket_t"][1], n) for n, v in out["moon"].items() if v["PASS"]]; out["moon_pick"] = min(okm)[1] if okm else None
R1 = json.load(open("../E491/results_E491.json"))["mars"]["pess"]; R2 = json.load(open("../E492/results_E492.json"))["options"]["pess"]; m = out["mars"]; near = lambda x, y: abs(x / y - 1) < .01 or abs(x - y) <= .1
d = m["0 in, 30 out"]; out["controls"] = dict(E491=near(m["50 in, 0 out"]["hold_h"], R1["50mm"]["hold_h"]) and near(m["0 in, 0 out"]["hold_h"], R1["0mm"]["hold_h"]), E492=near(out["moon"]["under the bags (today)"]["hold_h"], R2["A_bags_on_blanket_h"]) and near(out["moon"]["over the bags"]["hold_h"], R2["B_blanket_outside_h"]), decoy_rejected_by_T3=d["hold_h"] >= RU["hold_repair_h"] and d["heat_kW"] <= base and d["slip_h"] < RU["slip_h"])
out["controls"]["all_pass"] = all(out["controls"].values()); out["bare_metal_moon_W_m2K"] = round(MET, 2); out["heat_limit_kW"] = round(base, 2)
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out))
