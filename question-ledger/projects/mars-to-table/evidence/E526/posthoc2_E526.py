"""E-526, after the fact, second part: what measured stands say about straw per kg of grain, a mixed route, and the start with it. Not preregistered. AI safety gate not yet passed; human review required (DR-25)."""
import json
from run_E526 import *
from posthoc_E526 import smooth
out = {}
# harvest index of each case against measured stands (NASA chamber 0.29, 0.30, 0.40; Utah State 0.41 to 0.44)
out["harvest_index"] = {f"{int(w)} {rd}": round((20 + (0 if rd == "A" else .4 * (w / 56 - 1) * 50)) / (50 * w / 56), 3) for w in (56., 78., 96., 129.) for rd in "AB"}
# wheat sown to the grain we need: straw a day depends on the harvest index alone
out["straw_for_20_g_of_grain"] = {h: dict(straw_g=round(20 * (1 - h) / h, 1), extra_kg_d=round(WHEAT * (20 * (1 - h) / h - 30) / 1000, 2), waste_kg_d=round(WOB + WHEAT * (20 * (1 - h) / h - 30) / 1000, 2), area_share={int(w): round(20 / (50 * w / 56 * h), 2) for w in (78., 96., 129.)}) for h in (.29, .30, .40, .44)}
# mixed route: digester up to D, the rest dry to the burner
x = extra(78.); tot = WOB + x; out["design_case_kg_d"] = tot; M2 = out["mixed"] = {}
for D in (7.32, 7.65, 8.0, 8.4, 8.75, 8.8, 9.17, tot):
    r = waste(D, tot - D); M2[round(D, 2)] = dict(load=round(r["load_g_L_d"], 2), fan=round(1.5 * r["high"]["extraction"], 1), relief=round(r["high"]["peak"] + 1, 2), burner_kW=round(r["heat_kW"], 2), dryer=round(r["evap"], 1), media_L=round(r["media_L_180d"], 1), media_days_at_35L=round(180 * 34.6 / r["media_L_180d"]), N_back=round(r["N_back"], 3), air_m3_h=round(2.86 * r["heat_kW"] / 1.29, 1))
# oxygen by the hour if the burned part goes in the crop's bright hours
b = tot - 8.8; d0 = day(78., 0.); order = sorted(range(24), key=lambda h: -d0["net"][h])
def ox(n):
    hrs = sorted(order[:n]); R = rates(78.); dig = (8.8 - WOB) * OX * C * 32 / 12.011 / 24; net = [v - dig for v in d0["net"]]; q = b * OX * C * 32 / 12.011 / n
    for h in hrs: net[h] -= q
    return dict(hours=hrs, makeup=round(-sum(net), 2), removal=round(max(net), 3), supply=round(-min(net), 3))
out["oxygen_mixed"] = {n: ox(n) for n in (6, 8, 10, 12, 24)}
# the start with the mixed route: 1.67 kg/d burned at once, the rest after 37 days
def mixed_start(w, stretch=1., crew=15, full=370., baled=False, area=1., days=780, dt=.25):
    s = full; lo = s; t = 0.; day_lo = 0; ex = extra(w) * area
    while t < days:
        up = back = 0.
        for k in AREA:
            wh = k[1] == "wheat"; L = DAYS[k[1]]; T = L * (stretch if wh else 1); a = AREA[k] * (area if wh else 1); up += a * o2(k[1], w) / 1000 * O2C * min(1, t / T)
            dry = a * ined(k[1], 56.) / 1000; ramp = lambda lag: max(0., min(1., (t - L - lag) / max(1e-9, T - L) if T > L else float(t >= L + lag))); back += OX * C * CC * dry * ramp(37)
            if wh and not baled: q = a * (ined("wheat", w) - 30) / 1000; f = min(1, (tot - 8.8) / extra(78.)); back += OX * C * CC * q * (f * ramp(2) + (1 - f) * ramp(37))
        s = min(full, s + dt * (crew * CREW_O2 * RQ * O2C + back - up))
        if s < lo: lo = s; day_lo = t
        t += dt
    return dict(draw=round(full - lo), lowest=round(lo), on_day=round(day_lo))
out["start_mixed"] = {f"{int(w)}, sown over {round(90*st)} d": mixed_start(w, st) for w in (56., 78., 96., 129.) for st in (1., 1.25, 1.5, 2.)}
out["start_baled_78"] = {f"sown over {round(90*st)} d": mixed_start(78., st, baled=True) for st in (1., 1.25, 1.5)}
# if the stand turns out faster, sow only the area the grain needs (harvest index 0.29)
out["start_trimmed"] = {int(w): mixed_start(w, 1.25, area=min(1, 20 / (50 * w / 56 * .29))) for w in (96., 129.)}
out["start_trimmed_note"] = "straw here is reading A on the smaller area, so a little more straw is returned than at 0.29"
# early planting with no crew: how much CO2, Moon and Mars
out["early_planting_CO2_t"] = {int(w): [round(start(w, 15, G, l, 370, lead=132)["draw_kg"] / 1000, 2) for l in (2, 37)] for w in (56., 78.)}
json.dump(rnd(out), open("posthoc2_E526.json", "w"), indent=1); print(json.dumps(rnd(out)))
