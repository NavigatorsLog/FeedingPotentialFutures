"""E-522: what the larger room air flow and a faster-growing wheat would bring with them. Hand sums, reported and not judged. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
es = lambda t: .61121e3 * math.exp((18.678 - t / 234.5) * (t / (257.14 + t))); g = lambda t, rh: rh * es(t) * 18.015 / 8.314 / (t + 273.15); d = g(23, .75) - g(22, .5)
r = json.load(open("results_dampers_A4_E522.json")); mean = lambda b, w, k: r[f"option | {b} | wheat {w} | dark {k}"]["mean"]; out = dict(vapour_g_m3=round(d, 2), vapour_kg_d={}, latent_kW={})
for nm, q in (("today, 176 m3/h", 176), ("wheat 56", mean("full", 56, .3)), ("wheat 96", mean("full", 96, .3)), ("highest case", max(v["mean"] for k, v in r.items() if k.startswith("option |")))): out["vapour_kg_d"][nm] = round(q * d * 24 / 1000, 1); out["latent_kW"][nm] = round(q * d * 2450 / 3.6e6, 2)
A = 5013.45 / 56 + 66.02 * (5013.45 / 56) / 83.669; out["lit_wheat_m2"] = round(A, 1)
for o in (78, 96, 129): out[f"extra straw at {o} g O2, kg/d dry, grain as planned"] = round((o / 56 * 50 - 50) * A / 1000, 1)
out["residue today kg/d dry"] = 7.33; json.dump(out, open("side_effects_E522.json", "w"), indent=1); print(out)
