# E-566: the waste corner of the commons
AI safety gate not yet passed; human review required (DR-25). Start with `E-566_waste_corner_of_the_commons_report.md`.

- **Rules:** `prereg_E566.md`, `amendment_A1.md` to `A5.md`, `inputs_E566.json` (from `mk_inputs.py`); hashes with times in `FROZEN_E566.txt`.
- **The list:** `mk_classes.py` and `classes_E566.json` put each of the 178 tags in a class, `list566.py DUMP SERVICES.json OUT.json` looks for them in the model; `list_before.json`.
- **Floor places:** `pack566.py`, `pack_E566.json` (three layouts); `mk_layout.py`, `layout_E566.json`, `place566.py`, `place_E566.json` (the chosen one at 1 cm, today's, and the planted one).
- **Every place to the millimetre:** `mk_parts.py` writes `digester.json`, which the walkthrough draws.
- **Judges:** `fit566.py` with `touch_allowed_E566.json` and `fit_1.json`, `fit_3.json`, `fit_4.json`; `reach566.py` with `reach_1.json` to `reach_4.json`; `vents566.py` with `vents_e565w.json` (before) and `vents_e566w.json`; `check566.py`, `check_E566.json` (air, arrestor, food, weight); `floor566.py`, `floor_E566.json`; `judge566.py`, `judge_E566.json` (all rules and planted faults in one place).
- **Escape light:** `corner_light.py` (my sum for the corner), `lamps_E566.json`, `ways_E566.json`; the page's own test is `light565b.py` of E-565, results in `walkthrough_checks/`.
- **Weight:** `mass_GX.py`, `mass_GX.json`, line M-72 of `../mass_register/mass_register_v1_28.csv`.
- **Picture:** `E566_waste_corner_before_after.png`, drawn by `pic566.py` with `shot.py`.
- **Page tests:** `walkthrough_checks/`. Ends, verify, load, signs and light ran on the page as published; through, walk, tap, areas, rib, way and model on the page before the last way-out sign was hung. `signs566.py` is the sign test on two sets of ways.
- **Model and sheets:** `walkthrough_src/` (changed: `commons.js`, `lampspots.js`, `digester.js`, `digester.json`, `services.json`, `floor.js`, `room.js`, `safety.js`, `app.js`, `build_base.py`), `drawing_system_RevGX/`, `walkthrough_checks/`.
- The triangles of the rooms come from `dump_lines.py` of E-525. The programs hold the folder names of the machine they ran on.
