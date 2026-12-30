"""E-526: extra wheat straw, the waste unit, the CO2 store and the oxygen loop (OI-613). Usage: python3 run_E526.py OUT.json. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys
EV = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/"; J = lambda p: json.load(open(EV + p))
M = {m["name"]: m for m in J("E485/tables/E049.json")["rules"]["R2"]["modules"]}; INED = J("E485/tables/E186_in.json")["inedible_dry_g_m2_d"]; E205 = J("E485/tables/E205_in.json"); PH, ST = E205["photoperiod_h"], E205["schedules"]["SB_DR82"]; CAP = J("E485/tables/E188.json")["K5"]
PER = dict(wheat=56., white_potato=32.23, sweet_potato=41.12, peanut=35.84, dry_bean=30.67, lettuce=7.78, pepper=24.71, kale=7.19)      # g O2 per lit m2 a day (E-522)
DAYS = dict(wheat=90, white_potato=132, sweet_potato=85, peanut=104, dry_bean=85, lettuce=28, pepper=85, kale=85)                       # D-413, E-047
G = ("G1", "G2", "G3", "G4"); O2C = 44.01 / 31.999; CC = 44.01 / 12.011; C = .42; OX = .85; RQ = .92; CREW_O2 = 13.4 / 15               # E-190, E-193
def sc(g): return M[g]["o2_kg_d"] * 1000 / sum(a * PER[c] for c, a in M[g]["crops"].items())
def o2(c, w): return w if c == "wheat" else PER[c]
AREA = {(g, c): a * sc(g) for g in G for c, a in M[g]["crops"].items()}; WHEAT = sum(a for (g, c), a in AREA.items() if c == "wheat")
def ined(c, w, rd="A"):                                                    # dry waste, g per lit m2 a day; reading A: all extra growth is straw; B: grain keeps its share
    if c != "wheat": return INED[c]
    x = (w / 56 - 1) * 50; return 30 + (x if rd == "A" else .6 * x)
WOB = sum(AREA[k] * ined(k[1], 56) for k in AREA) / 1000                   # waste today, kg dry a day
extra = lambda w, rd="A": WHEAT * (ined("wheat", w, rd) - 30) / 1000
# ---- the waste unit (E-193, E-194 rebuilt)
def waste(dig, burn, V=2.75, moist=.30):
    """dig: dry kg/d into the digester; burn: dry kg/d straight to the dryer and burner"""
    vs = .9 * dig; o = dict(load_g_L_d=vs / V)
    for k, y in (("design", .2), ("high", .3)):
        ch4 = vs * y; bio = ch4 / 24 * 101.325 / 56.5 * 295 / 273.15 / .55; cg = ch4 / .022414 / .55 * .012011; o[k] = dict(ch4=ch4, biogas_m3_h=bio, C_gas=cg, extraction=3 * bio * .55 / .0125, peak=3 * bio)
    left = dig - o["design"]["C_gas"] / C * .9; o["cake_dry"] = left; ev = left / .25 - left / .9; ev2 = burn / (1 - moist) - burn / .9; o["evap"] = ev + max(0, ev2); o["dry_kW"] = o["evap"] * 2.44 / 86.4; o["heat_kW"] = left * 14 / 86.4 + o["design"]["ch4"] * 35.9 / 86.4 + burn * 16 / 86.4
    o["media_L_180d"] = 34.6 * (vs * .3) / 1.9764; o["N_back"] = .6 * dig / (dig + burn) if dig + burn else 0
    o["rules"] = dict(load=o["load_g_L_d"] <= 3.0, fan=1.5 * o["high"]["extraction"] <= 60, relief=o["high"]["peak"] + 1 <= 1.9, burner=o["heat_kW"] <= 1.2 * 1.29, dryer=o["evap"] <= 75, scrubber=o["media_L_180d"] <= 35, N=o["N_back"] >= .5); o["ok"] = all(o["rules"].values()); return o
# ---- oxygen and CO2 through the day (E-204 rebuilt)
def rates(w, area=1.):
    """each crop's rate in the light and in the dark, kg O2/h, by room; dark breathing is 0.2 of the light rate"""
    return {k: (lambda d, p: (d / (p - .2 * (24 - p)), .2 * d / (p - .2 * (24 - p))))(AREA[k] * (area if k[1] == "wheat" else 1) * o2(k[1], w) / 1000, PH[k[1]]) for k in AREA}
