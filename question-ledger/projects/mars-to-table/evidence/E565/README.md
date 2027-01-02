# E-565: escape lamps
AI safety gate not yet passed; human review required (DR-25). Start with `E-565_escape_lamps_light_every_way_out_report.md`.

- **Rules:** `prereg_E565.md`, `amendment_A1.md` to `A8.md`, `inputs_E565.json`; hashes with times in `FROZEN_E565.txt`. Programs that an amendment changed are hashed again further down.
- **The page's own rays:** `light565b.py PAGE OUT.json SITE [POSES.json]`, run from the folder of E-547 (it reads `lampspots.py`, `ways.json`, `lamps.json` and `inputs_E547.json`). Results `page_*.json`: Mars and Moon, robot parked (`rest`), at the place with the least light (`least`, `pose_least.json`), at the worst place for one dead lamp (`dead`, `pose_dead.json`).
- **Second program:** `ray565.py` (Embree), `pose_light.py` (rooms with plants, lifts, robot), `fine.py` (robot every 10 cm), `judge565.py` with `judge_GW.json`. With `HELD=1` it uses the places held back: `judge_heldout_GW.json`. `judge_before_GV.json`: the old 93 lamps by the same rules. `now_final.txt`: 50 robot places and eight lifts.
- **Shapes:** `poses.npz`, `poses2.npz` (robot and lifts), `carried.npz` (plant in the robot's hooks), `crops_G1.npz` to `crops_G4.npz` (plants), written by `poses565.py`, `poses565_h.py`, `carry_dump.py`, `crops_dump.py`. The triangles of the rooms come from `dump_lines.py` of E-525.
- **Search:** `find4.py` with `find565_w.py`; `find_G1.json` to `find_G4.json` and their logs. `find_G1_with_one_less.log`: 40 tries with three added lamps in G1, all short.
- **The lamps:** `lampspots_final.js` (as in the page), `lamps_E565.json` (places in the base's frame, light by space; D-418 is drawn from it).
- **Do they fit, can one reach them:** `heads565.py`, `heads_GW.json`; `reach565.py`, `reach_E563_on_GW.json`, `judge_E563_on_GW.json`, `hold_E563_on_GW.json`.
- **Planted faults:** `lamps_planted.js`, `page_planted.json`, `ray_planted.json`.
- **Why the two programs differed:** `pairs3.py` lists lamp and point pairs; `inside.py` looks for points inside solid things.
- **Picture:** `E565_light_before_after.png`, drawn by `pic565.py`.
- **Earlier runs:** the three sets of places that were thrown away.
- **Model and sheets:** `walkthrough_src/` (only `lampspots.js` changed), `drawing_system_RevGW/`, `walkthrough_checks/`.
- The programs hold the folder names of the machine they ran on.
