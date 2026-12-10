# E-369 preregistration: harvest cells, trays and elevators re-sized on the bigger crop plan (HOLD 156)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any run. Claude's choices marked [CL].

Christopher's "Continue" (13:11) answered "start the harvest re-size next?"; it is read as that work direction only [CL]. DR-114 and DR-115 stay provisional. DR-116 governs the drawings.

## Plain-language summary
Each growth room's harvest work cell was sized on the earlier crop plan and the earlier room length: E-132 the cell, E-141 the tray elevators and block schedule, E-143 the hardware, E-134 the harvest power load. I re-run those scripts unchanged in a sandbox, with only the two earlier-plan files swapped for their bigger-plan versions. I check every rule. Then I redraw whatever changes (DR-116), and update the hand-built harvest model (E-133's harvest_model_v3) value by value where its sources change.

## Instrument (fixed now)
- **Scripts, unchanged (hashes checked):** E-132 (e132_run.py, then e132_a1.py), E-134 (e134_run.py), E-141 (e141_run.py) and E-143 (e143_run.py, then e143_variants.py).
- **Sandbox:** the same relative folder layout. Two files are swapped:
  - E049/E049_results.json becomes E-340's E049_results_P10.json, the bigger plan's modules (same structure, checked: 132 leaves, none missing).
  - E071/sizing_dr46.json becomes E071/sizing_dr88.json, the DR-88 room geometry (same structure plus one marker key; 12 values change by about 1%).

  E084's inputs and E128's run_D46 results (read by E-134) are not swapped. Whether they belong to the earlier geometry is reported.
- **Controls:** the same sandbox with the original files must reproduce each experiment's original results files exactly.

## Rules, classified before any bigger-plan run (from reading each script's rule code)
- **Calibration checks** reproduce a hard-coded earlier figure. They are judged on the control run only:
  - E-134 control_pass (5.084);
  - E-141 control_K1 (residence 738 and 488 s);
  - E-143 G1 control_pass (centreline 0.06 m);
  - plus E-139's and E-140's controls, out of scope here.
- **Must keep their earlier outcome on the bigger-plan run:**
  - E-132: R5, R6, R8, R9, the rule_pass table (R2 to R4 for every crop) and the decoy rules;
  - E-141: elevator duty per room and tier;
  - E-143: M0 (catalog-part check), the peak drive power rule, the stop and maintenance rule, and the G1 rail clearance (outer edge at least the clearance);
  - E-131's decoy control is out of scope.
- **HOLD 156 resolves** only if every must-keep rule keeps its outcome and every calibration check passes on its control run. Otherwise it stays open and the changes are reported.

## Drawings (DR-116)
- Every harvest sheet value that changes is redrawn: D-410 to D-415, D-200, and anything else that reads these results.
- harvest_model_v3 gets a v4 in which only values traced to changed E-132 or sizing outputs are updated, each with its source.
- Earlier-plan lines come off D-410 only when all its values are on the bigger plan.
- The water sheets wait for the combined run (DR-116).

## Predictions (frozen)
1. Robot and elevator utilisation rises a few percent with bigger crops; no rule changes outcome.
2. The upper-tier area grows about 1% with the longer rooms.
3. The harvest load on D-200 changes by under 0.5 kW.
4. The rail clearance is unchanged (the room width is unchanged).

## Out of scope, recorded
E-131, E-139 and E-140 (adoption and partner studies, D-800 and related) also read the earlier room geometry (sizing_dr46). They get an open item, not a re-run here.