def day(w, burned, crew=15, shift=None, area=1., rooms=G):
    R = rates(w, area); awake = CREW_O2 * crew / (16 + .7 * 8); res = [OX * C * WOB * 32 / 12.011 / 24] * 24; ex = OX * C * burned * 32 / 12.011; hrs = shift or range(24); net, up = [], []
    for h in hrs: res[h] += ex / len(hrs)
    for h in range(24):
        q = 0; u = 0
        for (g, c), (li, da) in R.items():
            on = (h - ST[g]) % 24 < PH[c]; q += li if on else -da; u += li * O2C if on else 0
        net.append(q - (awake * .7 if h >= 23 or h < 7 else awake) - res[h]); up.append(u)
    return dict(makeup=-sum(net), removal_peak=max(net), supply_peak=-min(net), uptake_peak=max(up), net=net)
def co2_day(w, burned, kept=0., area=1.): return CREW_O2 * 15 * RQ * O2C + OX * C * (WOB + burned) * CC - sum(AREA[k] * (area if k[1] == "wheat" else 1) * o2(k[1], w) for k in AREA) / 1000 * O2C
# ---- the start: one batch a week, day by day
def start(w, crew, rooms, lag, full, lead=0, running=(), shape="flat", rd="A", stretch=1., cap=None, standing=True, days=420, burn_extra=None, crew0=None, extra_start=0.):
    """store level by the day. crew: people from day 0 on (crew0 before it is nobody); rooms: rooms that start on day -lead; running: rooms already in balance"""
    cap = full if cap is None else cap; s = full + extra_start; lo = s; need = 0.; peak = s; vent = 0.; empty = 0; short = 0.; tot = 0.; ret = {}; t0 = -lead; log = []; bat = []
    for k in AREA:
        if k[0] not in rooms: continue
        L = DAYS[k[1]]; n = max(1, round(L / 7)); f = stretch if k[1] == "wheat" else 1.
        for i in range(n): bat.append((k, AREA[k] / n, t0 + 7 * i * f, L))
    lost = 0.
    for t in range(t0, days):
        q = 0.
        for k, a, s0, L in bat:
            if t < s0: continue
            age = (t - s0) % L; r = a * o2(k[1], w) / 1000 * O2C; x = r if shape == "flat" else (0 if age < 15 else r * L / (L - 15)); q += x
            if age >= int(L) - 1 and age < int(L) or (age == L - 1): ret[t + 1] = ret.get(t + 1, 0) + a * ined(k[1], w, rd) * L / 1000
        if not standing: q = sum(AREA[k] * o2(k[1], w) for k in AREA if k[0] in rooms) / 1000 * O2C                       # decoy: as if plants held no carbon
        back = sum(v / 7 for d, v in ret.items() if d + lag <= t < d + lag + 7) * OX * C * CC if standing else sum(AREA[k] * ined(k[1], w, rd) for k in AREA if k[0] in rooms) / 1000 * OX * C * CC
        if running: q += sum(AREA[k] * o2(k[1], w) for k in AREA if k[0] in running) / 1000 * O2C; back += sum(AREA[k] * ined(k[1], w, rd) for k in AREA if k[0] in running) / 1000 * OX * C * CC
        br = (crew if t >= 0 else 0) * CREW_O2 * RQ * O2C; s += br + back - q; tot += q
        if s > cap: vent += s - cap; s = cap
        if s < 0: empty += 1
        lo = min(lo, s); log.append((t, round(s, 1), round(q, 2), round(back, 2)))
    # the same with a store that cannot go under zero: what the plants go without
    s = full + extra_start; miss = 0.; md = 0
    for t, _, q, back in log:
        s += (crew if t >= 0 else 0) * CREW_O2 * RQ * O2C + back - q
        if s < 0: miss += -s; md += 1; s = 0
        s = min(s, cap)
    return dict(lowest_kg=round(lo), draw_kg=round(full + extra_start - lo), days_below_zero=empty, vented_kg=round(vent), short_kg=round(miss), short_days=md, short_share=round(miss / tot, 3), log=log)
