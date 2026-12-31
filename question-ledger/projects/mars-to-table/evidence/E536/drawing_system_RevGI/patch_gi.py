"""Rev GH to Rev GI (E-536): a commons floor plan with a place for every machine, and the cellar the floor leaves room for (D-513)."""
DAY = "2026-12-30"; n = 0; src = open("draw_gh.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, *e):
    s = open(old, encoding="utf-8").read()
    for x, y in e: s = edit(s, x, y, s.count(x))
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GH"', 'REV = "GI"'); rep('s.checked = "E-535 AI checks;', 's.checked = "E-536 AI checks;')
i = src.index('("GH", "2026-12-30", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GI", "{DAY}", "Commons floor plan, D-513: places for the dryer, thresher, root store and repair room, and room kept for a cellar (E-536)")' + src[j:]
import re
m = re.search(r'\("D-512", "[^"]*"\)', src); rep(m.group(0), m.group(0) + ', ("D-513", "Commons floor plan and cellar")')
rep('exec(open("d510_512_section_fw.py").read())', 'exec(open("d510_512_section_fw.py").read())\nexec(open("d513_section_gi.py").read())')
O189, N189 = "Drying cabinet, thresher and root store: place, power, dust control (E-523)", "Drying cabinet, thresher and root store: places set; feeds, controls and grain dust open (E-523, E-536)"
O195, N195 = "Repair corner: no place, power or noise plan yet; milled and printed parts not proof-tested (E-533)", "Repair room: place set (D-513); chips, nitrogen, noise and proof tests of made parts open (E-533, E-536)"
rep(O189, N189, src.count(O189)); rep(f'NEWH["{O195}"] = (195, "OI-627")', f'NEWH["{N195}"] = (195, "OI-627"); NEWH["Food that waits in the lander: warmth, a carrying box, and whether to build the cellar (E-536)"] = (197, "OI-631")')
rep('"drying cabinet, thresher, root store: place, power, dust control"', '"dryer, thresher, root store: places on D-513; feeds, controls, dust open"')
sec("d807_section_gg.py", "d807_section_gi.py", (O195, N195))
open("draw_gi.py", "w", encoding="utf-8").write(src); print(n, "edits")
