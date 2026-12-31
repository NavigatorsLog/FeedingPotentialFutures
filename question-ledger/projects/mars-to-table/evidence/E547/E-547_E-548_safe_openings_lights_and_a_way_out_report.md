# E-547 and E-548: safe openings, signs, lights that lead out, and a way on to the surface
AI safety gate not yet passed; human review required (DR-25). 2026-12-31. The rules were written down and fixed before the first run. Six amendments, dated. Amendments 2 to 4 got their checksums only later the same morning; until then only the times of the files show that they came before the runs they rule. The dust rule (4) and its sum are from the same minute, so that one is weaker evidence.

Christopher asked, 2026-12-31 07:33: is a hanging magnet really safe on the cellar cover? Shouldn't the harvest robot's path and the floor hatches be marked? Will lights lead people to the nearest place that still keeps them alive when the power fails? And can one leave the corridor on to the Moon or Mars?

## In short
- **The magnet was not safe.** It lets go at a push of 106 newtons. A person with boxes pushes harder than that. A steel hook holds the cover now; the magnet only holds the hook, so that smoke can still let it go.
- **The robot's guards stood far too close.** It needs 2.19 m to stop before somebody walking can touch it. Its light curtains stood 3 cm out. Now the floor is watched 2.2 m out, with a striped line, a sign and a lamp in every lane.
- **Lights lead out when the power fails.** To the habitat if all air is good; if any air is bad, to the nearest place with good air that can be shut. They were tried in all 1,024 combinations of bad spaces and never showed green into bad air.
- **131 signs, 18 kinds.** 128 can be read from the ways people walk. Three at one escape door only after turning a corner.
- **There is a way out on to the surface:** a small lock at the far hatch, and a stair. In the 3D walkthrough you can go out and come back, and go through all three escape doors.
- **Nothing is built.** A human safety reviewer has to walk every one of these ways.

## The cellar opening
| | Old | New | Limit |
|---|---|---|---|
| A push on the open cover | lets go at 106 N | holds | 890 N |
| Stress in the post; in the pin | | 77; 19 MPa | 150; 80 |
| Weight on a person under it, Earth, Mars, Moon | | 37, 17, 10 N | 67 N |
| One of the two dampers broken: time to fall | | 3.0 s | 3 s |
| Gate beside the hole | none | 1.07 m high, shuts itself | 1.07 m |
| The hoist's hook | hung in the opening | parks beside it, up | nothing below 2.03 m |

With both dampers broken the cover would hit with 37 joules on Earth and 17 on Mars. That is reported, not solved: two at once is taken as unlikely.

## The harvest robot
Distance = 1.6 m/s for 0.7 s, plus 0.85 m of arm, plus the 0.23 m the robot still travels: 2.19 m. The sheet used to say that the robot goes on slowly when somebody is near. It stops now (SF-47). A robot moving at 2 m/s would need 6.8 m; that was the planted case.

## The lights
- **Which way.** Two programs written differently search the way from every point in every combination: 110,592 cases, no disagreement. Lights that always point to the habitat, the simple way, would lead into bad air in 45,472 of them.
- **My first rule was wrong.** It sent people to the habitat whenever any way was left, once 62 m through three rooms, past a good room 7 m away. He had asked for the closest. The rule was changed and everything was run again (A1).
- **Sometimes no clean way exists.** The case that matters: smoke in the commons and somebody in the cellar below. Both stairs end in the smoke. The lights turn amber, and two breathing sets now hang at the foot of the stair.
- **How bright.** The first sum hung lamps in the air every 3 m. A lamp has to hang on something. So the 3D model was asked what is overhead along every way, and the fewest lamps were chosen that keep the rule in every space by itself, shadows of racks counted (A2): 93.

| Light on the floor | Worst space | Limit |
|---|---|---|
| On average | 13.1 lux | 10.8 |
| At any point | 1.6 lux | 1.1 |
| At any point with one lamp dead | 0.57 lux | 0.55 |
| Longest clean way | 43 m | 5 minutes at a slow walk |

## The signs
The first check counted every place on the floor, also behind a rack in the next aisle, and 40 of 122 signs failed. The places are now the ways people walk, as the rule had said from the start (A3). Signs that still failed were moved or repeated. One of them had been inside a wall. The last page check found that the fire mist line ran through the top of two hanging signs, and that a lamp's hanger ran into such a line in the commons. They were moved by a few centimetres and checked again (A6). Three still fail and stay as they are: at the escape door in the commons the mushroom room hides them from the main aisle.

## The surface lock
A room 2.6 m long and 2.6 m across with a door at each end, a platform, and 15 steps down to the ground, 2.77 m below. Each door opens only towards the higher pressure, so neither can be opened against the air, and one is always shut.

- The wall needs 0.53 mm; 3 mm are planned.
- 1.1 kg of air is lost each time, if a pump first takes back nine tenths. A 1.5 kW pump needs about 47 minutes for that (A5, a sum, not a test). It shares the cooking limit, so the base needs no more power at its worst hour.
- It has its own relief valve, PSV-SL-01, opening at 73.0 kPa like the corridor's. The first drawing had none; the review ledger showed the gap (A5).
- **Dust.** I had missed something: the food system already has a lock that keeps lunar dust out, at the habitat end (D-406). A second door outside goes round it. So this lock has the same filter, and the inner door opens only when the air is clean: 21 minutes after one person, 23 after two. The sum first had to give the older lock's own 10.2 minutes; it gave 10.1 (A4).
- **It is not an escape route yet.** It leads outside, in a suit. The second way to the habitat, which could join a port on its side, still has no route (HOLD 64).

## Checked in the 3D page
On a phone and a desktop screen, Moon and Mars: from the corridor through the lock to the ground and back; never both doors open; from 24 sides nobody walks through the base; every escape door both ways, and it opens before the visitor moves; the robot stops at the striped line; the lights and words in every room; both cellar stairs up and down, with gate and cover.

## Weight
Escape lights 0.08 to 0.16 t, surface lock 0.75 to 1.24, frames in the soil 0.20 to 0.58, the rest 0.06 to 0.10. The base is now 247 to 307 t on the Moon and 257 to 325 t on Mars (register v1.20). Most of these are planning guesses.

## What this does not show
- How the lights learn which air is bad, and what happens if a sensor lies (HOLD 200, OI-637).
- Insulation, heat, a shield against small meteoroids, suits and the pump of the lock, and what leaves with its air on Mars (HOLD 201, OI-638).
- The hook, the dampers and the robot's 0.7 seconds are not measured.

**Open:** OI-637, OI-638, OI-102, OI-103; HOLD 64, 200, 201.

Sources: SRC-494 to SRC-498; E-137, E-480, E-531, E-538; DR-232, DR-233, DR-234; D-406, D-411, D-413, D-418, D-419, D-513, D-620, D-700 (Rev GO). Files: evidence/E547.