def slim(d): return {k: v for k, v in d.items() if k != "log"}
def rnd(o): return {k: rnd(v) for k, v in o.items()} if isinstance(o, dict) else [rnd(v) for v in o] if isinstance(o, list) else round(o, 3) if isinstance(o, float) else o
if __name__ == "__main__":
    out = {}; W = (56., 78., 96., 129.)
    e = json.load(open(EV + "E373/p10/E194/results_E194.json")); e3 = json.load(open(EV + "E373/p10/E193/results_E193.json"))["routes"]["A"]; w0 = waste(7.32, 0); d0 = day(56., 0.)
    ctl = {"digester gas design, m3/h": (w0["design"]["biogas_m3_h"], e3["design"]["biogas_m3_h_cabin"]), "gas high": (w0["high"]["biogas_m3_h"], e3["high"]["biogas_m3_h_cabin"]), "extraction high": (w0["high"]["extraction"], e3["high"]["q_ext_m3_h"]), "drying kW": (w0["dry_kW"], e["digestate"]["drying_kW"]), "burner heat kW": (w0["heat_kW"], e["T1"]["heat_total_kW"]), "water dried kg/d": (w0["evap"], e["digestate"]["evap_kg_d"])}
    out["control"] = dict(waste={k: dict(here=a, record=b, ok=abs(a / b - 1) <= .02) for k, (a, b) in ctl.items()}, oxygen={k: dict(here=a, record=b, ok=abs(a - b) <= .05) for k, (a, b) in {"make-up kg/d (E-217)": (d0["makeup"], 4.70), "make-up kg/d (E-373)": (d0["makeup"], 4.81), "removal peak kg/h": (d0["removal_peak"], .036), "supply peak kg/h": (d0["supply_peak"], .502)}.items()}, co2=dict(here=co2_day(56., 0.), record=4.99, ok=abs(co2_day(56., 0.) - 4.99) <= .3), waste_today_kg=WOB, wheat_lit_m2=WHEAT)
    out["extra_straw_kg_d"] = {f"{int(w)} {r}": extra(w, r) for w in W for r in "AB"}
    O = out["options"] = {}
    for rd in "AB":
        for w in W[1:]:
            x = extra(w, rd); y = WHEAT * 30 / 1000; k = f"{int(w)} {rd}"; tot = WOB + x
            o = {"O1 all in the digester": waste(tot, 0)}
            for m in (.3, .9): o[f"O2 extra straw to the burner, {int(m*100)}% water"] = waste(WOB, x, moist=m); o[f"O3 all wheat straw to the burner, {int(m*100)}% water"] = waste(WOB - y, x + y, moist=m)
            V = .9 * tot / 3.; b = waste(tot, 0, V=V); o["O4 bigger digester"] = dict(b, needs=dict(V_m3=V, times=V / 2.75, extra_water_t=V - 2.75, burner_times=b["heat_kW"] / 1.29, fan_m3_h=1.5 * b["high"]["extraction"], relief=b["high"]["peak"] + 1, media_L=b["media_L_180d"]))
            o["O6 straw baled"] = dict(waste(WOB, 0), bales_m3_per_500_d=x * 513.75 / 400, co2_balance=co2_day(w, 0.)); O[k] = o
            if rd == "B": o["O5 less wheat"] = dict(area_share=20 / (20 + .4 * (w / 56 - 1) * 50), waste_kg_d=WOB - y + y, note="grain as planned from less area; straw, gas and oxygen fall back to today's")
    S = out["steady"] = {}
    for w in W:
        for rd in "AB":
            x = extra(w, rd); d = day(w, x); R = rates(w); best = None
            order = sorted(range(24), key=lambda h: -day(w, 0.)["net"][h])
            for n in range(1, 25):
                q = day(w, x, shift=sorted(order[:n])) if x else d
                if best is None or q["removal_peak"] < best[1] - 1e-9: best = (n, q["removal_peak"], q["supply_peak"], sorted(order[:n]))
            S[f"{int(w)} {rd}"] = dict(co2_balance_kg_d=co2_day(w, x), co2_if_extra_not_burned=co2_day(w, 0.), o2_makeup_kg_d=d["makeup"], o2_removal_peak=d["removal_peak"], o2_supply_peak=d["supply_peak"], o2_removal_if_straw_burned_at_the_best_hours=best, co2_busiest_hour=d["uptake_peak"],
                valves={g: CAP[g]["cap_kg_d"] / 24 / sum(v[0] * O2C for (gg, c), v in R.items() if gg == g) for g in G})
    T = out["start"] = {}
    for w in W:
        for lag in (2, 37):
            for sh in ("flat", "late"):
                k = f"{int(w)} | {lag} d | {sh}"; T[k] = {"S1 crew of 15 on day 0": slim(start(w, 15, G, lag, 370, shape=sh)), "S2 planted 132 d ahead": slim(start(w, 15, G, lag, 370, lead=132, shape=sh)), "S3 G1, G2, crew 4": slim(start(w, 4, ("G1", "G2"), lag, 114, shape=sh)), "S3 G1, G2, crew 6": slim(start(w, 6, ("G1", "G2"), lag, 114, shape=sh)), "S4 G3, G4 added, crew 15": slim(start(w, 15, ("G3", "G4"), lag, 370, running=("G1", "G2"), shape=sh))}
    out["decoy"] = slim(start(129., 15, G, 2, 370, standing=False)); out["log"] = {f"S1 {int(w)}": [l[1] for l in start(w, 15, G, 37, 370)["log"]][:300] for w in W}
    json.dump(rnd(out), open(sys.argv[1], "w"), indent=1); c = rnd(out["control"]); print(json.dumps(c, indent=0)[:2600]); print(out["decoy"])
