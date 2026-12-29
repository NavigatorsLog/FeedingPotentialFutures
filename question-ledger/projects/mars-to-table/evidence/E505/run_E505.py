"""E-505: count and weigh the equipment that is in no total. Usage: python3 run_E505.py REPO out.json
AI safety gate not yet passed; human review required (DR-25)."""
import glob, json, math, re, sys
REPO, OUT = sys.argv[1:3]; EV = REPO + "/question-ledger/projects/mars-to-table/evidence/"; tags = set(); AL, ST = 2700., 7850.
for f in glob.glob(EV + "drawings/D-*.json"): tags |= {s["tag"] for s in json.load(open(f))["symbols"] if s.get("tag")}
tags = {t for t in tags if "-E-" not in t}                                                      # Earth-only sheets' own equipment
def count(pre): return sum(4 if "Gn" in t else 1 for t in tags if t.split("-")[0] in pre)
ell = lambda D: 1.084 * D * D                                                                    # one 2:1 end cap
area = lambda D, L: math.pi * D * L + 2 * ell(D)
liner = 4 * area(7.40, 13.667) + area(7.40, 12.67) + area(3.24, 26.1) - ell(3.24); shell = 4 * area(7.70, 13.667) + area(7.70, 12.67) + area(3.44, 26.1) - ell(3.44)
def duct(a):                                                                                     # growth room: two supply halves and a return, as the 3D model shapes them
    w = min(.96, math.sqrt(a / 2) * 1.05); h = a / 2 / w; r = .96 if a > 1.4 else .86; return 12.6 * (2 * 2 * (w + h) + 2 * (r + a / r)) + 8
