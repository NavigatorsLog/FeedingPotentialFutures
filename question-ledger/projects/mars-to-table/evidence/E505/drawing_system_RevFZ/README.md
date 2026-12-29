# Drawing program, Rev FZ

AI safety gate not yet passed; human review required (DR-25). 2026-12-29.

Rev FZ is the Rev FY program (E501/drawing_system_RevFY, with its README) plus the files here. Put these beside it in the E071 folder, and the folders E503 and E505 (results) in the build folder. Run `patch_fz.py`: it reads draw_fy.py and d205_section_fy.py and writes draw_fz.py and d205_section_fz.py. Then build with nudges_FY.json. Install with `python3 tools/install_drawings.py BUILT_DIR FY FZ 2026-12-29` from the repository root.

- New sheet D-803, floor structure and air ducts. D-205 and D-400 carry new content.
- New HOLD 186 (OI-598).
- `check_drawings_E505.py` (one folder up) tests the finished sheets and must say ALL. E-501's own check now fails on one line on purpose: it looks for yesterday's totals.
- `overprint.py DIR` should list only D-611, a false alarm from a joined "fi".
