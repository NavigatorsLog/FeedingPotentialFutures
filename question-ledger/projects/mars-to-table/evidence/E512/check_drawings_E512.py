"""E-512 drawing check: are 75 mm, the half water, the leak limit and the three choices on the sheets, and are the old figures gone? Reads texts from a build's manifests and the results files, never the drawing program. Usage: check_drawings_E512.py BUILD_DIR EVIDENCE_DIR
AI safety gate not yet passed; human review required (DR-25)."""
import json, os, sys
D, EV = sys.argv[1:3]; J = lambda p: json.load(open(os.path.join(EV, p))); G = ("G1", "G2", "G3", "G4"); t5 = J("E510/results_E510.json")["layouts"]["a: 91 panels, 50 mm deep"]["table"]; M = J("E507/results_post_E507.json")["picked floor"]["moon"]; H = J("E511/results_heater_E511.json"); L = J("E511/results_E511.json"); P = J("E512/results_post_E512.json"); C = J("E512/results_E512.json")["liner"]["pick_mm"]
def T(s): p = os.path.join(D, f"manifest_{s}.json"); return [t["text"].strip() for t in json.load(open(p, encoding="utf-8"))["texts"]] if os.path.exists(p) else []
txt = lambda s: " ".join(T(s)); has = lambda s, *w: all(x in txt(s) for x in w); no = lambda s, *w: bool(txt(s)) and all(x not in txt(s) for x in w); cells = lambda s, *w: all(x in T(s) for x in w); f1 = lambda v: f"{v:.1f}"; R = lambda q, k: f"{min(v[k] for v in q):.0f} to {max(v[k] for v in q):.0f}"; r = {}
mo, ma = [M[g] for g in G], [t5[g] for g in G]
r["75 mm drawn, 50 mm gone"] = cells("D-802", "75 mm aerogel") and no("D-802", "50 mm aerogel", "Christopher decides") and has("D-802", "DR-206", "keep 50 mm")
r["Mars table"] = all(cells("D-802", *[f1(v[k]) for v in ma]) for k in ("before_soil", "settled", "middle")) and has("D-802", "needed 6.1", "needed 11.5")
r["leak limit and start-up test"] = has("D-802", f"at most {L['limit_new'][0][0]:.0f} W/K a room", f"more than {H['startup_limit_W_K']:.0f} W for each degree", "HOLD 188")
r["bags"] = has("D-802", "1.0 x 0.5 x 0.5 m, 375 kg", "woven aramid", f"about {P['bag']['count']:,}")
r["vessel sheet"] = has("D-400", "half on Mars", R(mo, "settled") + " h under its soil", R(ma, "settled") + " h on Mars", R(mo, "before_soil") + " and " + R(ma, "before_soil") + " h", "75 mm of insulation, the rest 50 mm") and no("D-400", "46 L/m2")
r["water panels"] = has("D-803", "50 mm on Mars, with half the water", "91 to a room")
r["liner and ducts"] = has("D-803", f"{C['people pass, 685 N']:.1f} mm where people pass", f"{C['closed off, 165 N']:.1f} mm behind racks", "aluminium, 0.64 mm")
r["heater"] = cells("D-340", f1(H["kW_a_room"]), f1(H["gas_t"]), "{} to {}".format(*(f1(v) for v in H["composite_t"]))) and no("D-340", "2.4 to 2.8", "50 mm aerogel (kW)")
r["base totals"] = cells("D-205", *("{:.0f} to {:.0f}".format(*P["base_t"][w]) for w in ("Moon", "Mars")))
r["hold listed"] = has("D-005", "Leaks past the Mars insulation")
print(json.dumps(r, indent=1)); print("ALL" if all(r.values()) else "NOT ALL"); print("failed on this set:", len([k for k in r if not r[k]]), "of", len(r))
