# E-554 and E-555: the lock at the habitat door, and a warm box for sweet potatoes

2026-12-31. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Sums and a 3D model; nothing built.

## In plain words
- **The door to the habitat could not open on the Moon.** It swings into a small dust lock. The lock was drawn 1.10 m from its middle line to the wall. The open door needs 1.26 m.
- **Now there is one lock for both worlds,** as wide as the corridor.
- **The heavy lines go out through two legs under it.** Water, carbon dioxide and used air go down one, power down the other. Valves and joints are 1.2 to 1.5 m above the ground, where a person in a suit can reach them.
- **New sweet potatoes get a warm shelf** in the top of the root store. It takes no floor space and weighs about 5 kg.

## E-554: four ways for the lock
| Way | Door opens | Lines find their way | Joints in reach | Weight (t) |
|---|---|---|---|---|
| As drawn until now | no | no route | none | 0.29 to 0.47 |
| Narrow lock, lines past it | yes | air ducts do not fit | too high, 2.4 to 5.1 m | 0.35 to 0.56 |
| Wide, lines through its far wall | yes | yes | too high | 0.44 to 0.71 |
| **Wide, lines down two legs** | yes | yes | yes | 0.92 to 1.33 |

| Worked out | |
|---|---|
| Insulation on the water pipes | 50 mm on Mars, 125 mm on the Moon |
| No pump and no power on a cold night | over 9 hours until a tenth of the water is ice; 8.7 wanted |
| A small meteoroid makes a hole in a water pipe in 15 years, Moon | 1 in 629 |
| Dust gone from the lock | 4.9 minutes on a normal day, 10.9 after a bad case |
| Our air through the habitat's docking joint | fits, at 8.9 m/s, if the mouths are rounded |

The reactors' converter station had no place. It now stands beside the habitat end, five meters of cable from the power leg, away from the water.

On the Moon this adds 0.43 to 0.57 t over the old lock, on Mars all of the 0.92 to 1.33 t (register M-64).

## E-555: where sweet potatoes heal
They want 27 to 29.4 °C and damp air for 4 to 7 days, then 14 °C. The warm part sits on top, the cool part below, with a 60 mm foam shelf between.
- **Heat:** a mat of 16 W. The roots also warm themselves. In a warm room they would pass 33 °C, so a small fan does more than the mat.
- **If the mat sticks on:** a second switch opens at 30.5 °C. If that is broken too, an alarm at 30 °C comes an hour before 32.
- **The cooler** of 60 W is still strong enough, now with the roots' own heat counted.

## How it was checked
Rules first, then the runs, each with its hash.
- E-554 failed at first by a little on three sizes: a water joint, the cable box and the air mouths. I changed the parts, not the limits.
- E-555 failed at first for two reasons: a mistake in my sum of the fan, and a heater that was too strong. Both are in its amendment.
- Controls repeat D-406's dust times and E-542's hours. Decoys fail: a bare pipe, a pipe with no outer skin, no warm place, the drying cabinet.
- In the built 3D model the door swings free with at least 0.16 m. A duct I planted in its way was caught. A visitor can walk into the lock and back.
- After the run I found the lock had no relief valve of its own. It has one now, PSV-DL-01, 73.0 kPa, like the corridor's [CL]. The new small loads have their place in the shed order (Load_shed_plan_v9_addendum_2.md).

## What this does not show
- Whether anyone can close a 102 mm joint in a dusty suit.
- The seals where pipes and studs pass the walls, and frost in the used-air pipe.
- The neighbour: it does not exist yet, and NASA sets its docking standard after September 2027.
- The roots' own heat: two good sources differ 13 times. I ran both ends.

**Narrowed:** OI-640 (HOLD 203), OI-242 (HOLD 113), OI-615 (HOLD 189). **New:** OI-641.

Sources: SRC-400, SRC-401, SRC-501, SRC-509 to SRC-513; E-137, E-480, E-539, E-542, E-548, E-551; D-406, D-422, D-515 (Rev GQ). Files: evidence/E554, evidence/E555.
