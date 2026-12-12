"""Rev FI (E-395, DR-130): D-202 PCS-E-01 five 100 kW channels and REC-E-SB two 60 kW channels; D-409 names CH-E-01 as the standby chiller."""
src = open("draw_fh.py").read(); sec = open("d407_409_section_el.py").read(); n = 0
def rep(a, b, count=1, where="src"):
    global src, sec, n
    t = src if where == "src" else sec
    assert t.count(a) == count, (a[:90], t.count(a)); t = t.replace(a, b); n += 1
    if where == "src": src = t
    else: sec = t
rep('REV = "FH"', 'REV = "FI"')
rep('"rectifiers, 4 x 100 kW to 160 V dc"', '"rectifiers, 5 x 100 kW to 160 V dc"')
rep('"2 x 50 kW, 160 V dc"', '"2 x 60 kW, 160 V dc"')
rep('exec(open("d407_409_section_el.py").read())', 'exec(open("d407_409_section_fi.py").read())')
rep('sh.t(4.2, 9.2, "one of the three is the spare", size=6, ha="center", role="ref")',
    'sh.t(4.2, 9.2, "one of the three is the spare", size=6, ha="center", role="ref")\nsh.t(2.0, 9.34, "CH-E-01: standby chiller (DR-128)", size=6, ha="center", role="ref"); sh.t(2.0, 9.2, "soft start, fed from PNL-E-SB (D-202)", size=6, ha="center", role="ref")', where="sec")
rep('("FH", "2026-12-11", "Earth ac-to-dc conversion on D-202: PCS-E-01, PNL-E-SB, REC-E-SB (DR-129, E-394)")',
    '("FH", "2026-12-11", "Earth ac-to-dc conversion on D-202: PCS-E-01, PNL-E-SB, REC-E-SB (DR-129, E-394)"), ("FI", "2026-12-11", "PCS-E-01 and REC-E-SB channels resized on D-202; standby chiller named on D-409 (DR-130, E-395)")')
open("draw_fi.py", "w").write(src); open("d407_409_section_fi.py", "w").write(sec); print("replacements", n)
