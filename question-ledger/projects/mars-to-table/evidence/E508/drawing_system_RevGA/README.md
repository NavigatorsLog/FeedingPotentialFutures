# Drawing program, Rev GA

AI safety gate not yet passed; human review required (DR-25). 2026-12-29.

Rev GA is the Rev FZ program (E505/drawing_system_RevFZ, with its README) plus `patch_ga.py`. Put it in the E071 folder, and results_E507.json, results_post_E507.json and results_E508.json in a folder E507 beside it. Run `patch_ga.py`: it reads draw_fz.py, d802_section_fy.py and d803_section_fz.py and writes draw_ga.py, d802_section_ga.py and d803_section_ga.py. Then build with nudges_FY.json. Install with `python3 tools/install_drawings.py BUILT_DIR FZ GA 2026-12-29`.

- D-803: floor openings, skirts and finish. D-802: hold times. D-400: its note on hold times. New HOLD 187 (OI-603).
- `check_drawings_E508.py` (one folder up) tests the finished sheets and must say ALL.
- The walkthrough's changed files are in ../walkthrough_src; the rest is in E504/walkthrough_src. E-508 runs beside its own copies of model_E507.py and post_E507.py; set M2T_EVIDENCE to the evidence folder.
