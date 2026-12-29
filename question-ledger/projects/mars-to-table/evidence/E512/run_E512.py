"""E-512: inside liner, soil bags, ducts. Usage: python3 run_E512.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, math, os, sys
EV = os.environ.get("M2T_EVIDENCE", "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence"); L5 = {l["what"][:20]: l for l in json.load(open(EV + "/E505/results_E505.json"))["lines"]}
AL = 2700.; ell = lambda D: 1.084 * D * D; area = lambda D, L: math.pi * D * L + 2 * ell(D); out = {}
# 1 liner
def rib(t, F, n, h=.012, w=.025, span=.5):                                # hat rib pressed from the sheet, sheet between ribs works with it over 30 t each side
    top, web, base = w * t, 2 * h * t, 2 * 30 * t * t; Atot = top + web + base; y = (top * h + web * h / 2) / Atot; I = top * (h - y) ** 2 + web * (h * h / 12 + (h / 2 - y) ** 2) + base * y * y
    return 1.25 * F / n * span / 8 * max(y, h - y) / I / 1e6              # MPa, ends held by the next bays
T = (.4, .5, .6, .8, 1.0); Y = 193.; tab = {f: {t: round(rib(t / 1000, F, 2)) for t in T} for f, F in (("people pass, 685 N", 685.), ("closed off, 165 N", 165.))}
pick = {f: next((t for t in T if v[t] < Y), None) for f, v in tab.items()}
R, FL = 3.70, 1.27; th = 2 * math.acos(FL / R); low_cyl = th / (2 * math.pi); seg = (R * R / 2 * (th - math.sin(th))) / (math.pi * R * R)
room = lambda L: (math.pi * 7.40 * L * (1 - low_cyl) + 2 * ell(7.40) * (1 - seg)); above = 4 * room(13.667) + room(12.67) + area(3.24, 26.1) - ell(3.24); whole = 4 * area(7.40, 13.667) + area(7.40, 12.67) + area(3.24, 26.1) - ell(3.24)
stretch, clips = 1.05, (.10, .25); tm = .35 * pick["people pass, 685 N"] + .65 * pick["closed off, 165 N"] if None not in pick.values() else None
lin = [round(above * tm / 1000 * AL * stretch * (1 + c) / 1000, 2) for c in clips] if tm else None
out["liner"] = dict(rib_MPa=tab, yield_MPa=Y, pick_mm=pick, area_all_m2=round(whole), area_above_floor_m2=round(above), mean_mm=round(tm, 3) if tm else None, mass_t=lin, was_t=[2.63, 6.58])
# 2 bags
soil, rho, gM = 1382., 1500., 3.71; S = {"0.028": (.3048, .3048, .3048), "0.10": (.5, .5, .4), "0.25": (1., .5, .5), "0.50": (1., 1., .5), "1.00": (1., 1., 1.)}; Kp = 3.; bags = {}
for nm, (l, w, h) in S.items():
    V = l * w * h; n = soil / V; cloth = 2 * (l * w + l * h + w * h); s1 = rho * gM * 3.9; B = min(l, w); Tn = s1 * B / (2 * (B / h * Kp - 1)); need = 10 * Tn / 100
    fits = abs(round(.5 / w) * w - .5) < .01 or abs(round(.5 / h) * h - .5) < .01; days = n * 20 / 60 / 24
    bags[nm] = dict(count=round(n * 1.05), kg=round(V * rho), N_on_Mars=round(V * rho * gM), m2_per_m3=round(cloth / V, 1), pull_N_cm=round(Tn / 100, 1), need_N_cm=round(need), fits_half_metre=fits, crane_ok=V * rho * 1.25 < 17000, lifting_days=round(days), PASS=fits and days <= 236 and V * rho * 1.25 < 17000)
c120 = (438., .061); g_need = {k: round(max(v["need_N_cm"] / c120[0] * c120[1], .12), 3) for k, v in bags.items()}      # style 120: 61 g/m2, 250 lb/in; no cloth under 0.12 kg/m2
for k, v in bags.items(): V = float(S[k][0] * S[k][1] * S[k][2]); v["cloth_kg_m2"] = [g_need[k], round(g_need[k] * 1.4, 3)]; v["t"] = [round(v["count"] * v["m2_per_m3"] * V * g * 1.25 / 1000, 2) for g in v["cloth_kg_m2"]]
okb = {k: v for k, v in bags.items() if v["PASS"]}; best = min(okb, key=lambda k: okb[k]["t"][0]) if okb else None; out["bags"] = dict(table=bags, pick_m3=best, was_t=[3.13, 9.39])
# 3 ducts
m2 = L5["air ducts, m2 of she"]["count"]; du = [round(m2 * .64e-3 * AL * (1 + x) / 1000, 2) for x in (.15, .30)]; pipes = [round(sum(L5[k]["t"][i] for k in L5 if k.startswith("pipes")), 2) for i in (0, 1)]
out["ducts"] = dict(m2=m2, sheet_mm=.64, ducts_t=du, pipes_t=pipes, mass_t=[round(du[i] + pipes[i], 2) for i in (0, 1)], was_t=[1.44, 3.32])
new = [round(out["liner"]["mass_t"][i] + bags[best]["t"][i] + out["ducts"]["mass_t"][i], 2) for i in (0, 1)]; was = [round(2.63 + 3.13 + 1.44, 2), round(6.58 + 9.39 + 3.32, 2)]
out["sum_t"], out["was_sum_t"], out["change_t"] = new, was, [round(a - b, 2) for a, b in zip(new, was)]
out["band_ok"] = {"liner": lin[1] / lin[0] <= 1.6, "bags": bags[best]["t"][1] / bags[best]["t"][0] <= 1.6, "ducts and pipes": out["ducts"]["mass_t"][1] / out["ducts"]["mass_t"][0] <= 1.6}
out["controls"] = dict(liner=abs(whole - L5["inside liner with th"]["count"]) <= 2, bags=abs(soil / .3048 ** 3 - 48805) <= 2, ducts=m2 == 642, decoy_fails=rib(.0004, 685., 1) > Y); out["controls"]["all_pass"] = all(out["controls"].values())
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=0))
