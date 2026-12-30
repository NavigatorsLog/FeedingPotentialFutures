"""E-526, after the fact, fourth part: keep the weekly rhythm, sow a share of each week's wheat in the first round. Week 5: read the wheat's CO2 uptake and cut the share further if 29% grain needs less. From the first harvest on: sow what the weighed grain asks for. Not preregistered. AI safety gate not yet passed; human review required (DR-25)."""
import json
from run_E526 import *
D8 = 8.8
def run(w, hi, share, crew=15, full=370., days=514, gate=True):
    g = 20. if hi is None else 50 * w / 56 * hi; st = 50 * w / 56 - g; s = full; lo = s; lod = 0; ret = {}; grain = plan = 0.; n = 13; a13 = WHEAT / n; live = [0.] * n; oth = []
    for k in AREA:
        if k[1] != "wheat":
            m = max(1, round(DAYS[k[1]] / 7)); oth += [(k, AREA[k] / m, 7 * i) for i in range(m)]
    for t in range(days):
        if t % 7 == 0:
            i = (t // 7) % n
            if t >= 91:                                                          # this week's trays are harvested, then sown again
                ret[t] = ret.get(t, 0) + live[i] * st * 90 / 1000; grain += live[i] * g * 90 / 1000; plan += a13 * 20 * 90 / 1000
            f = share
            if gate and t >= 35: f = min(f, 20 / (50 * w / 56 * .29))
            if t >= 98: f = min(1., 20 / g)
            live[i] = a13 * f
        up = sum(a * PER[k[1]] / 1000 * O2C for k, a, s0 in oth if t >= s0) + sum(live) * w / 1000 * O2C
        for k, a, s0 in oth:
            L = DAYS[k[1]]
            if t >= s0 and (t - s0) % L == L - 1: ret[t] = ret.get(t, 0) + a * INED[k[1]] * L / 1000
        dry = sum(v / 7 for d, v in ret.items() if d + 2 <= t < d + 9); f = max(0., 1 - D8 / dry) if dry > D8 else 0.
        back = (dry * f + sum(v / 7 * (1 - f) for d, v in ret.items() if d + 37 <= t < d + 44)) * OX * C * CC
        s = min(full, s + crew * CREW_O2 * RQ * O2C + back - up)
        if s < lo: lo, lod = s, t
    return dict(lowest_kg=round(lo), on_day=lod, grain_kg=round(grain), of_plan=round(grain / plan, 2))
CASES = [(56., .4)] + [(w, h) for w in (78., 96., 129.) for h in (.44, .4, .29, None)]
out = {}
for sh in (1., .85, .8, .75, .7, .6):
    r = {f"{int(w)}, {'reading A' if h is None else h}": run(w, h, sh) for w, h in CASES}; out[f"first round {sh}"] = r
    print(sh, 'worst store', min(v['lowest_kg'] for v in r.values()), 'worst grain', min(v['of_plan'] for v in r.values()), {k: (v['lowest_kg'], v['of_plan']) for k, v in r.items()})
out["no rule at all"] = {f"{int(w)}, {'reading A' if h is None else h}": run(w, h, 1., gate=False) for w, h in CASES}
json.dump(out, open("posthoc4_E526.json", "w"), indent=1)
