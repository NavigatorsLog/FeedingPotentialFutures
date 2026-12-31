"""E-537: can the cellar be built? python3 run_E537.py E503_DIR OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, importlib.util
import numpy as np
sp = importlib.util.spec_from_file_location("e503", sys.argv[1] + "/run_E503.py"); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E)
I = json.load(open("inputs_E537.json")); O = {}; s = I["shape"]; R, AX = s["liner_r"], s["axis_y"]; sh = lambda x: AX - math.sqrt(R * R - x * x)
# 1 food
ca = I["aisle_m"]["v"] / 2; rk = I["rack"]; top = s["beam_under_y"] - rk["gap_top"]; hf = top - s["deck_y"]; x0 = s["post_x"] + s["post_half"] + .01; hb = top - (sh(x0 + rk["back_d"]) + .03); L = 2 * (s["half_len"] - s["end_gap"]); A, B = I["stairs"]["A"], I["stairs"]["B"]; w = lambda t: t[1] - t[0]
fits = ca + rk["front_d"] <= s["post_x"] - s["post_half"] + 1e-6; lf = (L - w(B)) + (s["half_len"] - s["end_gap"] - A[1] - w(B)); lb = (L - w(B) - 2.1) + (0. - A[1]); vf, vb = lf * rk["front_d"] * hf, lb * rk["back_d"] * hb; need = I["need_m3"]["Mars"] - I["upstairs_m3"]["v"]; back = max(0, need - vf)
S = L / I["nozzles"]["v"]; m = I["mist"]; O["food"] = dict(front_fits=fits, front_len_m=lf, front_h_m=hf, front_m3=vf, back_m3=vb, needed_m3=need, back_used_m=back / (rk["back_d"] * hb), spare_front_share=(vf - need) / need, moon_needed_m3=I["need_m3"]["Moon"] - I["upstairs_m3"]["v"], nozzle_spacing_m=S, shelf_ok=(rk["front_d"] + rk["back_d"]) <= m["shelf_max_share_of_spacing"] * S, nozzle_clear=ca >= m["clear_nozzle_m"] - 1e-9)
O["food"]["pass"] = bool(fits and vf + vb >= need and O["food"]["shelf_ok"] and O["food"]["nozzle_clear"])
# 2 strength: E-503's plane frame, own loads
RC, A0, HC = E.RC, E.A0, E.HC; S45 = E.ring_sec(.0045); beam = E.ibeam(.12, .05, .003, .0015); post = E.tube(.06, .002); FOOD = I["kg_m3"]["v"]
def slice_(loads, cellar, g, xp=(-1.075, 1.075), beam=beam, post=post, NR=240):
    a = math.degrees(math.acos(-A0 / RC)); ang = set(np.round(np.arange(0, 360, 360 / NR), 6)) | {round(a, 6), round(360 - a, 6)}; cx = [x for x, _ in cellar]
    for x in list(xp) + cx: ang |= {round(180 - math.degrees(math.asin(x / RC)), 6) % 360}
    ang = sorted(ang); N = [np.array([RC * math.sin(math.radians(t)), RC * math.cos(math.radians(t))]) for t in ang]; at = {t: i for i, t in enumerate(ang)}; n = len(ang); el = []; F = {}; tot = 0.
    xs = sorted(set([-HC, HC] + [round(max(-HC + .001, min(HC - .001, v)), 4) for l in loads for v in l[:2]] + list(map(float, xp)) + [round(v, 4) for v in np.linspace(-3.4, 3.4, 61)])); ids = []
    for x in xs:
        if abs(x) >= HC - 1e-9: ids.append(at[round(a if x > 0 else 360 - a, 6)])
        else: ids.append(len(N)); N.append(np.array([x, -A0]))
    near = lambda x: ids[int(np.argmin([abs(q - x) for q in xs]))]
    for (i, xa), (j, xb) in zip(zip(ids, xs), zip(ids[1:], xs[1:])):
        mid = (xa + xb) / 2; p = sum(k / (r - l) for l, r, k in loads if l <= mid <= r) * g + 40 * g; el.append((i, j, beam, (0, -p))); tot += p * (xb - xa)      # 40 kg/m2 of floor, pipes and small things [CL]
    F[near(0.)] = np.array([0, -560. * g, 0]); tot += 560 * g; nb = len(el)
    for x, k in cellar: q = at[round(180 - math.degrees(math.asin(x / RC)), 6) % 360]; F[q] = F.get(q, np.zeros(3)) + [0, -k * g, 0]; tot += k * g
    bed = I["bed_half_m"]["v"]; rg = []
    for i in range(n):
        j = (i + 1) % n; mm = (N[i] + N[j]) / 2; d = N[j] - N[i]; l = math.hypot(*d); rg.append((i, j, S45, np.array([0, tot / (2 * bed) * abs(d[0]) / l]) if mm[1] < 0 and abs(mm[0]) <= bed else np.zeros(2)))
    sc = tot / sum(e[3][1] * math.hypot(*(N[e[1]] - N[e[0]])) for e in rg); el += [(i, j, S_, tuple(v * sc)) for i, j, S_, v in rg]; np_ = len(el)
    for x in xp: el.append((near(x), at[round(180 - math.degrees(math.asin(x / RC)), 6) % 360], post, (0, 0)))
    crown, base = at[0.0], min(range(n), key=lambda i: N[i][1]); u, q, _ = E.frame([v.astype(float) for v in N], el, F, [3 * crown, 3 * base, 3 * base + 1]); sg = lambda o, S_: E.SF * (o[0] / S_["A"] + o[1] * S_["c"] / S_["I"])
    fb = np.array([u[3 * i + 1] for i in ids]); pts = [(-HC, fb[0])] + [(x, u[3 * near(x) + 1]) for x in xp] + [(HC, fb[-1])]; sag = np.max(np.abs(fb - np.interp(xs, *zip(*pts)))); span = max(b[0] - a_[0] for a_, b in zip(pts, pts[1:])); P = max([o[0] for o in q[np_:]], default=0.); LP = math.sqrt(RC ** 2 - 1.075 ** 2) - A0
    return dict(beam_MPa=max(sg(o, beam) for o in q[:nb]) / 1e6, ring_MPa=(max(sg(o, S45) for o in q[nb:np_]) + E.PR * E.R / .0045) / 1e6, post_kN=P / 1000, post_ok=bool(E.post_ok(post, P, LP)) if xp else None, sag_mm=1000 * float(sag), sag_limit_mm=1000 * span / 360, load_kN=tot / 1000)
ctl = E.slice_model(S45, beam, post, [-1.075, 1.075], "Earth", "middle"); O["control_E503_beam_MPa"] = ctl["beam_MPa"]; lim = I["limits"]
full = [(-ca, FOOD * hf * rk["front_d"] / 2), (-ca - rk["front_d"], FOOD * hf * rk["front_d"] / 2), (ca, FOOD * hf * rk["front_d"] / 2), (ca + rk["front_d"], FOOD * hf * rk["front_d"] / 2)]; one = full + [(-x0, FOOD * hb * rk["back_d"] / 2), (-x0 - rk["back_d"], FOOD * hb * rk["back_d"] / 2)]
def verdict(r, site): return dict(r, fails=[k for k, b in (("beam", r["beam_MPa"] > lim["beam_MPa"]), ("ring", r["ring_MPa"] > lim["weld_MPa"]), ("post", r["post_ok"] is False), ("sag", site == "Mars" and r["sag_mm"] > r["sag_limit_mm"])) if b])
O["strength"] = {}
for nm, ld in I["slices"].items():
    if nm == "src": continue
    for site, g in (("Earth", 9.81), ("Mars", 3.71), ("Moon", 1.62)):
        for cn, c in (("no cellar", []), ("cellar full", full), ("full, back row on the left", one)): O["strength"][f"{nm} | {site} | {cn}"] = verdict(slice_(ld, c, g), site)
O["decoy_no_posts"] = verdict(slice_(I["slices"]["racks, z -1.7"], full, 9.81, xp=()), "Earth")
# a stronger beam where one is needed: E-503's catalogue, lightest that passes
O["repair"] = {}
for nm, ld in I["slices"].items():
    if nm == "src" or not any(O["strength"][k]["fails"] for k in O["strength"] if k.startswith(nm)): continue
    for b in E.BEAMS:
        if b["h"] > .12 + 1e-9: continue
        rs = [verdict(slice_(ld, one, g, beam=b), s_) for s_, g in (("Earth", 9.81), ("Mars", 3.71))]
        if not any(r["fails"] for r in rs): O["repair"][nm] = dict(beam_mm=[round(1000 * b[k], 1) for k in ("h", "b", "tf", "tw")], kg_m=2700 * b["A"], was_kg_m=2700 * beam["A"], Earth=rs[0]); break
    else: O["repair"][nm] = "none 120 mm deep passes"
O["third_post"] = {}
for site, g in (("Earth", 9.81), ("Mars", 3.71), ("Moon", 1.62)):
    for cn, c in (("no cellar", []), ("cellar full", full), ("full, back row on the left", one)): O["third_post"][site + " | " + cn] = verdict(slice_(I["slices"]["digester, z 1.5"], c, g, xp=(-2.58, -1.075, 1.075)), site)
lp = math.sqrt(RC ** 2 - 2.58 ** 2) - A0; O["third_post_kg"] = 3 * lp * post["A"] * 2700 * 1.3
# 3 way out
e = I["escape"]; zA, zB = sum(A) / 2, sum(B) / 2; far = max((zB - zA) / 2, s["half_len"] - zB, zA + s["half_len"]); toh = max(zA + s["half_len"], 5.5 - zB + 3.0); rise = -s["deck_y"]
def tout(far_, toh_, k): return (e["react_s"][k] + (far_ + toh_) / e["speed_m_s"][k] + rise / e["climb_m_s"][k] + e["hatch_s"][k]) / 60
O["way_out"] = dict(farthest_to_stair_m=far, stair_to_door_m=toh, minutes=[tout(far, toh, 0), tout(far, toh, 1)], one_stair_minutes=tout(s["half_len"] - zA, zA + s["half_len"], 1), leak_min={k: v for k, v in I["leak_min"].items() if k != "src"}); O["way_out"]["pass_25mm"] = O["way_out"]["minutes"][1] < I["leak_min"]["25 mm"][0]; O["way_out"]["clears_100mm_slow"] = O["way_out"]["minutes"][1] < I["leak_min"]["100 mm"][0]
# 4 air
c = I["cabin"]; mol = I["people"]["v"] * I["people"]["co2_kg_h"] / .044; O["air"] = dict(rise_kPa=mol * 8.314 * c["T_K"] / I["fan_m3_h"]["v"] / 1000, vent_m2=I["vent_m"]["v"][0] * I["vent_m"]["v"][1]); O["air"]["pass"] = O["air"]["rise_kPa"] <= .05 and O["air"]["vent_m2"] >= I["opening_m2"]["v"]
# 5 mist and weight
area = 2 * (ca + rk["front_d"]) * L; q1 = m["L_m2_min"] * area / I["nozzles"]["v"]; O["mist"] = dict(area_m2=area, L_min_nozzle=q1, L_two={t: 2 * q1 * t for t in I["mist_min"]["v"]}, L_all={t: 4 * q1 * t for t in I["mist_min"]["v"]}); wtr = 2 * q1 * I["mist_min"]["use"]
O2 = (E.math.pi * 0 + 119.5) * c["kPa"] * 1000 * c["O2_frac"] / 8.314 / c["T_K"] * .032; O["mist"]["O2_in_cellar_kg"] = O2; O["mist"]["food_that_air_could_burn_kg"] = O2 / 1.2
W = I["cellar_kg"]; racks = (lf + back / (rk["back_d"] * hb)) * rk["kg_m"] - (27.6023 - I["upstairs_m3"]["v"]) / (.55 * 2.3) * rk["kg_m"]; kg = {"deck": W["deck_kg_m2"] * 2 * ca * L, "racks beyond those moved": racks, **{k: v for k, v in W.items() if isinstance(v, (int, float)) and k != "deck_kg_m2"}, "three posts under the digester": O["third_post_kg"], "mist bottle, empty": I["bottle_kg_per_L"]["v"] * wtr}; O["kg"] = dict({k: round(v, 1) for k, v in kg.items()}, dry_total=sum(kg.values()), band=[sum(kg.values()) * b for b in W["band"]], mist_water=wtr)
json.dump(O, open(sys.argv[2], "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
for k in ("food", "control_E503_beam_MPa", "decoy_no_posts", "repair", "way_out", "air", "mist", "kg"): print(k, json.dumps(O[k], default=lambda o: o.item() if hasattr(o, "item") else str(o))[:900])
for k, v in O["strength"].items():
    if "Moon" not in k: print(k, {a: (round(b, 1) if isinstance(b, float) else b) for a, b in v.items()})
