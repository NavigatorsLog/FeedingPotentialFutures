"""E-526 after the fact: a second look at the start-up sums, and what fixes would cost. Not preregistered. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
import run_E526 as R
from run_E526 import *
out = {}
# ---- second look: smooth sowing instead of weekly batches, solved on its own
def smooth(w, crew, rooms, lag, full, running=(), lead=0, days=420, dt=.25, straw_lag=None):
    s = full; lo = s; t = -lead
    while t < days:
        x = t + lead; up = back = 0.
        for k in AREA:
            u = AREA[k] * o2(k[1], w) / 1000 * O2C; L = DAYS[k[1]]
            if k[0] in rooms:
                up += u * min(1, x / L); w0 = AREA[k] * ined(k[1], 56.) / 1000; ex = AREA[k] * ined(k[1], w) / 1000 - w0; back += OX * C * CC * (w0 * (x >= L + lag) + ex * (x >= L + (lag if straw_lag is None else straw_lag)))
            elif k[0] in running: up += u; back += AREA[k] * ined(k[1], w) / 1000 * OX * C * CC
        s = min(full, s + dt * ((crew if t >= 0 else 0) * CREW_O2 * RQ * O2C + back - up)); lo = min(lo, s); t += dt
    return full - lo
L2 = out["second_look_draw_kg"] = {}
for w in (56., 78., 96., 129.):
    for lag in (2, 37):
        L2[f"S1 {int(w)} {lag} d"] = [round(start(w, 15, G, lag, 370)["draw_kg"]), round(smooth(w, 15, G, lag, 370))]
    L2[f"S2 {int(w)} 37 d"] = [round(start(w, 15, G, 37, 370, lead=132)["draw_kg"]), round(smooth(w, 15, G, 37, 370, lead=132))]
L2["S3 crew 4, 37 d"] = [round(start(56., 4, ("G1", "G2"), 37, 114)["draw_kg"]), round(smooth(56., 4, ("G1", "G2"), 37, 114))]
# ---- the first phase with 4 and 6 people, in steady running
W12 = sum(AREA[k] * ined(k[1], 56.) for k in AREA if k[0] in ("G1", "G2")) / 1000; U12 = sum(AREA[k] * o2(k[1], 56.) for k in AREA if k[0] in ("G1", "G2")) / 1000 * O2C
out["phase1"] = dict(uptake_kg_d=U12, waste_dry_kg_d=W12, waste_by_oxygen_share_E211=WOB * (M["G1"]["o2_kg_d"] + M["G2"]["o2_kg_d"]) / sum(M[g]["o2_kg_d"] for g in G), **{f"crew {n}": dict(balance=n * CREW_O2 * RQ * O2C + W12 * OX * C * CC - U12) for n in (4, 5, 6)})
for n in (4, 5, 6): out["phase1"][f"crew {n}"].update({f"draw over 514 d, lag {l}": start(56., n, ("G1", "G2"), l, 114, days=514)["draw_kg"] for l in (2, 37)}, **{f"draw over 780 d, lag 37": start(56., n, ("G1", "G2"), 37, 114, days=780)["draw_kg"]})
out["phase1"]["area share that balances with 4"] = 4 * CREW_O2 * RQ * O2C / (U12 - W12 * OX * C * CC)
# ---- extra straw straight to the burner (2 days), the rest through the digester (37 days)
def mix(w, **kw): return smooth(w, 15, G, 37, 370, straw_lag=2, **kw)
out["draw_with_dry_straw_burned_at_once"] = {int(w): round(mix(w)) for w in (56., 78., 96., 129.)}
# ---- fixes for the start at 129 (and the others): more CO2, slower sowing, a bigger tank that keeps the crew's early CO2
F = out["fixes"] = {}
for w in (78., 96., 129.):
    base = start(w, 15, G, 37, 370); need = max(0, base["draw_kg"] - 370); f = F[int(w)] = dict(draw=base["draw_kg"], more_CO2_kg=need, tank_for_it_kg=[round(need * .68), round(need * 2.66)])
    for st in (1.25, 1.5, 2., 2.5):
        q = start(w, 15, G, 37, 370, stretch=st); lost = (st - 1) * 90 / 2 * WHEAT * 20 / 1000; f[f"sowing {st} times slower"] = dict(draw=q["draw_kg"], ok=q["draw_kg"] <= 370, grain_not_grown_kg=round(lost))
    for cap in range(370, 3001, 10):
        if start(w, 15, G, 37, 370, cap=cap)["lowest_kg"] >= 0: break
    f["bigger tank, filled by the crew"] = dict(size_kg=cap, tank_kg=[round((cap - 370) * .68), round((cap - 370) * 2.66)])
# ---- plant food in the extra straw, nitrogen lost in the burner, heat and air
out["extra"] = {int(w): dict(nitrogen_burned_g_d=round(extra(w) * 15), nitrogen_500_d_kg=round(extra(w) * 15 * .51375, 1), salts_500_d_t=[round(extra(w) * v * 513.75 / 1e6, 2) for v in (109.2, 218.4)], burner_kW=round(waste(WOB, extra(w))["heat_kW"], 2), burner_air_m3_h=round(2.86 * waste(WOB, extra(w))["heat_kW"] / 1.29, 1), straw_dry_heap_m3_a_day=round(extra(w) / 150, 3)) for w in (78., 96., 129.)}
out["if_the_grain_comes_too"] = {int(w): dict(wheat_area_needed=round(20 / (20 + .4 * (w / 56 - 1) * 50), 2), lamp_kW_saved=round((1 - 20 / (20 + .4 * (w / 56 - 1) * 50)) * sum(M[g]["crops"].get("wheat", 0) * E205["kw_m2_avg"]["wheat"] for g in G) * 1, 1)) for w in (78., 96., 129.)}
json.dump(rnd(out), open("posthoc_E526.json", "w"), indent=1); print(json.dumps(rnd(out), indent=1))
