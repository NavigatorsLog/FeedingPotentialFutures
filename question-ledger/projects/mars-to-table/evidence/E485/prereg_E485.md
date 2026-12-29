# E-485 preregistration: room tables with the refitted crop plan (OI-583, HOLD 173)

AI safety gate not yet passed; human review required (DR-25). 2026-12-28, 23:30 Pacific. [CL] marks Claude's choices. Desk work, no hardware.

## Plain-language summary

E-482 moved some wheat and peanut between the four growth rooms so every crop has a shelf. The room tables for light, air, cooling, wiring, plant-food tanks and harvest still show the rooms as they were before. This run works them out again. Fifteen of the original scripts were lost when the workspace was reset. Their inputs and results survive for two crop plans. So I rebuild each lost calculation from one plan and its written method, freeze it, and only then test it on the other plan. A rebuilt calculation that misses is not used.

## What I am measuring with

| Step | Script | State |
|---|---|---|
| Room split | E-049's formulas, crops placed by E-482's place counts instead of the fill order | original code recovered |
| Peak light, load split | E-058 rule (E340/s2_peaks.py), E-062 (e062_calc.py) | original recovered |
| Light schedule | E-205 | **rebuilt** |
| Feeders and main board | E-150, E-342 retotal | **rebuilt** |
| Feeders as drawn | E-151 layout C | **rebuilt** |
| Room equipment, converters, heater feeders | E-178, E-179, E-180, DR-69 rows | **rebuilt** |
| Battery ride-through | E-161 | **rebuilt** |
| Oxygen and spine air | E-166 | **rebuilt** |
| Room air, cold plates, new fans | E-188 and its knock-on | **rebuilt** |
| Coolant loops, exchangers | E-195 | **rebuilt** |
| Upper tier blocks | E-141 (T2 to T5) | **rebuilt** |
| Water, plant-food stock, galley outlet, drain-down | E-185, E-186, E-187, E-196 | original, in E372 |

The room split takes each crop's planned total area and shares it by places: a room with 256 of 458 wheat places has 256/458 of the wheat area. Nothing else about a crop changes.

## Gate A: is a rebuilt script good enough to use?

- **A1, building leg:** it reproduces the stored results on the bigger plan (E-340, E-344, E-366, E-374), every number at its stored precision.
- **A2, held-out leg:** the same on the earlier plan. The files are E374/ctrl, E366/control, E151/asdrawn_C.json, E180/results_DR69.json and the tables in the E-150, E-161, E-178, E-179, E-180 and E-205 reports. They are opened by the test script only after the rebuilt scripts are hashed.
- **A3, decoy:** with one constant 5% wrong, the script must fail A1.
- A script that fails A2 is not used. Its tables stay under HOLD 173. It may be repaired once, in a written amendment that says what was wrong; then A2 is no longer blind for it and the report says so.
- **Seen before freezing:** the earlier-plan tables printed in the reports of E-150, E-178, E-180, E-195 and E-141 (I read them to learn the methods). Not seen: E374/ctrl, E366/control, asdrawn_C.json, results_DR69.json. For the seen tables A2 is a check, not a blind test.

## Gate B: may the new tables replace the old ones?

| Rule | Pass | Source |
|---|---|---|
| B1 nothing lost | total lit area, light, water, oxygen and load within 0.001% of the bigger plan | E-049 R2 |
| B2 nothing gets worse | every design rule that passed on the bigger plan still passes (DR-117); calibration checks tied to old totals are not judged (rule_for_combined_run.md) | DR-117 |
| B3 air over the plants | 0.20 to 0.70 m/s in every room. If heat alone gives less than 0.20 in a room, its fans run at the flow that gives 0.204 (E-482 A3), and the fan, running load and ducts use that flow | E-188, E-482 |
| B4 exchangers | each carries 1.2 times its half-loop peak | E-195 |
| B5 second look | each room's peak light, water, air flow, running load and half-loop duty within 3% of E-482 A2/A3's separate estimate | E-482 |
| B6 decoy | 30% more wheat in G4 breaks at least one of B2 to B4 | |

- **All of B1 to B6 pass:** the new tables go on the sheets as Rev FV, HOLD 173 is resolved and OI-583 closed.
- **Any size that changes** (breaker, wire, pipe, duct, tank, exchanger) is listed and drawn.
- **A rule fails:** the plan goes back to E-482's question, and the failing table stays held.

## One correction decided in advance [CL]

E-132 counted trays harvested per day from floor area divided by tray size. E-482 showed that floor area is the wrong column. D-410's "trays per day" will use the real trays on the racks, from E-482, divided by growing days. Both numbers go in the report. The robot's busy time scales with trays per day by crop where the stored results give the time per tray; if they don't, it stays as an upper bound and is marked.

## Predictions [CL]

1. The simple scripts (E-205, E-166, E-178, E-195, E-161) pass A2 at the first try. E-141 or E-179 is the likeliest to miss.
2. No breaker or wire size changes. G4's exchanger lands between 76 and 77 kW. No pipe size changes.
3. G1's air falls below 0.20 on heat alone, so B3's floor applies there and nowhere else.
4. No design rule gets worse.
5. G4 harvests about 7% more trays a day.

## Not covered

The ethylene filter by room (E-189), the size and air path of the coil beside the new bays (OI-584), and anything needing hardware.
