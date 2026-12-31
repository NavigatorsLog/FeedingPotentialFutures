# E-542 and E-543: food machines that stop safely, and smoke valves
AI safety gate not yet passed; human review required (DR-25). 2026-12-31. Methods written down and fixed before the first run; three amendments, dated.

## In short
- **The drum thresher has to go.** It strikes at 7 to 25 m/s, and a big handful of dry heads makes dust far above the limit right beside it. No set of switches fixes that. Two rubber belts that rub the grain out at under 1 m/s do the same job in the same box.
- **One motor drives the belts and the fan.** So the belts cannot run while the fan stands still. A foot pedal, a grille, a magnet and two contactors do the rest.
- **The dryer gets a heater that shuts itself down as it warms,** at about 90 degC. The heating rods I would have used are over 200 degC in normal work.
- **The root store gets a small cooler.** The one I had planned could chill sweet potatoes to harm in 1 to 2 hours if it stuck. Now it takes 4 to 8, and two thermometers call out first.
- **Smoke valves must shut within 4.5 seconds.** The 2 seconds on our sheet had no recorded reason. No valve we found in catalogues does it with nothing stored, so we drew one: a spring shuts it, a magnet holds it open, a small motor winds it up. By the sums it shuts in 0.3 seconds, 0.7 at its worst.
- **A false smoke alarm could have cost a whole room of crops.** If only a person at the hatch can open the ducts again, a room stays dark for up to 14 days in a solar storm stretch. Now it is done from the panel, in five steps, and nothing opens by itself.
- **Nothing is built or tested.**

## E-542: thresher, dryer, root store

Each machine was run in a small second-by-second model. One thing goes wrong, and one safeguard is already broken without anyone knowing. Then: is there dust that can burn beside something that can light it, can a hand get in, does it run in smoke, does it start by itself?

| Ways to thresh | Can nothing in it spark? | Bad cases, of all tried | Minutes a day |
|---|---|---|---|
| Drum as drawn until now | no | 17 | 8 to 16 |
| Drum with every safeguard | no | 2 | 8 to 16 |
| **Two rubber belts, one motor** | yes | 0 | 8 to 16 |
| Two rubber belts, hand crank | yes | 2 | 23 to 47 |
| Planted bad design (steel rollers, a lamp for a switch) | no | 20 | |

- **If a day's dust burnt in the box,** the pressure would reach 4.1 bar; with the box full of the worst mix, 8.5 bar. A thin box cannot hold that. The same sum gives 11.0 bar in ordinary air, where tests on grain, starch and wood dust gave 8.9 to 11.5.
- **Dryer:** heating rods fail even with a cut-out switch. Flat plates fail if the thermostat sticks while the cut-out is broken (128 degC). A self-limiting heater stays at 90 degC in every case. In the worst case the crop reaches 77 degC: spoiled, not on fire.
- **Off in smoke:** one contactor cuts all three machines (K-MC-C1). The dryer also has a second one that the smoke detector opens by itself.

## E-543: smoke valves

| Make | Shuts in | Shuts with nothing stored | Fit for |
|---|---|---|---|
| Catalogue spring motor | 15 s | yes | too slow |
| Fast motor with a stored charge | 2 s | no | the damper beside the valve |
| Spring flap held open by compressed air | under 3 s | no, needs air we do not have | |
| **Spring valve held open by a magnet** | 0.3 to 0.7 s | yes | the tight valve |

- **Why 4.5 seconds:** a slower valve lets a sound room lose more than 0.5 kPa through a 100 mm hole next door. For smoke 6 seconds would do.
- **Wiring:** the smoke detector's own contact cuts the magnet, so the valve shuts even if the safety box SIS-01 is dead. No single broken part leaves a duct open. The chance that nothing shuts is about 1 in 300 at worst; 1 in 100 is allowed.
- **One wrong signal could shut all four rooms.** The shared return duct had one smoke detector that did that. It gets a second one: one alone warns and shuts the way to the habitat, both shut the rooms.
- **After an alarm:** ducts shut and room off by itself. Then a person at the panel looks at four detectors, carbon monoxide and temperature; fans for ten minutes with the ducts shut; lights; ducts. New smoke at any step shuts everything again.

## Predictions
- E-542: P1, P3 and P4 right. P2 wrong at first, because the belts failed too (see below). P5 half right: 0.24 bar for the dust at the limit, but 8.5 bar for a full box, and I had said 5 to 8.
- E-543: Q1 wrong, the leak sets the time, not smoke. Q2 half right: the spring has to be 24 N m, not 9 to 16. Q3 right as asked, but asked wrongly (see below). Q4 right.

## What went wrong, and is kept
1. The first run of E-542 stopped on a slip in the burn sum. Nothing had been written.
2. **No thresher passed at first.** The belts failed because a feed chute left off after cleaning lets an arm in. The chute is now welded to the frame. The machine changed, not the rule (A2).
3. My rule for false alarms picked a logic that leaves lamps and fans on until a second detector answers. It saved a quarter of an hour of darkness and made a drawn safeguard weaker. I added a rule against that after seeing the result, and say so (A1).
4. **I described our own drawing wrongly.** I had written that every smoke order goes through SIS-01. Note 1 of sheet D-600 already asks for a path past it. I found that while drawing, and judged the design again (A3). What was missing was how that path is built; D-622 shows it now.

## What this does not show
- Nobody has tested how much wheat such belts leave in the ear. Belt threshers are sold for wheat and beans (SRC-472). A fair rule for the test, before it is run: at most 2% of the grain left after one pass and at most 2% cracked [CL].
- The 1 m/s limit was found in ordinary air. In richer air dust lights far more easily (SRC-469). That is why the belts have no metal that rubs on metal.
- Stop times, seal forces, failure chances and the rate of false alarms are my planning values. False alarms did happen on several station missions (SRC-481); I found no count.
- Two safeguards broken at once were not looked at.
- The root store has a warm box at 29 degC for new sweet potatoes (DR-210). I noticed too late that my model leaves it out. Its heater and its extra heat still have to be looked at (OI-615).
- A fire engineer still has to judge the pressure in a shut room (a rule of E-540 failed) and all of this.
- **The air ducts between the corridor and the rooms, with these valves, are not in the 3D model yet.** That is the next job (OI-635).
- The walkthrough now shows the belt thresher. The page checks passed: no broken door, no dead tap, no open pipe end, and the machines and racks of the commons and the cellar stand where the plan puts them. On a phone the Moon base seen from outside draws 599,662 triangles against my limit of 600,000, so the air ducts need room made for them first.
- 17 valves at 5 kg weigh 17 to 68 kg more than counted. That goes into the weight list with the next change; it is under 0.03% of the base.

**Open:** OI-615, HOLD 189 (grain left by the belts, dust test in our air, fire review); OI-634, HOLD 199 (build and time a valve, count false alarms, fire review); HOLD 72 (separate channels in SIS-01, for the orders that are not smoke).

Sources: SRC-402, SRC-454, SRC-455, SRC-469 to SRC-486 (where the inputs say SRC-484 for speeds, it stands for SRC-484 to SRC-486); E-084, E-475, E-522, E-523, E-536, E-538, E-540; D-310, D-501, D-513 to D-515, D-600, D-610, D-612, D-622, D-700 (Rev GN). Files: evidence/E542.
