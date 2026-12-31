"""Rev GI to Rev GJ (E-537): the cellar under the commons, built from the start (Christopher, 2026-12-30): D-513, notes on D-620 and D-803, base mass on D-205."""
DAY = "2026-12-30"; n = 0; src = open("draw_gi.py", encoding="utf-8").read()
def edit(s, a, b, count=1):
    global n
    assert s.count(a) == count, (a[:140], s.count(a)); n += 1; return s.replace(a, b)
def rep(a, b, count=1):
    global src; src = edit(src, a, b, count)
def sec(old, new, *e):
    s = open(old, encoding="utf-8").read()
    for x, y in e: s = edit(s, x, y)
    open(new, "w", encoding="utf-8").write(s); rep(f'exec(open("{old}").read())', f'exec(open("{new}").read())')
rep('REV = "GI"', 'REV = "GJ"'); rep('s.checked = "E-536 AI checks;', 's.checked = "E-537 AI checks;')
i = src.index('("GI", "2026-12-30", "'); j = src.index('")', i) + 2; n += 1; src = src[:j] + f', ("GJ", "{DAY}", "The cellar under the commons, built from the start: D-513, D-620, D-803 (E-537)")' + src[j:]
rep('exec(open("d513_section_gi.py").read())', 'exec(open("d513_section_gj.py").read())')
rep('NEWH["Food that waits in the lander: warmth, a carrying box, and whether to build the cellar (E-536)"] = (197, "OI-631")', 'NEWH["Cellar: how long the fire mist must last, a fire test with packed food, and a safety review (E-537)"] = (197, "OI-631")')
rep('parallel branches) and the galley (WM-C1, D-500).', 'parallel branches), the galley (WM-C1, D-500), the commons (WM-C1-02) and its cellar (WM-C1-03, D-513; its own smoke detectors AT-C1-433 to 435 start SF-36 too, E-537 [CL]).')
sec("d803_section_gf.py", "d803_section_gj.py", ('to clear escape door XO-01 (E-531) [CL].", ["E-519", "D-311", "E-512"])', 'to clear escape door XO-01 (E-531) [CL]. Under the digester, at 0.5, 1.5 and 2.5, a post stands 2.58 left of the middle and the beams are 100 x 80 x 5 mm (E-537, D-513).", ["E-519", "D-311", "E-512", "E-537"])'))
sec("d205_section_gg.py", "d205_section_gj.py", ('(register v1.14)", "{:.0f} to {:.0f}".format(*json.load(open("../E533/register_total.json"))["moon_t"]))', '(register v1.15)", "{:.0f} to {:.0f}".format(*json.load(open("../E537/register_total.json"))["moon_t"]))'), ('(register v1.14)", "{:.0f} to {:.0f}".format(*json.load(open("../E533/register_total.json"))["mars_t"]))', '(register v1.15)", "{:.0f} to {:.0f}".format(*json.load(open("../E537/register_total.json"))["mars_t"]))'))
open("draw_gj.py", "w", encoding="utf-8").write(src); print(n, "edits")
