"""E-547 and E-548, the sums. Usage: python3 run_E547.py inputs_E547.json results_E547.json. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys
I = json.load(open(sys.argv[1])); V = lambda a, b: I[a][b]["v"]; G = I["g"]; o = {}
# A. the cellar's cover
kg, L = V("cover", "kg"), V("cover", "length_m"); sp, op = V("cover", "spring_Nm"), math.radians(V("cover", "open_deg")); J = kg * L * L / 3; push = V("limits", "guard_push_N"); h = V("cover", "catch_height_m")
b, _, t = V("cover", "post_mm"); W = (b ** 4 - (b - 2 * t) ** 4) / (6 * b); post = push * h * 1000 / W; pin = push * L / h / (math.pi * V("cover", "pin_mm") ** 2 / 4)
A = dict(magnet_alone_lets_go_at_N=round(V("cover", "magnet_N") * h / L), post_MPa=round(post, 1), pin_MPa=round(pin, 1), A1_old=V("cover", "magnet_N") * h / L >= push, A1=post <= V("cover", "post_MPa") and pin <= V("cover", "pin_MPa"), at={})
for n, g in G.items():
    rest = (kg * g * L / 2 + sp) / L; w = lambda s: op / s * 1.5; e = lambda s: .5 * J * w(s) ** 2; fall = kg * g * L / 2 * math.sin(op) + sp * op
    A["at"][n] = dict(rest_on_a_person_N=round(rest, 1), touch_J=round(e(V("cover", "close_s")), 3), one_damper_s=round(V("cover", "close_s") / 2, 1), one_damper_J=round(e(V("cover", "close_s") / 2), 3), both_broken_J=round(fall, 1), A2=rest <= V("limits", "push_on_a_person_N") and e(V("cover", "close_s")) <= V("limits", "edge_J"), A3=V("cover", "close_s") / 2 >= V("limits", "close_min_s") and e(V("cover", "close_s") / 2) <= V("limits", "edge_J"))
A["power_W"] = V("cover", "magnet_W"); o["A cover"] = A
# B. the robot
def need(v): d = V("robot", "decel_m_s2"); T = V("robot", "react_s") + v / d; own = v * V("robot", "react_s") + v * v / 2 / d; return dict(stop_s=round(T, 2), robot_travels_m=round(own, 3), need_m=round(V("robot", "walk_m_s") * T + V("robot", "reach_m") + own, 2))
B = need(V("robot", "speed_m_s")); B["has_today_m"] = V("robot", "curtain_from_area_m"); B["B1_today"] = B["has_today_m"] >= B["need_m"]; B["marked_m"] = math.ceil(B["need_m"] * 10) / 10; B["decoy_2_m_s"] = need(2.)["need_m"]; B["at_quarter_speed"] = need(.125); o["B robot"] = B
# D2. light on the floor of a lane from lamps in a row over its middle, each spreading like a flat source; floor strip 0.4 m either side of the middle
lm, H = V("light", "lamp_lm"), V("light", "lamp_height_m")
def lane(s, n, dead=None):
    xs = [(i + .5) * s for i in range(n)]; X = [k * .1 for k in range(int(n * s / .1) + 1)]; E = [sum(lm / math.pi * H * H / ((x - a) ** 2 + y * y + H * H) ** 2 for i, a in enumerate(xs) if i != dead) for x in X for y in (0, .4)]; return sum(E) / len(E), min(E), max(E)
D = {"tries": []}
for k in range(20, 1, -1):
    s = k / 2; n = max(2, round(13.5 / s)); av, lo, hi = lane(s, n); worst = min(lane(s, n, d)[1] for d in range(n)); ok = av >= V("light", "average_lux") and lo >= V("light", "least_lux") and hi / lo <= V("light", "ratio") and worst >= V("light", "one_lamp_out_lux"); D["tries"].append(dict(spacing_m=s, lamps=n, average=round(av, 1), least=round(lo, 2), ratio=round(hi / lo, 1), one_dead=round(worst, 2), ok=ok))
    if ok: D["spacing_m"] = s; break
lanes = dict(growth=4 * (3 * 13.2 + 2 * 4.3), commons=18 + 6 + 3, cellar=12, corridor=26.4); m = sum(lanes.values()); nl = sum(math.ceil(x / D["spacing_m"]) for x in [13.2] * 12 + [4.3] * 8 + [18, 9, 12, 26.4]); Wh = (nl * lm / V("light", "lamp_lm_W") + m * V("light", "strip_W_m") / 3) * V("light", "minutes") / 60 / V("light", "battery_use")
D.update(way_m=round(m), lamps=nl, power_W=round(nl * lm / V("light", "lamp_lm_W") + m * V("light", "strip_W_m") / 3), battery_Wh=round(Wh), battery_kg=round(Wh / V("light", "battery_Wh_kg"), 1), all_kg=[round(Wh / V("light", "battery_Wh_kg") + nl * .35 + m * .12), round(Wh / V("light", "battery_Wh_kg") + nl * .7 + m * .3)]); o["D light"] = D
# E-548. the lock
r, Ll, p = V("lock", "inner_radius_m"), V("lock", "length_m"), V("lock", "pressure_kPa") * 1e3; need_mm = V("lock", "test_factor") * p * r / (.6 * V("lock", "alloy_MPa") * 1e6) * 1000; vol = math.pi * r * r * Ll; air = p * vol * V("lock", "gas_kg_mol") / 8.314 / V("lock", "temp_K"); skin = (2 * math.pi * r * Ll + 2 * math.pi * r * r) * V("lock", "wall_mm") / 1000 * V("lock", "density"); parts = {k: V("lock", k) for k in ("hatch_kg", "pump_kg", "stairs_kg", "legs_kg")}
rg = V("lock", "ribs_and_joints_factor"); tot = [skin * rg[i] + sum(v[i] for v in parts.values()) for i in (0, 1)]
o["E-548 lock"] = dict(wall_needed_mm=round(need_mm, 2), wall_mm=V("lock", "wall_mm"), S1=V("lock", "wall_mm") >= need_mm, volume_m3=round(vol, 1), air_kg=round(air, 1), lost_each_time_kg=round(air * (1 - V("lock", "air_kept")), 2), door_push_kN=round(p * 1.02 * 2.03 / 1000), skin_kg=round(skin), mass_t=[round(x / 1000, 2) for x in tot])
json.dump(o, open(sys.argv[2], "w"), indent=1); print(json.dumps({k: (v if k != "D light" else {a: b for a, b in v.items() if a != "tries"} | {"last_tries": v["tries"][-3:]}) for k, v in o.items()}, indent=1))
