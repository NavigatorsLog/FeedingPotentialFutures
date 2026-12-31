"""E-544, E-545: metres and kilograms beside what mass register v1.18 already holds (E-512 for ducts, E-529 for pipes, E-505 for trays). python3 weigh_E544.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, numpy as np
P = json.load(open("places_E544.json")); L = lambda t: float(sum(np.linalg.norm(np.subtract(b, a)) for a, b in zip(t["pts"], t["pts"][1:]))); T = P["things"]
fam = {"W": ("W-",), "WW": ("WW-",), "NSR": ("NS-",), "CO2": ("CO2-",), "EM": ("CW-EM",), "CD fan coil": ("CD-",)}; m = {}
for t in T:
    if t.get("kind") != "pipe": continue
    k = t["id"]; f = "EM" if k.startswith("CW-EM") or k.endswith(("-13", "-14")) else "CW headers" if k.startswith("CW-SP") else "CW branches" if k.startswith("CW-") else next(a for a, b in fam.items() if k.startswith(b)); m.setdefault(f, {}); m[f][round(t["d"] * 1000, 1)] = m[f].get(round(t["d"] * 1000, 1), 0) + L(t)
had = {"W": 110, "WW": 45, "NSR": 60, "CO2": 110, "EM": 110, "CW headers": 56, "CW branches": 0, "CD fan coil": 0}; dens = {"W": 8000, "WW": 8000, "CO2": 8000, "CD fan coil": 8000}; out = {"m": {k: {str(a): round(b, 1) for a, b in v.items()} for k, v in m.items()}, "had_m": had}; add = water = 0
for f, v in m.items():
    tot = sum(v.values()); d = sum(a * b for a, b in v.items()) / tot; kgm = math.pi * d / 1000 * (.71 if d < 60 else .89) / 1000 * dens.get(f, 4510) * 1.15; more = tot - had[f]; add += more * kgm; w = 0 if f == "CO2" else math.pi / 4 * ((d - 1.6) / 1000) ** 2 * 1000; water += more * w; out.setdefault("rows", []).append([f, round(tot, 1), had[f], round(more * kgm, 1), round(more * w, 1)])
R = json.load(open("results_E544.json")); d_m2 = sum(L(t) * (math.pi * t["d"] if "d" in t else 2 * (t["w"] + t["h"])) for t in T if t.get("kind") == "duct" or t["id"][-1] in "xt" and t["shape"] == "flat"); out["ducts_m2"] = round(d_m2, 1); out["ducts_had_m2"] = "60 for the commons, hoods and corridor together (E-505)"
duct = [max(0, d_m2 - 60) * .64e-3 * 2680 * 1.15, d_m2 * .64e-3 * 2680 * 1.30]; valves = [18 * 1.0 + 18 * .5, 18 * 5 + 18 * 2 + 5]; tray = [R["m"]["trays"] * 10.24 / 3 * 2700 / 7850 * (.8 * 1.5) - 104.4 * 10.24 / 3 * 2700 / 7850 * .8, 0]; foam = 25; coil = [60, 140]; tank = [15, 25]
out["add_kg"] = {"pipes": round(add), "water in them": round(water), "ducts": [round(x) for x in duct], "valves and dampers beyond the 1 to 4 kg each in M-42": [round(x) for x in valves], "foam": foam, "fan coil (17 kW, 8,600 m3/h) [CL]": coil, "waste tank 200 L [CL]": tank}
lo = add + duct[0] + valves[0] + foam + coil[0] + tank[0]; hi = add + duct[1] + valves[1] + foam + coil[1] + tank[1]; out["M-56_t"] = [round(lo / 1000, 2), round(hi / 1000, 2)]; out["water_t"] = round(water / 1000, 2)
# cables: my way beside the route on D-205 (which has 5 m inside the room and 20% slack)
at = {"MDP": 2.2, "ESB-01": 6.5, "ESB-02": 23.9}; X = {"C1": 4.35, "G1": 4.35, "G2": 13.05, "G3": 13.05, "G4": 21.75}; tail = {t["id"]: L(t) for t in T if t.get("kind") == "cable"}; tap = {t["id"]: t["pts"][0][0] for t in T if t.get("kind") == "cable"}
rt = {"E-G4-02": 24.3, "E-G4-03": 8.6, "E-G3-01": 19.1, "E-G2-03": 19.1, "E-C1-03": 29.5, "E-G1-03": 29.5}; I = json.load(open("inputs_E544.json"))["cables"]["feeders"][0]; out["cable_m"] = {i: [round((abs(tap[f"E-{t}-{'B' if g == 'B' else 'NA'}"] - at[f]) + 1.5 + tail[f"E-{t}-{'B' if g == 'B' else 'NA'}"]) * 1.2, 1), rt[i]] for i, f, t, n, s, g in I if i in rt}
json.dump(out, open("weights_E544.json", "w"), indent=1); print(json.dumps(out, indent=0)[:2600])
