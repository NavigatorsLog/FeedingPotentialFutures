"""E-489: what the base weighs on the current design. Reads the frozen inputs, the mass register and the Rev FW sheet records. Usage: python3 run_E489.py REPO_ROOT"""
import math, json, csv, glob, re, sys, os
R = sys.argv[1]; I = json.load(open("inputs_E489.json")); r1 = lambda v: round(v, 2)
# ---- the register: lines, ranges, and control C1
reg = {w: [0.0, 0.0] for w in ("moon", "mars")}; names = []
for row in csv.DictReader(open(os.path.join(R, I["register"]), encoding="utf-8")):
    names.append((row["line"], row["item"] + " " + row["source"] + " " + row["status"]))
    if row["line"].count(".") or row["in_ESM_boundary"] != "yes": continue
    for w in reg:
        v = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", row[f"{w}_t"].replace(" to ", " "))] or [0.0]; reg[w][0] += v[0]; reg[w][1] += v[-1]
c1 = {w: [r1(x) for x in reg[w]] + I["E239_range_in_v1_7"][w] for w in reg}   # A1: what v1.7 holds
# ---- classes of every tag type (R1). C counted, H by others, E Earth twin only, L a label or a module name, M missing with a mass, U missing with no mass on record
CLASS = {}
def put(cls, why, *tags):
    for t in tags: assert t not in CLASS, t; CLASS[t] = (cls, why)
put("C", "electrical hardware lines (E-156 to E-181, E-349)", "AFD", "ATS", "CB", "EB", "EN", "GFP", "IMD", "ISO", "K", "PCS", "PNL", "REC", "RT", "SA", "TX", "FSP")
put("C", "crop chamber factor, 70.2 kg/m2 (BVAD 4-88)", "TRAY", "AHU", "FN", "DMP", "BDD", "F", "BFP", "UV", "VB", "HTR", "FPV", "FCV", "LCV", "RK")
put("C", "upper tier line (DR-46)", "RKU")
put("C", "LED line (E-034)", "LED")
put("C", "heat rejection factor (E-034, E-233)", "HX", "CV", "TCV", "PDCV", "V", "FCU")
put("C", "structure charge (DR-44: floors, hatches, crossovers, rack frames until sized)", "SHL", "HT", "XO", "MPEV", "PSV", "SBA", "DT")
put("C", "kitchen and stores line (E-015)", "GAL", "CO", "CS", "HOB", "ML", "MUSH", "HD", "BIN", "HWS", "DL")
put("C", "residue loop line (E-021) and register M-11, M-15", "BR", "CAT", "MS", "ESS", "SCR", "TOX", "EIV", "RV", "PG", "RO", "FA")
put("C", "robots line (E-017), mass changed below", "GHR", "LC", "PCK", "RSD", "SR", "TEL", "TSD", "VC", "WSH", "WT", "ES")
put("H", "habitat or site system, by others", "BKP", "ECLSS", "HAB", "HABITAT", "PWR", "TCS", "CMP", "ICE", "LP")
put("E", "Earth twin only", "AL", "BLD", "CH", "DCB", "GEN", "MSK", "O2", "PV", "SWB", "UTIL", "VP")
put("L", "a room, module or sheet label", "BASE", "C1", "G1", "G2", "G3", "G4", "GR", "SP", "SPINE")
put("M", "emergency cooling loop", "RAD")
put("M", "power-free heater", "BNR", "CMB", "EFV", "EV", "FL", "HS", "IGN", "MVV", "PCV", "PI", "PLT", "RP", "RVT", "TE", "TSL", "VO")
put("M", "tanks: freeze water, reserve and nutrient tanks", "TK", "P")
put("M", "CO2 store, larger", "SK")
put("U", "instruments, controllers and the safety layer", "ANN", "AT", "CTL", "DFR", "FS", "FT", "LS", "LT", "MT", "PDT", "PT", "SIS", "TS", "TSH", "TT", "VT", "WDT", "ZS", "ZSE", "ZSG")
put("U", "escape and fire gear: breathing sets, hoods, extinguishers, mist, cylinders, refuge kits", "CYL", "FER", "HP", "KIT", "PBA", "PFE", "QDM", "SE", "WM")
put("U", "safety shutoff valves and handwheels", "XV", "HV")
put("U", "trace heating", "HTT")
put("U", "the Lookout window", "WIN")
tags = {}
for f in glob.glob(os.path.join(R, "question-ledger/projects/mars-to-table/evidence/drawings/D-*.json")):
    if os.path.basename(f)[:4] == "D-00": continue
    for x in json.load(open(f, encoding="utf-8"))["symbols"]:
        g = x.get("tag") or ""
        if g: m = re.match(r"[A-Z]+\d?(?=-|$)|[A-Z0-9]+", g); tags.setdefault(m.group(0) if m else g, set()).add(g)
