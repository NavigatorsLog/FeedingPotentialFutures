"""E-533 amendment A3 (after the first result). AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, copy, csv, contextlib, io
sys.path.insert(0, '/home/claude/e529m/new')
from routes_E527 import routes
import numpy as np
with contextlib.redirect_stdout(io.StringIO()): import run_E533 as R0
A3 = dict(piece_m=dict(v=2.5, src="[CL] longest pipe one person carries through a room door"), film_mm=dict(v=.1, src="[CL] water left on the wall of an emptied pipe"), module_kW=dict(v=6, src="[CL]"), kg_per_kW=dict(v=1.8, src="D-205 note 9"), spare_modules=dict(v=1, src="[CL]"), below_water=["suction", "last stretch to the tank"])
cnt = {}
for r in ("G1", "G2", "G3", "G4"):
    for p in routes(r):
        if p["kind"] in ("gutter", "drip"): continue
        L = sum(math.dist(a, b) for a, b in zip(p["pts"], p["pts"][1:])); c = cnt.setdefault(p["what"], dict(od=p["od"], pipes=0, m=0., joints=0)); c["od"] = max(c["od"], p["od"]); c["pipes"] += 1; c["m"] += L; c["joints"] += 1 + (math.ceil(L / 2.5) - 1)
low = sum(c["joints"] for k, c in cnt.items() if k in A3["below_water"]); high = sum(c["joints"] for k, c in cnt.items() if k not in A3["below_water"])
film = max(math.pi * c["od"] / 1000 * 2.5 * .1 for k, c in cnt.items() if k not in A3["below_water"])        # litres on one 2.5 m length
I = R0.I; b3 = next(b for b in I["breaks"] if b["id"] == "J03"); i3 = I["breaks"].index(b3)
hi = dict(b3, id="J03a", what="between lengths of plant food pipe, emptied first", n=high, od=max(c["od"] for k, c in cnt.items() if k not in A3["below_water"]), behind_L=round(film, 3)); lo = dict(b3, id="J03b", what="plant food pipe below the tank's water line", n=low, od=127., q=8.27, opens=.1, behind_L=80)
R0.PAIR["J03a"] = 12; R0.PAIR["J03b"] = 2
R0.K["clampd"] = dict(what="hand clamp with a drain cock at the low side; the line is emptied first", hand=1, seals=2, spill="drained", min=3, kg1=.35, max_od=170, src="[CL] amendment A4")
R0.HAND.append("clampd"); _d = R0.drop; R0.drop = lambda k, b: 0. if k == "clampd" else _d(k, b)
SZ = sorted({c["od"] for k, c in cnt.items() if k not in A3["below_water"]}); part = {}
for od in SZ:
    b = dict(hi, id="J03a", od=od, behind_L=math.pi * od / 1000 * 2.5 * .1); f1 = R0.gates("clamp", b); part[od] = ("clamp" if not f1 else "clampd", f1, sum(c["joints"] for k, c in cnt.items() if c["od"] == od and k not in A3["below_water"]))
n_plain = sum(v[2] for v in part.values() if v[0] == "clamp"); n_drain = high - n_plain
hi = dict(hi, id="J03a", what="between lengths of plant food pipe up to 64 mm, emptied first", n=n_plain, od=max(o for o, v in part.items() if v[0] == "clamp")); hi["behind_L"] = round(math.pi * hi["od"] / 1000 * .25, 3); hb = dict(hi, id="J03c", what="the same, bigger pipe", n=n_drain, od=max(SZ), opens=.3, behind_L=round(film, 3)); hi["opens"] = 1.7; R0.PAIR["J03c"] = 6
kg_clamp = sum(.25 * max(.3, c["od"] / 50) * c["joints"] for k, c in cnt.items() if k not in A3["below_water"])
sel = []
_g = R0.gates
def gates4(kind, b, force=False):
    if kind == "clampd":
        if b["id"] not in ("J03a", "J03c") and not force: return ["not made for this"]
        return []
    return _g(kind, b, force)
R0.gates = gates4
for b in (hi, hb, lo): c, P = R0.choose(b); sel.append(dict(id=b["id"], what=b["what"], n=b["n"], opens=b["opens"], choice=c, passes=P, crew_h=round(R0.hours(c, b), 2) if c else None, spill_L=b["behind_L"] if c == "clamp" else 0, kPa=round(R0.drop(c, b) * R0.PAIR[b["id"]], 2) if c else None, fails={k: R0.gates(k, b) for k in R0.K if k not in ("plug", "lug") and R0.gates(k, b)}))
br = I["breaks"][:i3] + [hi, hb, lo] + I["breaks"][i3 + 1:]; A = R0.A[:i3] + sel + R0.A[i3 + 1:]
CH = {a["id"]: a["choice"] for a in A}
def plan(pick):
    t = dict(seals=0, kg=0., crew_h=0., litres=0., bad=0)
    for b in br:
        k = pick(b); K = R0.K[k]; t["seals"] += K["seals"] * b["n"]; f = sum(max(.3, o / 50) * v[2] for o, v in part.items() if (v[0] == "clamp") == (b["id"] == "J03a")) if b["id"] in ("J03a", "J03c") else b["n"] * (1 if b["line"] == "AIR" else max(.3, b["od"] / 50)); t["kg"] += K["kg1"] * f; t["crew_h"] += R0.hours(k, b); t["litres"] += R0.spill(k, b) * b["opens"]; t["bad"] += bool(R0.gates(k, b, True))
    return {k: round(v, 1) for k, v in t.items()}
PL = {"Q quick everywhere": plan(R0.q), "R by the rules": plan(lambda b: CH[b["id"]]), "T tools": plan(R0.tools)}
# converters as modules
kW = [28.0, 25.9, 60.5, 68.7, 17.6, 24.7, 24.7, 24.5, 24.5, 52.8, 52.8, 61.2, 61.2, 1., 1.]; M = 6; need, s = R0.contact(M * 1000 / 120); need_in, s_in = R0.contact(M * 1000 / 152); n = sum(math.ceil(k / M) + 1 for k in kW); conv = dict(sections=len(kW), modules=n, running=sum(math.ceil(k / M) for k in kW), kg_each=round(M * 1.8, 1), amps_out=50, needs_out=round(need, 1), contact_out=s[0], needs_in=round(need_in, 1), contact_in=s_in[0], extra_kg=round(len(kW) * M * 1.8, 1), carries_by_one=M * 1.8 <= R0.RU["carry_kg"])
E = copy.deepcopy(R0.E); e = next(x for x in E if x["id"] == "P03"); e.update(what="panel converters as 6 kW plug-in modules", amps=50, needs=round(need, 1), contact=s[0], choice="plug", n=2 * n, by_hand_ok=True, crew_h=round(.5 / 60 * 3.7, 2))
ALL = A + E; HAND, TRUE = R0.HAND, R0.TRUE
def sh(S, w, L): t = sum(x[w] for x in L); return round(100 * sum(x[w] for x in L if x["choice"] in S) / t, 1)
nt = [x for x in ALL if x["id"] != "J04"]
claim = {"all, by hand, by openings": sh(HAND, "opens", ALL), "all, by hand, by number": sh(HAND, "n", ALL), "all, true quick, by number": sh(TRUE, "n", ALL), "no tray drips, by hand, by openings": sh(HAND, "opens", nt), "no tray drips, by hand, by number": sh(HAND, "n", nt), "no tray drips, true quick, by openings": sh(TRUE, "opens", nt), "no tray drips, true quick, by number": sh(TRUE, "n", nt), "cables, true quick, by number": sh(TRUE, "n", E), "cables, true quick, by openings": sh(TRUE, "opens", E), "pipes, true quick, by number": sh(TRUE, "n", [x for x in A if x["id"] != "J04"]), "pipes, by hand, by number": sh(HAND, "n", [x for x in A if x["id"] != "J04"])}
# bigger spares with stock counted
reg = list(csv.DictReader(open('/home/claude/m2t_recovered/E066/sheet_register.csv'))); rr = {x["id"]: x for x in csv.DictReader(open('/home/claude/m2t_recovered/E066/register_e066.csv'))}
GR = {"fans": ["FAN"], "pumps": ["P-CW", "P-EM", "P-NS", "P-CD", "P-DOS", "P-WRES"], "valves": ["TCV", "EM-VLV", "LCV", "SOV", "CKV", "DMP"], "air filters": ["F-HEPA", "F-PRE", "F-TC"], "mill parts": ["MILL"], "galley machines": ["GALLEY"], "robot parts": ["ROBOT"]}
use = {}
for g, ids in GR.items():
    fl = ex = 0
    for i in ids:
        x = next(q for q in reg if q["ID"] == i); u = float(rr[i]["unit_kg"]); kg = float(x["Spares mass kg"] or 0); fl += kg; kf = float(rr[i]["kit_frac"] or 0); ex += min(kg, float(x["Expected events in 500 sols"]) * u * (kf if kf else 1))
    use[g] = round(ex / fl, 2) if fl else None
rows = []; save = 0
for w, kg, share, why in R0.V("e066"):
    if not share: continue
    m = kg * share; u = use[w]; s1 = m * (1 - 1.3 * u); rows.append([w, kg, share, round(m, 1), u, round(max(0, s1), 1)]); save += max(0, s1)
big = dict(rows=rows, could_be_made_kg=round(sum(r[3] for r in rows), 1), saved_a_stay_kg=round(save, 1), machines_kg=270, stays_to_pay=round(270 / save, 1), mill_only_stays=round(90 / save, 1))
# casting in a sealed box
W = R0.WAYS; W["cast_box"] = dict(W["cast"], sealed=1, kg=110, src="[CL] the same furnace in a sealed box of nitrogen"); sp = I["small_parts"]
def cb(s):
    f = R0.wgates("cast_box", s)
    if s["role"] in R0.G["no_cast_roles"] + ["fastener"]: f.append("H3 duty")
    if s["role"] in ("touches food", "touches plant food"): f.append("H5 material")
    return f
cast = [s["id"] + " " + s["what"] for s in sp if not cb(s)]; cov = {w: [s["id"] for s in sp if not R0.wgates(w, s)] for w in ("print", "print_big", "machine")}; cov["print or machine"] = sorted(set(cov["print"]) | set(cov["machine"])); cov["none but a flown spare"] = [s["id"] + " " + s["what"] for s in sp if not any(not R0.wgates(w, s) for w in ("print", "print_big", "machine"))]
fly_only = sum(b["fly_kg"] for b in R0.B["1"] if b["id"] in [x.split()[0] for x in cov["none but a flown spare"]]); all_fly = sum(b["fly_kg"] for b in R0.B["1"])
# control: a clamp in a closed slot
import room_E533 as RM
class _S: pass
def slot(g):
    p = dict(what="x", od=50., pts=[[0, -.6, -1], [0, -.6, 1]], kind="feed"); t = .0254 - .0004 + g; w = .05
    bx = [("wall", np.array([s * (t + w / 2), -.6, 0]), np.array([w / 2, .3, 1.2])) for s in (-1, 1)] + [("wall", np.array([0, -.6 + s * (t + w / 2), 0]), np.array([.3, w / 2, 1.2])) for s in (-1, 1)]
    RM.BX["T"] = bx; RM.CYL = lambda r: []; g2 = RM.spots("T", 0, [p]); return any(x[1] for x in g2), any(x[2] for x in g2)
ctl = {"closed slot 40 mm: ring fits, hand fits": slot(.040), "open space": slot(.30)}
O = dict(inputs=A3, by_size={str(k): v for k, v in part.items()}, counts={k: dict(v, m=round(v["m"], 1)) for k, v in cnt.items()}, joints_high=high, joints_low=low, clamp_kg=round(kg_clamp, 1), film_L=round(film, 3), J03=sel, plans=PL, claim=claim, converters=conv, big=big, cast_in_a_box=cast, coverage={k: (len(v), v) for k, v in cov.items()}, fly_only_kg=round(fly_only, 1), all_fly_kg=round(all_fly, 1), room_control=ctl, A=A, E=E)
json.dump(O, open("results_E533_A3.json", "w"), indent=1, default=str)
if __name__ == "__main__":
    for k in ("by_size", "joints_high", "joints_low", "clamp_kg", "film_L", "plans", "claim", "converters", "big", "cast_in_a_box", "coverage", "fly_only_kg", "all_fly_kg", "room_control"): print(k, json.dumps(O[k], default=str)[:1500])
    for s in sel: print({k: v for k, v in s.items() if k != "fails"}); 
