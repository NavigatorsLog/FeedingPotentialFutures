"""E-349: register Rev EQ values derived from results_E349.json (never read back from the drawings). Append-only."""
import json, shutil
REGF = "/home/claude/m2t_research/E331/checker/registry_e331.json"; reg = json.load(open(REGF)); r = json.load(open("results_E349.json"))
new = [{"v": r[k], "src": "E-349", "what": w} for k, w in (("panel_converters_kg_P10", "panel converters on the bigger plan (612.8 + (529.09 - 337.1) x 1.8)"), ("hw_new_kg", "D-205 Moon electrical hardware on the bigger plan"),
       ("hw_new_t", "D-205 ESM row: electrical hardware in t"), ("moon_total_t", "D-205 total now, Moon (E-182 + electrical change since)"), ("mars_total_t", "D-205 total now, Mars (E-182 + electrical change since)"))]
shutil.copy(REGF, "registry_before_E349.json"); reg["values"].extend(new); json.dump(reg, open(REGF, "w"), indent=1); json.dump(new, open("registry_added_E349.json", "w"), indent=1); print(new)
