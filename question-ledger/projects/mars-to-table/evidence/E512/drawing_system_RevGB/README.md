# Drawing program, Rev GB

AI safety gate not yet passed; human review required (DR-25). 2026-12-29.

Rev GB is the Rev GA program (E508/drawing_system_RevGA, with its README) plus `patch_gb.py`. Put it in the E071 folder, and results_E510.json, results_post_E510.json, results_E511.json, results_heater_E511.json, results_E512.json and results_post_E512.json in a folder E510 beside it. Run `patch_gb.py`: it reads draw_ga.py, d802_section_ga.py, d803_section_ga.py and d205_section_fz.py and writes the same names ending in gb. Then build with nudges_FY.json. Install with `python3 tools/install_drawings.py BUILT_DIR GA GB 2026-12-29`.

- D-802: 75 mm on the Mars growth rooms, new hold times, leak limit, start-up test, bags at their real size. D-803: panel depth, liner, ducts. D-340: Mars heater. D-400 and D-205: hold times and base totals. New HOLD 188 (OI-604).
- `check_drawings_E512.py` (one folder up) tests the finished sheets and must say ALL.
- The walkthrough's changed files are in ../walkthrough_src.
