"""E-503 amendment A3: the 6 g along the room, left out of the floor in run_E503.py. Usage: python3 run_E503_A3.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, run_E503 as M
from run_E503 import *
R = json.load(open("results_E503.json")); F = R["floor_layouts"]["two posts"]; b = ibeam(*[x / 1000 for x in F["beam_mm"]]); p = tube(*[x / 1000 for x in F["post_mm"]]); S = ring_sec(.0045); XP = [-1.075, 1.075]; out = {}
dry = R["rack"]["dry_kg"]; H, L = 1.2, 4.867; foot = dry * 6 * G0 * H / L / 2                                   # one of two feet at a run's end, racks not tied at the top
# (1) in the plane of the floor: half a room's dry gear hangs on 6.83 m of both floor edges
N = SF * DRY / 2 * 6 * G0 / 2 / (L0 / 2) / 1000; face = 1.0; D = EA / 1e6 * .5 * 26 ** 2 / 2; out["floor_as_a_wall"] = dict(edge_N_mm=round(N, 1), face_MPa=round(N / face, 1), limit_MPa=round(.577 * FY / 1e6), buckles_at_N_mm=round(5.35 * math.pi ** 2 * D / 1000 ** 2), ok=bool(N / face <= .577 * FY / 1e6 and N <= 5.35 * math.pi ** 2 * D / 1000 ** 2))
# (2) the racks' feet push and pull on the beam at the end of their runs, together with 2 g across
rows = {"six lower runs": [(r, foot) for r in ROWS], "middle runs also carry the upper tier flown stowed": [(r, foot * (1.33 if abs(r) < 2 else 1.)) for r in ROWS]}
def end_beam(feet, across, share, beam):
    """slice with only the feet, on the flying ring (shell shear holds it), feet split between two beams by 'share'"""
    keep = M.DRY; M.DRY = 1e-6; real = M.frame
    def fr(N, EL, F, fix):
        ys = [i for i, n in enumerate(N) if abs(n[1] + A0) < 1e-9]; V = 0.
        for r, f in feet:
            for v in (r - W2, r + W2): i = min(ys, key=lambda k: abs(N[k][0] - v)); q = share * f + across * .6 * keep * 2 * G0 / L0 / 12; F[i] = F.get(i, np.zeros(3)) + [0, -q, 0]; V += q
        w0 = across * .4 * keep * 2 * G0 / L0 / (2 * HC); V += w0 * 2 * HC; E2 = []
        for i, j, S0, w in EL:
            m = (N[i] + N[j]) / 2; d = N[j] - N[i]; l = math.hypot(*d)
            if S0 is beam: E2.append((i, j, S0, (0, -w0)))
            elif S0 is S: th = math.atan2(m[0], m[1]); q = V * math.sin(th) / (math.pi * RC); E2.append((i, j, S0, tuple(-q * d / l)))
            else: E2.append((i, j, S0, (0, 0)))
        fr.V = V; return real(N, E2, F, fix)
    M.frame = fr
    try: o = M.slice_model(S, beam, p, XP, "down2g", "mixed")
    finally: M.frame, M.DRY = real, keep
    return dict(beam_MPa=round(o["beam_MPa"]), ring_MPa=round(o["ring_MPa"]), post_kN=round(o["post_N"] / 1000, 1), load_kN=round(fr.V / 1000, 1), post_ok=bool(post_ok(p, o["post_N"], o["post_L"])))
chk = end_beam([(r, 0.) for r in ROWS], 1., 1., b); ref = slice_model(S, b, p, XP, "down2g", "mixed"); out["control_2g_only"] = [chk["beam_MPa"], round(ref["beam_MPa"])]
out["foot_kN"] = round(foot / 1000, 2); out["track_foot_kN_before"] = R["track"]["foot_kN"]
out["untied"] = {k: {("both on one beam" if s == 1 else "shared by two beams"): end_beam(v, 1., s, b) for s in (1., .5)} for k, v in rows.items()}
Mt = SF * foot / 4; tk = lightest(Mt, 1., FY, .06); out["track_kg_m"] = [R["track"]["kg_m"], round(tk["A"] * RHO, 2)]
W = rows["middle runs also carry the upper tier flown stowed"]; same = [ibeam(.12, .05, tf, .0015) for tf in (.003, .004, .005, .006, .008)]      # same height and width, so nothing under the floor moves: a 150 mm beam came within 36 mm of the CO2 tank (floor_check_E504.py, limit 50)
need = next(q for q in same if ok_beam(q) and end_beam(W, 1., 1., q)["beam_MPa"] <= FY / 1e6); g = end_beam(W, 1., 1., need); out["end_beam_mm"] = [round(1000 * need[k], 1) for k in ("h", "b", "tf", "tw")]; out["end_beam_loads"] = g
t60 = [tube(.06, t) for t in (.002, .0025, .003, .004)]; pn = next(q for q in t60 if post_ok(q, g["post_kN"] * 1000, slice_model(S, need, q, XP, "down2g", "mixed")["post_L"])); out["end_post_mm"] = [60, next(1000 * t for t, q in zip((.002, .0025, .003, .004), t60) if q is pn)]
out["extra_kg_per_room"] = round(1.15 * (4 * (need["A"] - b["A"]) * RHO * 2 * HC + 8 * (pn["A"] - p["A"]) * RHO * 2.12 + 12 * (tk["A"] * RHO - R["track"]["kg_m"]) * L0), 1); out["extra_t_base"] = round(out["extra_kg_per_room"] * 5 / 1000, 2)
json.dump(out, open(sys.argv[1], "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
