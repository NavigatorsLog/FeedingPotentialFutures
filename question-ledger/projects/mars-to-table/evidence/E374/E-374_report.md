# E-374: growth room air, humidity and fan coils on the bigger crop plan (HOLD 152 resolved, Rev EY)

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
- **The room air system handles the bigger plan with nothing failing.** I re-ran the three room-air checks unchanged with the bigger plan's heat, light, water, oxygen and room equipment:
  - the cooling coils work 2.5 to 7% harder (the largest, G4, goes from 95 to 102 kW);
  - the fans stay within each room's power allowance;
  - the design choice stays the same: LED cold plates take 30% of the light heat.
  - HOLD 152 is resolved, and D-311 is redrawn on the bigger plan.
- **One check is not judged, by design.** E-166's first check compares the crops' oxygen to the earlier plan's 14.76 kg a day. On the bigger plan it reads 15.56, so it no longer matches. It is a calibration check, judged on the earlier inputs only, where it still passes.
- **Only heater gas (HOLD 159) remains on the earlier plan.**

## What was frozen
- prereg_E374.md, frozen as 080b56cb before any run.
- The scripts are unchanged and their hashes match.
- **Controls:** all three result files were reproduced exactly.
- **Inputs:** from E-340 (heat, light, transpiration, crop O2, lit area, room volume) and E-344 (re-sized room equipment and fans). Each mapping was checked against the original numbers before the freeze.
- **Spine route model:** E-344's bigger-plan version [CL].

## Results
- **Must-keep rules:** none changed across 110 booleans. The recommended option is B both times.

| Room | Coil duty, earlier plan | Coil duty, bigger plan | Fan each, earlier | Fan each, bigger |
|---|---|---|---|---|
| G1 | 39.6 kW | 40.6 kW | 2.46 kW | 2.47 kW |
| G2 | 36.6 kW | 37.4 kW | 2.84 kW | 2.89 kW |
| G3 | 92.0 kW | 97.6 kW | 5.97 kW | 6.19 kW |
| G4 | 95.1 kW | 101.7 kW | 6.16 kW | 6.44 kW |

- **Heater switch-on step:** 9.3% to 9.9% of the power plant with one unit out (the rule's limit is unchanged).
- **Spine air exchange ducts (E-166):** at most 0.112 m across (was 0.109).
- **Rev EY against Rev EX, differing sheets:** D-001, D-005, D-006 and D-311, all inside the frozen list.
  - The control rebuild of Rev EX is identical.
  - The checker passes, after 527 values were registered from result files.
- **Predictions:** 4 of 4 held.

## Still on the earlier crop plan
Heater gas (HOLD 159): D-340.

## Answers corrected, and blind review
- **Q-0388** listed seven re-size holds as still open. Most had closed between E-366 and E-373, but the answer's own evidence never changed, so it was never flagged as stale. It now lists only heater gas (HOLD 159); the No stands.
- **Packet P288 was accepted:** both reviewers caught the planted item, and all six changed answers were reviewed.
- Both reviewers disagreed with two older answers, which join the reopen queue:
  - **Q-0056:** it cites a release date that is stale.
  - **Q-2786:** it says each catalog value names the experiment that made it; only about a quarter do.
