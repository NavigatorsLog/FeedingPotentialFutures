"""Rev FH (E-394): Earth twin ac-to-dc conversion on D-202 (OI-527, DR-129): PCS-E-01 rectifier station to MDP-01; ATS-E-01 normal input from SWB-E-01;
standby ac panel PNL-E-SB feeding standby rectifier REC-E-SB (backup inputs of ESB-01 and ESB-02, in place of BKP-HAB) and standby chiller CH-E-01."""
src = open("draw_fg.py").read(); n = 0
def rep(a, b, count=1):
    global src, n
    assert src.count(a) == count, (a[:90], src.count(a)); src = src.replace(a, b); n += 1
rep('REV = "FG"', 'REV = "FH"')
rep('sh.line("E", [(2.0, 8.02), (2.0, 6.62)], "E-UTIL-01", label_pos=(2.06, 7.4), ha="left")', 'sh.line("E", [(2.0, 8.02), (2.0, 7.32)], "E-UTIL-01", label_pos=(2.06, 7.62), ha="left")')
rep('sh.line("E", [(5.0, 8.02), (5.0, 6.62)], "E-PV-01", label_pos=(5.06, 7.4), ha="left")', 'sh.line("E", [(5.0, 8.02), (5.0, 7.32)], "E-PV-01", label_pos=(5.06, 7.62), ha="left")')
old = src[src.index('sh.sym("box", 3.5, 6.2, tag="SWB-E-01"'):src.index('sh.sym("source", 8.2, 9.0, tag="GEN-E-01"')]
rep(old, '''sh.sym("box", 3.5, 6.9, tag="SWB-E-01", tag_pos=None, w=4.6, h=0.8, allow_text_over=True)
sh.t(1.35, 7.12, "SWB-E-01", size=7, weight="bold", role="tag", in_symbol=True); sh.t(1.35, 6.95, "service switchboard (ac): utility and solar in", size=6, role="ref", in_symbol=True)
sh.line("E", [(3.0, 6.5), (3.0, 6.07)], "E-SWB-01", label_pos=(3.08, 6.3), ha="left")
sh.sym("box", 3.0, 5.8, tag="PCS-E-01", tag_pos=None, w=2.7, h=0.52, allow_text_over=True)
sh.t(1.75, 5.9, "PCS-E-01", size=7, weight="bold", role="tag", in_symbol=True); sh.t(1.75, 5.72, "rectifiers, 4 x 100 kW to 160 V dc", size=6, role="ref", in_symbol=True)
sh.line("E", [(3.0, 5.54), (3.0, 5.12)], "E-PCSE-01", label_pos=(3.08, 5.32), ha="left")
sh.offsheet(3.3, 5.0, "D-200", "MDP-01", direction="right", text=None); sh.t(3.0, 4.8, "to MDP-01 main bus on D-200 (replaces PWR-HAB on Earth)", size=6, ha="center", va="top", role="ref")
sh.line("E", [(5.2, 6.5), (5.2, 5.12)], "E-SWB-03", label_pos=(5.28, 5.9), ha="left")
sh.offsheet(5.5, 5.0, "D-409", "CH-E", direction="right", text=None); sh.t(5.9, 4.8, "chillers (ac)", size=6, ha="center", va="top", role="ref")
sh.line("E", [(5.8, 7.05), (7.95, 7.05)], "E-SWB-02", label_pos=(6.2, 7.12), ha="left")
''')
old = src[src.index('sh.line("E", [(8.2, 6.65), (8.2, 5.3)], "E-ATS-01"'):src.index('resolved_hold(sh, "Earth standby generator rating, fuel and run time"')]
rep(old, '''sh.line("E", [(8.2, 6.65), (8.2, 6.36)], "E-ATS-01", label_pos=(8.28, 6.5), ha="left")
sh.sym("box", 8.5, 6.15, tag="PNL-E-SB", tag_pos=None, w=2.8, h=0.42, allow_text_over=True)
sh.t(7.2, 6.22, "PNL-E-SB", size=7, weight="bold", role="tag", in_symbol=True); sh.t(7.2, 6.05, "standby ac panel", size=6, role="ref", in_symbol=True)
sh.line("E", [(7.6, 5.94), (7.6, 5.71)], "E-PNLSB-01", label_pos=(7.68, 5.82), ha="left")
sh.sym("box", 7.6, 5.5, tag="REC-E-SB", tag_pos=None, w=1.5, h=0.42, allow_text_over=True)
sh.t(6.9, 5.57, "REC-E-SB", size=7, weight="bold", role="tag", in_symbol=True); sh.t(6.9, 5.41, "2 x 50 kW, 160 V dc", size=6, role="ref", in_symbol=True)
sh.line("E", [(7.6, 5.29), (7.6, 5.12)], "E-RECSB-01", label_pos=(8.0, 4.96), ha="left")
sh.offsheet(7.3, 5.0, "D-210", "ESB-01", direction="right", text=None); sh.t(7.6, 4.8, "to ESB-01 and ESB-02 on D-210 (backup inputs)", size=6, ha="center", va="top", role="ref")
sh.line("E", [(9.6, 5.94), (9.6, 5.12)], "E-PNLSB-02", label_pos=(9.68, 5.55), ha="left")
sh.offsheet(9.3, 5.0, "D-409", "CH-E-01", direction="right", text=None); sh.t(9.6, 4.8, "standby chiller", size=6, ha="center", va="top", role="ref"); sh.t(9.6, 4.68, "CH-E-01, soft start", size=6, ha="center", va="top", role="ref")
''')
rep('("FG", "2026-12-11", "Earth standby generator on D-202; HOLD 84 resolved (DR-128, E-393)")',
    '("FG", "2026-12-11", "Earth standby generator on D-202; HOLD 84 resolved (DR-128, E-393)"), ("FH", "2026-12-11", "Earth ac-to-dc conversion on D-202: PCS-E-01, PNL-E-SB, REC-E-SB (DR-129, E-394)")')
open("draw_fh.py", "w").write(src); print("replacements", n)
