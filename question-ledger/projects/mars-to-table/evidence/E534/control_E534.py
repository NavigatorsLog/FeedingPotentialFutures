"""C1, C3 and C4 on E-530's own calendars; draws no new calendar. AI safety gate not yet passed; human review required (DR-25)."""
import json, sim_E534 as S
J = json.load(open('/home/claude/e530w/inputs_E530.json')); R = json.load(open('/home/claude/e530w/results_E530_A1.json'))["base"]; W0 = S.world(None, "W0", 0); out = {}; bad = 0
def up(u):
    x = J["upsets"][u]; plan = J["schedules"][x["of"]]; real = [x["change"].get(str(i), c) if str(i) in x["change"] else c for i, c in enumerate(plan)]; return [c for c in real if c], plan
C = {c: (J["schedules"][c], J["schedules"][c]) for c in R["planned"]}; C.update({u: up(u) for u in R["upsets"]})
for k, (real, plan) in C.items():
    a = S.run("forecast", None, W0, e530=(real, plan)); b = (R["planned"].get(k) or R["upsets"].get(k))["Forecast, calendar"]; same = all(a[q] == b[q] for q in ("brought_kg", "lowest_kg", "food_share", "lost_share", "sown_m2", "let_out_kg")); bad += not same
    out[k] = dict(same=same, here=[a[q] for q in ("brought_kg", "lowest_kg", "food_share", "sown_m2")], e530=[b[q] for q in ("brought_kg", "lowest_kg", "food_share", "sown_m2")], books=round(a["books"], 6))
L = [dict(ps=0, pe=700, pn=15, rs=0, re=700, rn=15, ke=700)]
print(json.dumps(out, indent=0)[:2500]); print("C1", "PASS" if not bad else "FAIL"); print("C4", {c: round(sum(q) / len(q), 6) for c, (q, a, b) in S.CUR.items()}); print({c: (round(a, 1), round(b, 1)) for c, (q, a, b) in S.CUR.items()})
for w in ("W0", "W1"):
    a = S.run("full", L, S.world(None, w, 700)); print(w, "books", a["books"], "food", a["food_share"], "brought", a["brought_kg"], a["lowest_kg"])
# carbon in a crop at the planned rate: uptake against food and waste
import collections
for c in sorted({b["c"] for b in S.BATCH}):
    upk = S.O2(c, 56.) * S.O2C; wa = S.INED(c, 56.) * S.C * S.CC; print(c, "uptake g CO2", round(upk, 1), "waste", round(wa, 1), "left for food as dry g", round((upk - wa) / S.C / S.CC, 1), "kcal", round(S.KC[c], 1), "kcal per dry g", round(S.KC[c] / ((upk - wa) / S.C / S.CC), 2))
json.dump(out, open("control_E534.json", "w"), indent=1)
