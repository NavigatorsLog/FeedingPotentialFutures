"""Rev FS to Rev FT (E-480 to E-483): crossovers moved and drawn with the racks changed to suit (D-400, D-410), the hatch
and crossover detail sheet D-404, emergency stop and fire trip for the harvest stations, set points for 14 trips and the
room heater, voting shown on D-600, and notes brought up to date (drawing review of 2026-12-21, batch 2)."""
import re
src = open("draw_fs.py").read(); n = 0
def rep(a, b, count=1):
    global src, n
    assert src.count(a) == count, (a[:110], src.count(a)); src = src.replace(a, b); n += 1
rep('REV = "FS"', 'REV = "FT"'); rep('E-476 AI checks; safety gate not yet passed (DR-25)', 'E-482 AI checks; safety gate not yet passed (DR-25)')
rep('("D-405", "Gravity register (Moon, Mars, Earth twin)")', '("D-404", "Hatch and crossover detail"), ("D-405", "Gravity register (Moon, Mars, Earth twin)")')
rep('exec(open("d405_406_section.py").read())', 'exec(open("d404_section_ft.py").read())\nexec(open("d405_406_section.py").read())')
A, B, C = "Trip values from the chosen unit: digester, mill, heater, thermal step (E-483)", "Per-room light, air, water and feeder tables after wheat moves to G4 (E-482)", "Hatch mock-up, corridor openings and seal: tests, pressure-vessel check (E-480)"
rep('exec(open("d612_section_fp.py").read())', 'exec(open("d612_section_ft.py").read())')
i = src.index('E475 = json.load(open("../E475/results_E475.json"))')
src = src[:i] + f'NEWH["{A}"] = (172, "OI-582"); NEWH["{B}"] = (173, "OI-583"); NEWH["{C}"] = (174, "OI-580")\nE483 = json.load(open("../E483/results_E483.json")); E482 = json.load(open("../E482/results_E482_A2.json"))\n' + src[i:]; n += 1
rep('"Escape times at drawn sizes, DR-93 rule, safety levels: D-611, D-400, D-610 (E-476)")', '"Escape times at drawn sizes, DR-93 rule, safety levels: D-611, D-400, D-610 (E-476)"), ("FT", "2026-12-28", "Crossovers moved, hatch sheet D-404, harvest stop, 15 trip values (E-480 to E-483)")')
# a line at the top right of every sheet whose per-room figures are from before the move
FLAG = 'sh.hold(11.75, 10.47, "' + B + '", "OI-583"); sh.t(12.32, 10.47, "per-room figures are from before 15 places of wheat moved to G4 (E-482)", size=6, role="ref", va="center", src=["E-482"])\n'
for f, a in ((None, 'save(sh, "D-200_'), (None, 'save(sh, "D-310_'), (None, 'save(sh, "D-410_')): rep(a, FLAG + a)
for f in ("d311_section_ey.py", "d321_section_ew.py", "d205_section_eu.py", "d302_section_fm.py"):
    t = open(f).read(); k = re.findall(r'^save\(sh, "D-', t, re.M); assert len(k) == 1, (f, len(k)); g = f.replace(".py", "_ft.py"); open(g, "w").write(t.replace('\nsave(sh, "D-', "\n" + FLAG + 'save(sh, "D-')); rep(f'exec(open("{f}").read())', f'exec(open("{g}").read())')
