"""E-522: E-517's chain with wheat's growth tied to its light (measured slope). Usage: run_chain_E522.py FACTOR OUTDIR --own-allowance [EXPONENT]. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, shutil, subprocess, sys
EV = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/"; sys.path.insert(0, EV + "E485"); F, OUT = float(sys.argv[1]), sys.argv[2]; FIX = "--own-allowance" in sys.argv; HIT = []
import types
src = open(EV + "E485/chain.py").read(); a = "L = sum(a[c] * kw[c] for c in a);"; assert src.count(a) == 1
src = src.replace(a, "L = LF.get(g, 1.0) * sum(a[c] * kw[c] for c in a);"); 
X = float(sys.argv[4]) if len(sys.argv) > 4 else .755; GR, HV, WT = F ** X, F ** (X + .0485), 1 + (F - 1) * .41          # growth (gas, plant food), grain, water
for a, k in (("transp_kg_d=sum(a[c] * tr[c] for c in a)", "WT"), ("o2_kg_d=sum(a[c] * o2[c] for c in a) / 1000", "GR")):
    assert src.count(a) == 1, a; h, t = a.split("=", 1); src = src.replace(a, f'{h}={k}.get(g, 1.0) * ({t})')
C = types.ModuleType("chain"); C.LF, C.GR, C.WT = {"G4": F}, {"G4": GR}, {"G4": WT}; C.__file__ = EV + "E485/chain.py"; sys.modules["chain"] = C
exec(compile(src, "chain_E517", "exec"), C.__dict__); HIT.append("E-049 average light (chain.split)")
_s = C.script
def script(s, files, args, out, edit=None):
    if s.endswith("s2_peaks.py"):
        edit = (edit or []) + [('        out[m["name"]] = dict(peak_light=pl,', f'        pl *= {{"G4": {F}}}.get(m["name"], 1.0)\n        out[m["name"]] = dict(peak_light=pl,')]; HIT.append("E-058 peak light (s2_peaks.py)")
    if FIX and s.endswith("e062_calc.py"):   # amendment A1, fix 1: shares over the adopted plan's totals, so one room's change stays in that room
        b = json.load(open(EV + "E485/tables/E049.json"))["rules"]["R2"]["totals"]
        edit = (edit or []) + [("m * L[g] / sum(L.values()) + (1 - m) * T[g] / sum(T.values())", f"m * L[g] / {b['lighting_kW']!r} + (1 - m) * T[g] / {b['transp_kg_d']!r}")]
    return _s(s, files, args, out, edit)
C.script = script
import run_E485 as R
o = C.chain(C.floors_from_places(C.PLACES), .204); G = C.G; M = {m["name"]: m for m in o["E049"]["rules"]["R2"]["modules"]}
o["E189"] = dict(H44=R.e189({g: M[g]["lit_area_m2"] for g in G}, o["E166"]["R1|0.01"]["room_m3_h"])); o["E132"], o["E143v"], harv = R.harvest(o, C.PLACES)
for q in o["E132"]["rooms"]["G4"].values(): q["fresh_kg_per_day"] *= HV
HIT += ["E-049 oxygen (chain.split)", "E-049 water (chain.split)", "E-132 harvest"]
com = o["E049"]["rules"]["R3"]["commons_kW"]; P = o["peaks"]["peaks"]; tl, td = sum(v["peak_light"] for v in P.values()), sum(v["peak_design"] for v in P.values())
o["peaks_e058fmt"] = dict(photoperiod_h=o["peaks"]["photoperiod_h"], peaks=P, total_peak_light=tl, total_peak_design=td, peak_connected=td + com, src="E-485: E-058 rule on the refitted room split; connected = design + E-049 R3 commons")
r_ = "/home/claude/m2t_recovered/"; cur = {"growth": json.load(open("/home/claude/draw_build/E071/sizing_dr88.json"))["growth"], "_src": "E-375: E071/sizing_dr88.json growth (current room, DR-88)"}
t = OUT + "_e069"; os.makedirs(t + "/E069", exist_ok=True); os.makedirs(t + "/E049", exist_ok=True)
for s in ("e069_heat.py", "e069_explore.py", "e069_amend_a1.py", "sources_e069.json"): shutil.copy(r_ + "E069/" + s, t + "/E069")
json.dump(cur, open(t + "/E069/sizing_e059.json", "w"), indent=1); json.dump(o["E049"], open(t + "/E049/E049_results.json", "w"), indent=1)
for s in ("heat", "explore", "amend_a1"):
    subprocess.run(["python3", f"e069_{s}.py", f"e069_{s}_out.json"], cwd=t + "/E069", capture_output=True); o["e069_" + s] = json.load(open(t + f"/E069/e069_{s}_out.json"))
os.makedirs(OUT, exist_ok=True); [json.dump(v, open(f"{OUT}/{k}.json", "w"), indent=1) for k, v in o.items()]
fl = R.flags(o); json.dump(dict(factor=F, light_enters_at=sorted(set(HIT)), rules_failing=[k for k, v in fl.items() if not v], judged=len(fl), sizes=R.sizes(o), harvest=harv), open(OUT + "_summary.json", "w"), indent=1, default=str); print(len(o), "tables", OUT, sorted(set(HIT)))
