# E-562: what holds the pipes of a growth room
AI safety gate not yet passed; human review required (DR-25). Start with `E-562_what_holds_the_pipes_of_a_growth_room_report.md`.

- **Rules:** `prereg_E562.md`, `amendment_A1.md` to `A4.md`, `inputs_E562.json`, `inputs_A2.json`; hashes in `FROZEN_E562.txt`.
- **Placing:** `lines562.py` (every line with size, foam and ends), `firm562.py` (what may carry), `pre.py`, `cand562.py`, `more.py`, `filter.py`, `redo.py`, `fine.py`, `add.py` (all possible places), `pick562.py` (chooses), `loop.py` (chooses, judges, refuses, chooses again), `hooks562.py`, `extras562.py`. Up to chance: the last runs of the four rooms used the seeds 564, 568, 564 and 563.
- **Result:** `layout_G1.json` to `layout_G4.json`, `hooks_G*.json`, `extras_G*.json` (hoses and sleeves), in the room's own frame, in m. `walkthrough_src/holds.json` is the same for the 3D page.
- **Judging:** `judge562.py` (rules 2, 3, 7, 8), `hookjudge562.py`, `frame562.py` with `frame_E558.py` (rules 4 to 6), `endbeam562.py` (rule 10), `rest562.py` (rule 9), `plants562.py` (planted faults), `weigh562.py`, `mass_GT.py`. Results: `judge_E562.json`, `hj_E562.json`, `fr_G*.json`, `endbeam_E562.json`, `rest_E562.json`, `plants_E562.json`, `mass_E562.json`, `mass_GT.json`. `fr_first_H.json` is way H, where every hold grips.
- `walkthrough_checks/`: every check on the page of Rev GT. All read as they did for Rev GS.
- The programs hold the folder names of the machine they ran on.
