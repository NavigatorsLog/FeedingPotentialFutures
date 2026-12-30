"""Rev GC to Rev GD (E-519 to E-522): back-post racks and the harvest cell that fits its tray; exchange air that follows the oxygen reading; heater dries the air after a lost cooling loop; water notes read the room tables."""
DAY = "2026-12-29"; n = 0
src = open("draw_gc.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
rep('REV = "GC"', 'REV = "GD"'); rep('E-518 AI checks; safety gate not yet passed (DR-25)', 'E-522 AI checks; safety gate not yet passed (DR-25)')
g = 'air valve drawn as a guarded sleeve, D-404 (E-518)")'; rep(g, g + ', ("GD", "' + DAY + '", "Racks on back posts, harvest cell fits its tray (E-519); room air follows oxygen (E-522)")')
# ---- racks (E-519)
rep('_RK = []; _xx = -3.225\nfor _w, _kind in ((0.575, "R"), (1.0, "A"), (0.575, "R"), (0.575, "R"), (1.0, "A"), (0.575, "R"), (0.575, "R"), (1.0, "A"), (0.575, "R")):\n    if _kind == "R": _RK.append(_xx + _w / 2)\n    _xx += _w\n',
    '_RKE = ((-3.33, -2.71), (-1.71, -1.105), (-1.105, -0.50), (0.50, 1.105), (1.105, 1.71), (2.71, 3.33)); _RK = [(a + b) / 2 for a, b in _RKE]; _RW = [b - a for a, b in _RKE]   # E-519: posts only at the back, on 1.105 (shared) and 3.30\n')
rep('tag="RK-Gn" if _i == 0 else None, tag_pos=None, w=0.575 * KS, h=2.25 * KS, allow_text_over=True)\n    sh.ax.plot([x0 - 0.2875 * KS, x0 + 0.2875 * KS]', 'tag="RK-Gn" if _i == 0 else None, tag_pos=None, w=_RW[_i] * KS, h=2.25 * KS, allow_text_over=True)\n    sh.ax.plot([x0 - _RW[_i] / 2 * KS, x0 + _RW[_i] / 2 * KS]')
rep('tag="RKU-Gn" if _i == 0 else None, tag_pos=None, w=0.575 * KS', 'tag="RKU-Gn" if _i == 0 else None, tag_pos=None, w=0.605 * KS')
rep('sh.ax.plot([x0 - 0.2875 * KS, x0 + 0.2875 * KS], [fy + (_TB + 0.6) * KS] * 2', 'sh.ax.plot([x0 - 0.3025 * KS, x0 + 0.3025 * KS], [fy + (_TB + 0.6) * KS] * 2')
rep('3 cells across (two 0.575 m racks, 1.0 m corridor)', '3 cells across, 1.0 m corridors, posts at the back only so trays lift out (E-519)')
rep('_ycx + _xc * _PS - 0.2875 * _PS), _b - _a, 0.575 * _PS, fc="#d5f5e3"', '_ycx + (_xc - _RW[_RK.index(_xc)] / 2) * _PS), _b - _a, _RW[_RK.index(_xc)] * _PS, fc="#d5f5e3"')
R0 = 'for x0, x1 in ((-3.225, -2.65), (-1.65, -1.075), (-1.075, -0.5), (0.5, 1.075), (1.075, 1.65), (2.65, 3.225)):'; rep(R0, 'for x0, x1 in _RKE:', 2)
rep('for x0, x1 in ((-1.65, -1.075), (-1.075, -0.5), (0.5, 1.075), (1.075, 1.65)):', 'for x0, x1 in _RKE[1:5]:')
rep('for xc in (-2.15, 0.0, 2.15):', 'for xc in (-2.21, 0.0, 2.21):'); rep('dq(-2.15, fyl', 'dq(-2.21, fyl'); rep('dq(2.15, fyl, fyl + 1.9', 'dq(2.21, fyl, fyl + 1.9')
i = src.index('ST = [(-1.475, -1.0, -0.775, -0.3, "WSH-Gn")'); j = src.index('\nfor x0, y0, x1, y1, tg in ST:', i); n += 1
src = src[:i] + '''ST = [(-1.455, -0.712, -0.755, -0.012, "WSH-Gn"), (-1.455, 0.012, -0.755, 0.712, "RSD-Gn"), (0.505, -0.712, 1.705, 0.088, "TSD-Gn"), (0.805, 0.112, 1.405, 0.712, "PCK-Gn"),
      (-3.34, -1.30, -2.74, -0.30, "CUT-Gn"), (-3.34, 0.0, -2.74, 0.65, "BIN-Gn"), (2.74, -1.30, 3.34, -0.15, "BNC-Gn"), (2.79, 0.05, 3.29, 0.60, "BIN-R-Gn")]   # E-519''' + src[j:]
rep('_c = P(1.075, -0.4); sh.ax.add_patch(_C4(_c, 0.3 * KP, fill=False, ec="#5d6d7e", lw=0.7, zorder=5))', '_c = P(0.705, -0.612); sh.ax.add_patch(_R4(_c, 0.8 * KP, 0.6 * KP, fill=False, ec="#5d6d7e", lw=0.7, zorder=5))')
i = src.index('for xc in (-1.3625, -0.7875, 0.7875, 1.3625):\n    for sgn in (-1, 1):'); j = src.index('# gantry rails and bridge', i); n += 1
src = src.replace('P(0, 0.27)', 'P(0, -0.09)')   # the bridge drawn clear of the station names
i = src.index('for xc in (-1.3625, -0.7875, 0.7875, 1.3625):\n    for sgn in (-1, 1):'); j = src.index('# gantry rails and bridge', i)
src = src[:i] + '''for xc in (-1.4225, -0.7875, 0.7875, 1.4225):
    for sgn in (-1, 1): box(xc - 0.275, sgn * 1.0515 - 0.305, xc + 0.275, sgn * 1.0515 + 0.305, fc="#d5f5e3", ec="#1e8449", lw=0.9, z=5)
for xc in (-1.105, 1.105):   # one mast between each two lifts
    for sgn in (-1, 1): box(xc - 0.02, sgn * 1.0515 - 0.06, xc + 0.02, sgn * 1.0515 + 0.06, fc="#1e8449", ec="#1e8449", lw=0.6, z=6)
# handoff shelves, one each side, far end of the outer rows
for xc in (-2.985, 2.985): box(xc - 0.275, 0.7465, xc + 0.275, 1.3565, fc="#fef9e7", ec="#9a7d0a", lw=0.9, z=5)
''' + src[j:]
rep('"handoff shelf HS-Gn (4)"', '"handoff shelf HS-Gn (2)"'); rep('rq(0.675, fyl, 1.475, fyl + 0.9, "#f4f6f7", "k", z=5)', 'rq(0.505, fyl, 1.705, fyl + 0.9, "#f4f6f7", "k", z=5)')
rep('("Tier half-rows are planted and harvested as one block, so no tray is buried behind another.", s132),', '("Tier half-rows are planted and harvested as one block. In the 3D model all 1,023 trays can be lifted out (E-519).", ["E-132", "E-519"]),')
# ---- D-411, D-413
rep('json.load(open("../E370/harvest_model_v4.json"))', 'json.load(open("../E519/harvest_model_v5.json"))')
rep('"8 units, 20 kg, travel 1.80 m, 0.2 m/s, peak 0.15 kW, 34 to 42 kg each"', '"8 units, 20 kg, travel 1.92 m, 0.2 m/s, peak 0.15 kW, 34 to 42 kg each; wait at 2.82 m"')
rep('"4 tools; gripper 20 kg; picker 24 s per fruit, 18 to 61% success"', '"4 tools; wrist turns 180 deg; gripper 20 kg; picker 24 s per fruit, 18 to 61% success"')
rep('"HS-Gn": ("Handoff shelves (4)", "Crew set lower trays here", "4 shelves at 0.90 m")', '"HS-Gn": ("Handoff shelves (2)", "Crew set lower trays here", "2 shelves at 0.90 m, one each side, 0.55 x 0.61 m")')
rep('"one per corridor mouth")', '"one per corridor mouth, looking down from 2.16 m")')
rep('HD = {d["tag"]: d for d in HM["devices"]}; s133', '''for _s in HM["sequence"]:   # E-519
    if _s["id"] == "S2": _s["do"] = "Tier tray: one TEL-Gn at a time lowers it to 0.90 m. Lower tray: crew set it on HS-Gn (about 2 min)"
    if _s["id"] == "S7": _s["do"] = "GHR-Gn sets the tray on its elevator or shelf; TEL-Gn raises tier trays and waits at 2.82 m; the robot may not cross until ZSE-HV-Gn shows it up"
HD = {d["tag"]: d for d in HM["devices"]}; s133''')
# ---- D-414: lift pair, and the rack section
i = src.index('R(ex - 0.45, ey, 0.08, (SZ["tier"]["top_m"]) * K2 * 0.95'); j = src.index('sh.t(ex, ey + SZ["tier"]["top_m"] * K2 + 0.25, "TEL-Gn tray elevator', i); n += 1
src = src[:i] + '''_e19 = ["E-519"]; R(ex - 0.02 * K2, ey, 0.04 * K2, 3.0 * K2, fc="#1e8449", ec="#1e8449")
R(ex - (0.3175 + 0.275) * K2, ey + 0.90 * K2, 0.55 * K2, 0.06, fc="#fdebd0", ec="k"); R(ex - (0.3175 + 0.275) * K2, ey + 2.82 * K2, 0.55 * K2, 0.06, fc="none", ec="k", ls="--"); R(ex + (0.3175 - 0.275) * K2, ey + 2.82 * K2, 0.55 * K2, 0.06, fc="#fdebd0", ec="k")
for _x9 in (-0.605, 0.0): R(ex + _x9 * K2, ey + SZ["tier"]["base_m"] * K2, 0.605 * K2, (SZ["tier"]["top_m"] - SZ["tier"]["base_m"]) * K2, fc="none", ec="#1e8449", ls="--")
dm(ex - 0.8, ey + 0.90 * K2, ex - 0.8, ey + 2.82 * K2, f"travel {f2(T['travel_m'])} m", off=(-0.06, 0), rot=90, ha="right", src=_e19)
dm(ex + 0.75, ey, ex + 0.75, ey + 0.90 * K2, f"shelf {f2(0.90)} m", off=(0.06, 0), rot=90, ha="left")
dm(ex + 1.1, ey, ex + 1.1, ey + 2.82 * K2, "waits 2.82 m above floor", off=(0.06, 0), rot=90, ha="left", src=_e19); sh.t(ex + 0.35, ey + SZ["tier"]["top_m"] * K2 + 0.05, f"tier shelf {f2(SZ['tier']['base_m'])} m above floor", size=6, ha="center", role="label", src=["DR-46"])
''' + src[j:]
rep('"TEL-Gn tray elevator, elevation (1 in = 1.25 m)"', '"TEL-Gn, two lifts on one mast (1 in = 1.25 m)"'); rep("kg, 0.2 m/s; gate switch ZSE-HV-Gn\"", "kg, 0.2 m/s; one down at a time; ZSE-HV-Gn\"")
rep('hl(3.0, 0.62, "Drum design for low gravity"', '''K5 = 1 / 2.4; rx9, ry9 = 3.7, 3.98; X9 = lambda x: rx9 + x * K5; Y9 = lambda y: ry9 + y * K5   # E-519: racks on back posts
sh.ax.plot([X9(-3.40), X9(3.40)], [Y9(0)] * 2, color="k", lw=1.5, zorder=5)[0].set_gid("section")
for _sg in (-1, 1):
    R(X9(_sg * 1.105 - .03), Y9(0), .06 * K5, 4.47 * K5, fc="#1e8449", ec="#1e8449", lw=0.4); R(X9(_sg * 3.30 - .03), Y9(0), .06 * K5, 2.25 * K5, fc="#1e8449", ec="#1e8449", lw=0.4)
    for _tc, _hs in ((.7875, (.35, 1.45, 2.70, 3.60)), (1.4225, (.35, 1.45, 2.70, 3.60)), (2.985, (.35, 1.45))):
        for _h9 in _hs: R(X9(_sg * _tc - .275), Y9(_h9), .55 * K5, .15 * K5, fc="#e9f7ef", ec="#1e8449", lw=0.6)
sh.t(0.45, 5.55, "Racks RK-Gn, RKU-Gn,", size=7.5, weight="bold", role="ref"); sh.t(0.45, 5.40, "section (1 in = 2.4 m)", size=7.5, weight="bold", role="ref")
dm(X9(1.71), Y9(1.95), X9(2.71), Y9(1.95), "1.00", off=(0, 0.03), src=_e19); dm(X9(-.50), Y9(1.95), X9(.50), Y9(1.95), "1.00", off=(0, 0.03), src=_e19)
for _k9, _t9 in enumerate(("Posts 60 mm, only at the backs, 1.105 and", "3.30 m from the middle. Trays sit on 40 mm", "arms, 7 mm between trays, so each one", "slides out into a lane.")): sh.t(X9(1.95), 5.62 - 0.15 * _k9, _t9, size=6, va="center", src=_e19, role="label")
hl(3.0, 0.62, "Drum design for low gravity"''')
# ---- D-310: air that follows the oxygen reading (E-522, DR-209)
rep('"29 to 52 m3/h (DR-75)", size=6, role="ref", va="center", src=["E-192", "DR-75"]', '"36 to 180 m3/h (DR-209)", size=6, role="ref", va="center", src=["E-522", "DR-209"]')
rep('locked out during the commons meal air, as 450 + 670 + 167 m3/h passes the 1,164 m3/h spine duct.', 'locked out during the commons meal air, as 450 + 670 m3/h nearly fills the 1,164 m3/h spine duct. DMP-Gn-01/02 open as room O2 rises; the four rooms share at most 494 m3/h (E-522).')
rep('["E-405", "E-406"]),', '["E-405", "E-406", "E-522"]),')
# ---- D-320, D-300
rep('After a trip, CTL-Gn may bring lights back only up to what the remaining half loop can carry; restoring the lost half loop is a repair task.", []', 'After 15 min, and once humidity is under 80%, CTL-Gn may bring back the half of the lamps on the live loop. HTR-Gn dries the air: on from 72%, full at 76% (E-521). Restoring the lost half loop is a repair task.", ["E-521"]')
i = src.index('_R185 = json.load(open("../E485/tables/E185.json"))'); j = src.index("\n", i)
src = src[:j] + '''
_W20 = dict(use=_R185["reserve_tank_m3"] * 0.8 * 998, make=_R185["C1"]["makeup"], loss=_R185["C1"]["makeup"] - _I185["food_water_total_kg_d"], lossb=0.1 * _R185["C1"]["transp"], lo=R487["basis_B"]["residue_water_kg_d"], hi=R487["water"]["residue_water_kg_d"])   # E-520: the water notes read the room tables
_W20.update(mk=(_W20["make"] + _W20["lo"], _W20["make"] + _W20["hi"])); _W20.update(days=(_W20["use"] / _W20["mk"][1], _W20["use"] / _W20["mk"][0]), pause=_W20["use"] / _W20["loss"], bound=_W20["use"] / _W20["lossb"])''' + src[j:]; n += 1
rep("""f"{R487['basis_B']['makeup_kg_d']:.0f} to {R487['water']['makeup_true']:.0f}\"""", """f"{_W20['mk'][0]:.0f} to {_W20['mk'][1]:.0f}\"""")
for a, b in (("d301_section_ew_fx.py", "d301_section_gd.py"), ("d311_section_ey_fv.py", "d311_section_gd.py"), ("d612_section_ft.py", "d612_section_gd.py"), ("d801_section_fy.py", "d801_section_gd.py"), ("d803_section_gc.py", "d803_section_gd.py")): rep(f'exec(open("{a}").read())', f'exec(open("{b}").read())')
open("draw_gd.py", "w", encoding="utf-8").write(src)
def sec(a, b, *ed):
    s = open(a, encoding="utf-8").read()
    for x in ed: s = edit(s, *x)
    open(b, "w", encoding="utf-8").write(s)
sec("d301_section_ew_fx.py", "d301_section_gd.py",
    ("""f"{R487['R2']['options']['D pause harvest on reserve']['days']:.1f} d with harvest paused; {R487['water']['reserve_days_true']} to {R487['basis_B']['reserve_days']:.0f} d if not (E-487)\"""", """f"{_W20['pause']:.1f} d with harvest paused; {_W20['days'][0]:.1f} to {_W20['days'][1]:.0f} d if not (E-487)\""""),
    ('all condensate to the habitat would add 2,461 kg/d, about 43 times crew use.', 'all condensate to the habitat would add " + f"{_R185[\'C1\'][\'cond\']:,.0f}" + " kg/d, about 43 times crew use.'),
    ('the usable 560 L serves', 'the usable " + f"{_R185[\'reserve_tank_m3\'] * 800:.0f}" + " L serves'), ('pauses harvest while P-W-RES runs: 11.1 d at 98% recovery, 2.2 d at 90%.', 'pauses harvest while P-W-RES runs: " + f"{_W20[\'pause\']:.1f} d at 98% recovery, {_W20[\'bound\']:.1f} d at 90%.'))
sec("d311_section_ey_fv.py", "d311_section_gd.py", ('("Night: room temperature, humidity", "20 degC, 75% RH; fans slowed to 0.3 m/s in the canopy")', '("Night: room temperature, humidity", "20 degC, 75% RH at running load, drier at design load (E-521); fans at 0.3 m/s")'),
    ('"night need under 1 kW; rated 12.5 kW for freeze (DR-69)"', '"night need under 1 kW; 12.5 kW for freeze (DR-69) and drying (E-521)"'))
sec("d612_section_ft.py", "d612_section_gd.py", ('room exchange air doubled to 29 to 52 m3/h, so rooms run at most 34.7%.', 'more room air. That air was sized on the average of a day, but crops make their oxygen in 12 to 20 h, so by the hour rooms could reach 35.0% (E-522). DR-209: the dampers follow the O2 reading, up to 180 m3/h a room, and rooms run at most 34.7%.'))
sec("d801_section_fy.py", "d801_section_gd.py", ('"reserve tank 560 to 595 L, nutrient tanks about 265 L"', 'f"reserve tank {_R185[\'reserve_tank_m3\'] * 800:.0f} to 595 L, nutrient tanks about 265 L"'))
sec("d803_section_gc.py", "d803_section_gd.py",
    ('for _x in (-2.9375, -1.3625, -0.7875, 0.7875, 1.3625, 2.9375): _bx(_x, 0, 0.575, 2.25, _RK, ec="#1e8449")\nfor _x in (-1.3625, -0.7875, 0.7875, 1.3625): _bx(_x, 2.70, 0.575, 1.77 if abs(_x) < 1 else 1.10, _RK, ec="#1e8449")',
     'for _a0, _b0 in _RKE: _bx((_a0 + _b0) / 2, 0, _b0 - _a0, 2.25, _RK, ec="#1e8449")\nfor _a0, _b0 in _RKE[1:5]: _bx((_a0 + _b0) / 2, 2.70, _b0 - _a0, 1.77 if abs(_a0 + _b0) < 2 else 1.10, _RK, ec="#1e8449")   # E-519'),
    ('zorder=9) for _x in (-2.9375, -1.3625, -0.7875, 0.7875, 1.3625, 2.9375)]', 'zorder=9) for _x in (-3.02, -1.4075, -0.8025, 0.8025, 1.4075, 3.02)]'),
    ('for _x in (-2.9375, -1.3625, -0.7875, 0.7875, 1.3625, 2.9375): [_A.plot([_U(_x + _e), _U(_x + _e)], [_W(0), _W(6.35)], color="#1e8449", lw=0.8, zorder=4) for _e in (-0.2875, 0.2875)]', 'for _x in (-3.30, -1.105, 1.105, 3.30): _A.plot([_U(_x)] * 2, [_W(0), _W(6.35)], color="#1e8449", lw=1.8, zorder=7)   # E-519: rack feet only under the back posts'),
    ('They still do with half of every opening blocked (E-507) [CL].", ["E-507"])', 'They still do with half of every opening blocked (E-507) [CL]; the outer rack feet cover 30% of the slots (E-519).", ["E-507", "E-519"])'),
    ('mm wall (E-503).", ["E-503"])', 'mm wall (E-503). With posts only at the backs of the racks 4 mm would do; 5 mm is kept, and four rooms of racks weigh 0.09 t less than in the table (E-519).", ["E-503", "E-519"])'),
    ('A square-cornered duct would cut 21 mm into the upper racks; with the outer corner cut off it clears them by 0.20 (E-502).', 'With the outer corner cut off a duct clears the upper racks by 0.14 (E-519).'), ('Ducts are aluminium, 0.64 mm (E-512) [CL].", ["E-502", "D-311", "E-512"])', 'Ducts are aluminium, 0.64 mm (E-512) [CL].", ["E-519", "D-311", "E-512"])'))
print("edits", n)
