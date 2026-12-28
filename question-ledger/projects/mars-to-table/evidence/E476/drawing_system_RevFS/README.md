# Drawing program, Rev FS

AI safety gate not yet passed; human review required (DR-25). Rebuilt 2026-12-28 (E-476).

To draw all 53 sheets again:
1. Make a build folder and place every input at the path the program asks for. input_map.json says where each one is: this repository, reconstructed_inputs/ here, or the private early archive (11 files; Christopher's Drive and D: backups, never published, DR-193).
2. Put these files in its E071 folder and run tools/harness.py on draw_fs.py with M2T_NUDGES=nudges_FR.json and M2T_PINS=pins_FL.json. It takes about a minute.
3. Check with tools/compare.py (records) and tools/pixdiff.py (pictures) before changing anything.
4. Make the next revision as a new patch file, as patch_fs.py does. Install it with tools/install_drawings.py from the repository root.

A missing input never stops the run. It shows up as a named gap, and the install step refuses a sheet that still has one.
