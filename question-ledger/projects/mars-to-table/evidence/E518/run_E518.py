"""E-518: air valve beside each hatch. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, re, os
EV = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/"; src = open(EV + "E480/run_E480.py").read(); cwd = os.getcwd(); os.chdir(EV + "E480")
ns = {}; exec(src[:src.index("bore=lambda")], ns); os.chdir(cwd); L = ns["L"]; P0 = ns["P0"]; dP0 = ns["dP"]
def dP(A, Cd, Pu=P0): o = L["valve_Cd"]; L["valve_Cd"] = Cd; r = dP0(A, Pu=Pu); L["valve_Cd"] = o; return r / 1e3
area = lambda d: math.pi * d * d / 4; scr = lambda f: 1.3 * (1 - f) + (1 / f - 1) ** 2; sr = lambda e: 2 if e <= 4 else 5 if e <= 6 else 15 if e <= 8 else 25 if e <= 10 else 80 if e <= 12 else 120
def cd(e, w, worst=True): f = (e / (e + w)) ** 2; k = (.8 if worst else .5) + 1 + (.5 if worst else .2) + .03 + 2 * scr(f); return 1 / math.sqrt(k), f
out = {"control_kPa": dP(area(.25), .6), "record_kPa": .93}; lim = out["control_kPa"]; G = {}
for name, e, w in (("8 in 1.2 wire", 8, 1.2), ("10 in 1.2 wire", 10, 1.2), ("12 in 1.6 wire", 12, 1.6), ("20 in 2 wire", 20, 2.), ("DECOY 6 in 3 wire", 6, 3.)):
    c, f = cd(e, w); b = next((d for d in [x / 1000 for x in range(200, 405, 5)] if dP(area(d), c) <= lim + 1e-9), None); r = {"open share": f, "Cd_worst": c, "Cd_best": cd(e, w, False)[0], "kPa_at_0.25": dP(area(.25), c), "bore_m": b}
    if b: R = b / 2 - .002; q = sr(e) / 1000; half = math.hypot(R, .005) + q; r.update(kPa=dP(area(b), c), kPa_66=dP(area(b), c, 66.2e3), single_disc_pipe_m=2 * half, proud_each_side_m=half - .015); h2 = math.hypot(b / 4, .005) + q; r.update(two_blade_pipe_m=2 * h2, two_blade_proud_m=h2 - .015)
    r["V1_at_0.25"] = r["kPa_at_0.25"] <= lim; G[name] = r
out["guards"] = G
# V4 effort: E-480's budget, lever 0.65 m, 60 degrees, 0.6 efficient, 1.5 peak over mean, 58 N
wb = 5 * 80 * .025; arc = .65 * math.radians(60); have = 58 * arc * .6 / 1.5; out["V4"] = dict(lever_work_J=have, bolts_J=wb, left_J=have - wb, valve_may_take_J=(have - wb) / 2, mean_torque_Nm=(have - wb) / 2 / (math.pi / 2), everyday_lever_N=wb / arc / .6 * 1.5)
D = .26; T = {}
for p in (1, 5, 17, 29, 56.5): T[str(p)] = dict(single_disc_bound_Nm=math.pi / 16 * p * 1e3 * D ** 3, one_of_two_blades_bound_Nm=p * 1e3 * area(D) / 2 * (D / 2) / 4, bearing_friction_Nm=p * 1e3 * area(D) * .1 * .006, hand_N=p * 1e3 * .008)
out["by pressure (kPa)"] = T; out["V5_limit_kPa"] = 110 / .008 / 1e3
json.dump(out, open("results_E518.json", "w"), indent=1); print(json.dumps(out, indent=1))
