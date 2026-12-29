"""E-518 A1 and A2: balanced sleeve against single disc and two blades. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("run_E518.py").read())
E_, W_ = 10, 1.2; f = (E_ / (E_ + W_)) ** 2; ks = scr(f); HOOD = {.3: 1.53, .4: 1.39}; q0 = sr(E_) / 1000; have_all = out["V4"]["left_J"]; half = have_all / 2; R = {"left_J": have_all, "half_J": half}
def sleeve(edge=.0015, hd=.3, bask=.05, seal=None):
    for b in [x / 1000 for x in range(200, 405, 5)]:
        rg = b / 2 + .010 + .012 + q0; h = hd * b                       # cage wall and sleeve, then a 12 mm drive ring, then the ISO distance
        Ag = 2 * math.pi * rg * (h + .02) + math.pi * rg * rg; rb = rg; Ab = math.pi * rb * rb + 2 * math.pi * rb * bask; A = area(b)
        K = HOOD[hd] + 1 + .03 + ks * (A / Ag) ** 2 + ks * (A / Ab) ** 2; c = 1 / math.sqrt(K)
        if dP(A, c) <= lim + 1e-9: break
    m = 2 * math.pi * b / 2 * (h + .03) * .0015 * 2700 + .4; fr = .15 * m * 9.81; Se = math.pi * b * edge; r = dict(bore_m=b, port_height_m=h, Cd=c, kPa=dP(A, c), kPa_66=dP(A, c, 66.2e3), sleeve_kg=m, guard_radius_m=rg, basket_area_ratio=Ab / A, room_side_proud_m=2 * h + .012 + q0 + .006, corridor_side_proud_m=bask)
    for p in (9.3, 17, 29, 56.5):
        w = Se * p * 1e3 * h + fr * h + 2 * fr * h; free = half - w; r[f"work_J_{p}"] = w; r[f"with_seals_100_J_{p}"] = w + 100 * 2 * math.pi * b * .003 / 2
        if p == 17: r["seal_limit_N_per_m"] = free / (2 * math.pi * b * .003 / 2)
    r["V4a"] = r["work_J_17"] <= half and r["seal_limit_N_per_m"] >= 100; r["V4b_29"] = r["with_seals_100_J_29"] <= have_all; r["V4b_56.5"] = r["with_seals_100_J_56.5"] <= have_all
    # hand on the basket: air behind the wire sits near the upstream pressure less the velocity head at the basket
    r["hand_N"] = {}
    for p in (17, 29, 56.5):
        qb = min(p / K, .5 * 1.4 * 56.5 * .528) ; r["hand_N"][str(p)] = qb * 1e3 * (A / Ab) ** 2 * (1 + ks) * .008
    r["V5a"] = r["hand_N"]["56.5"] <= 110; r["end_plate_N_at_56.5"] = 56.5e3 * A; return r
R["sleeve"] = {str(h): sleeve(hd=h) for h in (.3, .4)}; R["decoy blunt edge 12 mm"] = sleeve(edge=.012)
D_ = .26; R["single disc"] = dict(torque_bound_Nm=math.pi / 16 * 17e3 * D_ ** 3); R["two blades"] = dict(torque_bound_Nm=2 * 17e3 * area(D_) / 2 * (D_ / 2) / 4)
for k in ("single disc", "two blades"): t = R[k]["torque_bound_Nm"]; R[k].update(times_over=t / out["V4"]["mean_torque_Nm"], V4a=t <= out["V4"]["mean_torque_Nm"], even_at_a_quarter_of_the_bound=t / 4 / out["V4"]["mean_torque_Nm"])
s = R["sleeve"]["0.3"]; vx, vy, rg = -.87, 1.15, s["guard_radius_m"]
R["V3"] = dict(bolts_m=-.605 - (vx + rg), gauge_m=(1.47 - .095) - (vy + rg), way_through_m=-.51 - (vx + rg), neck_wall_m=1.27 - (math.hypot(vx, vy - 1.08) + rg), lever="swings the other way, over the leaf (hatch.js)", door_leaf="opens to the hinge side"); R["V3"]["pass"] = min(v for v in R["V3"].values() if isinstance(v, float)) >= .025
json.dump(R, open("results_A1_E518.json", "w"), indent=1); print(json.dumps(R, indent=1))
