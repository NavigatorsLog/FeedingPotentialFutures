# E-564: cooling water for the lamps
AI safety gate not yet passed; human review required (DR-25). Start with `E-564_cooling_water_for_the_lamps_report.md`.

- **Rules:** `prereg_E564.md`, `amendment_A1.md` to `A6.md`, `inputs_E564_A4.json`, `sources_E564.json`; hashes in `FROZEN_E564.txt` and `FROZEN_A1_E564.txt` to `FROZEN_A4_E564.txt` (the last one holds A4, A5 and A6). `lay564.py` and `judge564_final.py` were changed after A4 as A6 says; what they are now is in `HASHES_final_E564.txt`.
- **Heat, jet, air:** `heat564_A4.py` gives `results_heat_A4.json`; `air.py` the air sums of D-311.
- **Where the pipes run:** `lay564.py` writes `lay_G1.json` to `lay_G4.json`. `net564.py` adds up flow, loss and water along them (`net_E564.json`), `frame564.py` stress, push and sag (`fr_G1.json` to `fr_G4.json`).
- **Judges:** `judge564.py` was used while fitting, against the model of Rev GU; `judge564_final.py` judges the pipes as drawn in the new model (`final_E564.json`). `reach564.py` (valves and joints, with kneeling), `under564.py` (under the floor), `bar564.py` (the clamp bar that moved).
- **E-563 again on the new model:** `reach_E563_on_GV.json`, `judge_E563_on_GV.json`, `hold_E563_on_GV.json`; first try in `earlier_runs/`, `again564.py` looked for the six places anew.
- **Escape light again:** `light564.py` with `light_E564.json`, and the same sums on the model of Rev GU, `light_GU.json`. The cellar (CEL) in both is not valid: its lamps were put at wrong coordinates. **The corridor (S1, S2, S3) in both is not valid either** (found by E-565): the height of its floor was added twice. Use `../E565/` for the light.
- **Planted faults:** `plant564.py`, `planted_E564.json`.
- **Weight:** `weigh564.py`, `mass_E564.json`, `mass_GV.json`.
- **Model and sheets:** `walkthrough_src/` (new: `lampwater.js`, `lampwater.json`), `mk_lamp_json.py`, `drawing_system_RevGV/`, `walkthrough_checks/`.
- **Earlier runs:** first program and A1 to A3, with their results.
- The programs hold the folder names of the machine they ran on.
