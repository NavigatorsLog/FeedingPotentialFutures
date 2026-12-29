# Drawing program, Rev FW

AI safety gate not yet passed; human review required (DR-25). 2026-12-29.

Rev FW is the Rev FV program (E485/drawing_system_RevFV, with its README) plus the files here. Put these beside them in the E071 folder, put the result files of E-486, E-487 and E-488 in the build folder as `E486/`, `E487/` and `E488/`, run `patch_fw.py` (it writes draw_fw.py and ten section files), then build with nudges_FW.json. Install with `python3 tools/install_drawings.py BUILT_DIR FV FW 2026-12-29` from the repository root.

- 33 sheets carry new content. New numbers come from the three result files, not from typing, except a few labels.
- HOLD 120 is resolved; HOLD 181 to 184 are new.
- `check_drawings_E487.py` and `check_drawings_E488.py` (one folder up, and in E487) test the finished sheets. Both must say ALL.
- `overprint.py DIR` should list only D-611, a false alarm from a joined "fi".
- D-612 reads some values from positions, because E-192's result file was lost. Don't move its tables.
