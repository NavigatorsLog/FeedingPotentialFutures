"""Rev GN to Rev GO (E-544 to E-548): new sheets D-417 (corridor ducts, pipes, cables, wall plates), D-418 (safe openings, signs, robot area, escape lights), D-419 (surface lock); D-206, D-303, D-310, D-400, D-404, D-406, D-411, D-413, D-414, D-501, D-513, D-600, D-621, D-622, D-700, D-801, D-802 follow them."""
DAY = "2026-12-31"; n = 0; src = open("draw_gn.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, *e):
    s = open(old, encoding="utf-8").read()
    for x, y in e: s = edit(s, x, y, s.count(x) or 1)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GN"', 'REV = "GO"'); rep('s.checked = "E-543 AI checks;', 's.checked = "E-548 AI checks;')
i = src.index('("GN", "2026-12-31", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GO", "{DAY}", "Corridor ducts, pipes and cables; safe openings, signs, escape lights; surface lock; soil kerbs; new sheets D-417, D-418, D-419 (E-544 to E-548)")' + src[j:]
rep('("D-416", "Planting that follows the crew")', '("D-416", "Planting that follows the crew"), ("D-417", "Corridor: ducts, pipes, cables and wall plates"), ("D-418", "Safe openings, signs and escape lights"), ("D-419", "Surface lock")')
H75o, H75n = "Spine piping, cable routing and hatch penetrations layout", "Corridor: brackets, seals, fire water holes, plate strength, drains, noise (E-545)"
HS = "Signs and escape lights: sensors that say which air is bad, wiring, lamp test, glow (E-547)"; HL = "Surface lock: insulation, heat, meteoroids, suits, planetary protection, power of pump (E-548)"
H168o, H168n = "Night boost damper, branch duct and fan selection (E-406)", "Night boost: maker of the dampers and of the fan (E-406, E-544)"
rep('NEWH["' + H168o + '"]', 'NEWH["' + H75n + '"] = (75, "OI-636"); NEWH["' + HS + '"] = (200, "OI-637"); NEWH["' + HL + '"] = (201, "OI-638"); NEWH["' + H168n + '"]'); rep(H168o, H168n, src.count(H168o))
# D-700
rep('Other spine runs: D-100; routing and penetrations: " + sh.hold_label("' + H75o + '", "OI-102") + ".", []),', 'Other runs: D-100, D-417.", ["E-544", "E-545"]),')
rep('("XV-SP-11 to XV-SP-16 (pressure-tight) close the spine ducts', '("XV-SP-11 to -17 (tight, each with a damper, D-417) close the spine ducts')
rep('for kx, xv in ((14, 5.55), (15, 6.4), (16, 7.25)): sh.sym("valve", xv, 9.25,', 'for kx, xv in ((14, 5.55), (15, 6.4), (16, 7.25)): sh.sym("valve", xv, 9.25,')
rep('No hatch is driven shut; HT-SP-01 shuts after 1 min, never locked.', 'No hatch is driven; HT-SP-01 shuts after 1 min.')
# D-600
rep('DMP-SP-01 to DMP-SP-04 fail closed (FC)', 'DMP-SP-01 to DMP-SP-07 fail closed (FC)')
# D-310
rep('branch at least 0.18 m; locked out during the commons meal air, as 450 + 670 m3/h nearly fills the 1,164 m3/h spine duct. DMP-Gn-01/02 open as room O2 rises; the four rooms share at most 494 m3/h (E-522).', 'branch 0.25 m (D-417); locked out during commons meals (670 of the duct\'s 1,164 m3/h). DMP-Gn-01/02 open as room O2 rises; the four rooms share at most 494 m3/h (E-522), in a boost three share 414; at 0.4 point over the corridor lamps dim (E-544).')
rep('"OI-542") + ".", ["E-405", "E-406", "E-522"])', '"OI-542") + ".", ["E-405", "E-406", "E-522", "E-544"])')
rep('alarms when a pair disagrees, and dims LED-Gn as O2 rises. On loss of power the dampers close and the lights go off, so no O2 surplus builds. Functions on D-600.', 'alarms if they disagree, and dims LED-Gn as O2 rises. With no power dampers shut, lights off.')
# sections
sec("d404_section_gf.py", "d404_section_go.py", ('Layout: " + sh.hold_label("' + H75o + '", "OI-102") + ".", ["E-074"])', 'All but the fire water holes have their place on D-417; still open: " + sh.hold_label("' + H75n + '", "OI-636") + ".", ["E-074", "E-545"])'))
sec("d303_section_gf.py", "d303_section_go.py", ('Wall crossings by the hatch: HOLD 75 on D-404.", ["D-404"]', 'Wall crossings by the hatch: D-417.", ["D-417"]'))
sec("d501_section_gn.py", "d501_section_go.py", ('"to TK-WW-C1 through an air gap (D-300), at most 10 kg/h; not to the crops (E-490)"', '"to TK-WW-C1 through an air gap (D-300), at most 10 kg/h; not to the crops (E-490). Places: D-513"'))
sec("d513_section_gn.py", "d513_section_go.py", ('for _k, _n in (("dryer", "dryer\\nDC-C1")', '_fc = [1.10 - .65, 1.10 + .65, -2.3 - 1.10, -2.3 + 1.10]; _bx(_OY, _fc, "none", 0.9, "--", 6); sh.t(_X(-2.3), _Y(1.10), "FCU-C1,\\noverhead", size=6, ha="center", va="center", role="ref", src=["E-544"])\nfor _k, _n in (("dryer", "dryer\\nDC-C1")'),
    ('_lb(_o2, [1.25, 1.95, 0.2, 6.0], "galley waste water and pipes: keep outside the posts")', '_lb(_o2, [1.25, 1.95, 1.4, 6.0], "pipes: keep outside the posts"); _bx(_o2, [1.30, 1.90, .70, 1.30], "#d7e6f2", 0.9, z=6); sh.t(_X(1.0), _o2 - 1.60 * _K, "TK-\\nWW-C1", size=5.8, ha="center", va="center", role="ref", src=["E-544"])'))
sec("d621_section_gm.py", "d621_section_go.py", ('sh.ax.plot([_px(1.45 + 2.9 * _j)], [_cy - .03]', 'sh.ax.plot([_px(1.45 + 2.9 * _j + (.30 if _j in (2, 8) else 0))], [_cy - .03]'), ('nozzle WM-SP-1 to WM-SP-3, one row down the corridor.", size=6, role="ref")', 'nozzle WM-SP-1 to WM-SP-3, one row down the corridor; the third and the last stand 0.30 m further on, clear of cabinets (E-544).", size=6, role="ref")'))
s205 = open("d205_section_gm.py", encoding="utf-8").read(); nn = s205.count("register v1.18"); s205 = s205.replace("register v1.18", "register v1.20").replace("../E541/register_total.json", "../E547/register_total.json"); open("d205_section_go.py", "w", encoding="utf-8").write(s205); assert nn == 2; rep('exec(open("d205_section_gm.py").read())', 'exec(open("d205_section_go.py").read())')
sec("d622_section_gn.py", "d622_section_go.py", ("""f"{_r43['hold_W']} W (in the board loads of D-200)\"""", """f"{round(_r43['hold_W'] / (17 * 5 + 15 * 5) * (18 * 5 + 18 * 5))} W, 18 of each (in the board loads of D-200)\""""))
rep('exec(open("d416_section_gl.py").read())', 'exec(open("d416_section_gl.py").read())\nexec(open("d417_section_go.py").read())\nexec(open("d418_section_go.py").read())\nexec(open("d419_section_go.py").read())')
# ---- E-546 to E-548
# D-400: the surface lock at the far hatch; the second connector joins its side port
rep('sh.sym("box", X0 + Lsp + 0.575, Y0, tag="SHL-SC", tag_pos=None, w=1.15, h=1.2 * rs, allow_text_over=True); sh.t(X0 + Lsp + 0.12, Y0 - 0.3, "SHL-SC, second connector", size=6, role="ref"); sh.t(X0 + Lsp + 0.12, Y0 - 0.43, "to habitat, about 48 m, no source (" + sh.hold_label("Second connector route, length and structure", "OI-102") + ")", size=6, role="ref")',
    'sh.ax.add_patch(Rectangle((X0 + Lsp + 0.07, Y0 - 1.36 * K), 2.64 * K, 2.72 * K, fc="#eaf2f8", ec="k", lw=1.2, zorder=3)); sh.ax.add_patch(Rectangle((X0 + Lsp + 0.07 + 2.64 * K, Y0 - .9 * K), 1.8 * K, 1.8 * K, fc="white", ec="k", lw=.8, zorder=3)); sh.ax.add_patch(Rectangle((X0 + Lsp + 0.07 + 4.44 * K, Y0 - .5 * K), 3.95 * K, 1.0 * K, fc="white", ec="k", lw=.7, zorder=3)); sh.ax.add_patch(Rectangle((X0 + Lsp + 0.07 + .55 * K, Y0 + 1.36 * K), 1.4 * K, 1.5 * K, fc="none", ec="k", lw=.9, ls="--", zorder=3)); sh.t(X0 + Lsp + 0.12, Y0 - 0.3, "SL-SP-01 surface lock, stair (D-419)", size=6, role="ref", src=["E-548"]); sh.t(X0 + Lsp + 0.12, Y0 - 0.43, "SHL-SC, second connector (dashed)", size=6, role="ref"); sh.t(X0 + Lsp + 0.12, Y0 - 0.56, "to habitat, about 48 m, no route (" + sh.hold_label("Second connector route, length and structure", "OI-102") + ")", size=6, role="ref")')
rep('sh.t(X0 + Lsp + 0.12, Y0 + 0.25, "HT-SP-04", size=6, weight="bold", ha="left", role="tag")', 'sh.t(X0 + Lsp + 0.45, Y0 + 0.25, "HT-SP-04, HT-SL-01", size=6, weight="bold", ha="left", role="tag")')
rep('with hatch HT-SP-04 into a second connector back to the habitat (DR-15). " +', 'with hatch HT-SP-04 into the surface lock (D-419); the second connector back to the habitat joins its side port (DR-15). " +')
# D-700
rep('leave by a clear segment', 'leave by a clear segment', src.count('leave by a clear segment')); rep('AT-SP-105 smoke in the shared return; AT-SP-101 O2.", size=6, role="ref")', 'AT-SP-105 smoke in the shared return; AT-SP-101 O2.", size=6, role="ref"); sh.t(0.7, 1.62, "Lights that lead out with no power, signs, breathing sets in the cellar and in the lock: D-418.", size=6, role="ref", src=["E-547"]); sh.t(0.7, 1.49, "Behind HT-SP-04 stands the surface lock (D-419). Until the second connector is built,", size=6, role="ref", src=["E-548"]); sh.t(0.7, 1.36, "that way leads only outside, in a suit; the routes that use it are not there yet.", size=6, role="ref", src=["E-548"])')
# D-411, D-413
rep('"one per corridor mouth, looking down from 2.16 m"', '"one per lane at the work area, looking down from 2.16 m: the last guard (E-547)"'); rep('("Floor area scanners (2)", "Which floor zones are occupied", "2 scanners")', '("Floor area scanners (2)", "Which floor zones are occupied", "2 scanners; watch every lane to a striped line 2.2 m out (D-418, E-547)")')
rep('"SF-47": "Crew in work area or zone (LC-HV-Gn, ZS-HV-Gn)"', '"SF-47": "Crew within 2.2 m (LC-HV-Gn, ZS-HV-Gn)"')
rep('EFF = {"SF-47": ("hold up, slow", "", "", "", "", "", "", "continue")', 'EFF = {"SF-47": ("stop, tool up", "stop", "stop", "", "", "", "", "continue")')   # E-547: it used to go on slowly
rep("Lower tray: crew set it on HS-Gn (about 2 min)", "Lower tray: crew set it on HS-Gn (about 2 min; the robot waits)")
# D-414: how the potatoes get in and out
rep('# tray\nTR = HD["TRY-Gn"]["ratings"]', """# E-546: the drum from the side, with its way in and its way out
_e46 = ["E-546"]; _k5 = 1 / .50; _DX = lambda u: 12.15 + u * _k5; _DY = lambda h: 3.98 + h * _k5 * .80
sh.t(10.75, 5.80, "The same from the end: in at the top, out below (E-546)", size=7.5, weight="bold", role="ref")
_k5 = 1 / .80; _DY = lambda h: 3.86 + h * _k5; _DX = lambda u: 11.75 + u * _k5
sh.ax.plot([_DX(-.62), _DX(.62)], [_DY(0)] * 2, "k", lw=1.2); sh.ax.add_patch(_C5((_DX(0), _DY(.87)), .30 * _k5, fc="#ffffff", ec="k", lw=1.1, zorder=4)); R(_DX(-.33), _DY(0), .66 * _k5, .47 * _k5, fc="#eef2f4", ec="k", lw=.8); R(_DX(-.24), _DY(.40), .48 * _k5, .05 * _k5, fc="#a04000", ec="k", lw=.6); R(_DX(-.18), _DY(.05), .36 * _k5, .20 * _k5, fc="#58d68d", ec="k", lw=.7)
sh.ax.plot([_DX(-.18), _DX(-.36)], [_DY(1.11), _DY(1.40)], "k", lw=1.2, zorder=5); sh.ax.plot([_DX(.18), _DX(.40)], [_DY(1.11), _DY(1.36)], "k", lw=1.6, zorder=5); R(_DX(-.27), _DY(1.43), .54 * _k5, .06 * _k5, fc="#e9f7ef", ec="#1e8449", lw=1.0)
for _x, _y, _tx, _ty, _s in ((.27, 1.46, .78, 1.42, "the robot turns the tray over\\nabove the funnel"), (.37, 1.32, .78, 1.13, "lid open to one side"), (.24, .43, .78, .80, "pan for the clay, slides out to the front"), (.18, .15, .78, .55, "crate: the drum stops with its lid down,\\nthe pan is out, the lid opens")): sh.ax.plot([_DX(_x), _DX(_tx)], [_DY(_y), _DY(_ty)], color="#555555", lw=.55, zorder=7); sh.t(_DX(_tx) + .04, _DY(_ty), _s, size=6, va="center", role="ref", src=_e46)
sh.t(_DX(.82), _DY(.22), "Before the drum the tops come off on CUT-Gn. After the last", size=6, role="ref", src=_e46); sh.t(_DX(.82), _DY(.11), "turn it waits 2.2 s on Mars, 3.2 s on the Moon, until the", size=6, role="ref", src=_e46); sh.t(_DX(.82), _DY(0), "potatoes lie still (model, not tested).", size=6, role="ref", src=_e46)
# tray
TR = HD["TRY-Gn"]["ratings"]""")
# D-404, D-406
def add(f, *e):
    s = open(f, encoding="utf-8").read()
    for x, y in e: s = edit(s, x, y)
    open(f, "w", encoding="utf-8").write(s)
add("d404_section_go.py", ("Spine hatches HT-SP-01 to HT-SP-04 and the Lookout hatch HT-LK-01 use", "Spine hatches HT-SP-01 to HT-SP-04, HT-SL-01 of the surface lock (D-419) and the Lookout hatch HT-LK-01 use"))
sec("d405_406_section.py", "d405_406_section_go.py", ("Mars uses the same lock if site dust needs it; the Earth twin keeps the hatches and interlock for test realism.", "Mars uses the same lock if site dust needs it; the Earth twin keeps the hatches and interlock for test realism. The surface lock at the other end of the corridor has the same filter and the same limit (D-419)."))
# D-513: a hook holds the cover, the hoist parks beside the hole
add("d513_section_go.py", ("Smoke also shuts both stair covers: A is held open by a magnet, B is always shut.", "Smoke also shuts both stair covers: a steel hook holds A open and a magnet only holds the hook; B is always shut (D-418)."), ('sh.t(_X(-5.0), _Y(0.65), "stair A,\\ndown"', 'sh.ax.add_patch(Rectangle((_X(-5.42) - .02, _Y(1.04) if _Y(1.04) < _Y(.36) else _Y(.36)), .04, abs(_Y(1.04) - _Y(.36)), fc="#f4d03f", ec="k", lw=.5, zorder=6)); sh.t(_X(-5.0), _Y(0.65), "stair A,\\ndown"'))
# D-620: the surface lock gets its own relief
rep("PSV-C1-02, PSV-SP-01 to PSV-SP-03", "PSV-C1-02, PSV-SP-01 to PSV-SP-03, and PSV-SL-01 of the surface lock (D-419)", src.count("PSV-C1-02, PSV-SP-01 to PSV-SP-03"))
# D-801, D-802
sec("d801_section_ge.py", "d801_section_go.py", ('("Fill soil on both sides of a room together; never one side more than 0.5 m ahead (D-802).", ["E-498", "E-499"])', '("The lowest three rows of bags go down first, as a kerb; then the bed behind them; then the room (E-546). After that, soil on both sides of a room together, never one side more than 0.5 m ahead (D-802).", ["E-498", "E-499", "E-546"])'),
    ('"14 more days: 283 at the middle guess, not 269 (E-501)")', '"14 more days: 283 at the middle guess, not 269 (E-501)"), ("Soil from the bed out to the kerb", "93 m3, 140 t", "13 more days: 296 (E-546)")'), ('src_rows=[_e, ["E-501"], _e, _e, _e, _e]', 'src_rows=[_e, ["E-501"], ["E-546"], _e, _e, _e, _e]'), ('"Second connector and far end"', '"Far end: hatch and surface lock"') )
X546 = 'json.load(open("../E546/results_E546.json"))["ways"]["E three rows laid, two filled, 1 in 1.8"]'
sec("d802_section_gb.py", "d802_section_go.py", ('holdpos=(5.75, 2.4)', 'holdpos=(5.75, 1.98)'), ('keypos=(5.75, 1.4)', 'keypos=(5.75, 1.0)'),
    ('_A.add_patch(_Ps([_pt(cx, _R + off, t) for t in ts] + [(cx - 3.75 * _K, _cy + yg * _K), (cx + 3.75 * _K, _cy + yg * _K)], closed=True, fc=_PACK, ec="#6e5c46", lw=0.8, zorder=2))',
     '_kr = _R + off; _y2 = yg + .9625 + .02; _A.add_patch(_Ps([_pt(cx, _R + off, t) for t in ts] + [(cx - _kr * _K, _cy + _y2 * _K), (cx - _kr * _K, _cy + yg * _K), (cx + _kr * _K, _cy + yg * _K), (cx + _kr * _K, _cy + _y2 * _K)], closed=True, fc=_PACK, ec="#6e5c46", lw=0.8, zorder=2))   # E-546: soil lies up to the kerb of bags, sloping 1 in 1.8 from the bed'),
    ('fc=_SOIL, ec="#8a7660", lw=0.6, zorder=4))\ndef _room', 'fc="#c2a57e" if i < 3 else _SOIL, ec="#8a7660", lw=0.6, zorder=4))\ndef _room'),
    ('_lead(*_pt(_xm, _R + 0.18, -0.35),', '_lead(_xm + 4.3 * _K, _cy - 3.5 * _K, _xm + 4.98 * _K, _cy - 2.2 * _K, "kerb: three\\nrows first", ["E-546"], "left"); _lead(_xr + 3.6 * _K, _cy - 2.98 * _K, _xr + 5.2 * _K, _cy - 1.2 * _K, "slope\\n1 in 1.8", ["E-546"], "left"); _lead(*_pt(_xm, _R + 0.18, -0.35),'),
    ('("Bed first: packed soil 6.0 m wide and 1.44 m deep at its edges, shaped to the shell. A bed 3 m wide would let a room on Mars sag up to 35 mm with no air inside; this one holds it to 15 mm, limit 19 (E-499).", ["E-499"])', '("The three lowest rows of bags go down first, as a kerb that holds the loose soil. Then the bed: packed soil the room lies on over 6.05 m (Mars) and 6.13 m (Moon), about 1.5 m deep at its edges, sloping 1 in 1.8 down to the top of the second row. A bed 3 m wide would let a room on Mars sag up to 35 mm with no air inside; at 6 m it is 15 mm, limit 19 (E-499, E-546).", ["E-499", "E-546"])'),
    ('Rooms stand 1.0 m apart, so two neighbours share one wall (E-484).', 'Rooms stand 1.0 m apart, so two neighbours share one wall (E-484). Steel frames 120 x 120 x 6 mm keep two openings free, 2.9 m wide at the far hatch and 3.9 m at the way to the habitat (E-546).'),
    ('(E-501).", ["E-501"])], w=5.2, size=6.2)', '(E-501). Filling up to the kerb takes another 93 m3 on Mars, 111 on the Moon: about 13 to 15 days (E-546).", ["E-501", "E-546"]),\n  ("The kerb holds if the bed soil, once packed, has a friction angle of 35 degrees: sliding 1.95 (limit 1.5), tipping 2.9 (limit 2.0). Test it at the site first. Drift sand of 18 degrees fails. Weaker soil needs a little stickiness: 1.0 kPa at 27 degrees (E-546).", ["E-546"])], w=5.2, size=6.2)'))
open("draw_go.py", "w", encoding="utf-8").write(src); print(n, "edits")
