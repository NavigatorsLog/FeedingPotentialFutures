# ---------------- D-612 (E-192, DR-75): alarm and trip set points ----------------
R192 = json.load(open("../E192/results_E192.json")); _s2 = ["E-192"]; _s2d = ["E-192", "DR-75"]
_O = R192["O2"]["C"]; _C1 = R192["CO2_C1_set"]; _G = R192["CO2_growth_as_drawn"]; _T = R192["T"]
sh = S("D-612"); head(sh, "Alarm and trip set points for case A (56.5 kPa, 34% O2): each alarm sits above normal running by one sensor error, each trip below its limit by one sensor error (E-192, DR-75).")
_r = [("O2 high, growth room (AT-Gn-108, -143, -144; 2 of 3)", "paramagnetic, 0.1 point", f"up to {_O['normal_max']:.1f}%", f"{_O['alarm_high']:.1f}%", f"{_O['trip_high']:.1f}%: lights off (SF-01)", "36% (materials, DR-26)"),
      ("O2 low, growth room (AT-Gn-108 set; at alarm: EAN36 on, leave; DR-95)", "paramagnetic, 0.1 point", "down to 33.7% (night)", f"{_O['low_alarm']:.1f}%", f"{_O['low_trip_SF46']:.1f}%: CO2 supply shut (SF-46)", "escape floor 100 mmHg (26.5%, DR-93)"),
      ("O2 low, commons (AT-C1-427; at alarm: EAN36 on, leave; DR-95)", "paramagnetic, 0.1 point", "down to 33.7% (meals, 670 m3/h)", "33.6%", "33.1%: SF-46", "escape floor 100 mmHg (26.5%, DR-93)"),
      ("O2 low, spine (AT-SP-101; at alarm: EAN36 on, leave; DR-95)", "paramagnetic, 0.1 point", "down to 33.8%", f"{R192['O2_low_spine']['alarm_para']:.1f}%", "33.2%: SF-46", "escape floor 100 mmHg (26.5%, DR-93)"),
      ("CO2, growth room crew level (AT-Gn-111, -153, -154)", "infrared, 30 ppm + 3%", "up to 1,500 ppm", f"{_G['alarm_mmHg']:.2f} mmHg", f"{_G['trip_mmHg']:.2f} mmHg: supply shut (SF-02)", "3 mmHg 1 h (crew)"),
      ("CO2, commons (AT-C1-425)", "infrared, 30 ppm + 3%", "up to 3,883 ppm (meals, 670 m3/h)", f"{_C1['alarm_mmHg']:.2f} mmHg", f"{_C1['trip_mmHg']:.2f} mmHg: SF-45", "3 mmHg 1 h (crew)"),
      ("Room temperature high (TT-Gn-110)", "0.5 K", "up to 24 degC (day)", f"{_T['high_alarm']:.1f} degC", f"{_T['high_trip_SF03']:.1f} degC: lights off, shed (SF-03)", "27 degC (REQ-011)"),
      ("Room temperature high, diverse (TSH-Gn-134)", "own switch", "", "", f"{_T['TSH_diverse']:.1f} degC: normal feeder off (SF-29)", "above SF-03"),
      ("Room temperature low (TT-Gn-104)", "0.5 K", "down to 19 degC (night)", f"{_T['low_alarm_crew']:.1f} degC", f"{_T['SF12_heater_on']:.1f} degC: heater on (SF-12)", "18 degC crew; crops"),
      ("Room smoke (AT-Gn-361 to -363, AT-C1-415 to -417)", "maker", "", "any one", "two of three: SF-36", ""),
      ("Module or segment pressure fall (at alarm: EAN36 on, leave; DR-93)", "", "", "fall of 0.5 kPa", "1.0 kPa in a spine segment: SF-35", "D-611"),
      ("Vessel or segment pressure high", "", "", "", "70.0 kPa: SF-40; relief 73.0 kPa", "75.0 kPa design (D-611)")]
_src = [_s2d] * 4 + [_s2] * 5 + [["E-073"]] * 3
y = sh.table(0.45, 10.0, ["Signal", "Sensor and error", "Normal running", "Alarm", "Trip (function)", "Limit"], _r, [3.6, 1.7, 1.9, 1.05, 3.0, 2.0], src_rows=_src, size=6.2, rowh=0.175, title="Set points, case A")
sh.hold(0.45, y - 0.25, "Smoke detector sensitivity and case B set points (maker data, tests)", "OI-103"); sh.t(0.95, y - 0.25, "case B (66.2 kPa, 28.5% O2) and smoke sensitivity not yet derived", size=6, role="ref", va="center")
notes(sh, 0.45, y - 0.65, [
    ("Rules (E-192): an alarm sits beyond normal running by at least one sensor error, so it does not sound for nothing; a trip plus one sensor error stays within its limit, so it still protects; trip and alarm are at least one error apart. For low O2 the limit is the DR-93 escape floor (100 mmHg, 26.5%) and the alarm sits near the 127 mmHg act point (E-303). Growth-room O2 normally runs no higher than 35.0%.", _s2),
    ("As first drawn, room O2 could run 1 point above spine air (E-166 flows), up to 35.2% with the habitat band, past the 34.5% alarm and the 35.0% trip, so lights would switch off in normal running. DR-75: paramagnetic O2 analyzers (0.1 point) and room exchange air doubled to 29 to 52 m3/h, so rooms run at most 34.7%.", _s2d),
    ("Case A cabin PIO2 is 128 mmHg, 1 mmHg above the 127 mmHg mild-hypoxia floor in NASA-STD-3001; NASA finds no sign that chronic 127 mmHg harms health but requires a health monitoring plan. With 670 m3/h of habitat air during meals the commons stays at or above 127 mmHg (DR-94, E-301).", _s2),
    ("The commons CO2 trip was at the crew limit itself, which a sensor error could pass; it now trips at 2.85 mmHg, with the alarm at 2.35 mmHg above long-meal levels (E-191).", _s2),
    ("Low-O2 trips sit 0.5 point below the alarm; the SF-12 heater-on point and the TSH-Gn-134 setting are planning choices.", _s2),
    ("Night entry to a growth room (DR-138, E-406): every crew member carries a portable monitor that reads O2 partial pressure and is rated for 56.5 kPa, alarming at 142.8 mmHg (19.04 kPa) of room O2, which is 127 mmHg inspired; a percent display set at sea level would show about 19.0% in 34% air. Before entry the room analyzer must read at least 34.1% for up to 2 crew, or at least 33.9% with the night boost running for up to 4 (D-310).", ["E-405", "E-406"]),
    ("Heater gas banks (DR-148, DR-150, E-418): when a heater's changeover shows reserve in use, the empty bank is refilled within the same sol; every bank gauge is read and logged once a sol, and a bank below its refill mark is refilled that sol, so both banks are never empty together.", ["E-418"])], w=15.5, size=6.3)
save(sh, "D-612_Alarm_and_trip_set_points", keypos=(0.45, 1.15), keycols=3, keycolw=3.4)
