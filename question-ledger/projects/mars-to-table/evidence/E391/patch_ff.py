"""Rev FF (E-391): DR-126 on D-202, Earth twin survival load 36 to 63 kW (E-389), rooms insulated like Mars, one chiller on the standby generator."""
src = open("draw_fe.py").read(); n = 0
def rep(a, b, count=1):
    global src, n
    assert src.count(a) == count, (a[:90], src.count(a)); src = src.replace(a, b); n += 1
rep('REV = "FE"', 'REV = "FF"')
rep('("Survival load, lights off (kW)", "not itemized", "OI-523")', '("Survival load, lights off (kW)", "36 to 63", "E-389")')
rep('("The standby generator carries only the survival loads on the essential buses, as the Moon and Mars plans do on loss of main power.", ["C-253"]),',
    '("The standby generator carries only the survival loads on the essential buses (rooms insulated like Mars), plus one chiller so survival heat can leave on hot days (DR-126, E-389).", ["DR-126", "E-389"]),')
rep('("FE", "2026-12-11", "Itemized survival load on D-201, D-202, D-210 (E-386, E-388)")',
    '("FE", "2026-12-11", "Itemized survival load on D-201, D-202, D-210 (E-386, E-388)"), ("FF", "2026-12-11", "Earth twin survival load and standby chiller on D-202 (DR-126, E-391)")')
open("draw_ff.py", "w").write(src); print("replacements", n)
