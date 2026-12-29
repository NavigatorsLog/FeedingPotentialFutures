# Drawing program, Rev FT

AI safety gate not yet passed; human review required (DR-25). 2026-12-28.

Rev FT is the Rev FS program (E476/drawing_system_RevFS, with its README, inputs, nudges and pins) plus the files here. Put these beside them in the E071 folder, add the results of E-480 to E-483 to the build folder, run `patch_ft.py` (it writes draw_ft.py and the four `_ft` sections), then run `tools/harness.py` on draw_ft.py. Install with `python3 tools/install_drawings.py BUILT_DIR FS FT 2026-12-28` from the repository root.

- D-404 is new, so the set has 54 sheets.
- patch_ft.py lists every change against Rev FS.
