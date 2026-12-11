"""E-375: build draw_ez.py from Rev EY by exact, counted replacements (HOLD 159: power-free heater gas on the current room and the bigger crop plan)."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_ey.py", "draw_ez.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_ez.py"; P = "../E375/P/E069"
rep(F, 'REV = "EY"', 'REV = "EZ"')
rep(F, '("EY", "2026-12-10", "Room air sheet on the bigger plan; HOLD 152 resolved (E-374)")',
       '("EY", "2026-12-10", "Room air sheet on the bigger plan; HOLD 152 resolved (E-374)"), ("EZ", "2026-12-10", "Heater gas on the current room and bigger plan; HOLD 159 resolved (E-375)")')
rep(F, 'H69 = json.load(open("e069_heat_out.json")); X69 = json.load(open("e069_explore_out.json")); R69 = H69["results"]',
       f'H69 = json.load(open("{P}/e069_heat_out.json")); X69 = json.load(open("{P}/e069_explore_out.json")); R69 = H69["results"]; A69 = json.load(open("{P}/e069_amend_a1_out.json"))["mars_cons_100h"]   # E-375: current room (DR-88) and bigger crop plan')
rep(F, 'sh = S("D-340"); head(sh,', 'sh = S("D-340"); resolved_new(sh, _H159, "(E-375): current room and bigger crop plan, see D-340"); head(sh,')
rep(F, '("Mars: free cooling 20 to 10 degC before firing (h)", "about 4"),', '("Mars: free cooling 20 to 10 degC before firing (h)", f"about {f0(min(X69[\'free_cooling_h_mars_50mm_cons\'].values()))} to {f0(max(X69[\'free_cooling_h_mars_50mm_cons\'].values()))}"),')
rep(F, '("Mars: added mass with composite tanks, 4 modules (t)", "3.0 to 3.4"),', '("Mars: added mass with composite tanks, 4 modules (t)", f"{f1(A69[\'copv_best_earth_gas_t\'])} to {f1(A69[\'copv_average_earth_gas_t\'])}"),')
rep(F, 'src_rows=[["E-069"]] * len(rows), size=6.2, title="Sizing (E-069 with sourced tank masses; DR-19)")', 'src_rows=[["E-069", "E-375"]] * len(rows), size=6.2, title="Sizing (E-069 tank masses; current room and bigger plan, E-375)")')
rep(F, '"Mars (DR-19): banks sized for the full 100 h with gas from Earth in composite tanks, about 3.0 to 3.4 t for four modules (E-069 amendment, sourced tank masses)',
       '"Mars (DR-19): banks sized for the full 100 h with gas from Earth in composite tanks, about " + f"{f1(A69[\'copv_best_earth_gas_t\'])} to {f1(A69[\'copv_average_earth_gas_t\'])}" + " t for four modules (E-069 amendment, sourced tank masses; current room and bigger plan, E-375)')
rep(F, 'EARLIER_MARK = {"D-340": _H159}', 'EARLIER_MARK = {}')
rep(F, 'heater gas (D-340) HOLD 159', 'heater gas (D-340) now re-sized, HOLD 159 resolved (E-375)')
print("patched")
rep(F, "Per-room loads, flows and equipment on the other sheets are still the earlier basis until re-sized: ", "Per-room loads, flows and equipment on the other sheets are now all re-sized on the bigger plan, as of this revision: ")
print("patched note")
