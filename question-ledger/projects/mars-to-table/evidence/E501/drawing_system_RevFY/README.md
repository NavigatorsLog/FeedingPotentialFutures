# Drawing program, Rev FY

AI safety gate not yet passed; human review required (DR-25). 2026-12-29.

Rev FY is the Rev FX program (E490/drawing_system_RevFX, with its README) plus the files here. Put these beside it in the E071 folder. Put the folders E490, E500 and E501 (results) and E499 in the build folder. Run `patch_fy.py`: it reads draw_fx.py and writes draw_fy.py, d205_section_fy.py and d801_section_fy.py. Then build with nudges_FY.json. Install with `python3 tools/install_drawings.py BUILT_DIR FX FY 2026-12-29` from the repository root.

- New sheet D-802, soil cover, deck and beds. D-205, D-400, D-401 and D-801 carry new content.
- New HOLD 185 (OI-601). HOLD 178 stays open and now also stands on D-802.
- `check_drawings_E501.py` (one folder up) tests the finished sheets and must say ALL. E-490's own check now fails on two lines on purpose: it looks for the older freeze hours and the older Moon total.
- `overprint.py DIR` should list only D-611, a false alarm from a joined "fi".
