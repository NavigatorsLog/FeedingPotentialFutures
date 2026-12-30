"""Rev GG to Rev GH (E-534, E-535): the sowing rule after its fresh test, and CO2 from the Mars air (D-416)."""
DAY = "2026-12-30"; n = 0; src = open("draw_gg.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
rep('REV = "GG"', 'REV = "GH"'); rep('s.checked = "E-533 AI checks;', 's.checked = "E-535 AI checks;')
i = src.index('("GG", "2026-12-30", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GH", "{DAY}", "D-416: the sowing rule after a fresh test (E-534) and CO2 from the Mars air (E-535); D-403: the intake freezes CO2 out")' + src[j:]
rep('exec(open("d416_section_gg.py").read())', 'exec(open("d416_section_gh.py").read())')
a = 'NEWH["Sowing by a weekly CO2 forecast: one model only, designed after the first result (E-530)"] = (196, "OI-629")'
rep(a, 'NEWH["Sowing by a weekly CO2 forecast: holds up on new calendars in models only, narrowly (E-534)"] = (196, "OI-629"); NEWH["Mars CO2 intake: six freezers on paper; filter, dust purge, place and test open (E-535)"] = (107, "OI-239")   # same hold, new words: E-535 rules out the plain compressor')
def sec(old, new, *e):
    s = open(old, encoding="utf-8").read()
    for x, y in e: s = edit(s, x, y)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
sec("d203_403_section_gc.py", "d203_403_section_gh.py",
    ('"outside air intake: filter and compressor, CO2 to SK-CO2-HAB"', '"outside air intake: filter, six CO2 freezers and a spare,\\ncarbon monoxide check; CO2 to SK-CO2-HAB (E-535)"'),
    ('sh.hold(bx + 0.55, by - 2.05, "Mars CO2 intake: compressor rating, filter and dust purge", "OI-239", ha="center")', 'sh.hold(bx + 0.55, by - 2.24, "Mars CO2 intake: six freezers on paper; filter, dust purge, place and test open (E-535)", "OI-239", ha="center")'),
    ('("Surface stay (d)", "500", "E-135")]', '("Surface stay (d)", "500", "E-135"), ("CO2 the six freezers catch, at best (kg/d)", "7.8", "E-535")]'),
    ('sh.t(bx + 0.55, by - 1.8, ', 'sh.t(bx + 0.55, by - 1.98, '),
    ('which is mostly CO2: filtered, compressed and stored, in place of the Moon\'s residue oxidation (E-135).", s135)', 'which is mostly CO2 (E-135). It is frozen out, not just compressed: a plain compressor would bring in the carbon monoxide of Mars air, 20 times what people may breathe on a long stay (E-535).", ["E-135", "E-535"])'))
open("draw_gh.py", "w", encoding="utf-8").write(src); print(n, "edits")
