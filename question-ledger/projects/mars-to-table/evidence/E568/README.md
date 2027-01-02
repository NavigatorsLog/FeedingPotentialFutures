# E-568: growth rooms: a way to every place where people stand
AI safety gate not yet passed; human review required (DR-25). Start with `E-568_growth_rooms_a_way_to_every_place_report.md`.

- **Rules:** `prereg_E568.md`, `amendment_A1.md` to `amendment_A6.md`, `inputs_E568_A2.json`, `inputs_E568.json` (the list of E-563 with the moved heads); hashes in `FROZEN_E568.txt`.
- **Reach:** `joinrule.py` (the new rule), `run563j.py` and `reach564j.py` (the programs of E-563 and E-564 with it), `run_all.sh`, `run_new.sh`, `fails.py`. Results: `r563_*` and `r564_*` with the tags `old` (control, without the rule), `rule` (with it, model of Rev GY), `planted` (cabinet), `new` (with it, Rev GZ). `again568.py`, `results_E568_again.json`, `judge563_E568.json` (second judge, 610 places and bodies), `hold563_E568.json` (what the steps grip).
- **Free floor:** `map568.py` prints the far end of a room.
- **Cables:** `mk_layout568.py` (what moved), `holds568.py` (clips, bars, channels), `merge568.py` (one list for four rooms; writes the walkthrough's `cables.json`), `layout568_held.json`, `layout_before.json`.
- **Judges:** `held568.py` (`held_before.json`, `held_after.json`: measured on the finished model), `judge568.py` (`judge_before.json`, `judge568.json`, `judge568_planted.json`), `planted568.py` (`planted_valve.json`, `held_planted.json`).
- **Weight:** `weight568.json`, `mass_GZ.py`, `mass_GZ.json`, line M-74 of `../mass_register/mass_register_v1_30.csv`.
- **Picture:** `E568_way_to_the_valves_before_after.png`, drawn by `pic568.py` with `shot.py`.
- **Model and sheets:** `walkthrough_src/` (changed: `cables.json`, `reach.js`, `reach.json`, `build_base.py`), `drawing_system_RevGZ/`, `walkthrough_checks/`.
- The programs hold the folder names of the machine they ran on.
- **Names:** until just before the release two cable names were swapped in the layout files (the cable of plant food pump A carried the name of the gas detector's cable). The names are right now; no shape changed.
