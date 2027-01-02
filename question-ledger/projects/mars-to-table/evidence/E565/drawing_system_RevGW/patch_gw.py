"""Rev GV to Rev GW (E-565): D-418 (escape lamps: 103, new places in the growth rooms, light with plants and robot), D-514 (37 W). AI safety gate not yet passed; human review required (DR-25)."""
DAY = "2027-01-01"; n = 0; src = open("draw_gv.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
rep('REV = "GV"', 'REV = "GW"'); rep('s.checked = "E-564 AI checks;', 's.checked = "E-565 AI checks;')
i = src.index('("GV", "2027-01-01", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GW", "{DAY}", "Escape lamps: 29 moved, 10 added, light judged with plants and robot; D-418, D-514 (E-565)")' + src[j:]
rep('exec(open("d418_section_go.py").read())', 'exec(open("d418_section_gw.py").read())')
s = open("d514_section_gs.py", encoding="utf-8").read(); s = edit(s, "escape lamps 33 W", "103 escape lamps 37 W"); open("d514_section_gw.py", "w", encoding="utf-8").write(s); rep('exec(open("d514_section_gs.py").read())', 'exec(open("d514_section_gw.py").read())')
open("draw_gw.py", "w", encoding="utf-8").write(src); print(n, "edits")
