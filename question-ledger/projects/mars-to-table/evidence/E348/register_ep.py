"""E-348: register Rev EP values derived from E-348 result files (never read back from the drawings). Append-only."""
import json, shutil
R = "/home/claude/m2t_research"; REGF = f"{R}/E331/checker/registry_e331.json"
reg = json.load(open(REGF)); L = reg["values"] if "values" in reg else reg
new = []
def add(v, what): new.append({"v": round(float(v), 6), "src": "E-348", "what": what})
D = json.load(open("results_DR106.json")); B = json.load(open("results_E160_n10.json"))
add(D["kWh"], "DR106 kWh per unit (500 cells x 3.2 V x 66 Ah)"); add(D["pack_kg_each"], "DR106 pack kg each (1,385 x 10/8)")
def leaves(o, p):
    if isinstance(o, dict): [leaves(v, f"{p}.{k}") for k, v in o.items()]
    elif isinstance(o, list): [leaves(v, f"{p}[{i}]") for i, v in enumerate(o)]
    elif isinstance(o, (int, float)) and not isinstance(o, bool): add(o, p)
leaves(B, "E160n10")
bat = 2 * D["pack_kg_each"]; add(bat, "derived D-205 battery packs, two units")
old_hw = [x for x in L if x.get("src") == "E-340" and x.get("what", "").startswith("derived D-205 Moon electrical hardware")][0]["v"]
add(old_hw - 2 * 1558 + bat, f"derived D-205 Moon electrical hardware: Rev EO {old_hw:,.1f} kg minus the DR-63 packs (2 x 1,558) plus the DR-106 packs (2 x {D['pack_kg_each']}); bays unchanged")
shutil.copy(REGF, "registry_before_E348.json")
L.extend(new); json.dump(reg, open(REGF, "w"), indent=1); json.dump(new, open("registry_added_E348.json", "w"), indent=1)
print(len(new), [(x["v"], x["what"][:50]) for x in new if x["what"].startswith(("derived", "DR106"))])
