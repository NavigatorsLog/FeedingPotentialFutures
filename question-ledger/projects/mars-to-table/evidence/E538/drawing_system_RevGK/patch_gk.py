"""Rev GJ to Rev GK (E-538): new sheet D-514; D-513, D-620, D-205, D-807 follow."""
DAY = "2026-12-30"; n = 0; src = open("draw_gj.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, *e):
    s = open(old, encoding="utf-8").read()
    for x, y in e: s = edit(s, x, y, s.count(x) or 1)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GJ"', 'REV = "GK"'); rep('s.checked = "E-537 AI checks;', 's.checked = "E-538 AI checks;')
i = src.index('("GJ", "2026-12-30", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GK", "{DAY}", "New sheet D-514: smoke cover, power, dust, chips and fire water for the commons (E-538); D-205, D-513, D-620")' + src[j:]
rep('("D-513", "Commons floor plan and cellar")', '("D-513", "Commons floor plan and cellar"), ("D-514", "Commons services, smoke and fire water")')
rep('exec(open("d513_section_gj.py").read())', 'exec(open("d513_section_gk.py").read())\nexec(open("d514_section_gk.py").read())')
O189, N189 = "Drying cabinet, thresher and root store: places set; feeds, controls and grain dust open (E-523, E-536)", "Drying cabinet, thresher and root store: controls, a dust test and a fire review open (E-538)"
O195, N195 = "Repair room: place set (D-513); chips, nitrogen, noise and proof tests of made parts open (E-533, E-536)", "Repair room: chip fire test, noise and proof tests of made parts open (E-533, E-538)"
O197, N197 = "Cellar: how long the fire mist must last, a fire test with packed food, and a safety review (E-537)", "Cellar: a fire test with packed food, and a safety review (E-537, E-538)"
rep(O189, N189, src.count(O189)); rep(f'NEWH["{O195}"] = (195, "OI-627")', f'NEWH["{N195}"] = (195, "OI-627"); NEWH["Fire water: rate, time, place of the second set and a fire engineer\'s review (E-538)"] = (198, "OI-632")'); rep(O197, N197)
rep('"dryer, thresher, root store: places on D-513; feeds, controls, dust open"', '"dryer, thresher, root store: controls, dust test, fire review open"')
sec("d807_section_gi.py", "d807_section_gk.py", (O195, N195))
s = open("d513_section_gj.py", encoding="utf-8").read()
for a, b in ((O189, N189), (O195, N195), (O197, N197), ('"mist bottle"', '"mist bottles\\nTK-WM-1"'), ('[1.25, 1.75, -3.4, -2.2]', '[1.25, 1.75, -4.4, -1.6]'), ('("Mist water", f"{_k7[\'mist_water\']:.0f} L")', '("Mist water", "D-514")'),
  ('(f"The water lasts 5 minutes with two nozzles open. Nobody has set how long it must last (HOLD 197).", _e7)', '("Smoke also shuts both stair covers: A is held open by a magnet, B is always shut. Either lifts from below. The mist water is half of a shared supply for the whole base (D-514).", ["E-538"])'),
  ('f"The cellar adds about {_dry / 1000:.2f} t dry and {_k7[\'mist_water\'] / 1000:.2f} t of mist water, by guess. No gas line or gas bottle may go in it."', 'f"The cellar adds about {(_dry - 161.3 - 2 * (14 - 6.73)) / 1000:.2f} t without its fire water, by guess. No gas line or gas bottle may go in it."')): s = edit(s, a, b, s.count(a) or 1)
open("d513_section_gk.py", "w", encoding="utf-8").write(s)
s = open("d205_section_gj.py", encoding="utf-8").read(); s = edit(s, "register v1.15", "register v1.16", 2); s = edit(s, "../E537/register_total.json", "../E538/register_total.json", 2); a = "AL_KG = sum(float(r[-1]) for r in rows)"
s = edit(s, a, a + '\n_f8 = json.load(open("../E538/results_E538_A1.json"))["power"]["freezers"]; _c3 = [r for r in rows if r[0] == "E-C1-03"][0]; _ampS = _c3[7]; rows.append(("E-CI-01", "MDP-01", "CO2 freezers (Mars)", "1.8", f"{_f8[\'peak_A\']:.0f}", str(_f8["breaker_A"]), "1 x 4 AWG", _ampS, "29.5", f2(float(_c3[9]) * _f8["peak_A"] / float(_c3[4])), _c3[10]))   # E-538: Mars only, length by guess, not in the totals')
open("d205_section_gk.py", "w", encoding="utf-8").write(s); rep('exec(open("d205_section_gj.py").read())', 'exec(open("d205_section_gk.py").read())')
rep('sh.sym("tank", 1.2, 7.35, tag="TK-WM-Gn", tag_pos="below", w=0.36, h=0.6); sh.t(1.2, 7.72, "stored-pressure", size=6, ha="center", role="ref")', 'sh.sym("box", 1.15, 7.35, tag="FL-WM-Gn", tag_pos="below", w=0.46, h=0.3, label="limiter"); sh.t(0.75, 7.80, "from TK-WM-1 and TK-WM-2 (D-514), two check valves", size=6, ha="left", role="ref", src=["E-538"])')
rep('sh.sym("tank", 6.5, 8.6, tag="TK-WM-SP", tag_pos="below", w=0.36, h=0.6)', 'sh.sym("tank", 6.5, 8.6, tag="TK-WM-1", tag_pos="below", w=0.36, h=0.6); sh.t(6.28, 8.98, "and TK-WM-2, D-514", size=6, ha="left", va="bottom", role="ref", src=["E-538"])')
rep("WM-C1-03, D-513; its own smoke detectors AT-C1-433 to 435 start SF-36 too, E-537 [CL]). Stored-pressure wet pipe with heat-released nozzles:", "WM-C1-03, D-513; smoke detectors AT-C1-433 to 435, SF-36). Two shared sets of stored-pressure bottles feed them (D-514). Heat-released nozzles:")
open("draw_gk.py", "w", encoding="utf-8").write(src); print(n, "edits")
