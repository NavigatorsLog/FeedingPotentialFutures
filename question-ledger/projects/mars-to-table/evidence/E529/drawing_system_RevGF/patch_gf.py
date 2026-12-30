"""Rev GE to Rev GF (E-529, E-531, E-532): what everything is made of (D-805, D-806), escape doors between the shell ribs, the tray cart on Mars."""
DAY = "2026-12-30"; n = 0; src = open("draw_ge.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, *e):
    s = open(old, encoding="utf-8").read()
    for a, b in e: s = edit(s, a, b)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GE"', 'REV = "GF"'); rep('s.checked = "E-527 AI checks;', 's.checked = "E-532 AI checks;')
i = src.index('("GE", "2026-12-30", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GF", "{DAY}", "Materials D-805, D-806 (E-529); escape doors between the shell ribs (E-531); tray cart on Mars (E-532)")' + src[j:]
rep('("D-804", "Handrails and grips")]', '("D-804", "Handrails and grips"), ("D-805", "Materials: pipes, ducts, wires and tanks"), ("D-806", "Materials: structure, cover, seals and crop hardware")]')
rep('exec(open("d804_section_ge.py").read())', 'exec(open("d804_section_ge.py").read())\nexec(open("d805_section_gf.py").read())')
rep('Thermal-mass water: polyethylene panels under floor, no silver (DR-154); blanket test (E-401)', 'Thermal-mass water: titanium panels under floor, no silver (DR-154, DR-216); blanket test (E-401)', 2)
a = '= (192, "OI-617")'; rep(a, a + "; NEWH[\"Materials not yet proven: titanium in plant food, robot cables, door seals, makers' parts (E-529)\"] = (193, \"OI-624\")")
_h0, _h1 = "Plant food pipes: tube material and joints, gutter clogging, low-gravity drain test (E-527)", "Plant food pipes: clamp joints, gutter clogging, low-gravity drain test (E-527)"; rep(_h0, _h1)
# escape doors (E-531)
rep('{"XO-01": 4.41, "XO-02": 5.63, "XO-03": 5.63}', '{"XO-01": 5.0, "XO-02": 6.0, "XO-03": 6.0}'); rep('sh.ax.plot([_mid + 5.25 * _PS, _mid + 6.01 * _PS]', 'sh.ax.plot([_mid + 5.62 * _PS, _mid + 6.38 * _PS]'); rep('sh.t(_mid + 5.63 * _PS, _ycx + _Rm * _PS + 0.02, "XO", size=6, ha="center", weight="bold", role="ref", src=["E-481"])', 'sh.t(_mid + 6.0 * _PS, _ycx + _Rm * _PS + 0.02, "XO", size=6, ha="center", weight="bold", role="ref", src=["E-481"])')
_e5 = '''_L531 = json.load(open("../E531/results_E531.json")); _B5 = _L531["best"]; _x5 = ["E-531"]
for _i in (-1, 1): _A.add_patch(Rectangle((_ox + _i * .50 * _q - .035 * _q, _oy + .02), .07 * _q, 1.78 * _q, fc="#d5d8dc", ec="#7f8c8d", lw=0.6, zorder=2))
_rr(_ox, _oy + .27 * _q, .90 * _q, 1.36 * _q, .32 * _q, fc="#f4f6f7", ec="k", lw=1.3, zorder=3); _rr(_ox, _oy + .34 * _q, .76 * _q, 1.22 * _q, .25 * _q, fc="white", ec="k", lw=1.1, zorder=4); sh.t(_ox + .56 * _q, _oy + 1.72 * _q, "shell rib", size=6, role="ref")'''
sec("d404_section_gc.py", "d404_section_gf.py", ('_A.add_patch(_Ci((_ox, _oy + .95 * _q), .80 * _q, fc="#f4f6f7", ec="k", lw=1.3, zorder=3)); _rr(_ox, _oy + .34 * _q, .76 * _q, 1.22 * _q, .12 * _q, fc="white", ec="k", lw=1.1, zorder=4)', _e5),
    ('"4.91 in C1; 4.41 in G2"', 'f"{_B5[\'XO-01\'][\'local\'][\'C1\']:.1f} in C1; {_B5[\'XO-01\'][\'local\'][\'G2\']:.1f} in G2"'), ('("XO-02", "HT-XO-02A, -02B", "G2 and G4", "5.63 in both")', '("XO-02", "HT-XO-02A, -02B", "G2 and G4", f"{_B5[\'XO-02\'][\'local\'][\'G2\']:.1f} in both")'), ('("XO-03", "HT-XO-03A, -03B", "G1 and G3", "5.63 in both")', '("XO-03", "HT-XO-03A, -03B", "G1 and G3", f"{_B5[\'XO-03\'][\'local\'][\'G1\']:.1f} in both")'),
    ('src_rows=[_x] * 3, size=6.2, rowh=0.17, title="Where the crossovers go (E-481)")', 'src_rows=[_x5] * 3, size=6.2, rowh=0.17, title="Where the crossovers go (E-481, moved in E-531)")'),
    ('("For escape only: normally shut,', '("Each sits midway between two shell ribs, 1.0 m apart, 20 mm clear of both. Tunnel 0.90 x 1.36 m outside, 3 mm skin, ribbed. The places used before put a rib through all six openings (E-531).", _x5), ("For escape only: normally shut,'), ('title="Crossover notes", w=4.3, size=6.2)', 'title="Crossover notes", w=4.3, size=6.0)'))
sec("d303_section_ge.py", "d303_section_gf.py", ('"../E527/pipes.json"', '"../E529/pipes.json"'), ('"../E527/results_E527.json"', '"../E529/results_pipes_E529.json"'), (_h0, _h1), ('"tube material, joints, clogging, drain test"', '"joints, clogging, drain test"'), ('src_rows=[_gd] * 12, size=6.2, rowh=0.165, title="1  The pipes")', 'src_rows=[["E-527", "E-529"]] * 12, size=6.2, rowh=0.165, title="1  The pipes: titanium grade 2 (D-805)")'),
    ('G2 and G3 keep a lower level so that this water has room (E-527) [CL].", _gd + ["D-300"])', 'G2 and G3 keep a lower level so that this water has room. Thinner walls hold more water, so mains and risers are a size smaller than in Rev GE, where G3 was 3 L over (E-529) [CL].", ["D-300", "E-527", "E-529"])'))
sec("d301_section_ge.py", "d301_section_gf.py", ('title="Line sizes (316L tube; orifices 3 mm bore)")', 'title="Line sizes (materials: D-805; orifices 3 mm bore)")'), ('("Coil and condensate wetted parts", "no copper or zinc (both harm roots)")', '("Coil and condensate wetted parts", "titanium; no copper, zinc or nickel (D-805)")'))
sec("d803_section_gd.py", "d803_section_gf.py", ('Ducts are aluminium, 0.64 mm (E-512) [CL].', 'Ducts are aluminium 5052-H32, 0.64 mm (E-512, D-805). In the commons, ribs and beams stand at 4.25, 5.0 and 6.0 past mid room, to clear escape door XO-01 (E-531) [CL].'))
rep('exec(open("d415_section_fw.py").read())', 'exec(open("d415_section_gf.py").read())')
open("draw_gf.py", "w", encoding="utf-8").write(src); print("edits", n)
