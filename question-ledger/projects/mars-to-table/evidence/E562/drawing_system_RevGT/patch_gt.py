"""Rev GS to Rev GT (E-562): new sheet D-425 (what holds the pipes of a growth room); D-803 (beams under the rounded ends), D-205 (register v1.25) changed. AI safety gate not yet passed; human review required (DR-25)."""
import json, re
DAY = "2027-01-01"; n = 0; src = open("draw_gs.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
rep('REV = "GS"', 'REV = "GT"'); rep('s.checked = "E-561 AI checks;', 's.checked = "E-562 AI checks;')
i = src.index('("GS", "2027-01-01", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GT", "{DAY}", "What holds the pipes, gutters and hoses of a growth room, new sheet D-425; beams under the rounded ends of a room on D-803 (E-562)")' + src[j:]
rep('("D-424", "Cables and trays of a growth room")', '("D-424", "Cables and trays of a growth room"), ("D-425", "What holds the pipes of a growth room")')
k = 'NEWH["Growth rooms: a way to reach lamps, trays and sensors 2.2 to 4.6 m above the floor (E-561)"] = (204, "OI-643");'; rep(k, k + ' NEWH["Growth rooms: makers and tests of clamps, sleeves and hoses; shaking in flight; rods of the air ducts (E-562)"] = (205, "OI-644");')
rep('exec(open("d424_section_gs.py").read())', 'exec(open("d424_section_gs.py").read())\nexec(open("d425_section_gt.py").read())')
s = open("d803_section_gj.py", encoding="utf-8").read()
s = edit(s, "for _x in (-3.30, -1.105, 1.105, 3.30): _A.plot(", """_E62 = json.load(open("../E562/endbeam_E562.json")); _hw = {r["beam"]: r["half_width_m"] for r in _E62["rows"]}   # E-562: two beams under the floor of the rounded end
for (_bn, _hh), _z in zip(sorted(_hw.items()), (7.5, 8.4)):
    _A.add_patch(Rectangle((_U(-_hh), _W(_z) - 0.025 * _P), 2 * _hh * _P, 0.05 * _P, fc=_BM, ec="none", zorder=5)); [_A.add_patch(Rectangle((_U(_s * 1.075) - 0.05, _W(_z) - 0.05), 0.10, 0.10, fc="white", ec=_BM, lw=1.2, zorder=6)) for _s in (-1, 1)]
sh.t(_U(_hf) + 0.22, _W(7.95), "0.9", size=6, src=["E-562"], role="label", va="center"); _A.annotate("", xy=(_U(_hf) + 0.16, _W(8.4)), xytext=(_U(_hf) + 0.16, _W(7.5)), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=8)
for _x in (-3.30, -1.105, 1.105, 3.30): _A.plot(""")
s = edit(s, "# ---- detail C: the beam", """sh.t(_px, 4.06, "In each rounded end the same beam stands twice, 1.0 and 1.9 past the last frame, on two posts each.", size=6, ha="center", src=["E-562"], role="note")
sh.t(_px, 3.92, f"At twice the load it reaches {max(r['MPa_at_twice_the_load'] for r in _E62['rows'] if r['posts']):.0f} of 241 MPa (E-562).", size=6, ha="center", src=["E-562"], role="note")
# ---- detail C: the beam""")
open("d803_section_gt.py", "w", encoding="utf-8").write(s); rep('exec(open("d803_section_gj.py").read())', 'exec(open("d803_section_gt.py").read())')
s5 = open("d205_section_gs.py", encoding="utf-8").read(); s5 = edit(s5, "register v1.24", "register v1.25", s5.count("register v1.24")); s5 = edit(s5, "../E561/register_total.json", "../E562/register_total.json", s5.count("../E561/register_total.json")); open("d205_section_gt.py", "w", encoding="utf-8").write(s5); rep('exec(open("d205_section_gs.py").read())', 'exec(open("d205_section_gt.py").read())')
open("draw_gt.py", "w", encoding="utf-8").write(src); print(n, "edits")
