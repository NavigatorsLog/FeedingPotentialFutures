"""E-365: build draw_es.py from Rev ER by exact, counted replacements (OI-501, OI-502, OI-495)."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_er.py", "draw_es.py"); shutil.copy("d205_section_er.py", "d205_section_es.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_es.py"
rep(F, 'REV = "ER"', 'REV = "ES"')
rep(F, 'REV, MH, date="2026-12-10")', 'REV, MH, date="2026-12-10")', 1)   # same day; kept
rep(F, 'exec(open("d205_section_er.py").read())', 'exec(open("d205_section_es.py").read())')
rep(F, '("ER", "2026-12-10", "Earlier-plan O2 note fixed; D-300 water marked earlier plan (E-363)")',
       '("ER", "2026-12-10", "Earlier-plan O2 note fixed; D-300 water marked earlier plan (E-363)"), ("ES", "2026-12-10", "Earlier-plan sheets marked; D-200 notes re-sized; O2 balance on D-610 (E-365)")')
# OI-502: one line under the heading of each sheet under an open re-size hold, naming the hold (D-005's package note)
rep(F, 'def notes(sh, x, y, items, title="Notes", w=5.4, size=6.5):',
'''_H152 = "Room air, humidity and fan coil duty re-sized (E-166, E-188)"; _H153 = "Coolant loops, pumps and exchangers re-sized, G4 first (E-195)"
_H154 = "Room water, condensate and drain-down re-sized (E-185, E-187, E-196)"; _H156 = "Harvest cells, trays and elevators re-sized (E-141, E-143)"
_H157 = "Galley timing and crew hours on the new menu (E-144, E-148, E-215)"; _H158 = "Residue loop and nutrient return re-sized for more dry biomass (E-193, E-194)"
_H159 = "Power-free heater gas for the longer rooms (E-069)"
EARLIER_MARK = {"D-311": _H152, "D-320": _H153, "D-321": _H153, "D-300": _H154, "D-301": _H154, "D-302": _H154, "D-410": _H156, "D-510": _H157, "D-500": _H158, "D-501": _H158, "D-340": _H159}   # E-365 (OI-502)
_head0 = head
def head(sh, sub=None):
    _head0(sh, sub)
    it = EARLIER_MARK.get(sh.m["sheet"])
    if it:
        lab = {_H152: "HOLD 152", _H153: "HOLD 153", _H154: "HOLD 154", _H156: "HOLD 156", _H157: "HOLD 157", _H158: "HOLD 158", _H159: "HOLD 159"}[it]   # plain text: D-005's register lists the hold; registering it here adds a sheet hold table that collides
        x0, y0 = {"D-410": (5.75, 10.44), "D-510": (4.85, 10.44)}.get(sh.m["sheet"], (0.45, 10.04))   # clear strips found from the Rev ER sheet records
        sh.t(x0, y0, f"Values on this sheet stay on the earlier crop plan until {lab} is done: {it.split(' (')[0][0].lower() + it.split(' (')[0][1:]}.", size=7, role="ref", color="#9a3412")
def notes(sh, x, y, items, title="Notes", w=5.4, size=6.5):''')
# OI-501: D-200 notes, values computed from the bigger-plan result files (E-340)
rep(F, '("Size feeders, breakers and panels on the peak column (all lights on, BVAD photoperiods, E-058); staggered photoperiods would bring the connected load toward 272.7 kW (E-060).',
       '("Size feeders, breakers and panels on the peak column (all lights on, BVAD photoperiods, E-058); staggered photoperiods would bring the connected load toward " + f1(TOT["design_kW"] + R3["commons_kW"]) + " kW (E-060, E-340).')
rep(F, 'Target is a lower model expectation and does not drive sizing (C-253).", ["E-058", "C-253", "E-178"]),',
       'Target is a lower model expectation and does not drive sizing (C-253).", ["E-058", "C-253", "E-178", "E-340"]),')
rep(F, 'The PNL-C1 load of 4.92 kW covers the galley', 'The PNL-C1 load of " + f2(R3["commons_kW"]) + " kW covers the galley')
rep(F, 'the mill and its dust fan are shed with the lights (DR-67).", ["C-253", "E-049", "E-177", "DR-67"]),',
       'the mill and its dust fan are shed with the lights (DR-67).", ["C-253", "E-340", "E-177", "DR-67"]),')
rep(F, 'At peak the normal feeder E-G4-01 carries the G4 lighting, about 358 A; the G4 essential loads, about 55 kW at design, come through E-G4-02 and E-G4-03 (D-210). The whole G4 panel would be about 702 A on one feeder (E-063 figure, corrected in E-064).", ["E-063", "E-064"]),',
       'At peak the normal feeder E-G4-01 carries the G4 lighting, about " + f0(json.load(open("../E340/results_E150_P10_al.json"))["C1"]["g4_normal_A_at_160"]) + " A; the G4 essential loads, about " + f0(MOD["G4"]["design_kW"] - MOD["G4"]["lighting_kW"]) + " kW at design, come through E-G4-02 and E-G4-03 (D-210). The whole G4 panel would be about 702 A on one feeder (E-063 figure, corrected in E-064).", ["E-063", "E-064", "E-150", "E-340"]),')
# OI-495: oxygen balance table on D-610, every value from its result file
rep(F, 'sh = S("D-610"); head(sh, "Safety requirements that the P&IDs rely on: escape breathing gas, safety-layer integrity, planning set points, habitat interface requirements, batteries and maintenance safety (E-073).")',
'''sh = S("D-610"); head(sh, "Safety requirements that the P&IDs rely on: escape breathing gas, safety-layer integrity, planning set points, habitat interface requirements, batteries and maintenance safety (E-073).")
_E217 = json.load(open("../E217/results_E217.json"))   # E-365 (OI-495): oxygen balance, bigger crop plan
_o2rows = [("Crop O2 produced", f2(TOTP["o2_kg_d"]), "kg/d"), ("Crew O2 use", "13.4", "kg/d"), ("Habitat make-up, nominal (IR-10)", f"{_E217['P10']['full']['o2_makeup_kg_d']:.1f}", "kg/d"),
           ("Habitat make-up, worst room lost", f"{_E217['worst_E199_basis_P10']:.1f}", "kg/d"), ("Habitat supply limit", "10", "kg/d"),
           ("Peak O2 to remove, net of crew and residue (IR-01; limit 0.1)", f"{_E217['P10']['full']['peak_removal_kg_h']:.3f}", "kg/h"), ("Peak habitat O2 supply (IR-10)", f"{_E217['P10']['full']['peak_supply_kg_h']:.2f}", "kg/h")]
sh.table(11.0, 4.3, ["Oxygen, bigger crop plan", "Value", "Unit"], _o2rows, [3.3, 0.7, 0.55], src_rows=[["E-340"], ["C-120"], ["E-217"], ["E-217", "E-199"], ["DR-78"], ["E-217"], ["E-217"]], size=6.2, title="Oxygen balance (whole base, bigger crop plan; E-217)")''')
print("patched")
