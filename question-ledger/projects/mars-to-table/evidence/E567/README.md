# E-567: cables, lamps and sensors of the commons
AI safety gate not yet passed; human review required (DR-25). Start with `E-567_cables_lamps_and_sensors_of_the_commons_report.md`.

- **Rules:** `prereg_E567.md`, `amendment_A1.md` to `A6.md`, `inputs_E567.json` and `inputs_E567_A1.json` (from `mk_inputs.py`, `mk_A1.py`); hashes with times in `FROZEN_E567.txt`.
- **The list:** `list567.py`, `list_E567.json` (184 tags, 97 with power or a signal).
- **Places:** `mk_places.py`, `places_E567.json`; `mk_lamps.py`, `lamps_E567.json`; `move_parts.py` (two parts of E-566 moved).
- **Ways, trays, clips:** `route567.py`, `layout567.py`, `holds567.py`, `layout_E567.json`; `all.sh` runs them in order. `export567.py` writes `cables_c1.json`, which the walkthrough draws.
- **Copper, breakers, weight, heat:** `size567.py`, `size_E567.json` (four layouts, planted faults), `totals567.py`, `totals_E567.json`, `mass_GY.py`, `mass_GY.json`, line M-73 of `../mass_register/mass_register_v1_29.csv`.
- **Judges:** `judge567.py`, `judge_1.json`; `judge567_under.py`, `judge_under.json` (under the floor); `check567.py`, `check_E567.json`; `held567.py`, `held_E567.json`.
- **Light:** `light567.py`, `lamps_before.json`, `light_before.json` (the right "before"), `light_E567.json` (planned), `light_new.json` (on the finished model).
- **Escape light of the aisle before the breathing sets:** `aisle_light.py` (my sum), `dark.py`, `lamps_escape_E567.json`, `ways_E567.json`; the page's own test is `light565b.py` of E-565, results in `walkthrough_checks/`.
- **Reach:** `reach567.py`, `reach_E567.json` (130 places, and E-566's 48 again on the finished model), `reach_old566.json` (E-566's 48 places on its own model: two fail), `joined567.py`, `joined_all_E567.json` (growth rooms: 145 of 1,660 standing places closed off), `joined_E567.json` (the same with stored steps and the two cables taken out: 49 stay).
- **Picture:** `E567_cables_before_after.png`, drawn by `pic567.py` with `shot.py`.
- **Model and sheets:** `walkthrough_src/` (changed: `cables_c1.js`, `cables_c1.json`, `commons.js`, `digester.json`, `app.js`, `build_base.py`), `drawing_system_RevGY/`, `ways_E567.json`, `walkthrough_checks/`.
- The programs hold the folder names of the machine they ran on.
