"""E-522 A1: oxygen in each growth room, hour by hour. Usage: python3 room_o2_E522.py OUT.json. AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
T = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E485/tables/"; J = lambda n: json.load(open(T + n + ".json")); I5, M, I8 = J("E205_in"), {m["name"]: m for m in J("E049")["rules"]["R2"]["modules"]}, J("E188_in"); G = ("G1", "G2", "G3", "G4")
PER = dict(wheat=56., white_potato=32.23, sweet_potato=41.12, peanut=35.84, dry_bean=30.67, lettuce=7.78, pepper=24.71, kale=7.19); ST = I5["schedules"]["SB_DR82"]; PH = I5["photoperiod_h"]; V = I8["room_free_m3"]; C = 56500 / 8.314462 / 295.15        # mol of air in a m3
NOW = {g: J("E166")["R1|0.005"]["room_m3_h"][g] for g in G}
def lit(g):   # lit area by crop: the module's lit area shared as its floor (E-049)
    a = M[g]["crops"]; k = M[g]["lit_area_m2"] / sum(a.values()) if False else None; return a
def scale(g): return M[g]["o2_kg_d"] * 1000 / sum(M[g]["crops"][c] * PER[c] for c in M[g]["crops"])                       # lit over floor, from the table's own oxygen
def rate(g, h, wheat, dark):
    """net mol of O2 per hour in hour h"""
    q = 0.
    for c, a in M[g]["crops"].items():
        d = a * scale(g) * (wheat if c == "wheat" else PER[c]); p = PH[c]; x = d / (p - dark * (24 - p)); q += x if (h - ST[g]) % 24 < p else -dark * x
    return q / 31.999
def run(g, Q, wheat=56., dark=.3, steady=False, days=6, dt=.02, disp=True):
    n = V * C; x = 0.; hi = 0.; lo = 9.
    m = sum(rate(g, h, wheat, dark) for h in range(24)) / 24; N = int(days * 24 / dt)
    for k in range(N):
        t = k * dt; r = m if steady else rate(g, int(t % 24), wheat, dark); x += (r * ((1 - .342) if disp else 1) / n - Q / V * x) * dt
        if t > (days - 1) * 24: hi, lo = max(hi, x), min(lo, x)
    return 100 * hi, 100 * lo
def need(g, wheat, dark, rise=.5, disp=True):
    a, b = 1., 2000.
    for _ in range(24):
        q = (a + b) / 2
        if run(g, q, wheat, dark, days=4, dt=.05, disp=disp)[0] > rise: a = q
        else: b = q
    return b
if __name__ == "__main__":
    D310 = dict(G1=29., G2=38., G3=52., G4=52.); out = dict(control={k: {g: round(run(g, NOW[g], steady=True, disp=d)[0], 3) for g in G} for k, d in (("simple balance (E-166)", False), ("full balance", True))}, flows_today=NOW, rooms={}, need={}, need_sum={})
    for b, d in (("simple", False), ("full", True)):
        for w in (56., 78., 96., 129.):
            out["rooms"][f"{b}, wheat {w:.0f}"] = {g: [round(34.2 + run(g, NOW[g], w, k, disp=d)[0], 2) for k in (.1, .3, .5)] for g in G}
            q = {g: [round(need(g, w, k, disp=d)) for k in (.1, .3, .5)] for g in G}; out["need"][f"{b}, wheat {w:.0f}"] = q; out["need_sum"][f"{b}, wheat {w:.0f}"] = [sum(q[g][i] for g in G) for i in range(3)]
    k5 = J("E188")["K5"]; out["co2_cap_over_peak"] = {}
    for w in (56., 78., 96., 129.):
        for g in ("G3", "G4"): d = sum(M[g]["crops"][c] * scale(g) * (w if c == "wheat" else PER[c]) / 1000 * 44.01 / 31.999 * 24 / PH[c] for c in M[g]["crops"]); out["co2_cap_over_peak"][f"{g} wheat {w:.0f}"] = round(k5[g]["cap_kg_d"] / d, 2)
    json.dump(out, open(sys.argv[1], "w"), indent=1); print("\n".join(f"{k}: {json.dumps(v)}" for k, v in out["control"].items())); [print(k, json.dumps(v)) for s in ("rooms", "need", "need_sum") for k, v in out[s].items()]
