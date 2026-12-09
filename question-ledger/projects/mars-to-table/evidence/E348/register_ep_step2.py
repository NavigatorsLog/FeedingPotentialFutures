"""E-348 step 2: src_check_ep.py flagged '15.5' on D-205's ESM table. It is the hardware total / 1000 by the generator's own arithmetic
(d205_section_ep.py: f"{hw / 1000:.1f}"), so the tonnes value is derived from the registered total and appended. Run once."""
import json
REGF="/home/claude/m2t_research/E331/checker/registry_e331.json"; reg=json.load(open(REGF))
add=json.load(open("registry_added_E348.json")); hw=[x for x in add if x["what"].startswith("derived D-205 Moon electrical hardware")][0]["v"]
v={"v":round(hw/1000,6),"src":"E-348","what":"derived D-205 ESM row: electrical hardware in t (hw / 1000, as the generator)"}
reg["values"].append(v); add.append(v); json.dump(reg,open(REGF,"w"),indent=1); json.dump(add,open("registry_added_E348.json","w"),indent=1); print(v)
