"""E-521 post hoc (not preregistered): how long does humidity stay over 80% after half a loop is lost, with half the lights back only once 15 min have passed and humidity is under 80%?"""
import json
from room_E521_A2 import *
out = {}
for g in G:
    for sw in [{}] + [dict(lai=2.), dict(lai=6.), dict(alpha=.7), dict(alpha=1.), dict(water=5.), dict(lag=0.), dict(lag=1200.), dict(shape="linear"), dict(heat="running")]:
        st = {}; s = Room(g, **sw)
        def f(t, x):
            if t >= 900 and x["RH"] < .795: st.setdefault("on", t)
            b = "on" in st; return day(s, loops=(0, 1), light=1. if t <= 10 else .5 if b else 0., other=s.Qo if t <= 10 else s.shed + heater(x), co2=s.co2up if t <= 10 else s.co2up / 2 if b else 0.)
        o = s.run(f, 3, dt=.5, rec=20); z = [r for r in o if r[0] > st.get("on", 1e9) / 60]
        out[f"{g} " + (",".join(f"{a}={b}" for a, b in sw.items()) or "middle")] = dict(lights_back_min=round(st.get("on", -60) / 60, 1), T_max=round(max(r[1] for r in z), 2) if z else None, RH_max_after=round(max(r[2] for r in z), 2) if z else None)
json.dump(out, open("posthoc_A2_E521.json", "w"), indent=1)
for g in G: q = [v for k, v in out.items() if k.startswith(g)]; print(g, "lights back after", min(v["lights_back_min"] for v in q), "to", max(v["lights_back_min"] for v in q), "min; T max", max(v["T_max"] for v in q), "RH max", max(v["RH_max_after"] for v in q))
