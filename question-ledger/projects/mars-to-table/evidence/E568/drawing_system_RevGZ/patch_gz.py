"""Rev GY to Rev GZ (E-568): growth rooms: cables out of the way behind the end racks, clips and channels for every cable, heater gas detector with two heads (D-340, D-424, D-426); D-205 register v1.30. AI safety gate not yet passed; human review required (DR-25)."""
import json, re
DAY = "2027-01-02"; n = 0; src = open("draw_gy.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, edits):
    s = open(old, encoding="utf-8").read()
    for a, b in edits: s = edit(s, a, b)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GY"', 'REV = "GZ"'); rep('s.checked = "E-567 AI checks;', 's.checked = "E-568 AI checks;')
i = src.index('("GY", "2027-01-02", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GZ", "{DAY}", "Growth rooms: a way to every place where people stand, clips and channels for every cable, two heads for the heater gas detector on D-424, D-426, D-340; D-205 follows (E-568)")' + src[j:]
s5 = open("d205_section_gy.py", encoding="utf-8").read(); s5 = edit(s5, "register v1.29", "register v1.30", s5.count("register v1.29")); s5 = edit(s5, "../E567/register_total.json", "../E568/register_total.json", s5.count("../E567/register_total.json")); open("d205_section_gz.py", "w", encoding="utf-8").write(s5); rep('exec(open("d205_section_gy.py").read())', 'exec(open("d205_section_gz.py").read())')
# D-340: where the two detectors hang
rep('sh.t(8.5, 7.48, "CO, own battery", size=6, ha="center", va="top", role="ref")', 'sh.t(8.5, 7.48, "CO, own battery", size=6, ha="center", va="top", role="ref")')
rep('AT-Gn-148 is a CO alarm on its own battery.", ["E-077"]),', 'AT-Gn-148 is a CO alarm on its own battery. AT-Gn-352 has two heads: CO 1.50 m up at the right side of the cooler HX-Gn, methane at the ceiling, 4.56 m; AT-Gn-148 hangs at the left side of the cooler, 1.50 m up (E-568, D-426).", ["E-077", "E-568"]),')
# D-424
sec("d424_section_gu.py", "d424_section_gz.py", [
  ('_L61 = json.load(open("../E563/layout_GU.json"))', '_L61 = json.load(open("../E568/layout568_held.json")); _L61["boxes"] = [b for b in _L61["boxes"] if b.get("rooms", 1) & 1]; _L61["tubes"] = [t for t in _L61["tubes"] if t.get("only", 1) & 1]; _W68 = json.load(open("../E568/weight568.json"))'),
  ("sensor, valve and machine (E-561, E-563). Drawn for G1;", "sensor, valve and machine, and what holds it (E-561, E-563, E-568). Drawn for G1;"),
  ('("LO", "100", "middle lamps of its side, fan B, second air sensors", f"{100 * _T4[\'LO\']:.0f}")', '("LO", "100", "middle lamps of its side, fan B, second air sensors, methane", f"{100 * (_T4[\'LO\'] + .2 / 30):.0f}")'),
  ('("RW", "100", "wall lamps, harvest cell, third sensor of each vote", f"{100 * _T4[\'RW\']:.0f}")', '("RW", "100", "wall and end lamps, harvest cell, third sensors, CO", f"{100 * (_T4[\'RW\'] + .2 / 30):.0f}")'),
  ('("LW", "50", "wall lamps",', '("LW", "50", "wall and end lamps",'), ("{min(_J61[r]['nearest_mm'] for r in _C):.0f}", "{min(_J68[r]['nearest_mm'] for r in _C):.0f}"), ('_J61 = json.load(open("../E561/judge_E561.json"))', '_J61 = json.load(open("../E561/judge_E561.json")); _J68 = json.load(open("../E568/judge568.json"))'),
  ('("Light lost when one cable fails, at most",', '("Clips on short bars, and channels, each room", f"{_W68[\'G1\'][\'clips\']} or 69; 9; {_W68[\'G1\'][\'bars_and_channels_kg\'] + _W68[\'G1\'][\'clips_kg\'] + _W68[\'fan channels, every room, kg\']:.0f} kg"), ("Light lost when one cable fails, at most",'),
  ('src_rows=[_e61] * 7, size=5.9, rowh=.165, title="6  Worked out")', 'src_rows=[_e61] * 3 + [["E-568"]] + [_e61] * 4, size=5.9, rowh=.165, title="6  Worked out")'),
  ('Who reaches which plug: D-426.", ["E-563", "D-426"])]', 'Who reaches which plug: D-426.", ["E-563", "D-426"]), ("Every cable is held at least every 1.15: by its tray, or by a clip on a short bar to rack, wall, cabinet or floor beam. Where nothing stands near, it lies in a channel. Above the hatch three run in metal pipes, held every 2.5. The cables of the end lamps cross 2.19 up, so that a person can walk in to the valves behind the end racks.", ["E-568", "DR-247"])]')])
# D-426
sec("d426_section_gu.py", "d426_section_gz.py", [('_S63 = json.load(open("../E563/sheet_E563.json"))', '_S63 = json.load(open("../E568/sheet_E568.json"))'),
  ("and which things came down to hand height (E-563).", "and which things came down to hand height (E-563, E-568)."),
  ('notes(sh, 9.95, _y - .28, [', 'notes(sh, 9.95, _y - .28, [("A place to stand counts only if a person can walk to it on a way 0.40 wide. Behind the end racks and the cooler is a space that is closed on all sides: nothing in there may need a hand in daily work (E-568).", ["E-568", "DR-246"]), ')])
open("draw_gz.py", "w", encoding="utf-8").write(src); print(n, "edits")
