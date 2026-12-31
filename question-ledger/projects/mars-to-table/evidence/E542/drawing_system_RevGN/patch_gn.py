"""Rev GM to Rev GN (E-542, E-543): new sheets D-515 (thresher, dryer, root store) and D-622 (smoke valves); D-310, D-501, D-513, D-514, D-600, D-612, D-700 follow them."""
DAY = "2026-12-31"; n = 0; src = open("draw_gm.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, *e):
    s = open(old, encoding="utf-8").read()
    for x, y in e: s = edit(s, x, y, s.count(x) or 1)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GM"', 'REV = "GN"'); rep('s.checked = "E-541 AI checks;', 's.checked = "E-543 AI checks;')
i = src.index('("GM", "2026-12-31", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GN", "{DAY}", "Thresher, dryer and root store controls, new sheet D-515 (E-542); smoke valves, new sheet D-622 (E-543)")' + src[j:]
rep('("D-514", "Commons services, smoke and fire water")', '("D-514", "Commons services, smoke and fire water"), ("D-515", "Thresher, dryer and root store: controls")')
rep('("D-621", "Fire water: sets, pipes and nozzles")', '("D-621", "Fire water: sets, pipes and nozzles"), ("D-622", "Smoke valves: make, wiring and false alarms")')
H1o, H1n = "Drying cabinet, thresher and root store: controls, a dust test and a fire review open (E-538)", "Belt thresher: how much grain it leaves; dust test in our air; fire review (E-542)"
H2o, H2n = "Smoke valves: timing, own relay, false alarms, fire review (E-540)", "Smoke valves: build and time one, count false alarms, fire review (E-543)"
rep(H1o, H1n, src.count(H1o)); rep(H2o, H2n, src.count(H2o))
# D-310
rep('close within 2 s on decompression (SF-14, SF-35), on smoke by their own relay (SF-04, E-540) or by hand switch HS-Gn-361 at the hatch.", ["E-081", "E-540"]', 'close within 4.5 s on decompression (SF-14, SF-35), on smoke (SF-04, D-622) or by hand switch HS-Gn-361 at the hatch.", ["E-081", "E-540", "E-543"]')
# D-600
rep('"trip TOX-C1, K-GAL-C1, ML-C1; dampers, valves; WM-C1"', '"trip TOX-C1, K-GAL-C1, K-MC-C1, ML-C1; ducts shut; WM-C1"')
rep('("SF-25", "Smoke in shared return", "AT-SP-105", "smoke in A-SP-02", "close DMP-SP-04, XV-SP-14, HT-SP-01, module dampers", "SIS-01", "FC")', '("SF-25", "Smoke in shared return", "AT-SP-105, AT-SP-159", "smoke in A-SP-02", "one: DMP-SP-04, XV-SP-14, HT-SP-01; both: room dampers", "SIS-01", "FC")')
rep('SF-36 to SF-41 detail on D-610 and D-620."', 'SF-36 to SF-41 detail on D-610 and D-620; SF-47 to SF-55 on D-413; SF-56 and SF-57 on D-515."')
rep('any channel may start the TCS-EM pumps (a false start is safe).", [])', 'any channel may start the TCS-EM pumps (a false start is safe). Smoke path of note 1: D-622.", ["E-543"])')
# D-700
rep('("Smoke in the shared return A-SP-02 (AT-SP-105) closes DMP-SP-04, HT-SP-01 and every module\'s exchange dampers DMP-Gn-01 and DMP-Gn-02, so smoke', '("Smoke in the shared return A-SP-02: one detector (AT-SP-105 or AT-SP-159) closes DMP-SP-04 and HT-SP-01; both also close every module\'s exchange dampers DMP-Gn-01 and DMP-Gn-02 (E-543), so smoke')
rep('or by hand switch HS-SP-361 to 363 (E-540). No hatch', 'or by hand switch HS-SP-361 to 363 (D-622). No hatch')
# sections
sec("d501_section_gl.py", "d501_section_gn.py", (H2o, H2n)); sec("d513_section_gm.py", "d513_section_gn.py", (H1o, H1n))
sec("d514_section_gm.py", "d514_section_gn.py", (H1o, H1n), ('"3  Grain dust from the thresher"', '"3  Grain dust from the thresher (its controls: D-515)"'), ("Inside the drum the dust can be thicker; only a test can show that.\", _e8)", "In a big handful the dust is far thicker, so the drum became two slow rubber belts (D-515).\", _e8 + [\"E-542\"])"))
rep('exec(open("d514_section_gn.py").read())', 'exec(open("d514_section_gn.py").read())\nexec(open("d515_section_gn.py").read())'); rep('exec(open("d621_section_gm.py").read())', 'exec(open("d621_section_gm.py").read())\nexec(open("d622_section_gn.py").read())')
s = open("d612_section_gd.py", encoding="utf-8").read()
s = edit(s, '_y6 = sh.table(0.45, 4.98,', '_r6 += [("SF-56 air", "thresher air, FS-C1-434", "m3/h", "200", "10", "185", "175", "162", "below it the worst dust passes 3.7 g a m3 (E-542)", ""), ("SF-57", "dryer air, TSH-C1-438, own switch", "degC", "35", "2", "", "45", "90", "the heater shuts itself down there (E-542)", "heater")]\n_y6 = sh.table(0.45, 4.98,')
s = edit(s, 'src_rows=[["E-483"]] * len(_r6)', 'src_rows=[["E-483"]] * (len(_r6) - 2) + [["E-542"]] * 2'); s = edit(s, 'size=6.0, rowh=0.152, title="Set points added in Rev FT', 'size=6.0, rowh=0.146, title="Set points added since Rev FT')
open("d612_section_gn.py", "w", encoding="utf-8").write(s); rep('exec(open("d612_section_gd.py").read())', 'exec(open("d612_section_gn.py").read())')
open("draw_gn.py", "w", encoding="utf-8").write(src); print(n, "edits")
