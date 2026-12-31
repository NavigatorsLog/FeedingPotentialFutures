# E-546: Christopher's seven points about the outside view and the potato drum

*AI safety gate not yet passed; human review required (DR-25). Choices by Claude are marked [CL].*

## Where it comes from
Christopher, 2026-12-31 06:24, with ten phone pictures: the insulation hides what is under the rooms when the view is cut open; the connector to the habitat floats; soil still blocks the exit hatch when it is cut away; potatoes stay hanging in the drum when it stops; it is not shown how they get from the tray into the drum; there are gaps between the soil bags; and the packed soil under the rooms looks cast in a mould.

## What was known before this was written
The new model was already drawn and looked at, so the seven checks on the model (part 2) are a finished-work check, not a prediction. For the bed (part 1) I had made hand sums only: with 35 degrees of friction a slope of 1 in 1.5 has a margin of about 1.05, and a slope of 1 in 1.8 about 1.26; two rows of bags looked good for sliding at about 1.6. The program had not been run.

## Part 1. Can the bed stand as drawn?
**Question.** The bed carries a room over 6.0 m of width and is 1.44 m high at that edge (E-499). Loose soil does not stand up straight. Which kerb and which slope hold it?

**Ruler, fixed now.** `run_E546.py`: trial wedges behind the kerb (every plane from the foot of the kerb, 0.1 degree apart), with the soil's real surface, the room's load spread evenly over the 6 m it lies on, no friction on the back of the kerb and no cohesion. The largest push counts. Sliding: weight on the plane times friction, over the push; on the ground and between the rows. Overturning: about the outer foot, the soil's push at a third of the height, the room's share at half. Friction cloth on cloth 0.54, cloth on soil the smaller of 0.54 and 0.75 tan(friction angle). The strength of gravity drops out: every load is a weight.

**Ways compared.** A: two rows, slope 1 in 1.5 (as first drawn). B: two rows filled to the brim, slope 1 in 1.8. C: three rows, slope 1 in 20.
**Stages.** 1: bed packed, no room. 2: a furnished room, 20 t, lies on it and nothing stands on the kerb yet. 3: wall of eight rows up and the half metre of soil on top.

**Pass**, with soil at 35 degrees and nothing for cohesion, for both worlds (kerb 3.93 or 4.075 m from the middle):
1. the room lies on at least 6.0 m (5.99 rounds to it);
2. slope: tan(35) / slope at least 1.25;
3. sliding at least 1.5 at every stage, on the ground and between rows;
4. overturning at least 2.0 at every stage.

**Choice.** The way with the fewest rows that passes. If none passes, the kerb is made two bags thick at its foot and tried again as an amendment.

**Controls.** Level fill and a smooth wall must give the textbook push, (1 - sin)/(1 + sin), within 1%; a sloping fill with no load must give Rankine's sloping value within 3% or be on the safe side. **Decoys that must fail:** Mars drift soil at 18 degrees; a kerb of one row (must miss point 1).
**Reported whatever comes:** how much cohesion a soil of 27 and 30 degrees would need; the extra soil and the extra bags.

## Part 2. Are the seven points really gone?
`model_check.mjs/py` on the built page, on a phone-size and a desktop-size screen, Moon and Mars. The page of the release before (Rev GN) is the control and must fail every one.
1. **Under the rooms.** Cut open, seen from in front of the cut ends: of the lines of sight that cross the round end below the floor, none ends on insulation.
2. **Connector.** Stands from ground to tube, no more than 6.3 m apart, the tube no more than 2 cm above its cross beam.
3. **Far hatch.** Cut open and covered: of the lines of sight straight on to the hatch's disc, none ends on soil.
4. **Drum at rest.** From 1.5 s after the drum stops until its lid opens: every potato moves slower than 2 cm/s, and lies on the mesh or on other potatoes (nearest thing below it no more than 1 cm away).
5. **Tray to drum.** The tray passes the cutting table; its tops are cut before it leaves; it turns over by at least 120 degrees with its middle over the open lid; all 12 potatoes of each of three trays end in the crate; no potato passes through the drum's wall by more than 1 cm.
6. **Soil.** Of the lines of sight on to the covered base from 60 places around it, none reaches insulation or shell (hatch frame and Lookout left out), and none goes more than 12 cm deep into a joint.
7. **Bed.** No soil surface outside the bags is steeper than the slope chosen in part 1, plus 3 degrees for unevenness.

If a point fails it is fixed and the check is run again; every run is kept.