# ---- D-400: crossovers at the E-481 places
rep('_yy = Y0 + (1 if _ua else -1) * (rs + 0.1 + _Va["head_depth"] * K + 0.62 * min(_Va["cyl_len"], _Vb["cyl_len"]) * K)', '_yy = Y0 + (1 if _ua else -1) * (rs + 0.1 + _Vb["head_depth"] * K + (_Vb["cyl_len"] / 2 + {"XO-01": 4.41, "XO-02": 5.63, "XO-03": 5.63}[_xo]) * K)   # E-481')
rep('for _a, _b in ((_xc0 + 0.6 * _PS, _wa0), (_wa1, _xc1 - 0.6 * _PS)):\n', 'for _a, _b in ((_xc0 + 0.6 * _PS, _wa0), (_wa1, _xc1 - 0.6 * _PS - (1.217 * _PS if _xc == _RK[-1] else 0))):   # E-481: two outer bays left out at a crossover\n')
rep('sh.t(_px0 - 0.05, _ycx, "hatch", size=6, ha="right", va="center", role="ref")', '''sh.t(_px0 - 0.05, _ycx, "hatch", size=6, ha="right", va="center", role="ref")
for _sg in (-1, 1):   # E-482: two bays each side of the cooling coil at the far end
    _yb = _ycx + (1.4 if _sg > 0 else -2.617) * _PS; sh.ax.add_patch(_Rect((_mid + 6.9335 * _PS, _yb), 0.575 * _PS, 1.217 * _PS, fc="#a9dfbf", ec="#1e8449", lw=0.6, zorder=6))
sh.ax.add_patch(_Rect((_mid + 6.95 * _PS, _ycx - 1.2 * _PS), 0.5 * _PS, 2.4 * _PS, fc="#d6eaf8", ec="#1f618d", lw=0.5, zorder=6)); sh.ax.plot([_mid + 5.25 * _PS, _mid + 6.01 * _PS], [_ycx + 3.62 * _PS] * 2, color="#922b21", lw=2.4, zorder=7)
sh.t(_mid + 5.63 * _PS, _ycx + _Rm * _PS + 0.05, "XO", size=6, ha="center", weight="bold", role="ref", src=["E-481"])''')
rep('sh.hold(4.65, 4.42, "Hatch clear openings: modules, spine segments, far end and crossovers", "OI-432"); ', 'resolved_new(sh, "Hatch clear openings: modules, spine segments, far end and crossovers", "(DR-196, E-480, E-481): 1.02 x 2.032 m; crossovers 0.76 x 1.22 m, D-404"); sh.t(4.65, 4.42, "Detail: D-404", size=6.5, weight="bold", role="ref", src=["E-480"]); ')
rep('bridge the 1.0 m vessel gap with a hatch at each end (HT-XO-01A and -01B and so on, D-700), so crew can reach a neighbouring module and its own spine segment (DR-15).", ["DR-15"])', 'bridge the 1.0 m vessel gap with a hatch at each end (places and sizes: D-404), so crew can reach a neighbouring module and its own spine segment (DR-15).", ["DR-15", "E-481"])')
rep(' m runs; upper tier RKU-Gn over the middle rows, tray elevators TEL-Gn at the row ends (DR-46).", ["E-115", "E-128"])', ' m runs, less two bays at each crossover, plus four at the far head (E-482); upper tier RKU-Gn over the middle rows, elevators TEL-Gn at the row ends (DR-46).", ["E-115", "E-128", "E-482"])')
rep('its latches hold the reverse case.', 'its bolts and hooks hold the reverse case (D-404).') if src.count('its latches hold the reverse case.') == 1 else rep('its latches hold the reverse case', 'its bolts and hooks hold the reverse case')
# ---- D-410
rep('Motion drives sit behind one safe torque off contactor;', 'Motion drives sit behind one safe torque off contactor, the three stations behind a second;')
# ---- D-411 to D-413: the three stations stop on the emergency stop, a fire or leak trip and a controller fault (F3)
rep('HM = json.load(open("../E370/harvest_model_v4.json")); ', '''HM = json.load(open("../E370/harvest_model_v4.json"))
for _d in HM["devices"]:   # E-482 (review F3) [CL]: stations behind their own hardwired contactor
    if _d["tag"] in ("PCK-Gn", "WSH-Gn", "RSD-Gn"): _d["safety"] = (["SF-48"] if _d["tag"] == "PCK-Gn" else []) + ["SF-49", "SF-53", "SF-54", "SF-55"]
    if _d["tag"] == "SR-HV-Gn": _d["safety"] = _d["safety"] + ["SF-55"]
_k = [i for i, d in enumerate(HM["devices"]) if d["tag"] == "K-STO-HV-Gn"][0]; _n2 = json.loads(json.dumps(HM["devices"][_k])); _n2.update(tag="K-STO2-HV-Gn", safety=["SF-49", "SF-53", "SF-55"], circuit="E-HVGn-05"); _n2["o2"]["contacts"] = "hermetically sealed dc contactor"; HM["devices"].insert(_k + 1, _n2)
for _c in HM["circuits"]:
    if _c["id"] == "E-HVGn-05": _c["to"] = "PCK-Gn, WSH-Gn, RSD-Gn, through K-STO2-HV-Gn"
''')
src = src.replace('\nHD = {d["tag"]: d for d in HM["devices"]}', '\nHD = {d["tag"]: d for d in HM["devices"]}')
rep('"Opens K-STO-HV-Gn on any stop"', '"Opens the contactors on a stop"')
rep('"K-STO-HV-Gn": ("Safe torque off contactor", "Cuts drive torque; brakes hold", "on circuits E-HVGn-02 to 04"),', '"K-STO-HV-Gn": ("Safe torque off contactor", "Cuts drive torque; brakes hold", "on circuits E-HVGn-02 to 04"),\n         "K-STO2-HV-Gn": ("Station contactor", "Cuts power to pick, wash, reseed", "on circuit E-HVGn-05; stays shut when crew walk in"),')
rep('size=6.0, rowh=0.158, title="Harvest cell equipment list', 'size=6.0, rowh=0.152, title="Harvest cell equipment list'); rep('y411 = 9.85 - (len(rows) + 1) * 0.158', 'y411 = 9.85 - (len(rows) + 1) * 0.152')
rep('_yo = sh.table(8.6, 5.02,', '_yo = sh.table(8.6, 5.08,'); rep('[["E-142"]] * len(_o2r), size=6.0, rowh=0.15,', '[["E-142"]] * len(_o2r), size=6.0, rowh=0.144,')
rep('sh.line("E", [(8.4, 7.22), (8.4, 6.22)], "E-HVGn-05", label_pos=(8.46, 6.95), ha="left")', '''sh.line("E", [(8.4, 7.22), (8.4, 6.86)], "E-HVGn-05", label_pos=(8.46, 7.05), ha="left"); sh.line("E", [(8.4, 6.64), (8.4, 6.22)], "E-HVGn-05", show_label=False, arrow=False)
sh.sym("box", 8.4, 6.75, tag="K-STO2-HV-Gn", tag_pos=None, w=1.5, h=0.2, allow_text_over=True); sh.t(8.4, 6.72, "K-STO2-HV-Gn", size=6, weight="bold", ha="center", role="tag", in_symbol=True)''')
rep('sh.line("SIG", [(13.0, 7.66), (13.0, 6.75), (6.95, 6.75)], arrow=True)', '''sh.line("SIG", [(13.0, 7.66), (13.0, 6.75), (9.15, 6.75)], arrow=True); sh.line("SIG", [(10.0, 6.75), (10.0, 6.48), (7.2, 6.48), (7.2, 6.75), (6.95, 6.75)], arrow=True); sh.dot(10.0, 6.75, "SIG")''')
rep('("K-STO-HV-Gn opens on any SR-HV-Gn input or an SIS-01 trip; the stations on E-HVGn-05 stop through CTL-HV-Gn and SF-53.", s133)', '("K-STO-HV-Gn opens on any SR-HV-Gn input or an SIS-01 trip. K-STO2-HV-Gn cuts the three stations, hardwired, on the emergency stop (SF-49), an SIS-01 trip (SF-53) or a controller fault (SF-55); it stays shut when crew walk in, so the wash works by hand (Rev FT).", ["E-133", "E-482"])')
rep('"SF-49": ("torque off", "", "torque off", "torque off", "", "", "alarm", "hand mode")', '"SF-49": ("torque off", "", "torque off", "torque off", "power off", "power off", "alarm", "hand mode")')
rep('"SF-53": ("torque off", "", "torque off", "torque off", "stop", "stop", "alarm", "hand mode"), "SF-54": ("brakes hold", "", "brakes hold", "brakes hold", "stop", "", "", "hand mode")', '"SF-53": ("torque off", "", "torque off", "torque off", "power off", "power off", "alarm", "hand mode"), "SF-54": ("brakes hold", "", "brakes hold", "brakes hold", "stop", "stop", "", "hand mode")')
rep('"SF-55": ("safe stop", "", "safe stop", "safe stop", "", "", "alarm", "hand mode")', '"SF-55": ("safe stop", "", "safe stop", "safe stop", "power off", "power off", "alarm", "hand mode")')
rep('Torque off: K-STO-HV-Gn opens, spring brakes hold. Hand', 'Torque off: K-STO-HV-Gn opens, spring brakes hold. Power off: K-STO2-HV-Gn opens. Hand')
# ---- D-600: voting (F18), evidence labels (F10), stale notes (F24)
rep('("SF-02", "CO2 high for crew", "AT-Gn-111",', '("SF-02", "CO2 high for crew", "AT-Gn-111, -153, -154 (2 of 3)",'); rep('("SF-18", "Low O2 in a module", "AT-Gn-108",', '("SF-18", "Low O2 in a module", "AT-Gn-108, -143, -144 (2 of 3)",')
rep('("SF-46", "O2 low for crew", "AT-Gn-108, AT-SP-101, AT-C1-427",', '("SF-46", "O2 low for crew", "AT-Gn-108 set, SP-101, C1-427",')
rep('_CALC = {"SF-01", "SF-02", "SF-03", "SF-45", "SF-46"}', '_CALC = {"SF-01", "SF-02", "SF-03", "SF-45", "SF-46", "SF-05", "SF-06", "SF-07", "SF-12", "SF-16", "SF-19", "SF-26", "SF-27", "SF-28", "SF-34"}')
rep('"Set points: D-612 (E-192); SF-36 to SF-41 detail on D-610 and D-620."', '"Set points: D-612 (E-192, E-483); AT-Gn-108 set = AT-Gn-108, -143, -144, 2 of 3; SF-36 to SF-41 detail on D-610 and D-620."'); rep('calculated = trip value derived on D-612 (E-192).', 'calculated = trip value derived on D-612 (E-192, E-483).')
rep('(FC, all flow through RAD-EM-01).', '(FC, all flow through HX-EM-01, D-330).')
rep('against 21.8 to 56.1 kW of remaining capacity (E-062)', 'against 22.4 to 60.2 kW of remaining capacity (D-320, E-195)')
rep('settings and the grounding scheme are held (E-057, D-600)', 'settings are on D-207 and wait for tests in cabin air (E-057)')
rep('well below the crew limit in both cases; the design set point is held.', 'well below the crew limit in both cases; the set point is 1,200 ppm (D-311).')
rep('fixed suppression in modules and spine is held (D-600)', 'fixed mist in modules and spine is on D-620')
# ---- D-620, D-340, D-700
rep('tag="F-ET-Gn", tag_pos=None, w=1.45, h=0.28, label="F-ET-Gn ethylene scrubber"', 'tag="F-TC-Gn", tag_pos=None, w=1.45, h=0.28, label="F-TC-Gn ethylene filter", ref=True'); rep('F-ET-Gn scrubs ethylene (AT-Gn-139)', 'F-TC-Gn (D-311) takes out ethylene (AT-Gn-139)')
rep('Gauges PI-OX-Gn and PI-ME-Gn are read at the monthly pressure-decay check (D-611).', 'Gauges PI-OX-Gn and PI-ME-Gn are read and logged once a sol (DR-150); the pressure-decay check is monthly (D-611).')
i = src.index("EGF['longest_conservative_min_of_shortest']"); j = src.index('min conservative (E-376)', i); src = src[:j] + 'min conservative (E-376), at most 24.0 with the crossovers moved (E-481)' + src[j + len('min conservative (E-376)'):]; n += 1
rep('("Second connector and crossovers (DR-15): about 6.4 t ESM (E-061).", ["E-061", "DR-15"])', '("Second connector and crossovers (DR-15): about 6.4 t ESM (E-061). Hatches and crossover places: D-404.", ["E-061", "DR-15", "E-481"])')
open("draw_ft.py", "w").write(src); print("replacements", n)
# ---- D-612: heater trip (F19) and the 14 set points (F10)
t = open("d612_section_fp.py").read()
def r2(a, b):
    global t
    assert t.count(a) == 1, a[:80]; t = t.replace(a, b)
