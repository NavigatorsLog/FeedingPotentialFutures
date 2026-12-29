"""Rev FZ to Rev GA (E-506, E-507, DR-204): openings and a dull finish so that heat rises from the water under the floor with no power; the hold times corrected."""
DAY = "2026-12-29"; n = 0
src = open("draw_fz.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
rep('REV = "FZ"', 'REV = "GA"'); rep('E-505 AI checks; safety gate not yet passed (DR-25)', 'E-507 AI checks; safety gate not yet passed (DR-25)')
rep('air ducts placed (E-502 to E-505)")', 'air ducts placed (E-502 to E-505)"), ("GA", "' + DAY + '", "Openings in the floors and a dull finish, so heat rises with no power; holds corrected (E-506, E-507)")')
H = "Floor openings and finish: fans on, smoke, spills, litter, wear (E-507)"
i = src.index('R487 = json.load(open("../E487/results_E487.json"))'); src = src[:i] + 'NEWH["' + H + '"] = (187, "OI-603")\nP507 = json.load(open("../E507/results_post_E507.json"))["picked floor"]\nR507 = json.load(open("../E507/results_E507.json"))\n_p5 = lambda w, k: [P507[w][g][k] for g in ("G1", "G2", "G3", "G4")]\n' + src[i:]; n += 1
rep('the Moon holds above 5 degC for " + f"{min(_H501):.0f}" + " to " + f"{max(_H501):.0f}" + " h under its soil, Mars about 12 h; before it " + f"{min(_B501):.0f}" + " to " + f"{max(_B501):.0f}" + " and " + f"{min(_h401a):.1f}" + " to " + f"{max(_h401a):.1f}" + " h (D-802; "',
    'the Moon holds above 5 degC for " + f"{min(_p5(\'moon\', \'settled\')):.0f}" + " to " + f"{max(_p5(\'moon\', \'settled\')):.0f}" + " h under its soil, Mars " + f"{min(_p5(\'mars\', \'settled\')):.0f}" + " to " + f"{max(_p5(\'mars\', \'settled\')):.0f}" + " h; before it " + f"{min(_p5(\'moon\', \'before_soil\')):.0f}" + " to " + f"{max(_p5(\'moon\', \'before_soil\')):.0f}" + " and " + f"{min(_p5(\'mars\', \'before_soil\')):.0f}" + " to " + f"{max(_p5(\'mars\', \'before_soil\')):.0f}" + " h, with the floor openings of D-803 (E-507; "')
rep('exec(open("d802_section_fy.py").read())', 'exec(open("d802_section_ga.py").read())'); rep('exec(open("d803_section_fz.py").read())', 'exec(open("d803_section_ga.py").read())')
open("draw_ga.py", "w", encoding="utf-8").write(src)
s = open("d802_section_fy.py", encoding="utf-8").read(); i = s.index('y = sh.table(_rx, 9.75, ["Moon, unpowered room, worst case"'); j = s.index('y = sh.table(_rx, y - 0.42, ["Mars, unpowered room, 50 mm aerogel"'); k = s.index("\n", j)
NEW = '''_r0 = lambda q: ["{:.0f}".format(v) for v in q]; _e8 = json.load(open("../E507/results_E508.json"))["options"]
y = sh.table(_rx, 9.75, ["Moon, unpowered room, worst case", "G1", "G2", "G3", "G4"], [
  ("Hours above 5 degC, soil warm", *_r0(_p5("moon", "settled"))), ("Two weeks after the soil goes on", *_r0(_p5("moon", "day14"))), ("A tenth of the soil and deck gone", *_r0(_p5("moon", "tenth_gone"))), ("Before any soil", *_r0(_p5("moon", "before_soil"))),
  ("No deck on top, two weeks after the soil", *_r0([_e8["A bags on the blanket, posts under the room"]["rooms"][g]["day14"] for g in G])), ("No deck and no posts, two weeks after", *_r0([_e8["A0 bags on the blanket"]["rooms"][g]["day14"] for g in G]))], [2.55, 0.62, 0.62, 0.62, 0.62], src_rows=[["E-507"]] * 4 + [["E-508"]] * 2, size=6.2, rowh=0.17, title="1  How long a room stays warm (goal 100 h)")
y = sh.table(_rx, y - 0.42, ["Mars, unpowered room, 50 mm aerogel", "G1", "G2", "G3", "G4"], [("Before its soil (needed 6.1)", *[f1(v) for v in _p5("mars", "before_soil")]), ("With its soil, worst case (needed 11.5)", *[f1(v) for v in _p5("mars", "settled")]), ("With its soil, middle case", *[f1(v) for v in _p5("mars", "middle")])], [2.55, 0.62, 0.62, 0.62, 0.62], src_rows=[["E-507"]] * 3, size=6.2, rowh=0.17, title="2  Mars: the soil helps, at no cost")'''
s = s[:i] + NEW + s[k:]; n += 1
a = s.index('  ("More water in the rooms would also reach 100 h'); b = s.index("\n", a)
s = s[:a] + '  ("With the floor openings of D-803 a room would reach 101 h with no deck on top, only posts and plates under it. That misses the 110 h kept as a margin [CL], so the deck stays and this is the backup (E-508).", ["E-508"]),' + s[b:]; n += 1
s = edit(s, '("Mars keeps 50 mm of aerogel on the shell: rooms are heated three months before the last soil goes on (D-801, E-496).", ["E-496"])', '("Mars keeps 50 mm of aerogel for now. 75 mm with half the freeze water would hold longer and weigh less: Christopher decides (E-507, OI-534).", ["E-507"])')
open("d802_section_ga.py", "w", encoding="utf-8").write(s)
s = open("d803_section_fz.py", encoding="utf-8").read()
s = edit(s, "# ---- plan B: far half of a room\n", '''# ---- openings (E-507): slots along both walls with skirts, a grating in the walkway; arrows show still gas with no power
_wx = 3.36; _A.add_patch(Rectangle((_X(-0.30), _Y(-0.035)), 0.60 * _K, 0.07 * _K, fc="white", ec="k", lw=0.5, hatch="||||", zorder=7))
for _s in (-1, 1):
    _A.add_patch(Rectangle((_X(_s * _wx - 0.075), _Y(-0.035)), 0.15 * _K, 0.07 * _K, fc="white", ec="k", lw=0.5, zorder=7))
    _sk = [(_X(_s * math.sqrt(3.57 ** 2 - (_yy - _ax) ** 2)), _Y(_yy)) for _yy in [-0.17 - 1.33 * i / 14 for i in range(15)]]; _A.plot([p[0] for p in _sk], [p[1] for p in _sk], color="#b9770e", lw=1.4, zorder=6)
    _A.annotate("", xy=(_X(_s * 2.52), _Y(-1.62)), xytext=(_X(_s * 3.05), _Y(-1.02)), arrowprops=dict(arrowstyle="-|>,head_length=0.35,head_width=0.14", color="#2471a3", lw=1.0), zorder=8)
_A.annotate("", xy=(_X(0), _Y(0.62)), xytext=(_X(0), _Y(0.08)), arrowprops=dict(arrowstyle="-|>,head_length=0.35,head_width=0.14", color="#c0392b", lw=1.0), zorder=8)
sh.t(_X(0), _Y(0.72), "warm gas up", size=5.5, ha="center", role="ref", zorder=9); sh.t(_X(-1.72), _Y(-1.52), "cold gas", size=5.5, ha="center", role="ref", zorder=9); sh.t(_X(-1.72), _Y(-1.70), "down", size=5.5, ha="center", role="ref", zorder=9)
_A.plot([_X(2.38), _X(2.78)], [_Y(-0.86), _Y(-0.92)], color="#333333", lw=0.6, zorder=8); sh.t(_X(2.34), _Y(-0.90), "skirt", size=6, ha="right", role="ref", zorder=9)
# ---- plan B: far half of a room
''')
s = edit(s, "_A.add_patch(_Cs((_U(-0.5), _W(1.9)), 0.45 * _P", '''_A.add_patch(Rectangle((_U(-0.30), _W(0)), 0.60 * _P, 3.35 * _P, fc="none", ec="#c0392b", lw=1.0, ls=(0, (3, 2)), zorder=8)); [_A.add_patch(Rectangle((_U(_s * 3.36 - 0.075), _W(0)), 0.15 * _P, 6.83 * _P, fc="#fdebd0", ec="#b9770e", lw=0.5, zorder=6)) for _s in (-1, 1)]
_A.add_patch(_Cs((_U(-0.5), _W(1.9)), 0.45 * _P''')
s = edit(s, 'sh.t(_px, _W(9.05), "Plan B', 'sh.t(_U(0.42), _W(3.12), "grating", size=6, role="ref", zorder=9, bbox=dict(fc="white", ec="none", pad=0.5)); sh.t(_U(-3.62), _W(5.6), "slot", size=6, ha="right", role="ref", zorder=9)\nsh.t(_px, _W(9.05), "Plan B')
s = edit(s, '  ("Posts pass through the spill tray', '''  (f"Openings let still gas carry heat up from the water with no power: a slot 0.15 wide along each wall (4.1 m2 in all) with a sheet skirt 1.5 deep, 0.13 off the liner and notched at the stock tanks, and a grating 0.6 x 6.7 in the walkway (4.0 m2). They still do with half of every opening blocked (E-507) [CL].", ["E-507"]),
  ("Water panels, the floor's underside and the liner have a dull finish that gives off 85% or more of a black surface's heat. Worn down to 60% it fails on Mars before the soil (E-507).", ["E-507"]),
  ("Posts pass through the spill tray''')
s = edit(s, 'sh.hold(_rx, y - 0.12, "Floor, racks, door frames: review, flight shaking, ride in the ship (E-503)", "OI-598"); sh.t(_rx + 0.55, y - 0.12, "review, flight shaking, ride in the ship", size=6, role="ref", va="center")', 'sh.hold(_rx, y - 0.12, "Floor, racks, door frames: review, flight shaking, ride in the ship (E-503)", "OI-598"); sh.t(_rx + 0.55, y - 0.12, "review, flight shaking, ship", size=6, role="ref", va="center")\nsh.hold(_rx + 2.35, y - 0.12, "Floor openings and finish: fans on, smoke, spills, litter, wear (E-507)", "OI-603"); sh.t(_rx + 2.90, y - 0.12, "openings with fans on, smoke, spills", size=6, role="ref", va="center")')
open("d803_section_ga.py", "w", encoding="utf-8").write(s); print("edits", n)
