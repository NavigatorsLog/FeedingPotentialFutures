# E-569: growth rooms: what was missing, and how anyone gets under the floor
AI safety gate not yet passed; human review required (DR-25). Start with `E-569_growth_rooms_under_the_floor_report.md`.

- **Rules:** `prereg_E569.md`, `amendment_A1.md` to `amendment_A4.md`; input numbers with their sources in `inputs_E569.json`, `inputs_E569_A2.json`, `inputs_E569_A3.json`. Hashes in `FROZEN_E569.txt`, `FROZEN_E569_A1.txt`, `FROZEN_E569_A2.txt`.
- **The list:** `tags569.py` (every tag of a growth room, from the sheets), `classes569.py` (what each one is), `list569.py` and `list569b.py` (is it in the model), `list_before.json`, `list_after.json`, `list_planted.json`.
- **Sums:** `calc569.py` (heater without power, expansion tanks, water left; results in `results_calc_A2.json`, controls included), `cooler569.py` (does everything fit the cooler's case).
- **Places:** `find569.py` (free places), `route569.py` (finds pipe routes), `layout569.py` (puts everything down; writes `below.json`), `into_src.py` (into the walkthrough).
- **Judges:** `judge569.py` (`judge_last.json`: exact distance of every new part to everything else), `reach_low.py` (below the floor: `low_before_*`, `low_after_*`), `reach_up.py` (above it: `up.json`), `through_E569.py` (30 ways in the page, `through_r3.json`), `light569.py` (escape light, the lanes included), `signs569.py` with `signs_E569.py` (signs; the cover signs judged from the aisle, amendment 4).
- **Old tests again on the new model:** `r563_*.json`, `r564_*.json` (programs of E-568): 587 places, only the planted ones out of reach.
- **Weight:** `weight569.py`, `weight569.json`, `mass_HA.py`, `mass_HA.json`, line M-75 of `../mass_register/mass_register_v1_31.csv`.
- **Picture:** `E569_under_the_floor.png`, drawn by `pic569.py` from a view taken with `shot.py`.
- **Model and sheets:** `walkthrough_src/` (new: `below.js`, `below.json`; changed: `room.js`, `floor.js`, `app.js`, `services.json`, `lampspots.js`, `outside.js`, `build_base.py`), `drawing_system_RevHA/`, `walkthrough_checks/`.
- **Changed after the hash of amendment 2,** without touching a rule: `layout569.py` (switches, smoke head, kit and mist switches moved until they passed; at the end two thin lines led on into the shell), `judge569.py` (two pairs that touch on purpose, an import path), `reach_up.py` (a reading fault). Their last hashes are at the end of `FROZEN_E569.txt`.
- The programs hold the folder names of the machine they ran on.