ducts = sum(duct(a) for a in (.74, .81, 1.70, 1.93)) + 60                                        # 60 m2 for the commons, hoods and corridor [CL]
soil = 1382.; bag1 = 6 * .3048 ** 2 * 1.15; n1 = soil / .3048 ** 3; big = 2 * (.5 * .5) + 4 * .5 * 1.; nb = soil / .25
inst = count({"AT", "PT", "LT", "FT", "TT", "TE", "MT", "FL", "FS", "LS", "TS", "TSH", "TSL", "PDT", "PI", "PG", "HS", "WDT", "ZS", "ZSE", "ZSG", "VT", "DT", "IMD", "ANN", "HP"}); ctl = count({"CTL"}); xv = count({"XV"}); hand = count({"V", "HV"}); pfe = count({"PFE"}) + 3; kit = count({"KIT"})
wm = {k: count({"WM"}) for k in (0,)}[0]; L = []
def line(g, what, n, lo, hi, how, src): L.append(dict(group=g, what=what, count=n, unit_kg=[round(lo, 3), round(hi, 3)], t=[n * lo / 1000, n * hi / 1000], how=how, src=src))
line("liner", "inside liner with the triangle pattern (DR-45), m2", round(liner), .4e-3 * AL, 1.0e-3 * AL, "pressed aluminium, 0.4 to 1.0 mm [CL]", "D-400 sizes; DR-45")
line("soil-bag cloth", "bags of one cubic foot, whole base", round(n1), bag1 * .10, bag1 * .30, "0.10 to 0.30 kg per m2 of woven cloth [CL], 15% for seams", "E-484: 1,382 m3, one cubic foot each")
line("ducts and pipes", "air ducts, m2 of sheet", round(ducts), .5e-3 * AL * 1.15, 1.0e-3 * AL * 1.20, "0.5 mm [CL] to 1.0 mm (building practice for sides up to 1.5 m)", "D-311 areas; walkthrough lengths")
line("ducts and pipes", "pipes in a growth room: 210 m of small tube to the trays, 110 m of 25 to 50 mm", 4, 210 * .10 + 110 * .45, 210 * .25 + 110 * 1.2, "lengths and kg per m [CL]", "D-300, D-310, walkthrough")
line("ducts and pipes", "pipes in the corridor and commons, m", 180, .9, 2.8, "50 to 75 mm lines, length and kg per m [CL]", "D-700, D-500")
line("cable trays", "m of tray, 300 mm wide", round(4 * 26.1 + 5 * 2 * 14), 10.24 / 3 * AL / ST * .8, 10.24 / 3 * AL / ST * 1.6, "maker's steel tray at aluminium's weight", "E-165 (corridor), rooms [CL]")
line("sensors", "instruments on the sheets", inst, .4, 1.5, "sensor, bracket and 15 m of cable [CL]", "counted from the sheets")
line("controllers", "control cabinets", ctl, 8., 25., "[CL]", "counted from the sheets"); line("safety boards", "safety system and its boards SIS-01, PNL-SYS-A, PNL-SYS-B", 3, 25., 80., "[CL]", "D-600, D-205")
line("safety shutoff valves", "shutoff valves with actuator", xv, 1., 4., "[CL]", "counted from the sheets"); line("safety shutoff valves", "handwheel valves", hand, .3, 1.5, "[CL]", "counted from the sheets")
line("breathing sets", "60 min sets: 15 in the commons, four in each growth room", 31, 14., 14., "on record", "OI-162; D-610"); line("hoods", "filtering escape hoods", 31, .7, 2., "[CL]", "D-610, D-700")
line("extinguishers", "portable mist extinguishers, three in the corridor added", pfe, 6., 10., "[CL]", "counted from the sheets"); line("mist", "stored-pressure mist systems: tank, water, gas, pipe, nozzles", count({"WM"}), 25., 90., "[CL]", "D-620")
line("mist", "breathing air bottles CYL-SP and nitrogen bottle", 4, 12., 35., "[CL]", "D-700, D-500"); line("refuge kits", "carbon dioxide kits", kit, 4., 7.7, "high end on record", "E-376")
line("Lookout window", "window, frame, heaters, shutter", 1, 150., 940., "one 0.8 m window with four panes, to half of ESA's Cupola (1,880 kg, seven windows)", "ESA Cupola fact sheet; OI-187")
line("trace heating", "heaters on outside lines", 1, 20., 80., "[CL]", "D-340"); line("ground supports", "stands under the corridor, 2.13 m high", 7, 45., 130., "aluminium to steel frames [CL]", "E-484, HOLD 179")
line("furniture and hand tools", "15 seats, tables, benches, tools", 1, 280., 700., "[CL]", "D-500, D-413"); line("Moon dust lock", "tunnel 1.6 m across, 2.2 m long, two hatches, fan and filter", 1, 350., 900., "shell 3 to 5 mm, hatches as the escape tunnels (E-503), rest [CL]", "D-406")
names = {"breathing sets", "hoods", "extinguishers", "mist", "refuge kits", "sensors", "controllers", "safety boards", "safety shutoff valves", "Lookout window", "trace heating", "Moon dust lock", "soil-bag cloth", "ground supports", "crane", "offloading gear", "liner", "ducts and pipes", "cable trays", "furniture and hand tools"}
apart = {"crane": "only 146 kg of structure for a smaller crane on record (SRC-365); nobody has chosen one", "offloading gear": "belongs to the lander (OI-585)"}; oi = next(r for r in json.load(open(REPO + "/site/assets/data/catalog.json"))["OpenItems"]["rows"] if r[0] == "OI-599")[1]
def r1(lines): have = {l["group"] for l in lines} | set(apart); return sorted(n for n in names if n not in have), sorted(n for n in names if not all(w in oi.lower() for w in re.findall(r"[a-z]+", n.lower()) if w not in ("soil", "bag", "and", "moon", "hand")))
miss, unknown = r1(L); C1 = math.pi * .1 * .7e-3 * ST; C2 = (.300 + 2 * .050 + 2 * .012) * 1.2e-3 * ST * 3; sums = {}
for s in ("Moon", "Mars"): K = [l for l in L if s == "Moon" or l["group"] != "Moon dust lock"]; sums[s] = [round(sum(l["t"][i] for l in K), 2) for i in (0, 1)]
E503 = json.load(open("../E503/results_E503.json"))["R3"]["new_base_t"]; new = {s: [round(E503[s][i] + sums[s][i], 1) for i in (0, 1)] for s in sums}; ins = json.load(open(EV + "E489/results_E489.json"))["insulated_m2"]
grp = {}
for l in L: g = grp.setdefault(l["group"], [0., 0.]); g[0] += l["t"][0]; g[1] += l["t"][1]
out = dict(controls=dict(C1_kg=round(C1, 3), C2_kg=round(C2, 2), C3_growth_rooms_m2=round(4 * area(7.70, 13.667)), E489_m2=ins, all_shells_m2=round(shell), decoy_fails=bool(r1([l for l in L if l["group"] != "liner"])[0])), R1=dict(missing=miss, not_in_OI599=unknown, PASS=not miss and not unknown), lines=L, groups_t={k: [round(x, 2) for x in v] for k, v in grp.items()}, R3_material=[k for k, v in grp.items() if v[1] > 2.3], sum_t=sums, before_t=E503, new_base_t=new, big_bags=dict(count=round(nb), m2=round(nb * big * 1.15), t=[round(nb * big * 1.15 * x / 1000, 2) for x in (.10, .30)]), left_out=apart, diggers_t=.53)
out["controls"]["all_pass"] = bool(abs(C1 / 1.75 - 1) <= .05 and abs(C2 / 10.24 - 1) <= .25 and out["controls"]["decoy_fails"] and abs(4 * area(7.70, 13.667) / ins[0] - 1) <= .03)
json.dump(out, open(OUT, "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "lines"}, indent=1)); [print(l["group"], "|", l["what"][:50], "|", l["count"], [round(x, 2) for x in l["t"]]) for l in L]
