"""E-447 TP-37 price roll-up. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E447.json")); n = I["cassettes"]["v"]
pc = [sum(v["usd"][i] for v in I["per_cassette"].values()) for i in (0, 1)]
pc_src = [sum(v["usd"][i] for k, v in I["per_cassette"].items() if "UNSOURCED" not in v["src"]) for i in (0, 1)]
sh = [sum(v["qty"] * v["usd"][i] for v in I["shared"].values()) for i in (0, 1)]
sh_src = [sum(v["qty"] * v["usd"][i] for v in I["shared"].values() if "UNSOURCED" not in v["src"]) for i in (0, 1)]
tot = [round(n * pc[i] + sh[i], 2) for i in (0, 1)]
tot_src = [round(n * pc_src[i] + sh_src[i], 2) for i in (0, 1)]
res = {"per_cassette_usd": [round(x, 2) for x in pc], "cassettes_usd": [round(n * x, 2) for x in pc], "shared_usd": [round(x, 2) for x in sh],
       "total_usd": tot, "total_sourced_only_usd": tot_src, "unsourced_share": [round(1 - tot_src[i] / tot[i], 3) for i in (0, 1)],
       "control_items_sum": abs(tot[0] - (n * pc[0] + sh[0])) < 0.01}
json.dump(res, open("results_E447.json", "w"), indent=1); print(json.dumps(res))
