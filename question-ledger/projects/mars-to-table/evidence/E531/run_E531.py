"""E-531: escape tunnels between the ribs. Usage: python3 run_E531.py results_E531.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, os
EV = os.environ.get("M2T_EVIDENCE", "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence")
src = open(EV + "/E481/run_E481.py").read(); cwd = os.getcwd(); os.chdir(EV + "/E481"); exec(src[:src.index("diag=lambda")].replace('S["C1"].append(["DINING",-1.92,.45,6.10,2.5,.9,1.74])', ""), globals()); os.chdir(cwd)
diag = lambda n: math.hypot(V[n][2] + 2 * 1.925, 6.945)
FL, W_, H_, R1, CLEAR = .060, .90, 1.36, 1.0, .015
half = lambda L: [z for z in [.5 + i for i in range(8)] if z < L / 2]
RIB = {n: sorted([-z for z in half(V[n][2])] + half(V[n][2])) for n in ("G1", "G2", "G3", "G4")}; C1_old = sorted([-z for z in half(12.67)] + half(12.67)); RIB["C1"] = C1_old
C1_new = sorted([-z for z in half(12.67)] + [.5, 1.5, 2.5, 3.5, 4.25, 5.0, 6.0])
def gap(n, z, w, rib): return min(abs(r - z) for r in rib[n]) - FL / 2 - w / 2
old = {"XO-01": {"C1": 4.91, "G2": 4.41}, "XO-02": {"G2": 5.63, "G4": 5.63}, "XO-03": {"G1": 5.63, "G3": 5.63}}; out = {}
MODEL_C1 = {**RIB, "C1": [-6.005 + i for i in range(13)]}                       # the live model drew the commons' ribs on whole metres
out["control_old"] = {k: {n: round(1000 * gap(n, z, .76, MODEL_C1 if n == "C1" else RIB)) for n, z in d.items()} for k, d in old.items()}      # mm between rib flange and the bare opening; negative = rib in the opening
new_rib = {**RIB, "C1": C1_new}
# furniture: E-481's solids with the moves it made, the far-end bays of E-482, and the left dining table as it stands now or turned lengthwise
for n in ("G1", "G2", "G3", "G4"):
    for sx in (-1, 1): S[n].append(["FAR BAYS", sx * (1.4 + BAY), 1.0, 7.221, 2 * BAY, 2.0, .60])
MV = {"MUSH-C1": -.25, "TOX-C1": -.25, "NIT-C1": -.25}
try: MV = json.load(open(EV + "/E481/results_E481.json"))["X1_X2_X3"]["XO-01"]["best"]["moved_m"]; MV.pop("DINING", None)
except Exception as e: print("moves", e)
TAB = {"as it stands": ["DINING", -1.92, .45, 6.40, 2.5, .9, 1.74], "turned lengthwise": ["DINING", -1.65, .45, 6.30, 1.74, .9, 2.5]}
def dome_ok(t): dz = max(0, t[3] + t[6] / 2 - 12.67 / 2); return abs(t[1]) + t[4] / 2 <= 3.70 * math.sqrt(max(0, 1 - (dz / 1.825) ** 2)) - .15
out["table_fits_dome"] = {k: dome_ok(t) for k, t in TAB.items()}
c = {}
for k, (a, b, _) in PAIR.items():
    c[k] = []
    for i in range(-7, 8):
        zw = V[b][1] + sg(b) * i; la, lb = loc(a, zw), loc(b, zw)
        g_ = {n: gap(n, loc(n, zw), W_, new_rib) for n in (a, b)}; g_old = {n: gap(n, loc(n, zw), W_, RIB) for n in (a, b)}
        if min(g_.values()) < CLEAR: continue
        ok1 = all(.30 + W_ / 2 <= abs(loc(n, zw)) <= V[n][2] / 2 - W_ / 2 - .10 for n in (a, b)); ok3 = all(loc(n, zw) + V[n][2] / 2 + 1.8 >= diag(n) / 2 for n in (a, b))
        if not (ok1 and ok3): continue
        bb = tuple(x for x in bays(b, zw) if True); ba = tuple(bays(a, zw)) if a != "C1" else ()
        trim = lambda n, z0, bs: tuple(q for q in bs if min(z0 + .6, (START + (q[1] + 1) * BAY) if q[0] > 0 else -(START + q[1] * BAY)) - max(z0 - .6, (START + q[1] * BAY) if q[0] > 0 else -(START + (q[1] + 1) * BAY)) > .02)      # a bay that only touches the clear floor by under 20 mm stays
        bb = trim(b, lb, bb); ba = trim(a, la, ba) if ba else ba
        for tn, t in (TAB.items() if a == "C1" else [("", None)]):
            if t is not None: S["C1"] = [x for x in S["C1"] if x[0] != "DINING"] + [t]
            BX = BOX
            h = []
            for n, side, bs in ((a, 1, ba), (b, -1, bb)): globals()["BOX"] = (1.16, 1.0, 2.0); h += [f"{n}: {q}" for q in hits(n, side, zw, MV if n == "C1" else {}, bs)]; globals()["BOX"] = BX
            c[k].append(dict(z_world=round(zw, 3), local={a: round(la, 2), b: round(lb, 2)}, rib_clear_mm={n: round(1000 * x) for n, x in g_.items()}, needs_new_rib_in_C1=a == "C1" and g_old["C1"] < CLEAR, trays_lost=2 * (len(ba) + len(bb)), table=tn, table_fits=t is None or dome_ok(t), blocked_by=sorted(set(h)), from_main_door_m=round(min(loc(n, zw) + V[n][2] / 2 + 1.8 for n in (a, b)), 1)))
best = {k: next(iter(sorted([x for x in v if not x["blocked_by"] and x["table_fits"]], key=lambda r: (r["trays_lost"], r["table"] == "turned lengthwise", -r["from_main_door_m"]))), None) for k, v in c.items()}
out["candidates"], out["best"] = c, best; out["trays_lost"] = sum(b["trays_lost"] for b in best.values() if b)
out["decoy_round"] = {k: {n: round(1000 * gap(n, z, 1.6, new_rib)) for n, z in b["local"].items()} for k, b in best.items() if b}
ex = max(2 * abs(best[k]["z_world"] - PAIR[k][2]) for k in best if best[k]); out["escape_min"] = round(23.7 + ex / .5 / 60, 2)
# strength
P, SF, R, WELD = 73e3, 2., 3.85, .6 * 538.; a_, b_ = W_ / 2, H_ / 2; rows = {}
for t in (.0045, .006): sh = P * R / t / 1e6; rows[f"shell {1000 * t} mm"] = dict(hoop_MPa=round(sh, 1), beside_the_oval_x2=round(SF * (sh * (1 + 2 * a_ / b_) - sh / 2)), beside_a_round_hole_x2=round(SF * 2.5 * sh))
CR = .32          # amendment A1: rounded rectangle, corner radius
def oval(I_over_c_per_m, A_per_m, N=1500):
    """closed ring, rounded rectangle, air inside; most stress for a strip 1 m long, at twice the pressure"""
    f, h = b_ - CR, a_ - CR; L1, L2, L3 = f, math.pi / 2 * CR, h; q = SF * P; ds = (L1 + L2 + L3) / N; n = []
    for i in range(N):
        s_ = (i + .5) * ds
        n.append((a_, s_) if s_ < L1 else (h + CR * math.cos((s_ - L1) / CR), f + CR * math.sin((s_ - L1) / CR)) if s_ < L1 + L2 else (h - (s_ - L1 - L2), b_))
    M = [q * ((a_ - x) ** 2 + y ** 2) / 2 - q * a_ * (a_ - x) for x, y in n]; m0 = -sum(M) / N; mm = max(abs(m0 + z) for z in M); return mm, (mm / I_over_c_per_m + q * b_ / A_per_m) / 1e6
sk = .003; res = []
for pitch in (.10, .125, .15, .20):
    for h in (.02, .025, .03, .035, .04, .05, .06, .07, .08):
        for w in (.006, .008):
            A = sk * pitch + h * w; yb = (sk * pitch * sk / 2 + h * w * (sk + h / 2)) / A; I_ = pitch * sk ** 3 / 12 + sk * pitch * (yb - sk / 2) ** 2 + w * h ** 3 / 12 + h * w * (sk + h / 2 - yb) ** 2; Z = I_ / max(yb, sk + h - yb) / pitch; mm, sig = oval(Z, A / pitch)
            if sig <= WELD: res.append((A / pitch * 2700, pitch, h, w, round(sig), round(mm)))
res.sort(); peri = 2 * (H_ - 2 * CR) + 2 * (W_ - 2 * CR) + 2 * math.pi * CR; LEN = 1.10; k_ = res[0]; frame = 1.15 * 2.3 * .0009 * 2700 * peri
tun = k_[0] * peri * LEN * 1.15; leaf = .82 * 1.28 * 37 * .82 / 1.08; ins = .10 * .010 * 2700 * peri; rib = 2 * math.pi * 3.77 * (.10 * .008 + .06 * .016) * 2700 * 1.0; three = 3 * tun + 6 * (leaf + ins + frame)
ck = lambda: (lambda k: k)(None)
_a, _b, _c = a_, b_, CR; a_, b_, CR = .8, .8, .7999; round_m = oval(1., 1.)[0]; a_, b_, CR = _a, _b, _c          # check: a round ring must carry no bending
out["strength"] = dict(check_round_ring_bends_Nm=round(round_m, 2), oval_bends_Nm=round(k_[5]), shell=rows, limit_MPa=round(WELD), tunnel=dict(skin_mm=3.0, rib_every_mm=1000 * k_[1], rib_mm=[1000 * k_[3], 1000 * k_[2]], stress_x2_MPa=k_[4], kg=round(tun)), ok=k_[4] <= WELD and all(r["beside_the_oval_x2"] <= WELD for r in rows.values()))
out["mass"] = dict(three_tunnels_t=[round(three / 1000, 2), round(1.3 * three / 1000, 2)], was_t=[.77, .99], extra_rib_kg=round(rib), extra_beam_kg=17)
out["rules"] = dict(Y1=all(min(b["rib_clear_mm"].values()) >= 15 for b in best.values() if b) and all(best.values()), Y2=all(best.values()) and out["escape_min"] <= 30, Y3=out["trays_lost"] <= 20, Y4=out["strength"]["ok"], control=all(x < 0 for d in out["control_old"].values() for x in d.values()), decoy=all(x < 0 for d in out["decoy_round"].values() for x in d.values()))
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "candidates"}, indent=0))
for k, v in c.items():
    for x in v: print(k, x["local"], x["trays_lost"], x["table"], x["blocked_by"], x["rib_clear_mm"])
