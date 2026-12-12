"""Rev FG (E-393): DR-128 on D-202: GEN-E-01 100 kW diesel, soft starters on the standby chiller, 48 h fuel; HOLD 84 resolved."""
src = open("draw_ff.py").read(); n = 0
def rep(a, b, count=1):
    global src, n
    assert src.count(a) == count, (a[:90], src.count(a)); src = src.replace(a, b); n += 1
IT = "Earth standby generator rating, fuel and run time"
rep('REV = "FF"', 'REV = "FG"')
rep(f'sh.hold(8.2, 9.6, "{IT}", "OI-200", ha="center")',
    f'resolved_hold(sh, "{IT}", "OI-200", "(DR-128, E-392): diesel, soft-start chiller, two days of fuel; see D-202"); sh.t(8.2, 9.6, "DR-128", size=6, role="ref", ha="center", va="center", src=["DR-128"])')
rep('sh.t(8.2, 8.9, "standby generator", size=6, ha="center", role="ref", in_symbol=True)',
    'sh.t(8.2, 8.9, "standby, 100 kW diesel", size=6, ha="center", role="ref", in_symbol=True)')
rep('("Survival load, lights off (kW)", "36 to 63", "E-389"),',
    '("Survival load, lights off (kW)", "36 to 63", "E-389"), ("Standby generator, diesel (kW)", "100", "DR-128"), ("Fuel store for 48 h at worst survival load (L)", "935", "E-392"), ("Standby chiller compressors", "soft start", "DR-128"),')
rep('("FF", "2026-12-11", "Earth twin survival load and standby chiller on D-202 (DR-126, E-391)")',
    '("FF", "2026-12-11", "Earth twin survival load and standby chiller on D-202 (DR-126, E-391)"), ("FG", "2026-12-11", "Earth standby generator on D-202; HOLD 84 resolved (DR-128, E-393)")')
rep('notes(sh, 11.0, 7.5, [("Earth ground twin in the Fresno area (DR-33).', 'notes(sh, 11.0, 7.08, [("Earth ground twin in the Fresno area (DR-33).')
open("draw_fg.py", "w").write(src); print("replacements", n)
