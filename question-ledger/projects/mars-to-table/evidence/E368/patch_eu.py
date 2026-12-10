"""E-368: build draw_eu.py from Rev ET by exact, counted replacements (OI-508: TCS-EM on the bigger crop plan, under DR-116)."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_et.py", "draw_eu.py"); shutil.copy("d205_section_et.py", "d205_section_eu.py"); shutil.copy("d331_section_eb.py", "d331_section_eu.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_eu.py"
rep(F, 'REV = "ET"', 'REV = "EU"')
rep(F, 'exec(open("d205_section_et.py").read())', 'exec(open("d205_section_eu.py").read())')
rep(F, 'exec(open("d331_section_eb.py").read())', 'exec(open("d331_section_eu.py").read())')
rep(F, '("ET", "2026-12-10", "Coolant loops re-sized on the bigger crop plan; HOLD 153 resolved (E-366)")',
       '("ET", "2026-12-10", "Coolant loops re-sized on the bigger crop plan; HOLD 153 resolved (E-366)"), ("EU", "2026-12-10", "Emergency loop TCS-EM on the bigger crop plan (E-368, DR-116)")')
# every read of E-173's results now takes the bigger-plan re-run (E-368)
for fn in (F, "d205_section_eu.py", "d331_section_eu.py"):
    rep(fn, '"../E173/results_E173.json"', '"../E368/results_E173_P10.json"')
# D-330 table: residual per room and commons on the bigger plan (E-340); spine row is the E-173 heat less the bigger-plan base
rep(F, '''rows = [(g, f1(B62[g]["resid_shed_kW"])) for g in G] + [("C1 commons allowance (margin)", f2(R3["commons_kW"])), ("Spine coils, pumps and fans (E-169, E-173)", f1(R173["R3"]["heat_kW"] - Q64)), ("Sizing load (kW)", f1(R173["R3"]["heat_kW"]))]''',
       '''_B2E = json.load(open("../E340/e062_out_P10.json"))["partB"]["modules"]; _R3E = json.load(open("../E340/E049_results_P10.json"))["rules"]["R3"]; _QE = json.load(open("../E368/E173_inputs_P10.json"))["survival_base_kW"]   # E-368: bigger crop plan
rows = [(g, f1(_B2E[g]["resid_shed_kW"])) for g in G] + [("C1 commons allowance (margin)", f2(_R3E["commons_kW"])), ("Spine coils, pumps and fans (E-169, E-173)", f1(R173["R3"]["heat_kW"] - _QE)), ("Sizing load (kW)", f1(R173["R3"]["heat_kW"]))]''')
rep(F, 'src_rows=[["E-062"]] * 4 + [["E-049"], ["E-169", "E-173"], ["E-064", "E-173"]], size=6.2, title="Heat TCS-EM must carry (survival, after load shed)")',
       'src_rows=[["E-062", "E-340"]] * 4 + [["E-340"], ["E-169", "E-173"], ["E-064", "E-173", "E-368"]], size=6.2, title="Heat TCS-EM must carry (survival, after load shed; bigger crop plan, E-368)")')
rep(F, '("Sizing load is the survival heat left after load shed in G1 to G4 (E-062) plus the whole commons load as margin',
       '("Sizing load is the survival heat left after load shed in G1 to G4 (E-062, on the bigger crop plan, E-340, E-368) plus the whole commons load as margin')
print("patched")
