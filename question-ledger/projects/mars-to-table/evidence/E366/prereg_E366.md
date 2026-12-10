# E-366 preregistration: module coolant loops re-sized on the bigger crop plan (HOLD 153, D-320, D-321)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before the re-run. Claude's choices marked [CL]. Christopher's "Continue" (10:21) is read as approval of the coolant-first option offered [CL].

## Plain-language summary
Each growth room's two cooling loops were sized by E-195 from that room's peak heat on the earlier crop plan. The bigger plan puts 3 to 7% more heat into each room. I re-run the same sizing script, unchanged, with only the heat swapped for E-340's bigger-plan figures. Then I check whether plain water still passes every rule, and redraw D-320 and D-321 from the result.

## Instrument (fixed now)
- **Script:** E195/e195_run.py, used unchanged; its hash must match FROZEN_HASHES_E195.txt.
- **Inputs:** E195/inputs_frozen.json with one change: heat_peak_kW per module = E-340's e062_out_P10.json partA.modules.Gn.peak_design, rounded to 0.1 kW as E-195 did. Every other input (temperatures, fluids, pipe sizes, margins, coefficients) is unchanged.
- **Control:** the unchanged script on the original inputs must reproduce E195/results_E195.json exactly, or the run is void.

## Decision rules
- **HOLD 153 is resolved** if, on the bigger plan, water still passes:
  - K48 (normal use);
  - K49 (pump at most 2% of duty and speed at most 1.5 m/s) in all four modules, G4 first;
  - K50 (coil gap and exchanger balance);
  - and each half loop's pipe bore is one of the listed sizes.

  If any of these fails, HOLD 153 stays open, the failure is reported, and the sheets are not redrawn as re-sized.
- K51 (cold soak) failed in E-195 for every liquid and is a separate matter (the drain-down design, D-321 Detail A). It is reported, not re-decided.
- **Predictions (frozen):**
  - every half-loop duty rises 2.6 to 6.4%;
  - pump power rises by roughly the cube of the flow change (about 8 to 20%);
  - no pipe bore changes size, because E-195 left at least 20% velocity margin;
  - water stays chosen.

  All four are scored, whichever way they land.

## Drawing revision Rev ET (only if HOLD 153 resolves)
- **D-321:** every value from the new results file. The note values (habitat loop total heat and flow, all-pump input, the PG35 pump share) are computed, not typed.
- **D-320:**
  - the module table moves to the bigger plan (E-340 partA and partB);
  - the note ranges (residual after shedding, half-loop duty, non-lighting heat) are computed;
  - the earlier-plan line under the heading is removed.
- **D-005:** HOLD 153 is shown resolved (E-366).
- **D-001 and D-006:** index and history.
- Only these sheets may change. The usual checks follow:
  - a Rev ES rebuild reproduces the published sheets;
  - D1 to D20;
  - changed answers re-recorded or re-answered, with blind review;
  - deep sheet check on D-320 and D-321 (runbook v4, method arm, two judges).

## Out of scope, recorded as found
D-330 (the emergency loop) sizes from the earlier-plan residual loads and has no earlier-plan mark. It gets an open item, not a fix here.
