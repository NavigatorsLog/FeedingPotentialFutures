"""E-450 screen. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E450.json")); lim = I["mass_limit_frac"]["v"]; salt = I["salt_ferment_frac"]["v"]
def verdict(import_frac, safe, equip_existing, unsourced=False):
    if import_frac is not None and import_frac > lim: return "REJECT (R1 mass)"
    if not safe: return "REJECT (R2 safety)"
    if not equip_existing or unsourced: return "CHECK"
    return "ADOPT"
S = {
 "grains_legumes": {"dry storage at wheat <=13%, soy <=11% moisture, sealed bins": verdict(0, True, True),
                    "freezing": verdict(0, True, True) + " (not needed: dry storage keeps)"},
 "tubers": {"cool storage: potato 4 to 10 C, sweet potato 12.5 to 15 C (two zones)": verdict(0, True, False),
            "drying (flakes)": verdict(0, True, True), "freezing": verdict(0, True, True),
            "home canning (low-acid)": verdict(0, False, False)},
 "fruit_vegetables": {"lactic fermentation (pepper)": verdict(salt[1], True, True), "drying (tomato, pepper)": verdict(0, True, True),
                      "vinegar pickling": verdict(0.5, True, True, unsourced=True), "freezing": verdict(0, True, True)},
 "greens": {"lettuce: do not overgrow (plan planting to eating)": verdict(0, True, True),
            "kale: lactic fermentation": verdict(salt[1], True, True), "kale: drying": verdict(0, True, True)},
 "mushrooms": {"drying": verdict(0, True, True)},
 "all": {"do not overgrow: plan planting to eating": verdict(0, True, True)}}
ctl = S["fruit_vegetables"]["vinegar pickling"].startswith("REJECT (R1") and S["fruit_vegetables"]["lactic fermentation (pepper)"] == "ADOPT"
res = {"screen": S, "salt_frac": salt, "control_pass": ctl}
json.dump(res, open("results_E450.json", "w"), indent=1); print(json.dumps(res, indent=1))