left = sorted(set(tags) - set(CLASS)); unused = sorted(set(CLASS) - set(tags))
R1 = dict(types=len(tags), left_over=left, not_on_sheets=unused, PASS=not left, by_class={k: sum(CLASS[t][0] == k for t in tags if t in CLASS) for k in "CHELMU"})
# ---- decoys: is an offered item already counted?
def verdict(tag, words):
    if tag in CLASS and CLASS[tag][0] == "H": return "by others"
    hit = [l for l, s in names if all(w.lower() in s.lower() for w in words)]
    return "counted: " + (hit[0] if hit else CLASS[tag][1]) if hit or CLASS.get(tag, ("", ""))[0] == "C" else "missing"
decoys = {"ride-through batteries": verdict("RT", ["ride-through"]), "habitat backup source": verdict("BKP", ["backup source"]), "coolant half loops": verdict("HX", ["coolant half-loops"])}
D_ok = decoys["ride-through batteries"].startswith("counted") and decoys["habitat backup source"] == "by others" and decoys["coolant half loops"].startswith("counted")
# ---- C2
b = I["bvad_4_88_kg_m2"]; c2 = abs(sum(v for k, v in b.items() if k not in ("used", "src")) - b["used"]) <= 0.1
# ---- the lines (R3: low end assumes the NASA factor already covers what it names)
# A2: water is summed from its parts
A = I["lit_m2"]; counted_root = b["root zone, water and nutrients"] * A / 1000; water = [I["added_freeze_t"] + I["tray_t"][i] + I["nutrient_tanks_t"][i] for i in (0, 1)]; body = [k / I["tray_m2"] * A / 1000 for k in I["tray_body_kg"]]
p = I["panels"]; sc = I["added_freeze_t"] / p["for_water_t"]; e = I["tcs_em"]; k = I["connector"]; q = I["co2"]; d = I["dryer"]
mech = b["mechanization"] * A / 1000; x = I["robots"]
L = {"Crop and freeze-protection water beyond NASA's root-zone allowance": [water[0] + body[0] - counted_root, water[1]],
     "Freeze-water panels and UV loop": [p["film_bag_t"] * sc + p["uv_loop_t"], p["HDPE_t"] * sc + p["uv_loop_t"]],
     "Reserve water and its tank": [I["reserve_tank"]["water_t"] + I["reserve_tank"]["tank_t"]] * 2,
     "Emergency cooling loop, main part": [e["radiator_t"][0] + e["rest_t"] - e["counted_t"], e["radiator_t"][1] + e["rest_t"] - e["counted_t"]],
     "Second connector and segment hatches": [k["volume_m3"] * k["old_kg_m3"] / 1000, k["O2_t"] + k["volume_m3"] * (k["new_kg_m3"] - k["old_kg_m3"]) / 1000],
     "First fill of air": I["first_gas_t"], "Food reserve, 2.5 t instead of 1.08": [I["food_reserve"]["now_t"] - I["food_reserve"]["counted_t"]] * 2,
     "Four more rack bays in each room": I["rack_bays_t"], "Electrical hardware on today's plan": [(I["electric"]["E349_added_kg"] + I["electric"]["D205_now_kg"] - I["electric"]["E349_kg"]) / 1000] * 2,
     "Larger CO2 store": [q["register_t"][0] * (q["new_kg"] / q["old_kg"] - 1), q["register_t"][1] * (q["new_kg"] / q["old_kg"] - 1)], "Larger residue dryer": [d["register_t"][0] * (d["scale"][1] / d["scale"][0] - 1), d["register_t"][1] * (d["scale"][1] / d["scale"][0] - 1)]}
