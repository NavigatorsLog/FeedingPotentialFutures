"""Rev GX to Rev GY (E-567): new sheet D-429 (cables, sensors, sockets and lamps of the commons and its cellar); D-510, D-512 (inverter beside PNL-C1), D-200, D-205 (heat of these cables, register v1.29), D-418 (way-out sign of the waste corner), D-428 (two parts moved, cables now on D-429). AI safety gate not yet passed; human review required (DR-25)."""
import json, re
DAY = "2027-01-02"; n = 0; src = open("draw_gx.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, edits):
    s = open(old, encoding="utf-8").read()
    for a, b in edits: s = edit(s, a, b)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GX"', 'REV = "GY"'); rep('TOTAL, REV, MH, date="2027-01-01")', 'TOTAL, REV, MH, date="2027-01-02")'); rep('s.checked = "E-566 AI checks;', 's.checked = "E-567 AI checks;')
i = src.index('("GX", "2027-01-01", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GY", "{DAY}", "Cables, sensors, sockets and lamps of the commons and its cellar, new sheet D-429; kitchen inverter beside PNL-C1; D-200, D-205, D-418, D-428, D-510, D-512 follow (E-567)")' + src[j:]
rep('("D-428", "Waste loop corner of the commons")', '("D-428", "Waste loop corner of the commons"), ("D-429", "Cables, sensors and lamps of the commons")')
k = 'NEWH["Waste loop corner: makers, hot fan and catalyst, trial of press and pumps (E-566)"] = (209, "OI-651");'; rep(k, k + ' NEWH["Commons: makers and trial of sensors, lamps and sockets; safety boards and signal cables between rooms (E-567)"] = (210, "OI-652");')
# heat of the new cables: busiest hour on D-200, largest cooking burst on D-205
k = 'E39 = json.load(open("../E561/power_E561.json")); E61 = E39;'; rep(k, k + ' _h67 = json.load(open("../E567/totals_E567.json"))["heat_kW"]; [E61["R3"][_b].update(worst_hour=E61["R3"][_b]["worst_hour"] + _h67["busiest_hour"]) for _b in ("moon", "mars")]; E61["R7"].update(main_kW=E61["R7"]["main_kW"] + _h67["cooking_burst"], main_A=(E61["R7"]["main_kW"] + _h67["cooking_burst"]) / .152);')
rep('src.append(["E-539", "E-557", "E-561"])', 'src.append(["E-539", "E-557", "E-561", "E-567"])')
s5 = open("d205_section_gx.py", encoding="utf-8").read(); s5 = edit(s5, "register v1.28", "register v1.29", s5.count("register v1.28")); s5 = edit(s5, "../E566/register_total.json", "../E567/register_total.json", s5.count("../E566/register_total.json")); s5 = edit(s5, "The same with every load of E-561 (kW / A)", "The same with every load of E-561 and E-567 (kW / A)"); open("d205_section_gy.py", "w", encoding="utf-8").write(s5); rep('exec(open("d205_section_gx.py").read())', 'exec(open("d205_section_gy.py").read())')
sec("d514_section_gx.py", "d514_section_gy.py", [("105 escape lamps 38 W;", "107 escape lamps 38 W;")])
sec("d418_section_gx.py", "d418_section_gy.py", [("../E566/lamps_E566.json", "../E567/lamps_escape_E567.json"), ('sh.t(_kx, _ky - .53,', 'sh.t(_kx, _ky - .95, "Since E-566 one more WAY OUT sign hangs\\nat the waste corner of C1. Since E-567 two\\nlamps light the aisle of its breathing sets,\\nwhich was black with the power off.", size=6, va="top", role="ref", src=["E-566", "E-567"]); sh.t(_kx, _ky - .53,')])
s = open("d428_section_gx.py", encoding="utf-8").read(); s = edit(s, '("Cables of these machines and what holds the pipes come next (OI-642).", _e66)', '("Cables of these machines: D-429. What holds the pipes comes next (OI-642).", _e66 + ["E-567"]), ("The explosion stop ESS-C1-01 stands 0.25 m nearer to the front and the refuge kit KIT-CO2-C1 under the breathing sets: a hand or a body could not get there before (E-567).", ["E-567"])'); s = edit(s, "evidence/E566/digester.json", "evidence/E567/digester.json"); open("d428_section_gy.py", "w", encoding="utf-8").write(s); rep('exec(open("d428_section_gx.py").read())', 'exec(open("d428_section_gy.py").read())\nexec(open("d429_section_gy.py").read())')
sec("d510_512_section_fw.py", "d510_512_section_gy.py", [('for tg, yy in (("INV-GAL-C1", 2.3), ("PNL-GAL-C1", 1.55)):', 'for tg, yy in (("PNL-GAL-C1", 1.55),):'), ('sh.t(P(ZW, 0)[0] + 0.05, P(ZW, 1.3)[1], "on wall", size=6, role="ref")', 'sh.t(P(ZW, 0)[0] + 0.05, P(ZW, 1.3)[1], "on wall", size=6, role="ref"); sh.t(P(ZW, 0)[0] + 0.05, P(ZW, 2.55)[1], "INV-GAL-C1:", size=6, role="ref", src=["E-567"]); sh.t(P(ZW, 0)[0] + 0.05, P(ZW, 2.55)[1] - .12, "beside PNL-C1", size=6, role="ref", src=["E-567"]); sh.t(P(ZW, 0)[0] + 0.05, P(ZW, 2.55)[1] - .24, "(D-429)", size=6, role="ref", src=["E-567"])'),
  ('obox(xA + 3.8, Y1, 1.6, 0.42, "INV-GAL-C1", "dc to 230/400 V ac", fc="#e8f8f5")', 'obox(xA + 3.8, Y1, 1.6, 0.42, "INV-GAL-C1", "dc to 230/400 V ac", fc="#e8f8f5"); sh.t(xA + 3.8, Y1 - 0.33, "beside PNL-C1 (D-429)", size=6, role="ref", src=["E-567"])')])
open("draw_gy.py", "w", encoding="utf-8").write(src); print(n, "edits")
