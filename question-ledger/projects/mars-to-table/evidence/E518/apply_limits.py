"""Fill three blank limits cells in the catalog (found by a blind reader of packet P409, 2026-12-29). AI safety gate not yet passed; human review required (DR-25)."""
import json
p = "site/assets/data/catalog.json"; raw = open(p, encoding="utf-8").read(); c = json.loads(raw); A = " (Cell was blank until 2026-12-29; found by blind review P409.)"
L = {"E-377": "Six answers only, checked by the same AI that wrote them; whether each new answer is right rests on the blind reviews that followed (P291 to P293). No new data.",
     "E-378": "The 23.7 min route is a model time, with no drill behind it; set durations are the makers' ratings, not measured here. The 40% O2 45 min set stays below 1.5 times the route in case B.",
     "E-379": "Two answers only, checked against the record by the same AI that wrote them; no new data. How likely the shared bus source is to fail was not worked out here (OI-128)."}
n = 0
for r in c["Experiments"]["rows"]:
    if r[0] in L: assert not r[6]; r[6] = L[r[0]] + A; n += 1
assert n == 3; open(p, "w", encoding="utf-8").write(json.dumps(c, indent=1, ensure_ascii=False)); print(n)
