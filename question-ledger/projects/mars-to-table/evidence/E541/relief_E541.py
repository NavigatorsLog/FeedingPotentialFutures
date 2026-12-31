"""One air bottle lets go through its burst disc: how high does the room get? Added after the run, when a blind reader of packet P458 asked for the bottles' relief. AI safety gate not yet passed; human review required (DR-25)."""
import json, os
here = os.path.dirname(os.path.abspath(__file__)); d = json.load(open(here + "/inputs_E541.json"))["cabin"]; r = json.load(open(here + "/results_E541_A4.json"))["R4"]; n = 6
O = {"rule": "cabin + fire + one bottle must stay below the relief valves", "relief_kPa": d["relief_kPa"]["v"]}
for s in ("growth room, under the floor at the pumps", "corridor piece", "cellar"):
    one = r[s]["rise_kPa"] / n; t = d["kPa"]["v"] + d["fire_kPa"]["v"] + one; O[s] = {"one_bottle_kPa": round(one, 2), "room_with_a_fire_kPa": round(t, 1), "passes": t < d["relief_kPa"]["v"]}
json.dump(O, open(here + "/relief_E541.json", "w"), indent=1); print(O)
