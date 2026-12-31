"""E-546 to E-548: what the new things weigh, for the mass register (v1.20). Ranges are Claude's planning guesses unless a source is named [CL]. AI safety gate not yet passed; human review required (DR-25)."""
import json
L = json.load(open("results_E547.json")); A = json.load(open("/home/claude/e546w/ev/add_E546.json")); n = len(json.load(open("lamps.json"))["lamps"]) + 2; D = L["D light"]; lock = L["E-548 lock"]["mass_t"]
o = {"lamps_drawn": n, "lamps_in_the_sum": D["lamps"]}
o["M-58 escape lights and their batteries, t"] = [round(v / 1000, 2) for v in D["all_kg"]]
f = [20, 45]; o["dust filter, fan and counter, kg [CL]"] = f; o["M-59 surface lock, t"] = [round(lock[0] + f[0] / 1000, 2), round(lock[1] + f[1] / 1000, 2)]
s = sum(A["frame_kg_each"].values()); o["steel frames, kg"] = s; o["M-60 frames that keep two openings in the soil free, t"] = [round(s * 2700 / 7850 / 1000, 2), round(s / 1000, 2)]
k = {"four breathing sets, two in the cellar and two in the lock [CL]": [32, 48], "hook, two dampers, gate [CL]": [12, 20], "131 signs of thin aluminium, 0.1 to 0.2 kg each, and floor marking [CL]": [16, 34]}; o["M-61 parts, kg"] = k
o["M-61 safety things, t"] = [round(sum(v[i] for v in k.values()) / 1000, 2) for i in (0, 1)]; json.dump(o, open("mass_E547.json", "w"), indent=1); print(json.dumps(o, indent=0))
