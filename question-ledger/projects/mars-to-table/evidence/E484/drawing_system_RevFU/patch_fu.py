"""Rev FT to Rev FU (E-484, DR-198): new sheet D-801, build and start-up sequence; the corridor flies as three pieces (D-400, D-800)."""
src = open("draw_ft.py").read(); n = 0
def rep(a, b, count=1):
    global src, n
    assert src.count(a) == count, (a[:110], src.count(a)); src = src.replace(a, b); n += 1
rep('REV = "FT"', 'REV = "FU"'); rep('E-482 AI checks; safety gate not yet passed (DR-25)', 'E-484 AI checks; safety gate not yet passed (DR-25)')
rep('("D-800", "Adoption variants and partner interfaces")]', '("D-800", "Adoption variants and partner interfaces"), ("D-801", "Build and start-up sequence")]')
i = src.index('E475 = json.load(open("../E475/results_E475.json"))')
src = src[:i] + '''for _q, _v in (("Lander offload, crane and carrier for room halves and reactors (E-484)", (175, "OI-585")), ("Allowed leak rate and leak test for each vessel (E-484)", (176, "OI-586")), ("Robots joining, sealing and connecting the pieces, or a crew that does it (E-484)", (177, "OI-587")), ("Soil bags on the shells: holding, load on insulation, digging rate (E-484)", (178, "OI-589")), ("What the rooms and corridor stand on: packed beds, steel stands (E-484)", (179, "OI-590"))): NEWH[_q] = _v
''' + src[i:]; n += 1
rep('Growth rooms and the commons fly as bolted halves (DR-39, E-198).", ["E-113", "E-198"])', 'Growth rooms and the commons fly as bolted halves, the spine as three 8.7 m pieces joined between doorways (DR-39, D-801).", ["E-113", "E-198", "E-484"])')
rep('eight growth halves, two commons halves, two spine segments (E-198).", s131 + ["E-197", "E-198"])', 'eight growth halves, two commons halves, two carrying the three spine pieces (E-198, E-484).", s131 + ["E-197", "E-198", "E-484"])')
a = 'save(sh, "D-800_Adoption_variants_interfaces", holdpos=(0.45, 2.85), holdw=[0.6, 4.6, 0.7], keypos=(0.45, 2.95))\n'; rep(a, a + 'exec(open("d801_section_fu.py").read())\n')
rep('"Crossovers moved, hatch sheet D-404, harvest stop, 15 trip values (E-480 to E-483)")', '"Crossovers moved, hatch sheet D-404, harvest stop, 15 trip values (E-480 to E-483)"), ("FU", "2026-12-28", "Build and start-up sheet D-801; spine flies as three pieces (E-484)")')
open("draw_fu.py", "w").write(src); print("replacements", n)
