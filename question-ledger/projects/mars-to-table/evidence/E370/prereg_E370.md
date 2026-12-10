# E-370 preregistration: harvest sheets redrawn on the bigger crop plan (Rev EV, DR-117), with E-143's two hard-coded earlier inputs corrected

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any run or build. Claude's choices marked [CL].

Christopher chose option 1 at 14:59 ("Continue with option 1"): accept E-369's harvest re-size, close HOLD 156 (DR-117), and redraw the harvest sheets (DR-116).

## Plain-language summary
- **What E-369 missed.** E-143, the harvest hardware experiment, has two earlier-plan numbers typed into its own inputs rather than read from the shared files. E-369 swapped only the shared files, so it did not catch them:
  - the four rooms' crop area, 320.4 m2 (334.8 m2 on the bigger plan, from E-369's E-132 run);
  - the gantry rail length, 3.11 m. That is the old 2.71 m work area plus 0.4 m overtravel. The work area is now 2.73 m, so the rail is 3.13 m.
- **What this experiment does.**
  - I correct those two numbers, re-run E-143 unchanged otherwise, and check its rules under the DR-117 template.
  - Then I build harvest model v4 and redraw the harvest sheets (Rev EV) from the bigger-plan results.
  - Finally, I check that only the sheets that should change do.

## Instrument (fixed now)
- **E-143 re-run.** In a sandbox (E-369's sb_P10 layout), two values change:
  - inputs_frozen.json: e132_L.crop_m2 = round(E-369 E-132 R8 crop_m2, 1) = 334.8; gantry_geometry.rail_len_m = round(sizing_dr88 tier.work_area_m, 2) + 0.4 = 3.13.
  - e143_variants.py: one literal, `crop = 320.4`, becomes `crop = 334.8`. This is a counted replacement, and both hashes are recorded.
  - Nothing else changes.
- **Control.** The same sandbox with both values at their earlier settings must reproduce E-369's sb_P10 E-143 files exactly.
- **harvest_model_v4.json.** Copied from v3. Only values traced to a changed output are updated, each with its source written into the device basis:
  - GHR-Gn travel_y_m: round(work area, 2);
  - GHR-Gn mass_kg: E-370 M1 low/high totals;
  - TEL-Gn mass_kg, if E-370 M2 changes.
  - A check lists every changed key, and the list must match these.
- **Rev EV build.** patch_ev.py makes counted exact replacements from Rev EU:
  - every read of E-132, E-132 A1 and E-141 results goes to E-369's sb_P10; E-143 variants go to E-370; harvest_model goes to v4;
  - D-410 loses its earlier-plan mark;
  - HOLD 156 is shown resolved (DR-117);
  - the D-005 package note and the revision entry are updated.

## Decision rules (DR-117 template, written before any data)
- **E-143.** No must-keep rule that passed on the earlier plan may fail: M0, P1 peak drive power, R1 stops and maintenance, G1 rail clearance, and M3 within_budget, moon_pays and mars_pays. Any failing rule that passes is reported. The control must reproduce exactly. If a passing rule fails, HOLD 156 reopens and the sheets keep their mark.
- **Drawings.**
  - The control rebuild of Rev EU must match the published Rev EU, title block ignored.
  - Rev EV sheets that differ from Rev EU must be a subset of D-003, D-004, D-005, D-200 and D-410 to D-415. Any other differing sheet is a failure, investigated and reported.
  - The checker (D1 to D20) must pass.

## Predictions
1. The E-143 rules all keep their outcome. kg per m2 falls about 4% (area +4.5%).
2. The gantry mass rises by under 1 kg. The rail is 2 cm longer on each of two rails.
3. The differing sheets are D-003, D-004 (revision), D-005, D-410, D-411 and D-414. D-200, D-412, D-413 and D-415 are unchanged.
4. D-410's workload, block and variant tables change. Its drum table does not.

## Out of scope
- The combined water and harvest run (HOLD 154) is the next experiment, under evidence/E367/rule_for_combined_run.md.
- OI-514 (E-131, E-139 and E-140) is unchanged.
