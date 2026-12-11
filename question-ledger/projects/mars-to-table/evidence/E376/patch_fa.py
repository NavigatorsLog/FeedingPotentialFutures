"""E-376: build draw_fa.py from Rev EZ by exact, counted replacements (OI-517: egress, refuge and freeze figures on the current room)."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_ez.py", "draw_fa.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_fa.py"; G = "../E376/G"
rep(F, 'REV = "EZ"', 'REV = "FA"')
rep(F, '("EZ", "2026-12-10", "Heater gas on the current room and bigger plan; HOLD 159 resolved (E-375)")',
       '("EZ", "2026-12-10", "Heater gas on the current room and bigger plan; HOLD 159 resolved (E-375)"), ("FA", "2026-12-10", "Egress, refuge and freeze figures on the current room (E-376)")')
rep(F, 'EGF = json.load(open("e068_egress_out.json"))', f'EGF = json.load(open("{G}/E068/e068_egress_out.json")); _F68 = json.load(open("{G}/E068/e068_freeze_out.json"))["sites"]; _S71 = json.load(open("{G}/E071/e071_safety_out.json")); _S61 = json.load(open("{G}/E061/e061_out.json"))')
rep(F, 'src_rows=[["E-068", "E-061"]] * 5, size=6.0, title="Fire case: number of clear routes; shortest clear path; its time, nominal / conservative")',
       'src_rows=[["E-068", "E-061", "E-376"]] * 5, size=6.0, title="Fire case: number of clear routes; shortest clear path; its time, nominal / conservative")')
rep(F, "With any one segment on fire every module keeps a clear route (fire-case table); the longest is 24.0 min conservative.",
       'With any one segment on fire every module keeps a clear route (fire-case table); the longest is " + f"{EGF[\'longest_conservative_min_of_shortest\']:.1f}" + " min conservative (E-376).')
rep(F, "with no swap (E-073). Refuge: a closed growth module holds 4 crew under the CO2 limit about 21.9 h by air volume alone (E-061), 10.4 h worst case with crop lights off (need 4 h); KIT-CO2-Gn, about 6.4 kg lithium hydroxide, extends it to 24 h (E-071).",
       'with no swap (E-073). Refuge: a closed growth module holds 4 crew under the CO2 limit about " + f"{_S61[\'refuge_h\'][\'A|4crew\']:.1f}" + " h by air volume alone (E-061), " + f"{_S71[\'worst_dark_warm_h\']:.1f}" + " h worst case with crop lights off (need 4 h); KIT-CO2-Gn, about " + f"{_S71[\'lioh_kg_max\']:.1f}" + " kg lithium hydroxide, extends it to 24 h (E-071, E-376).')
rep(F, "a module stays above 5 degC for 100 h only if its shell loses at most about 1.3 W/m2: Moon multilayer insulation gives about 87 to 261 h; Mars aerogel 50 to 100 mm gives about 6 to 17 h (E-068).",
       'a module stays above 5 degC for 100 h only if its shell loses at most about " + f"{_F68z[\'mars\'][\'q_max_W_m2\']:.1f}" + " W/m2: Moon multilayer insulation gives about " + f"{_F68z[\'moon\'][\'hold_h_at_3x_mli\']:.0f}" + " to " + f"{_F68z[\'moon\'][\'hold_h_at_mli_lab\']:.0f}" + " h; Mars aerogel 50 mm gives about " + f"{_F68z[\'mars\'][\'hold_h_50mm_k_high\']:.1f}" + " h at the high conductivity (E-068 on the current room, E-376).')
rep(F, 'sh = S("D-400"); sh.scale = "As noted";', f'_F68z = json.load(open("{G}/E068/e068_freeze_out.json"))["sites"]   # E-376: freeze hold on the current room\nsh = S("D-400"); sh.scale = "As noted";')
rep(F, 'at the high conductivity (E-068 on the current room, E-376). The D-300 drains', 'at the high conductivity (E-068 on the current room, E-376). The D-300 drains', 1)
s2 = open(F).read(); i = s2.find("at the high conductivity (E-068 on the current room, E-376)."); j = s2.find('["E-068", "E-069"]),', i); assert 0 < j - i < 900
open(F, "w").write(s2[:j] + '["E-068", "E-069", "E-376"]),' + s2[j + len('["E-068", "E-069"]),'):])
print("patched")
