"""E-363: site corrections by exact, counted replacements; every new value read from its source file."""
import json
R = "/home/claude/m2t_research"; S = "/home/claude/m2t_site2"
P10 = json.load(open(f"{R}/E340/E049_results_P10.json"))["rules"]["R2"]["totals"]; E217 = json.load(open(f"{R}/E217/results_E217.json"))
D400 = json.load(open(f"{R}/E071/revER/manifest_D-400.json"))
o2 = f"{P10['o2_kg_d']:.2f}"; o2r = f"{P10['o2_kg_d']:.1f}"; tr = f"{P10['transp_kg_d']:,.0f}"; tr_r = f"{round(P10['transp_kg_d'], -2):,.0f}"
mk = f"{E217['P10']['full']['o2_makeup_kg_d']:.1f}"; rl = f"{E217['room_lost_E199_basis_P10']['G4']:.1f}"
ves = [t["text"] for t in D400["texts"] if "DR-46" in t.get("src", [])][0]
assert (o2, o2r, tr, tr_r, mk, rl, ves) == ("15.56", "15.6", "2,512", "2,500", "4.7", "9.4", "42.0"), (o2, o2r, tr, tr_r, mk, rl, ves)
def rep(fn, old, new, count=1):
    s = open(fn, encoding="utf-8").read(); n = s.count(old); assert n == count, (fn, old[:60], n); open(fn, "w", encoding="utf-8").write(s.replace(old, new))
rep(f"{S}/fpf.py", "breathe out about 2,300 kg of water a day", f"breathe out about <s>2,300</s> {tr_r} kg of water a day")
rep(f"{S}/fpf.py", "make about 15 kg of oxygen", f"make about <s>15</s> {o2r} kg of oxygen")
rep(f"{S}/build.py", "true pressure vessels (+31.5 t)", f"true pressure vessels (+{ves} t on D-400; <s>+31.5 t</s> at the first sizing, E-059)")
p = f"{S}/site/assets/data/claims_dashboard.json"; d = json.load(open(p))
c18 = d["claims"][17][1]; c19 = d["claims"][18][1]; assert c18["id"] == "PC-18" and c19["id"] == "PC-19"
c18["numbers"] = [tr_r]; c18["number_sources"] = [{"num": tr_r, "file": "E340/E049_results_P10.json", "source_value": tr}]
c18["maturity_basis"] = f"Flow computed on the bigger crop plan ({tr} kg/d, E-340; about 2,290 kg/d on the earlier plan, DR-71, C-253); the recovery equipment is still sized on the earlier plan (HOLD 154, D-300) and the recovered amount assumes the 98% planning value (HOLD 36)."
c18.setdefault("corrections", []).append({"old": "about 2,300 kg of water a day", "new": f"about {tr_r} kg of water a day (bigger crop plan, E-340; E-363)"})
c19["numbers"] = [f"{o2r} kg"]; c19["number_sources"] = [{"num": f"{o2r} kg", "file": "E340/E049_results_P10.json", "source_value": o2}]
c19["experiments"] = sorted(set(c19["experiments"]) | {"E-217", "E-340"})
c19["maturity_basis"] = f"Crop O2 {o2} kg/d on the bigger crop plan (E-340; 14.76 kg/d on the earlier plan, E-193); two independent looks agree the base is short of O2 overall, not on by how much."
c19["failure_case"] = f"The food system as a whole is short of O2 (habitat adds {mk} kg/d nominal, up to {rl} kg/d with a room lost, E-217; 5.2 and 9.7 kg/d on the earlier plan); double failures exceed the habitat supply (G214, accepted residual risk)."
c19.setdefault("corrections", []).append({"old": "make about 15 kg of oxygen", "new": f"make about {o2r} kg of oxygen (bigger crop plan, E-340; E-363)"})
json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)
print(json.dumps({"o2": o2, "o2_page": o2r, "transp": tr, "transp_page": tr_r, "makeup": mk, "room_lost": rl, "vessel_t": ves, "value_check": "PASS"}))
