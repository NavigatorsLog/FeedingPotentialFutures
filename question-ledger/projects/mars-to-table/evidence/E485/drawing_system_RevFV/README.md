# Drawing program, Rev FV

AI safety gate not yet passed; human review required (DR-25). 2026-12-28.

Rev FV is the Rev FU program (E484/drawing_system_RevFU, with its README) plus the files here. Put these beside them in the E071 folder, put `E485/tables` in the build folder as `E485/tables`, run `patch_fv.py` (it writes draw_fv.py and five section files), then build with nudges_FV.json. Install with `python3 tools/install_drawings.py BUILT_DIR FU FV 2026-12-28` from the repository root.

- Every per-room table reads from E485/tables. 15 sheets carry new numbers: D-100, D-200, D-205, D-206, D-300, D-301, D-302, D-310, D-311, D-320, D-321, D-330, D-410, D-500, D-600.
- HOLD 173 is resolved; HOLD 180 is new.
- `overprint.py DIR` finds text printed over text. It should list only D-611, a false alarm from a joined "fi".
- D-612 reads some values from positions, because E-192's result file was lost. Don't move its tables.