r2('f"{_T[\'SF12_heater_on\']:.1f} degC: heater on (SF-12)", "18 degC crew; crops")', '"16.0 degC: heater on (SF-12)", "15 degC warm crops; crew 18: alarm")')
r2('_src = [_s2d] * 4 + [_s2] * 5 + [["E-073"]] * 3', '_src = [_s2d] * 4 + [_s2] * 4 + [["E-483", "E-192"]] + [["E-073"]] * 3')
r2('the SF-12 heater-on point and the TSH-Gn-134 setting are planning choices.", _s2)', 'the TSH-Gn-134 setting is a planning choice. SF-12 protects crops, so it comes on at 16.0 degC, one sensor error above the 15 degC warm crops need (Rev FT, was 15.0).", ["E-192", "E-483"])')
r2('save(sh, "D-612_', '''def _q(v): return "" if v is None else f"{v:g}"
_u6 = {"% of set flow": "% flow", "% of standby flow": "% flow", "% of normal fill": "% fill", "% of lower flammable limit": "% LFL", "% of low-speed flow": "% flow", "Pa below room": "Pa below"}
_r6 = [(r["id"], r["signal"], _u6.get(r["unit"], r["unit"]), _q(r["normal"]), _q(r["error"]), _q(r["alarm"]), _q(r["trip"]), "" if r["limit"] is None else f"{r['limit']:g}", r["basis"].replace(" (SRC-307)", "").replace(" (SRC-361)", "").replace(" (SRC-362)", "").replace(" (SRC-363)", ""), r["hold"]) for r in E483["rows"] if r["id"] != "SF-12"]
_y6 = sh.table(0.45, 4.98, ["Function", "Signal", "Unit", "Normal", "Error", "Alarm", "Trip", "Limit", "Why that limit", "Still from the maker"], _r6, [0.8, 3.55, 0.8, 0.55, 0.45, 0.5, 0.45, 0.45, 5.4, 1.95], src_rows=[["E-483"]] * len(_r6), size=6.0, rowh=0.152, title="Set points added in Rev FT (E-483, same rule as note 1)")
sh.hold(14.75, 5.1, "''' + A + '''", "OI-582"); sh.t(15.3, 5.1, "values from the maker", size=6, role="ref", va="center")
save(sh, "D-612_''')
open("d612_section_ft.py", "w").write(t)
