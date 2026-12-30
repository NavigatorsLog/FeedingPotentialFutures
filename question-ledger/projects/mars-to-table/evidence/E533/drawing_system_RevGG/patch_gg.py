"""Rev GF to Rev GG (E-530, E-533): planting that follows the crew (D-416), joints that open by hand (D-807), replacement parts (D-808)."""
DAY = "2026-12-30"; n = 0; src = open("draw_gf.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, *e):
    s = open(old, encoding="utf-8").read()
    for a, b in e: s = edit(s, a, b)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GF"', 'REV = "GG"'); rep('s.checked = "E-532 AI checks;', 's.checked = "E-533 AI checks;')
i = src.index('("GF", "2026-12-30", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GG", "{DAY}", "Planting that follows the crew, D-416 (E-530); joints that open by hand, D-807, and replacement parts, D-808 (E-533)")' + src[j:]
rep('("D-415", "Mars shared harvest cell and tray carry routes")', '("D-415", "Mars shared harvest cell and tray carry routes"), ("D-416", "Planting that follows the crew")')
rep('("D-806", "Materials: structure, cover, seals and crop hardware")]', '("D-806", "Materials: structure, cover, seals and crop hardware"), ("D-807", "Joints that open by hand"), ("D-808", "Replacement parts: shelf, mill, printer")]')
rep('exec(open("d415_section_gf.py").read())', 'exec(open("d415_section_gf.py").read())\nexec(open("d416_section_gg.py").read())')
rep('exec(open("d805_section_gf.py").read())', 'exec(open("d805_section_gf.py").read())\nexec(open("d807_section_gg.py").read())')
a = '= (193, "OI-624")'; rep(a, a + "; NEWH[\"Joints not yet proven: titanium quick disconnects, hand clamps in gloves, keys, 500 joinings (E-533)\"] = (194, \"OI-628\"); NEWH[\"Repair corner: no place, power or noise plan yet; milled and printed parts not proof-tested (E-533)\"] = (195, \"OI-627\"); NEWH[\"Sowing by a weekly CO2 forecast: one model only, designed after the first result (E-530)\"] = (196, \"OI-629\")")
sec("d805_section_gf.py", "d805_section_gg.py", ('["Pipe", "Made of", "Standard; wall (mm)", "Joints"]', '["Pipe", "Made of", "Standard; wall (mm)", "Joints (opened: D-807)"]'))
_o = '("Whole base, all weighed lines, {0} (E-489 to E-512)", "{{:.0f}} to {{:.0f}}".format(*json.load(open("../E510/results_post_E512.json"))["base_t"]["{0}"]))'
_w = '("Whole base, all weighed lines, {0} (register v1.14)", "{{:.0f}} to {{:.0f}}".format(*json.load(open("../E533/register_total.json"))["{1}"]))'
sec("d205_section_gc.py", "d205_section_gg.py", (_o.format("Moon"), _w.format("Moon", "moon_t")), (_o.format("Mars"), _w.format("Mars", "mars_t")))
open("draw_gg.py", "w", encoding="utf-8").write(src); print(n, "edits")
