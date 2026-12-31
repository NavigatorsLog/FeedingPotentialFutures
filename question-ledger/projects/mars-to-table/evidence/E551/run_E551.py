"""E-551. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
I = json.load(open("inputs_E551.json")); v = lambda k: I[k]["v"]; IN = .0254; O = {}
def fits(w, h, W, H, g, rnd=False):   # a box w by h in an opening W by H, at any tilt
    if rnd: return math.hypot(w, h) <= W - 2 * g
    W, H = W - 2 * g, H - 2 * g
    return any(w * math.cos(a) + h * math.sin(a) <= W + 1e-9 and w * math.sin(a) + h * math.cos(a) <= H + 1e-9 for a in [math.radians(d / 2) for d in range(181)])
g = v("hand_room_m"); O["loads"] = {n: {k: fits(*s, *o, g, "round" in k) for k, o in v("openings_m").items()} for n, s in v("loads_m").items()}; O["do_not_pass"] = {k: [n for n in O["loads"] if not O["loads"][n][k]] for k in v("openings_m")}
A = lambda inch: math.pi / 4 * (inch * IN) ** 2; F, L = v("full_base"), v("adapter_lines"); E = v("early_base")
air = L["air"][0] * A(L["air"][1]) * v("speeds")["air"] * 3600; cool = L["coolant"][0] * A(L["coolant"][1]) * v("speeds")["water"] * 1000 * v("coolant")["cp"] * v("coolant")["rise_K"] / 1000; pw = v("adapter_power")["cables_a_pole"] * v("adapter_power")["largest_conductor_kcmil"]; ek = sum(E["power_kW"]); ea = ek * 1000 / E["volts"]
def row(need, room, unit): return dict(need=round(need, 1), room=round(room, 1), unit=unit, share=round(room / need, 2), fits=bool(room >= need))
O["lines"] = {"full base": {"air": row(F["air_m3_h"], air, "m3/h"), "cooling": row(F["heat_kW"], cool, "kW"), "power": row(F["conductors_a_pole_500kcmil"] * 500, pw, "kcmil a pole"), "water": row(F["water_kg_d"], L["drinking water"][0] * A(.5) * v("speeds")["water"] * 1e3 * 86400, "kg a day"), "waste water": row(F["waste_L_d"], A(3) * .6 * 1e3 * 86400, "L a day")},
 "early base, 4 people": {"air": row(E["air_m3_h"], air, "m3/h"), "cooling": row(ek, cool, "kW"), "power": row(F["conductors_a_pole_500kcmil"] * 500 * ea / F["power_A"], pw, "kcmil a pole")}}
O["no_line_at_all"] = v("adapter_none"); O["pipe_the_cooling_needs_mm"] = round(math.sqrt(F["heat_kW"] * 1000 / v("coolant")["cp"] / v("coolant")["rise_K"] / 1000 / v("speeds")["water"] * 4 / math.pi) * 1000, 0)
P = v("people"); S = v("stay_days"); O["modules_for"] = {n: {"15 people": math.ceil(P["our crew"] / P[n]), "4 people": math.ceil(P["early crew"] / P[n])} for n in ("MPH", "Common Habitat", "NASA surface habitat")}
O["stay_covers"] = {"MPH": {"Moon": S["MPH"] >= S["our Moon"], "Mars": S["MPH"] >= S["our Mars"]}, "Common Habitat": {"Moon": S["Common Habitat"][1] >= S["our Moon"], "Mars": S["Common Habitat"][1] >= S["our Mars"]}}
r = "docking standard, round"; O["controls"] = {"E-139 again: tray and person yes, supply cart no": fits(*v("loads_m")["grow tray"], .8, .8, g, True) and .53 <= .75 and not O["loads"]["supply cart"][r], "planted cart caught": not fits(1.1, 1.6, *v("openings_m")["NASA port"], g), "a quarter of the air passes": F["air_m3_h"] / 4 <= air}
json.dump(O, open("results_E551.json", "w"), indent=1); print(json.dumps(O, indent=0).replace("\n", " "))
