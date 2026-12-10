"""E-365 rule 3: every new number on Rev ES read back from the sheet records and compared with its source file."""
import json
R = "/home/claude/m2t_research"; B = f"{R}/E071/revES"
P10 = json.load(open(f"{R}/E340/E049_results_P10.json"))["rules"]; E217 = json.load(open(f"{R}/E217/results_E217.json")); F150 = json.load(open(f"{R}/E340/results_E150_P10_al.json"))
g4 = [m for m in P10["R2"]["modules"] if m["name"] == "G4"][0]; A62 = json.load(open(f"{R}/E340/e062_out_P10.json"))["partA"]["modules"]["G4"]
exp = {"D-200": [f"{P10['R2']['totals']['design_kW'] if False else 0:.0f}"]}
def text(s): return " ".join(t["text"] for t in json.load(open(f"{B}/manifest_{s}.json"))["texts"])
d200 = text("D-200"); d610 = text("D-610")
tot = json.load(open(f"{R}/E340/e062_out_P10.json"))["partA"]["totals"]["design_kW"] if "design_kW" in json.load(open(f"{R}/E340/e062_out_P10.json"))["partA"].get("totals", {}) else None
checks = {
 "commons 5.00 kW": (f"{P10['R3']['commons_kW']:.2f}", d200, "load of 5.00 kW"),
 "G4 feeder 390 A": (f"{F150['C1']['g4_normal_A_at_160']:.0f}", d200, "about 390 A"),
 "G4 essential 58 kW": (f"{A62['design_kW'] - g4['lighting_kW']:.0f}", d200, "about 58 kW at design"),
 "connected 288.4 kW": (None, d200, "toward 288.4 kW"),
 "crop O2 15.56": (f"{P10['R2']['totals']['o2_kg_d']:.2f}", d610, "15.56"),
 "make-up 4.7": (f"{E217['P10']['full']['o2_makeup_kg_d']:.1f}", d610, "4.7"),
 "room lost 9.4": (f"{E217['worst_E199_basis_P10']:.1f}", d610, "9.4"),
 "peak removal 0.036": (f"{E217['P10']['full']['peak_removal_kg_h']:.3f}", d610, "0.036"),
 "peak supply 0.50": (f"{E217['P10']['full']['peak_supply_kg_h']:.2f}", d610, "0.50"),
}
out = {}
for k, (src, txt, shown) in checks.items():
    ok = shown in txt and (src is None or src in shown)
    out[k] = {"source": src, "shown": shown, "pass": ok}
# 288.4: E-339's registered P10 connected design load
reg = json.load(open(f"{R}/E331/checker/registry_e331.json"))["values"]
c = [v for v in reg if str(v["what"]).startswith("P10 connected design load")]
out["connected 288.4 kW"]["source"] = f"{float(c[0]['v']):.1f} ({c[0]['src']})"; out["connected 288.4 kW"]["pass"] = f"{float(c[0]['v']):.1f}" == "288.4" and "toward 288.4 kW" in d200
out["all_pass"] = all(v["pass"] for v in out.values() if isinstance(v, dict))
json.dump(out, open("value_check.json", "w"), indent=1); print(json.dumps(out, indent=1))
