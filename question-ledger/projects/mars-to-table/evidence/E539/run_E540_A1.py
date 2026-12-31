"""E-540, amendment A1: a second way to stop smoke. python3 run_E540_A1.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
I = json.load(open("inputs_E540.json")); O = {}
D = [d for d in I["ducts"] if not d[0].startswith("corridor return")] + [["corridor return to the habitat", 1, "DMP-SP-04", "XV-SP-14"]]; I["act_s"]["valve"] = 2   # A1
NEW = {"commons supply A-C1-09": "DMP-C1-03", "commons return A-C1-10": "DMP-C1-05"}   # A1, option D
def closers(opt):
    r = []
    for n, k, smoke, tight in D:
        smoke = NEW.get(n, smoke) if opt == "D" else smoke
        dev = [d for d in (smoke,) if d] + ([tight] if tight and opt != "C" else [])
        r.append(dict(duct=n, count=k, on_smoke=dev, by_hand=bool(tight) and opt != "C", ok=len(dev) >= 2 and (bool(tight) and opt != "C")))
    return r
O["S1"] = {o: dict(rows=closers(o), pass_=all(x["ok"] for x in closers(o)), ducts_with_two=sum(x["count"] for x in closers(o) if len(x["on_smoke"]) >= 2), ducts_with_one=sum(x["count"] for x in closers(o) if len(x["on_smoke"]) == 1), ducts_with_none=sum(x["count"] for x in closers(o) if not x["on_smoke"]), ducts=sum(k for _, k, _, _ in D)) for o in "ABCD"}
q = I["flow_m3_h"]["room"] / 3600; t = I["act_s"]
through = dict(A=q * (t["detect"] + t["valve"]), B=q * (t["detect"] + 2 * t["valve"]), C=q * (t["detect"] + t["crew_by_hand"])); O["S2"] = dict(m3=through, A_share=through["A"] / through["C"], B_share=through["B"] / through["C"], after_detection_only=dict(A=q * t["valve"], B=2 * q * t["valve"], C=q * t["crew_by_hand"]), decoy_leaky_valve_share=1.0)
O["S2"]["pass"] = {k: O["S2"][k + "_share"] <= .1 for k in "AB"}
P = I["room"]["P_kPa"] * 1000; g = I["gamma"]; L = I["leak"]; a = math.pi * L["duct_d_m"] ** 2 / 4; O["S3"] = {}
for room, V0 in I["room"]["m3"].items():
    V = V0 * I["room"]["free"]
    for Q in I["fire_kW"]:
        def run(leaky):
            p = 0.0; out = {}
            for s in range(1, 1801):
                leak = 2 * a * L["m3_s_m2_at_1kPa"] * math.sqrt(max(p, 0) / 1000) if leaky else 0.0
                p += (g - 1) * Q * 1000 / V - g * (P + p) * leak / V
                if s in (60, 120, 300, 600, 1800): out[s] = round(p / 1000, 3)
            return out
        x, y = run(True), run(False); m = I["leave_s"]; O["S3"][f"{room}, {Q} kW"] = dict(dampers_only_kPa=x, tight_valves_kPa=y, more_at_leave=y[m] / x[m] - 1, ok_lever=y[m] <= I["hatch"]["lever_ok_kPa"], extra_at_leave_kPa=y[m] - x[m], ok_10=y[m] / x[m] - 1 <= .1)
O["S3_pass"] = dict(lever=all(v["ok_lever"] for v in O["S3"].values()), ten_percent=all(v["ok_10"] for v in O["S3"].values()))
c = I["crew"]; V = I["room"]["m3"]["commons"] * I["room"]["free"]; kpa_h = c["n"] * c["co2_kg_h_each"] / 0.04401 * 8.314 * 296 / V / 1000; O["S4"] = dict(kPa_per_h=kpa_h, minutes_to_limit=60 * c["limit_kPa"] / kpa_h); O["S4"]["pass"] = O["S4"]["minutes_to_limit"] >= 30
nd = O["S1"]["A"]["ducts"]; O["parts"] = dict(switches=4 + 1 + 3, kg=round((4 + 1 + 3) * I["parts_kg"]["switch and wire per duct pair"], 1), extra_for_B="a position switch on each damper and one more rule in SIS-01")
json.dump(O, open("results_E540_A1.json", "w"), indent=1); print(json.dumps(O, indent=0)[:6000])
