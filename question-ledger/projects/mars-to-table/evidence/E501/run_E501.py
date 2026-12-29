"""E-501: size the deck, and race it against more water. Usage: python3 run_E501.py out.json"""
import json, sys, os, math, io, contextlib
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(H, "../E500")); s = open("run_E500.py", encoding="utf-8").read(); Q = {"__file__": os.path.abspath("run_E500.py")}
with contextlib.redirect_stdout(io.StringIO()): exec(s[:s.index("S, P = zones(W[")], Q)
os.chdir(H); W, N, RU, aged, A, sim, U0, U_mli, zones, post, k, rc, L, b, f, sl, R = (Q[x] for x in ("W", "N", "RU", "aged", "A", "sim", "U0", "U_mli", "zones", "post", "k", "rc", "L", "b", "f", "sl", "R")); KP = .66; TOP = ("top1", "top2", "top3")
def parts(lit, way, MPa, h, slip=0., hang=2.):
    S, P = zones(lit); q = [(b, U0, 0, 0, 0, None)]; u0 = 0.
    for x in S:
        if x in TOP: U = U0 + post(hang * P[x], MPa, h, KP) if way[0] == "P" else U_mli(P[x], .5)
        elif x == "bed": U = U0 + post(P[x], MPa, h, KP) if way[2] == "P" else U_mli(P[x], .5)
        else: U = U0
        q.append(((f - slip) * S[x], U, k, rc, L, None)); u0 += S[x] * (U if (x == "bed" or way[0] == "P") else U0)
    return q + ([(slip, U0, 0, 0, 0, None)] if slip else []), u0
def judge(r, lit, way, MPa, h):
    N["wl"] = r; keep = W[r]; W[r] = lit
    try:
        pr, u0 = parts(lit, way, MPa, h); v = dict(settled_h=round(sim(lit, pr), 1), day14_h=aged(pr, -170, 14)[0], day90_h=aged(pr, -170, 90)[0], slip_h=round(sim(lit, parts(lit, way, MPa, h, sl)[0]), 1), start_heat_kW=round(A * 180 * u0 / 1000, 2), start_hold_h=round(sim(lit, [(1., u0, 0, 0, 0, None)]), 1))
    finally: W[r] = keep
    v["PASS"] = v["settled_h"] >= 100 and v["day90_h"] >= 100 and v["slip_h"] >= RU["slip_h"] and v["start_heat_kW"] <= 25.9 and v["start_hold_h"] >= RU["slip_h"]; return v
def water(r, way, MPa=5, h=.15):
    lo, hi = 0, 800
    def ok(st): N["wl"] = r; lit = W[r] + 25 * st; keep = W[r]; W[r] = lit; pr = parts(lit, way, MPa, h)[0]; a = sim(lit, pr) >= 100 and aged(pr, -170, 90)[0] >= 100; W[r] = keep; return a
    while hi - lo > 1:
        m = (lo + hi) // 2; lo, hi = (lo, m) if ok(m) else (m, hi)
    return 25 * hi
E_, FY, D_ = 68.9e9, 276e6, 2700.
def deck(p1, hanging, MPa, h, radius=R):
    """p1 = largest push square to the deck at the real load (Pa)"""
    for t in (.0008, .001, .0012, .0015, .002):
        hw = .025; I = 1.25 * t * hw ** 2 / 8; Z = I / (hw / 2 + t / 2); sg = 2 * p1 / 8 / Z; de = 5 * p1 / (384 * E_ * I)
        if sg <= FY and de <= 1 / 150: break
    pull = 1215 * radius if hanging else 0.                                                                      # N per m, real load, at the crown
    for a in (.03, .04, .05, .06, .08):
        i = (a ** 4 - (a - .004) ** 4) / 12; z = i / (a / 2); ar = a * a - (a - .004) ** 2; sh = 2 * p1 / 10 / z + 2 * pull / ar; dh = p1 / (384 * E_ * i) * 2
        if sh <= FY and dh <= 1 / 150: break
    area = p1 / (MPa * 1e6); od = area / (math.pi * .003) + .003; ip = math.pi / 8 * (od - .003) ** 3 * .003; crit = math.pi ** 2 * 15e9 * ip / h ** 2 / p1
    kg = 1.15 * (1.25 * t * D_ + ar * D_) + area * h * 1850 + 2 * .1 * .1 * .004 * D_
    return dict(sheet_mm=t * 1000, sheet_MPa_2x=round(sg / 1e6), sheet_sag_mm=round(1000 * de, 1), box_mm=round(a * 1000), box_MPa_2x=round(sh / 1e6), post_od_mm=round(od * 1000), post_buckling_x=round(crit), kg_m2=round(kg, 2), PASS=bool(sg <= FY and sh <= FY and crit >= 4))
