# E-533: quick disconnects, printed parts and castings
Navigator's Log R&D, 2026-12-30. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Why.** Christopher: almost all the cables, pipes, lines and fittings will need to be quick disconnects, some 3D printing will be at every base for fast repair, and the types depend on use, material, tolerance, size and place. Parts might also be cast, if that is safe and reliable enough.

## In short
- **Opens by hand: yes, almost all.** 93% of all joints and cable ends come apart with no tool, and nearly every one that is opened in service.
- **True quick disconnects: yes for cables, no for most pipe.** 93% of cable ends are plugs. Only 18% of pipe and duct joints are quick disconnects, all on lines up to 25 mm. The rest are hand clamps, with valves where water stands behind them.
- **Why not on the big pipes.** The quick disconnects I could find are steel with rubber seals, up to 1 inch. Steel may not touch plant food. Putting them everywhere fails at 17 of 28 places, and has almost three times the seals to leak.
- **Making parts here: worth having, but not to save weight.** A small closed mill and lathe could make 20 of 24 kinds of small part. The metal printer that has flown on the space station could make 10. Neither pays for its weight in small parts: a stay's spares weigh about 23 kg.
- **Casting: not inside.** Molten aluminium is at 660 degC or more, in air with 34% oxygen. Even in a sealed box it adds nothing: every part it could make, the mill makes too.

## Part A. Which joint goes where
| Where | Joint |
|---|---|
| Plant food, condensate and cooling pumps, coils, exchangers | hand clamp, a valve each side, a drain cock |
| Between lengths of plant food pipe | hand clamp; the line is emptied first |
| Plant food and cooling filters | housing with a hand lid; the pipe stays shut |
| Dosing lines, stock cans, probes, lamp cold plates | quick disconnect, titanium and PTFE, made to order |
| Drinking-quality water to valves and galley | quick disconnect, steel |
| Gas bottles | pin-keyed yoke, so no bottle fits the wrong line |
| Drip to each tray | none: the hose bends away |
| Fans, filters | hand band clamps and clips |
| Lamps, fans, pumps, robot, sensors, heater | keyed plug, power off first |
| Feeders of 116 A and up | bolted: no plug in the table is big enough |

Three whole-base plans:

| Plan | Seals | Joint mass (kg) | Crew hours a stay | Places it fails |
|---|---|---|---|---|
| This one | 2,558 | 555 | 29 | 0 |
| Quick disconnects everywhere | 7,350 | 1,462 | 54 | 17 |
| Wrench joints everywhere | 2,662 | 236 | 1,036 | 23 |

- **No wrong joining.** Where two lines of one size meet they get different keys. Four keys are enough (D-807).
- **A pump swap** should take about 1.2 h, not the 4 h in the record. Six minutes of that is the joints [CL].
- **Panel converters** were single units of up to 69 kW, too heavy to carry and too big for a plug. They are now 6 kW plug-in modules of 10.8 kg, one spare in every section. That adds 162 kg.
- **Room for a hand.** A clamp and a hand fit somewhere on every plant food pipe under the floor. On the four bigger mains only an eighth of the length has room, so their joints go there.

## Part B. Replacing a small part
| Way | Danger inside | Kinds of 24 | Hours a part | Machine (kg) |
|---|---|---|---|---|
| Spare from the shelf | none | 24 | 0 | 0 |
| Closed mill and lathe | chips, kept in | 20 | about 4 | about 90 |
| Metal printer as flown by ESA | sealed box of nitrogen | 10 | about 40 | about 180 |
| The same with a 200 mm box | sealed box of nitrogen | 16 | about 60 | about 250 |
| Plastic printer | its parts burn in our air | 0 | | |
| Casting in a room | open molten metal | 0 | | |
| Casting in a sealed box | kept in; parts twice as heavy | 12 | about 6 | about 110 |

**Order of use [CL]:** shelf first, then the mill, then the printer. Four kinds come only from the shelf: drip nozzles, gutter ends, fan guards and plant food pump wheels.

**What a machine is worth.** Of the bigger spares in E-066 about 70 kg a stay could be made here. Counting the stock, that saves 45 kg at most, so a mill and printer together need six stays or more to pay. Their real worth is the part nobody thought to pack: on Mars the next ship can be 26 months away.

**How reliable is casting?** Aircraft rules count a casting checked only by eye at half its strength, and ask for X-rays where a failure could hurt someone. A base has no X-ray. Later, outside, castings from lander scrap could make feet, weights and blocks. That is not worked out here.

## Predictions
Right: P1, P2, P3, P6, P7. Wrong: P4 (I expected pipes with no room for a clamp; there are none). Half right: P5. Printing does not pay in one stay, but not over seven either, even if parts break ten times as often.

## What went wrong in this study
- The hand-room check was too slow and the parts sum never ended; both were fixed before any result was seen (A1, A2).
- **My first result put two valves on each of 900 pipe joints,** 2.5 t in all, because my rule ignored the drain valve the design already has. I changed that after seeing the result (A3, A4). The first result is kept.
- The 3D model first drew clamps on the plant food pipes only, none at the cooling pumps, exchangers, coils or condensate pump, and no valve at a plant food pump's outlet. It also showed one condensate pump where D-301 has two. Found by looking at the picture before release and fixed. `joint_rows_check.py` now counts both sides, and the model as it was fails it. The four joints at the commons coil are on the list but not in the model.

## Not proven
- Joint masses, times, counts of small parts and their chances of breaking are my guesses. Machine masses too, except ESA's.
- No titanium quick disconnect of this kind was found in a catalogue. Nothing has been joined 500 times, in gloves or by someone who does not know the base (HOLD 194, OI-628, TP-41).
- The repair corner has no place, power or noise plan (HOLD 195, OI-627). ESA's printer ran about four hours a day because of its noise.

**Decisions:** DR-219 and DR-220 [CL]. **Sheets:** D-807, D-808. **Maturity:** one look.
