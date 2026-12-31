# E-537: the cellar under the commons, designed to be built from the start
AI safety gate not yet passed; human review required (DR-25). 2026-12-30. Methods written down and fixed before each run; four amendments, each dated before its run.

**Decision by Christopher, 2026-12-30:** the cellar is in the plan from the start (DR-225).

## In short
- **All the food for a fifteen-person Mars stay now fits inside the base** (42.4 m3, reserve and packing counted): 15.6 m3 on racks upstairs, 22.3 m3 beside the cellar's aisle, 4.5 m3 in a back row that has room for 13.8. No trips to a lander.
- **A real fault turned up on the way, and it has nothing to do with the cellar.** The commons floor had never been checked for its own loads. Under the digester (about 2.3 t on each metre) it fails on the Earth twin and sags twice too far on Mars. Three stronger beams and three more posts, about 40 kg, repair it.
- **A second fault was my own.** The cellar as first drawn left only 0.34 m to get past the far stair, so a person at the far end would have been cut off from both ways out. The racks there now stop short: 0.67 m.
- **Nobody has said how long the fire mist must last,** in the cellar or anywhere else on this base. The bottle here holds 5 minutes for two nozzles, 323 L. That is a stand-in, not a safe answer. The written fire test TP-02 even asks that the water used stay within the drawn supply, and no supply was ever drawn. A fire engineer must set it.
- It adds about 0.61 t without the water (0.46 to 0.91), of which 0.04 t is the repair of the floor and 0.04 t the walls of the repair room, plus 0.32 t of mist water that can be made on site.

## What was asked, and what came out

| Question | Rule fixed before | Result |
|---|---|---|
| Does the food fit? | All of a Mars stay, boxes 0.5 m from a nozzle | Yes. The racks beside the aisle alone fall 17% short, so 4.6 m of the back row is used |
| Does the floor carry it? | Twice the load stays under yield; on Mars it sags no more than 6.7 mm | The cellar's food: yes. The digester upstairs: no (600 MPa against 241 on the Earth twin, 13 mm on Mars), with or without the cellar. Repaired |
| Can people leave in time? | Out before a 25 mm hole empties the room (13 min) | Yes: 1.0 to 2.0 min from the farthest rack. A 100 mm hole at its worst (0.8 min) is not cleared, as upstairs |
| Can they reach the stairs? (added, A3) | A way 0.66 m wide from every rack to both stairs | Not as first drawn (0.34 m). Yes with the shorter racks (0.67 m) |
| Is the air good? | Two people raise CO2 by 0.05 kPa at most | Yes: 0.049 kPa with a fan of 200 m3 an hour. Close to the limit |
| Does air get through in a leak? | Each vent at least 0.045 m2 | Yes: two vents of 0.0625 m2, shut by smoke |
| How much mist water? | None: nobody has set one | 323 L for two nozzles and 5 min; 129 L for 2 min; 645 L for 10 min, or for all four nozzles and 5 min |

**Controls.** The program gave E-503's own 233.8 MPa for a growth room. A floor with its posts taken away failed, as it must. A cellar with one stair was slower to leave (2.1 min). The first layout failed the new rule about getting past the stair.

**Predictions:** three right (the ring passes; the floor fails under the digester; the way out clears a 25 mm hole), one half right (the food fits, but not with the racks beside the aisle alone), one wrong (the mist water does not outweigh the rest).

## How it is built
- **Between the floor posts.** Aisle 1.00 m wide, 2.10 m to stand. Racks 0.54 m deep on both sides, 2.06 m high. A back row on the left behind the posts holds the reserve that is touched least; it is reached by emptying a rack in front of it.
- **Two steep stairs (70 degrees),** each between two floor beams, so no beam is cut. Stair A is by the corridor end and stays open. Stair B is 8 m away under a flush cover that lifts from below.
- **Fire:** four mist nozzles over the aisle, opened by heat, no power needed. At least 5 L on each m2 a minute, and shelves no deeper than half the space between nozzles, as the US Coast Guard asks for store rooms on ships (SRC-450). Three smoke detectors; two of three stop the fan and shut the vents. No gas line or gas bottle may go in it.
- **Under the digester:** a third post 2.58 m left of the middle and beams of 100 x 80 mm (5 mm flanges, 2 mm web) at 0.5, 1.5 and 2.5 m past the middle of the room. On the Earth twin the beam then reaches 240 of 241 MPa: it passes, with nothing to spare. There it also sags up to 14 mm, twice the 6.7 mm that the rule asks for only on Mars, where it sags 5.3 mm at most.

## What went wrong, and is kept
1. A1: the first run found the floor's fault; one post was added and the short rack at stair A removed. The cellar's figures did not depend on it.
2. A2: one post was not enough on the Earth twin. Three repairs were compared: two posts (still fails there), one post and stronger beams (39.7 kg, chosen), stronger beams alone (83.2 kg).
3. A3: the way past stair B, found while fitting the stairs in the 3D model.
4. A4: that test had a fault. Two of its standing spots lay inside a rack. Corrected and run again. The smallest cuts then came out at 0.50 and 0.45 m, but 0.645 m passes only within the tolerance of the 1 cm grid, so the larger cuts of A3 are used (0.50 and 0.65 m, 0.67 m wide) [CL]. They cost 0.22 m3 of rack.
5. The page showed no commons floor at all in its first build, and the fire pipe ran across the opening of stair B. Both were seen in the pictures and fixed before release.

## What this does not show
- One look, by calculation. No fire test with packed food, no engineer's review, no person has climbed these stairs in low gravity.
- The cellar's air holds about 30 kg of oxygen, enough to burn about 25 kg of food. The mist and the shut vents are there for that; whether they are enough is not shown.
- **A gap found while checking this report, not fixed yet:** smoke shuts the two vents, but stair A stands open, and that hole is about ten times as large as a vent (0.62 against 0.0625 m2). So shutting the vents does little to hold back smoke or starve a fire. Its cover needs a catch that lets go on smoke, so that it closes by itself and still lifts from below. This goes into the next revision of D-513.
- The new beams and posts were checked for use on Earth, Mars and the Moon, not for launch or arrival (OI-598).
- Weights are by guess (0.75 to 1.5 times). The digester's weight comes from its volume.
- **Open:** OI-631 (fire test with packed food and a safety review of the cellar), OI-632 (how much mist water, for how long, in every room), HOLD 197. TP-02 burns straw, wiring and battery cells; it needs a fire of packed food too.

Sources: SRC-450 (US Coast Guard, SOLAS-50, 2015, https://www.dco.uscg.mil/Portals/9/MSC/PRG/PRG.SOLAS-50.2015.06.30.MIST_Protected_Storage.pdf); E-475, E-503, E-533, E-536; D-513, D-620, D-803, D-205 (Rev GJ). Files: evidence/E537.