cyl = 2 * math.pi * R * 13.67; top_m2 = A / 2; bed_m2 = Q["arc"] * R * 13.67; w = 1215.; out = dict(area_m2=dict(top_per_room=round(top_m2, 1), bed_per_room=round(bed_m2, 1)), ways={})
for way in ("P-P", "P-0"):
    for MPa in (5, 10):
        for h in (.10, .15, .20):
            rooms = {r: judge(r, W[r], way, MPa, h) for r in W}; d1, d2 = deck(2 * w, True, MPa, h), deck(zones(W["G3"])[1]["bed"], False, MPa, h); t_ = 4 * (top_m2 * d1["kg_m2"] + (bed_m2 * d2["kg_m2"] if way == "P-P" else 0)) / 1000
            out["ways"][f"{way} {MPa} MPa {h:.2f} m"] = dict(PASS=all(v["PASS"] for v in rooms.values()) and d1["PASS"] and d2["PASS"], mass_t=round(t_, 2), deck=d1, sole=d2 if way == "P-P" else None, rooms=rooms); x = out["ways"][f"{way} {MPa} MPa {h:.2f} m"]; print(way, MPa, h, x["PASS"], x["mass_t"], {r: (v["settled_h"], v["day14_h"]) for r, v in rooms.items()})
print(d1, d2)
for way in ("W-P", "W-0"):
    x = {r: water(r, way) for r in W}; rooms = {r: judge(r, W[r] + x[r], way, 5, .15) for r in W}; half = {r: judge(r, W[r] + x[r] / 2, way, 5, .15)["PASS"] for r in W}; d2 = deck(zones(W["G3"] + x["G3"])[1]["bed"], False, 5, .15); sole = 4 * bed_m2 * d2["kg_m2"] / 1000 if way == "W-P" else 0; tw = sum(x.values()) / 1000
    out["ways"][way] = dict(PASS=all(v["PASS"] for v in rooms.values()), extra_water_L=x, water_t=round(tw, 2), hardware_t=[round(tw * .04 + sole, 2), round(tw * .21 + sole, 2)], mass_t=round(tw * 1.125 + sole, 2), rooms=rooms, half_fails=not all(half.values())); print(way, out["ways"][way]["PASS"], x, out["ways"][way]["mass_t"], out["ways"][way]["hardware_t"])
N["wl"] = "G1"; c = sim(W["G1"], parts(W["G1"], "P-P", 5, .10, hang=1.)[0]); ok = {n: v["mass_t"] for n, v in out["ways"].items() if v["PASS"]}; best = min(ok, key=ok.get); out["least"] = best; out["within_20pct"] = [n for n in ok if ok[n] <= 1.2 * ok[best]]
C1 = 2 * math.pi * R * 12.67; heads = A - cyl; sp = 2 * math.pi * 1.72 * 26.1 + 13; out["others_m2"] = dict(commons_top=round((C1 + heads) / 2, 1), commons_bed=round(Q["arc"] * R * 12.67, 1), spine_top=round(sp / 2, 1))
out["controls"] = dict(E500=round(c, 1), E500_ok=abs(c - 105.4) <= .2, half_water_fails=out["ways"]["W-P"]["half_fails"] and out["ways"]["W-0"]["half_fails"]); out["controls"]["all_pass"] = out["controls"]["E500_ok"] and out["controls"]["half_water_fails"]
json.dump(out, open(sys.argv[1], "w"), indent=1); print(best, out["within_20pct"], out["controls"], out["others_m2"], out["area_m2"], {r: W[r] for r in W})
