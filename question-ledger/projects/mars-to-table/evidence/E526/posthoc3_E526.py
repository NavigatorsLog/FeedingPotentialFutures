"""E-526, after the fact, third part: a sowing rule run week by week. Sow wheat weekly; in week 5 read the CO2 the wheat takes up and cap the wheat area at what 29% grain needs; at the first harvest weigh the grain and lift the cap if it is short. Not preregistered. AI safety gate not yet passed; human review required (DR-25)."""
import json
from run_E526 import *
D8 = 8.8
def run(w, hi=None, rule=True, pace=7, crew=15, full=370., days=514):
    """hi: true grain share of the plant (None = reading A: grain stays 20 g)"""
    s = full; lo = s; lod = 0; n = 13; cap = 1.0; bat = []; ret = {}; grain = 0.; other = []
    for k in AREA:
        if k[1] != "wheat":
            m = max(1, round(DAYS[k[1]] / 7)); other += [(k, AREA[k] / m, 7 * i) for i in range(m)]
    g = 20. if hi is None else 50 * w / 56 * hi; st = 50 * w / 56 - g; sown = 0
    for t in range(days):
        if t % pace == 0 and sown < n:
            if rule and t >= 35 and t < 97: cap = min(1., 20 / (50 * w / 56 * .29))
            if rule and t >= 97: cap = min(1., 20 / g)
            if (sown + 1) / n <= cap + 1e-9: bat.append(t); sown += 1
        up = 0.
        for k, a, s0 in other:
            if t >= s0:
                up += a * PER[k[1]] / 1000 * O2C; L = DAYS[k[1]]
                if (t - s0) % L == L - 1: ret[t] = ret.get(t, 0) + a * INED[k[1]] * L / 1000
        for s0 in bat:
            a = WHEAT / n; up += a * w / 1000 * O2C
            if (t - s0) % 91 == 90: ret[t] = ret.get(t, 0) + a * st * 90 / 1000; grain += a * g * 90 / 1000
        dry_now = sum(v / 7 for d, v in ret.items() if d + 2 <= t < d + 9); f = min(1., max(0., 1 - D8 / dry_now)) if dry_now > D8 else 0.
        back = dry_now * f * OX * C * CC + sum(v / 7 * (1 - f) for d, v in ret.items() if d + 37 <= t < d + 44) * OX * C * CC
        s = min(full, s + crew * CREW_O2 * RQ * O2C + back - up)
        if s < lo: lo = s; lod = t
    return dict(lowest_kg=round(lo), on_day=lod, wheat_sown=round(sown / n, 2), grain_kg=round(grain), grain_vs_plan=round(grain / (WHEAT / n * 20 * 90 / 1000 * sum(1 for i in range(n) for q in range(1, 9) if 7 * i + 91 * q <= days)), 2))
out = {f"{int(w)}, grain share {'as reading A' if h is None else h}, {'with' if r else 'without'} the rule, a sowing every {p} days": run(w, h, r, p) for w in (56., 78., 96., 129.) for h in ((.4, .29, None) if w > 56 else (.4,)) for r, p in ((False, 7), (True, 7), (True, 9), (True, 10))}
json.dump(out, open("posthoc3_E526.json", "w"), indent=1)
for k, v in out.items(): print(k, v)
