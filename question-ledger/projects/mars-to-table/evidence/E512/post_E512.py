"""E-512 A1: sums with the 0.25 m3 bag. Usage: python3 post_E512.py results_E512.json ../E511/results_heater_E511.json out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
r, h = (json.load(open(f)) for f in sys.argv[1:3]); W = {"0.028": .3048, "0.10": .5, "0.25": .5, "0.50": 1., "1.00": 1.}; T = r["bags"]["table"]
ok = {k: v for k, v in T.items() if v["PASS"] and W[k] <= .85}; best = min(ok, key=lambda k: ok[k]["t"][0]); b = T[best]
parts = {"liner": r["liner"]["mass_t"], "soil-bag cloth": b["t"], "ducts and pipes": r["ducts"]["mass_t"]}; new = [round(sum(v[i] for v in parts.values()), 2) for i in (0, 1)]; ch = [round(n - w, 2) for n, w in zip(new, r["was_sum_t"])]
out = dict(pick_m3=best, bag=b, parts_t=parts, sum_t=new, was_sum_t=r["was_sum_t"], change_t=ch, band_ok={k: v[1] / v[0] <= 1.6 for k, v in parts.items()}, base_t={"Moon": [round(238.7 + ch[0], 1), round(307.5 + ch[1], 1)], "Mars": [round(251.2 + ch[0] + h["net_t"][0], 1), round(327.9 + ch[1] + h["net_t"][1], 1)]}); json.dump(out, open(sys.argv[3], "w"), indent=1); print(json.dumps(out))
