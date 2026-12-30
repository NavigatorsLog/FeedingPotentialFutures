# E-519 to E-522: racks that let go of their trays, and what a room does when something changes
2026-12-29. AI safety gate not yet passed; human review required (DR-25). Desk work and computer models only. [CL] marks Claude's choices.

## In plain words
- **No tray could have left its rack.** The posts at the front stood in the way of all 1,023 trays. Now the racks stand on posts at the back, like shop shelves, ~~and every tray slides out into an aisle~~ and every lower tray slides out into an aisle. The 256 on the top shelf had no way along it to their lift; E-523 settles that. The racks also weigh 87 kg less.
- **More water through the plants reaches most of the drawings, not all.** A few notes were typed by hand and stayed behind. They now follow the tables. Two web pages had the wrong number of days of water in reserve; that is fixed.
- **Losing half the cooling is safe for heat, but the air gets damp.** With lights and pumps off, the cold coil has nothing to do, so it stops drying. The room's heater, already there against frost, now dries the air.
- **Real wheat makes more oxygen than we planned.** Between 1.4 and 2.3 times as much. The extra growth is straw, not grain, so the food plan stays as it is.
- **That question turned up a fault that has nothing to do with wheat.** The air each room swaps with the corridor was sized on a whole day's average, but plants make oxygen only while the lights are on. Rooms could have crept up to the level where the lights cut out. Now the air follows the oxygen reading.

## E-519: the harvest cell
| Layout | Racks, four rooms | Verdict |
|---|---|---|
| A as drawn | | Fails, as it must |
| B smaller tray | | Fails: too little growing area |
| C lower trays turned a quarter | 24 kg heavier | Passes |
| **D posts at the back [CL]** | **87 kg lighter** | **Passes, adopted** |
| E all trays turned | | Fails |
| F nearly square tray | | Fails |

- **The tray does not change:** 0.55 by 0.60 m, lying the same way everywhere, so the robot needs one grip.
- **The posts** stand 1.105 m and 3.30 m from the middle of the room. The aisles stay 1.0 m wide.
- **The lifts** share a mast in pairs. One comes down at a time; the others wait at 2.82 m, above the robot. A switch must show the lift is up before the robot may pass.
- **Also changed:** two handoff shelves instead of four, light curtains that look down instead of standing in the aisle mouth, and a robot wrist that turns 180 degrees.
- **Tested in the 3D model:** ~~all 1,023 trays can leave, the robot touches nothing,~~ the 767 lower trays can leave (the test moved the 256 upper ones along their shelf by a way nobody had designed, and tried the robot only at the lifts by the wash station; both settled in E-523), and the old model fails the same test for all 1,023.
- **The floor still holds:** 222 MPa in the beams, limit 241.

## E-520: 10% more water from room G3
| Rule | Result |
|---|---|
| R1 every link exists | **Fails**, 8 of 12: the condensate tank, the nutrient tank's hours, the nutrient pumps and the web pages do not follow |
| R2 no sheet keeps an old number | **Failed**: notes on D-300, D-301 and D-801. After the fix: none |
| R3 old numbers on the site get caught | **Failed**: nothing watched water. After the fix: 39 of 39 planted errors caught |
| R4 changed tables set off an alarm | Passes |
| R5 changing nothing changes nothing | Passes: 5,660 values and 57 sheets |

- **Wrong today, now fixed:** the claims and safety pages said the water reserve lasts 9.4 or 2.3 days. The drawing says 11.1 with harvest paused, or 2.2 if recovery drops to 90%.
- **Worth knowing:** G3's main feeder carries 490 A on a 500 A breaker, so more water from G3 would need the next size up.

## E-521: half the cooling lost
One model of air, humidity, coolant and carbon dioxide, ten cases for each room.

| Test | Limit | Result |
|---|---|---|
| Lights and other loads off | 26.5 degC, 90% humidity | Heat fine at 24.1 degC. **Humidity failed**, 90 to 93%. With the heater: 83% at most, passes |
| Half the lights back after 15 minutes | 24.5 degC, 80% | G1 and G2 pass. **G3 and G4 miss** by up to 2 points in some cases, and none of three fixes passes all |
| The trip itself fails | | G4 passes 26.5 degC in 1.8 minutes; the backup cuts power at 27.5 |
| A carbon dioxide valve sticks open | 1 hour to act | 2.2 hours or more |

- **The change [CL]:** the heater dries the air from 72% humidity and is full on at 76%. Half the lights may come back after 15 minutes, once humidity is under 80%. Tried after the planned tests, that takes 15 to 38 minutes.
- **Also found:** the drawing's 75% humidity at night holds at the load the rooms really run at, not at the load the wires are sized for.
- **A mistake of mine:** the first run had a slip of a thousand in the carbon dioxide sum. One test gave nonsense, which is how I found it. Both runs are kept.

## E-522: how much oxygen wheat makes
| Source | Grams of oxygen per m2 a day at our light |
|---|---|
| Our plan (NASA's Baseline Values) | 56 |
| BioSim | 96 |
| NASA's chamber, 20 m2 for 86 days | 78 to 103 |
| Utah State, 79 days in very strong light | 117 to 129 |

- **By the rule I had written down, our plan is too low.** 56 g is still right for the 50 g of plant we plan for. Real stands grow 70 to 115 g, and most of the extra is straw.
- **What stays [CL]:** 20 g of grain and 56 g of oxygen for feeding the crew and for their air, because that is the careful side. Anything that must carry oxygen away is now sized for 129.
- **Room air:** each room's dampers now follow its oxygen reading, from 36 to 180 m3 an hour, and the four rooms share at most 494. That holds oxygen within half a point of the corridor in 23 of 24 cases. The worst reaches 34.74% where I had promised 34.7; the alarm is at 34.8 and the lamps dim before that.
- **What it costs:** dark rooms dip up to 0.2 point lower than before, so the oxygen check at the door matters more. The corridor gets 29 to 59 kg of water vapour a day instead of 24.
- **Light now reaches the plants in our what-if runs:** 10% more light in G4 gives 7.5% more oxygen and 8% more grain. Nothing moves at today's light.
- **Two misses on the way:** my first control gave 0.33 point instead of 0.50, because my sum counted air the older one had left out. The first damper rule asked for more air than the duct can carry.

## What is not shown
Nothing has been built. The racks are rigid boxes in a model: no bending, no joints, no shaking. The room model is one well-mixed box. The wheat papers were read by extract, at sea-level pressure, with other varieties and lamps. If wheat really grows that fast, it leaves 3 to 10 kg more dry straw a day than the waste unit is sized for, and holds on to carbon dioxide the plants need (OI-613, next).

## Sources
Wheeler and Sager 1990, NASA TM 102788 (SRC-399). Bugbee and Salisbury 1988, Plant Physiology 88:869 (SRC-38).
