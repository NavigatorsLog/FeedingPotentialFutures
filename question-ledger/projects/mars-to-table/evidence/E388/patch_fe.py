"""Rev FE (E-388): itemized survival load (E-386) on D-201, D-202, D-210; OI-522."""
src = open("draw_fd.py").read(); n = 0
def rep(a, b, count=1):
    global src, n
    assert src.count(a) == count, (a[:90], src.count(a)); src = src.replace(a, b); n += 1
rep('REV = "FD"', 'REV = "FE"')
rep('("Food system connected design load (kW)", r1(P10["connected_kW"]), "E-339"), ("Survival load, lights off (kW)", "32 to 43", "C-253"), ("Transmission',
    '("Food system connected design load (kW)", r1(P10["connected_kW"]), "E-339"), ("Survival load, lights off (kW)", "35 to 43", "E-386"), ("Transmission')
rep('("Survival load, lights off (kW)", "32 to 43", "C-253"), ("Energy per year, design',
    '("Survival load, lights off (kW)", "not itemized", "OI-523"), ("Energy per year, design')
rep('after load shed the survival loads are 32 to 43 kW (C-253), at most about 270 A.", ["C-253", "E-064"]),',
    'after load shed the survival load is at most 48 kW (Mars, E-386), about 300 A.", ["E-386", "E-064"]),')
rep('("FD", "2026-12-11", "Battery mode switching K-BM-Gn on D-210; HOLD 165 resolved (E-385)")',
    '("FD", "2026-12-11", "Battery mode switching K-BM-Gn on D-210; HOLD 165 resolved (E-385)"), ("FE", "2026-12-11", "Itemized survival load on D-201, D-202, D-210 (E-386, E-388)")')
open("draw_fe.py", "w").write(src); print("replacements", n)
