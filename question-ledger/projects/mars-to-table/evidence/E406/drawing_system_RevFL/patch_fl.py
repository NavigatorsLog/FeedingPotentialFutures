"""Rev FL (E-406, DR-138): night boost note and HOLD 168 on D-310; night entry check and portable monitors on D-612."""
src = open("draw_fk.py").read(); n = 0
def rep(a, b, count=1):
    global src, n
    assert src.count(a) == count, (a[:90], src.count(a)); src = src.replace(a, b); n += 1
rep('REV = "FK"', 'REV = "FL"')
rep('NEWH["Thermal-mass water placement and blanket workmanship test (E-401)"] = (167, "OI-534")',
    'NEWH["Thermal-mass water placement and blanket workmanship test (E-401)"] = (167, "OI-534")\nNEWH["Night boost damper, branch duct and fan selection (E-406)"] = (168, "OI-542")')
rep('''There is no separate O2 line.", []),''',
    '''There is no separate O2 line.", []),
    ("Night boost (DR-138, E-406): one room at a time, 450 m3/h of spine air (4 crew at 127 mmHg), branch at least 0.18 m; locked out during the commons meal air, as 450 + 670 + 167 m3/h passes the 1,164 m3/h spine duct. Entry check: D-612. " + sh.hold_label("Night boost damper, branch duct and fan selection (E-406)", "OI-542") + ".", ["E-405", "E-406"]),''')
rep('so no O2 surplus builds. Functions on D-600.", ["E-057"])], w=5.6)', 'so no O2 surplus builds. Functions on D-600.", ["E-057"])], w=5.6, size=6.0)')
rep('exec(open("d612_section_ef.py").read())', 'exec(open("d612_section_fl.py").read())')
rep('("FK", "2026-12-13", "Thermal-mass water TK-TM-Gn on D-400; HOLD 166 resolved, HOLD 167 added (DR-134, E-401)")',
    '("FK", "2026-12-13", "Thermal-mass water TK-TM-Gn on D-400; HOLD 166 resolved, HOLD 167 added (DR-134, E-401)"), ("FL", "2026-12-15", "Night boost on D-310, HOLD 168; night entry check and monitors on D-612 (DR-138, E-406)")')
rep('MH, date="2026-12-13")', 'MH, date="2026-12-15")')
open("draw_fl.py", "w").write(src); print("replacements", n)