W = {"moon": dict(L), "mars": dict(L)}
W["moon"]["Power-free heater"] = I["heater"]["moon"]; W["mars"]["Power-free heater"] = I["heater"]["mars"]
W["moon"]["Robots as drawn"] = [x["moon_L_t"][0] - x["counted_moon_t"] - mech, x["moon_L_t"][1] - x["counted_moon_t"]]; W["mars"]["Robots as drawn"] = [x["mars_S_t"][0] - x["counted_mars_t"] - mech, x["mars_S_t"][1] - x["counted_mars_t"]]
# A5: shell insulation, low end the growth rooms only, high end every shell and the second connector
n = I["insulation"]; hd = lambda D_: 1.084 * D_ ** 2; cyl = lambda D_, L_: math.pi * D_ * L_
grow = 4 * (cyl(n["D_m"], n["growth_cyl_m"]) + 2 * hd(n["D_m"])); d_ = 2 * math.sqrt(k["volume_m3"] / n["connector_m"] / math.pi)
allm2 = grow + cyl(n["D_m"], n["commons_cyl_m"]) + 2 * hd(n["D_m"]) + cyl(n["spine_D_m"], n["spine_m"]) + 2 * hd(n["spine_D_m"]) + cyl(d_, n["connector_m"])
mli = n["mli_kg"] / n["mli_m2"]; W["moon"]["Shell insulation"] = [mli * grow / 1000, mli * allm2 / 1000]; W["mars"]["Shell insulation"] = [n["aerogel_m"] * n["aerogel_kg_m3"][i] * a / 1000 for i, a in enumerate((grow, allm2))]
C4 = abs(grow / 4 - n["E375_growth_m2"]) <= 0.5
out = {}
for w, ls in W.items():
    lo, hi = sum(v[0] for v in ls.values()), sum(v[1] for v in ls.values()); t0 = I["E241_totals"][w]; site = ["Crop and freeze-protection water beyond NASA's root-zone allowance", "First fill of air"]
    out[w] = dict(lines={n: [r1(v[0]), r1(v[1])] for n, v in ls.items()}, added_t=[round(lo, 1), round(hi, 1)], published_t=t0, total_t=[round(t0[0] + lo, 1), round(t0[1] + hi, 1)], added_pct=[round(100 * lo / t0[0], 1), round(100 * hi / t0[1], 1)],
                  water_and_air_t=[round(sum(ls[s][0] for s in site) + I["reserve_tank"]["water_t"], 1), round(sum(ls[s][1] for s in site) + I["reserve_tank"]["water_t"], 1)], material=lo > I["materiality"] * t0[0])
s = I["shells"]; area = lambda L_: math.pi * s["D_m"] * L_ + 2 * 1.084 * s["D_m"] ** 2   # A3: shells by outside area
all_ = lambda L_: [g / area(s["growth_cyl_old_m"]) * (4 * area(L_) + area(s["commons_cyl_m"])) + s["spine_t"] for g in s["growth_t"]]
sh = all_(s["growth_cyl_m"]); C3 = all(abs(a - b) <= 0.1 for a, b in zip(all_(s["growth_cyl_old_m"]), s["E121_t"]))
R4 = dict(shells_t=[r1(v) for v in sh], charge_t=s["charge_t"], room_left_t=[r1(s["charge_t"] - sh[1]), r1(s["charge_t"] - sh[0])], PASS=sh[1] < s["charge_t"])
C1 = all(abs(c1[w][i] - c1[w][i + 2]) <= 0.1 for w in c1 for i in (0, 1))
res = dict(controls=dict(C1_register_vs_E239=c1, C1=C1, C2=c2, C3_E121_reproduced=C3, C4_E375_area=C4, decoys=decoys, decoys_ok=D_ok, all_pass=C1 and c2 and C3 and C4 and D_ok), R1=R1, R2_material=all(o["material"] for o in out.values()), R4=R4, totals=out,
           no_mass_on_record=sorted({v[1] for v in CLASS.values() if v[0] == "U"}) + ["the Moon dust lock DL-M-01 (A1)", "soil bag cloth (OI-589)", "ground supports (OI-590)", "diggers, crane and offloading gear (OI-585)", "floors, floor beams and rack frames, never sized (DR-44)", "inside liner", "air ducts and water pipes", "cable trays", "dining furniture, hand tools and benches"], insulated_m2=[round(grow), round(allm2)])
json.dump(res, open("results_E489.json", "w"), indent=1); print(json.dumps(res, indent=1))
