"""E-550: drains in low gravity, flows, speeds, dew point. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
I = json.load(open("/home/claude/e550w/inputs_E550.json")); v = lambda k: I[k]["v"]; O = {}
def half(d, S, g): A = math.pi / 8 * d * d; R = d / 4; return A / v("manning_n") * math.sqrt(g / 9.81) * R ** (2 / 3) * math.sqrt(S) * 1000   # L/s; Manning's n holds the Earth's gravity, so the flow goes with the root of g
sizes = [38.1, 50.8]; O["drain_half_full_L_s"] = {str(od): {w: {str(S): round(half((od - 2 * v("branch_wall_mm")) / 1e3, S, g), 3) for S in (v("drain_slope"), .04, .06, .08)} for w, g in v("gravity").items()} for od in sizes}
O["need_L_s"] = v("drain_peak_L_s"); O["least_slope"] = {str(od): {w: round((v("drain_peak_L_s") / half((od - 2 * v("branch_wall_mm")) / 1e3, 1, g)) ** 2, 4) for w, g in v("gravity").items()} for od in sizes}
A = math.pi / 4 * ((v("branch_od_mm") - 2 * v("branch_wall_mm")) / 1e3) ** 2; f = {}
for loop, cp in (("habitat loop", v("cp_water")), ("emergency loop", v("cp_glycol"))):
    f[loop] = [dict(piece=i + 1, units=n, kg_s_each=round(q * 1000 / cp / v("coil_rise_K"), 4), speed_all_in_one=round(n * q / cp / v("coil_rise_K") / A, 2)) for i, (n, q) in enumerate(zip(v("coils")[loop], v("coil_kW")))]
O["flows"] = f; O["habitat main more, %"] = round(sum(x["units"] * x["kg_s_each"] for x in f["habitat loop"]) / 13.1 * 100, 1)
def dew(T, RH): a, b = 17.62, 243.12; g = math.log(RH / 100) + a * T / (b + T); return b * g / (a - g)
O["dew"] = dict(at_limits=round(dew(v("cabin")["T_most"], v("cabin")["RH_most"]), 1), at_22_50=round(dew(22, 50), 1), coil=v("cabin")["coil_water"], RH_at_27_that_drips=next(r for r in range(30, 90) if dew(27, r) > 17))
json.dump(O, open("sums_E550.json", "w"), indent=1); print(json.dumps(O, indent=0).replace("\n", " "))
