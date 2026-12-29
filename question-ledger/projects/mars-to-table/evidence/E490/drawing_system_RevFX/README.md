# Drawing program, Rev FX

AI safety gate not yet passed; human review required (DR-25). 2026-12-29.

Rev FX is the Rev FW program (E488/drawing_system_RevFW, with its README) plus the files here. Put these beside it in the E071 folder. Put the result files of E-489 and E-490 in the build folder as `E489/` and `E490/`. Run `patch_fx.py`: it reads draw_fw.py and writes draw_fx.py and four section files. Then build with nudges_FX.json. Install with `python3 tools/install_drawings.py BUILT_DIR FW FX 2026-12-29` from the repository root.

- Nine sheets carry new content: D-200, D-205, D-210, D-300, D-301, D-400, D-501, D-610 and D-801.
- HOLD 182, 183 and 184 are resolved. No new holds.
- `check_drawings_E490.py` (one folder up) tests the finished sheets and must say ALL. E-488's own check now fails on two lines on purpose: it looks for HOLD 183 and 184, which are resolved.
- `overprint.py DIR` should list only D-611, a false alarm from a joined "fi".
