# E-563: how a person reaches the high things in a growth room
AI safety gate not yet passed; human review required (DR-25). Start with `E-563_reaching_high_things_in_a_growth_room_report.md`.

- **Rules:** `prereg_E563.md`, `amendment_A1.md` to `A10.md`, `inputs_E563.json` (first), `inputs_E563_A8.json` (finished model), `sources_E563.json`; hashes in `FROZEN_E563.txt` and `FROZEN_A1_E563.txt` to `FROZEN_A10_E563.txt`.
- **Search:** `clouds_A5.py` turns the 3D model into points; `reach563_A10.py` looks for a place to stand, `pole563_A8.py` for a pole, `run_E563_A8.py` runs all of it and the sums on steps, drivers and lamps, `again563_A10.py` the last single thing.
- **Second judge:** `judge563_A8.py`, exact distances to the triangles of the model. `hold563_A8.py` looks for something the jaws can grip, `jaws563.py` adds up their loads.
- **Results:** `results_E563_A10.json`, `judge_E563_A10.json`, `hold_E563_A10.json`, `jaws_E563_A4.json`, `mass_E563.json`, `mass_GU.json`. Earlier runs, with what was refused: `earlier_runs/`.
- **Dropped:** `cover563.py` and `earlier_runs/cover_G1_rejected.json`, steps locked to the floor.
- **Model and sheets:** `walkthrough_src/` (new: `reach.js`, `reach.json`), `mk_reach_json.py` (the jobs shown under "High places"), `tubes563.py` (new pieces against all others), `drawing_system_RevGU/`, `layout_GU.json`.
- `walkthrough_checks/`: every check on the page of Rev GU.
- The programs hold the folder names of the machine they ran on.
