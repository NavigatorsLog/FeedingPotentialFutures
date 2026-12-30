# E-525: does every pipe end at something, and is every walkway clear?
Navigator's Log R&D, 2026-12-29. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Why.** Christopher walked through G1 on his phone and found three coloured pipes sticking up through the floor behind the fans, joined to nothing.

## In short
- **He was right, and it was wrong twice.** The pipes stopped 0.13 m short of the cooling unit, and they stood in the walkway. At their other end the cooling pipes fell between the two pumps.
- **The model showed one cooling loop. The drawing has two** (D-320), so that one failure leaves the other running. Both are now there, each with its own pump and plate exchanger.
- **The same check found more.** In each growth room 13 of 20 pipe ends were loose: the plant food lines stopped under the floor, and the water mist line stopped in the air. In the corridor, 5 service lines stopped short of the end walls. In the crew room two exhaust pipes ended in the air. Outside, 40 radiator legs did not reach the ground.
- **You could walk through the wash station.** The page allowed a path across the middle of each growth room that D-410 does not have. It is gone.
- Every pipe now ends at something, nothing stands in a walkway, and all 1,023 trays can still leave.

## Rules and results
| Rule | Version online until now (control) | New version |
|---|---|---|
| P1 every pipe ends at the thing it serves | fails: 13 loose ends in each growth room (15 in G1 with the decoy) | passes, all rooms |
| P1b every other thin rod ends at something | fails: 1 crew room, 10 corridor, 40 outside | passes |
| P2 nothing stands in a walkway, to 1.90 m | fails: 13 pieces in each growth room, 6 in the crew room, 3 in the corridor | passes |
| P3 cooling and condensate match D-320 and D-300 | fails: one loop, its ends between the pumps | passes |
| P4 the checks of E-524 still pass | | passes: 154 taps, nothing floats, 1,023 trays free, 160 sizes match, page load 498 drawing calls (limit: under 500) and 592,000 triangles on a phone (limit 600,000), robot round unchanged |
| Decoy: a loose pipe put in on purpose | caught | caught |

## Notes
- **My rule was too weak at first (amendment A1).** The control had to fail at all three pipes and failed at one, because one tip touched another pipe and stood near a rack leg. Each line may now end only at what the flow sheets say it serves. With that, all three are caught.
- P2 was frozen at 2.0 m. D-410 gives 1.90 m for crew, so 1.90 m is used. At 2.0 m the fan coils in the corridor and the galley hood would count: they hang 1.9 m and 1.97 m up. A person over 1.9 m would have to duck.
- Added after the freeze: does a pipe run through anything on its way? It found the new pipes crossing each other and a duct, and those were moved. None is left.
- The first new design trapped 8 trays in each room, because the feed branches touched them. The tray check caught it, and the branches now stop 20 mm short.
- A part card said that one nutrient pump works while the other waits. D-300 says both run side by side. Corrected.

## What this does not show
- **No sheet shows where any of these pipes run (OI-618).** D-300 and D-320 say what joins what, not where. The routes, the places of the plate exchangers and the wall crossings by the hatch are Claude's [CL].
- Not drawn: valves, filters, expansion tanks, drain tanks, the lines to the lamps' cold plates, the drip at each tray and the drain lines back to the tank.
- That a pipe joins two things does not show that it is large enough or can be reached for repair.

Evidence: `question-ledger/projects/mars-to-table/evidence/E525`.
