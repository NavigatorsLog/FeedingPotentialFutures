# Drawing program, Rev GC

AI safety gate not yet passed; human review required (DR-25). 2026-12-29.

Rev GC is the Rev GB program (E512/drawing_system_RevGB, with its README) plus `patch_gc.py`. Put it in the E071 folder and results_A1_E518.json in a folder E518 beside it, then run `patch_gc.py`: it reads draw_gb.py, d205_section_gb.py, d803_section_gb.py, d203_403_section_fw.py and d404_section_ft.py and writes the same names ending in gc.

Build with the label shifts (nudges_FY.json) and the saved values for lost result files (E476/drawing_system_RevFS/pins_FL.json); its tools/harness.py takes them as M2T_NUDGES and M2T_PINS. Without the saved values 13 sheets show gaps that the real build does not have (E-517).

- Notes on D-200, D-203, D-205, D-210, D-600 and D-803, and the tables of D-201, D-202 and D-409, read the room tables in E485/tables. No room number is typed in.
- D-600: lights off alone leaves 20 to 61 kW, not 20 to 55.
- D-404: the air valve, view 4 and its table (E-518).
- Changed tables: redraw, install, then set `sheets_drawn_from` in tools/room_numbers.json (tools/check_room_numbers.py says when).
