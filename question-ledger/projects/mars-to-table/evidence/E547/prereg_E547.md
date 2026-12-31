# E-547 and E-548: safe floor openings, signs, lights that lead to good air, and a way out to the surface

*AI safety gate not yet passed; human review required (DR-25). Choices by Claude are marked [CL].*

## Where it comes from
Christopher, 2026-12-31 07:33: "Is a hanging magnet really safe? I foresee someone coming up from the cellar with a stack of boxes, accidentally hitting this magnet and a heavy door slamming in their back. The way out hatches need to be traversible as well. We need to start marking areas with safety signage and stuff like that. For instance, the harvesters path could get someone hurt if they aren't respecting the area and paying attention. The same for hatches on the floor. And power failure lights that get a person to the close safe space with life support still supporting life. During the walkthrough, the user should be able to exit the spine onto the lunar or Martian surface."

A search of the catalog, the 70 sheets and the requirements by several words found no plan for signs, floor markings or escape lights. The harvest robot has light curtains, floor scanners and stop buttons (D-411), but nobody has shown that they stand far enough away.

**Seen before writing this:** the hoist's hook hangs in the middle of the stair opening, 1.25 m above the floor. In my head: a person walks about 1 m while the robot stops, so curtains 3 cm from its area can't be enough. The escape logic was written but not run.

## E-547 A. The cellar opening
As drawn today (control): a 112 N magnet holds the cover; no gate; the hook hangs in the opening. It must fail A1, A4 and A5.
New: a steel catch holds the cover and the magnet only holds the catch; two dampers, each strong enough alone; a gate that shuts by itself; the hoist parks to the side with its hook up.
- A1 A push of 890 N at the cover's top edge, either way, does not let it go; post and pin stay within their limits.
- A2 If it comes down on somebody: at most 67 N at rest and 1.7 J on touching, on Earth, Mars and the Moon.
- A3 With either damper broken: still 3 s or more, and still at most 1.7 J. With both broken: reported.
- A4 With the hoist parked nothing hangs over the opening, or within 0.30 m of it, below 2.03 m.
- A5 Rails or a gate 1.07 m high on every side while the cover is open; the gate shuts itself and swings away from the hole.
- A6 It still shuts by itself on smoke in 3 to 10 s (E-538), and it warns before it moves.

## E-547 B. The harvest robot's area
- B1 The robot stands still before somebody walking 1.6 m/s can touch anything that moves: distance = 1.6 x (reaction + braking) + 0.85 + the way the robot still travels.
- B2 That distance is marked on the floor in all six lane mouths, with a sign and a light that shows whether the robot is awake.
Control: the curtains as they are, 0.03 m out. Decoy: a robot at 2 m/s must need more room.

## E-547 C. Signs
Every hazard in the list (floor openings, robot area, tray lifts, power boards, hot kitchen, mill and thresher, doors to vacuum, oxygen-rich air, low beams) and every safety item (ways out, breathing sets, extinguishers, stop buttons, hatches) has a sign. Its height is at least a hundredth of the distance it must be read from, and at least 0.10 m. Checked in the model: the sign is in view, not hidden, from each way people come.

## E-547 D. Escape lights
1. **Which way.** Every case: all 1,024 sets of bad spaces and every point. The lights lead to the habitat when there is a way through good air, else to the nearest room that can be shut and has good air. They never lead into bad air, except to finish leaving the space one is in. An independent search must agree in every case. Control: lights that always point to the habitat must lead into bad air in some cases.
2. **How bright.** On the way out at least 10.8 lux on average, 1.1 at any point, 40 to 1 at most, for 90 minutes, from a battery in each lamp. With any one lamp dead, 0.55 lux at any point. Smallest spacing step 0.5 m; the widest that passes wins.
3. **Without any battery** a glowing strip still marks the way: 15 mcd/m2 after ten minutes, 2 after sixty. This is a buying rule, not a result.
4. **How long.** From the farthest point, at 0.5 m/s, at most 5 minutes in every case with a way.
Mass and power are reported.

## E-548. A way out to the surface
The far hatch opens on nothing today; the second way to the habitat, about 48 m, has no route yet (HOLD 64). [CL] A small surface lock is set there. Sums: wall, air lost each time, mass range.
- S1 Wall holds twice the pressure. S2 A door opens towards the higher pressure, so neither can be opened against it. S3 The way to the habitat can still be bolted on (a side port). S4 In the model one can walk from the corridor through the lock, down the stairs, on to the ground and back, on the Moon and on Mars, on a phone and a desktop; not through walls or the base.
- S5 In the model one can pass all three escape doors both ways, and the doors move out of the way before the visitor does.

**Whatever comes out is reported.** Anything that fails is changed as an amendment and run again; every run is kept.
