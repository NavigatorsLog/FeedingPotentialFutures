# E-486, E-487 and E-488: freeze water, the commons' missing services, and the last drawing findings

Date 2026-12-29. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Desk work, no hardware. Not for construction.

## Plain-language summary

- **Every finding of the December drawing review now has a home.** The review of all 53 sheets left 32 findings, plus 10 on D-400. Each is fixed on the new drawings (Rev FW) or has a numbered hold or open item. A script checks the fixes. It passes on the new set and fails on the old one for every line it checks.
- **Four of the findings hid real numbers nobody had worked out.** Three of my own rules failed when I did.
- **The reserve water tank does not last as long as we said.** The sheets said 8.8 days. The old sums left out the water that leaves the rooms inside crop residue. With it, the tank lasts 4.3 to 7.0 days. The target is 7. **Fix: pause the harvest while the base runs on its reserve.** Then nothing carries water out, and the tank lasts 11.1 days. It costs no mass.
- **The CO2 store must hold 370 kg, not 300.** The kitchen module uses CO2 to keep air out of the digester and the flour mill. No drawing showed where that gas came from.
- **The galley uses 154 kg of water a day, not 109.** One sheet had left out recipe water and sinks.
- **G4's lights need two cables, not one.** The breaker asked for (700 A) does not exist in the product range named on the drawing (630 A at most).
- **The Earth twin was cooling with water that is too warm:** 10 C where the plants' cooling coils need 4 C. Fixing that adds about 11.5 kW on the hottest day.
- **The freeze-protection water is now sized room by room.** The old sizing gave every room the average, but nearly all the water in the trays is in G1 with the potatoes. G4 was down to 101 hours against a 100-hour rule. Now every room holds 117 to 122 hours on the Moon.

## Freeze-protection water, room by room (E-486)

| Room | Added water before (L) | Hours held on the Moon with it | Added water now (L) | Hours held now | Hours if its nutrient tank is empty |
|---|---|---|---|---|---|
| G1 | 3,461 | 130.2 | 2,972 | 117.3 | 101.6 |
| G2 | 3,597 | 114.9 | 3,783 | 119.8 | 104.2 |
| G3 | 3,597 | 115.1 | 3,877 | 122.5 | 106.8 |
| G4 | 3,077 | 101.3 | 3,828 | 121.1 | 105.4 |

- **Total 14.46 t a base** (was 13.73), or 15.2 to 17.8 t with tanks (was 14.4 to 16.9).
- **On Mars the same water holds only 7.5 to 7.8 hours.** That has not changed in kind: on Mars the power-free heater is the answer, not the water.
- **R1, R2 and R3 pass.** The old water was still enough everywhere, but only just in G4. E-485's report had guessed the holds could "only be longer". That was wrong for G4 and was struck before that release.
- **Reserve rule:** never draw a room below 3,675 L in all, counting trays and tank.

## What the commons needed and no sheet carried (E-487)

**Water in crop residue.** Our record used two values and never compared them. NASA's baseline document gives 90% water for the leftover part of every crop, even crops harvested dry, which looks like a default. Our own bin sizing used 30% for wheat straw and 85% for the rest. I ran both.

| | NASA's value, 90% for all | Our bin values |
|---|---|---|
| Water leaving in residue (kg a day) | 66.0 | 16.3 |
| Make-up the crops need (kg a day; the sheets said 64) | 130 | 80 |
| Reserve lasts (days; the sheets said 8.8) | 4.3 | 7.0 (6.998) |
| Reserve lasts with harvest paused (days) | 11.1 | 11.1 |

- **R1 fails** on both, on the second by a hair. The real answer needs a scale and an oven: weigh residue fresh and dry (HOLD 181, OI-593).
- **R2 picks the harvest pause.** A bigger tank would cost 413 kg. Relying on the nutrient return line is lighter on paper, but that line waits for a test (HOLD 146), so the rule rejected it, as it should.
- If condensate recovery were only 90%, the paused reserve would last 2.2 days. Recovery itself is still a planning value (HOLD 36).

**CO2.** Fourteen days of crops (300 kg), fourteen days of the mill (39 kg) and one day of a stuck valve (24 kg) make 363, so the store must hold 370 kg and deliver 3.7 kg an hour. **R3 fails** at 300.
- A CO2 line stuck open into the kitchen module may pass at most 1.0 m3 an hour, so people stay under NASA's limit. At that flow the mill takes 37 minutes to fill, and my limit was 30. **R4 fails.** Fix: the line's fixed opening passes 1.2 m3 an hour, and the mill may only fill while the room gets at least 360 m3 of fresh air an hour.

**Also drawn now:** the fan and coil that cool the kitchen module, its air in and out, the nutrient return line to each room's tank, and the Lookout on the right vessel.

## The rest (E-488)

**Galley water.** Recipes and washing 64.5 L, dishwasher 84 L, sinks 10 L: 158.5 L a sol, or 154 kg a day. The habitat's supply line must give 231 to 284 kg a day, and take back up to 149 L of used water.

**G4's normal feeder** needs 638 A.

| Option | Fits | Result |
|---|---|---|
| A: one bigger air breaker | yes | rejected: larger than the fault checks done so far |
| **B: two 350 A feeders, half the lights each** | yes, main board 1.86 m of 2.35 with two breakers stacked | **chosen**, 109 kg |
| C: 600 A with lights capped (decoy) | yes | rejected: cuts 6% of G4's light |
| D: 700 A on a 630 A frame (decoy) | no | rejected |

Each half has its own contactors, and every light trip opens both.

**Earth twin.** At 4 C, with the kitchen module's heat counted: 296 kW of heat, 118 kW of chiller power, 422 kW for the site on a 40 C day (was 410; range 417 to 426). The outdoor coolers can help in winter but never do the job alone in Fresno.

**Spine movement.** Left cold and empty, the 26 m spine shortens about 72 mm at -100 C on Mars and 114 mm at -170 C on the Moon. Its stands must let it slide (HOLD 179).

**Also fixed:** four coolant pipe numbers that each named two pipes; the cold-plate branch drawn into the coolant loop; the second light contactor, battery contactors and bay heaters drawn in circuit; a battery bay size printed as "s x p x i"; how long each backup battery lasts (about 1.3 hours for the survival loads on one battery, 2.6 on both, or 25 minutes for everything); old loads on the Mars power sheet; one tag for each cable; cabinets in the spine plan moved in by about 0.54 m to where the section has room.

## What is not fixed, and where it went

| What | Where |
|---|---|
| Water in crop residue at harvest | HOLD 181, OI-593 |
| Where the kitchen module's condensate goes, and how much | HOLD 182, OI-594 |
| Sizes of the nutrient, condensate and recovered-nutrient tanks and pumps | HOLD 183, OI-595 |
| Loads, cables and trips of the feeders to the emergency pumps, safety boards and batteries | HOLD 184, OI-596 |
| Fill, drains and leak check of the freeze-protection water | OI-535, OI-547 |
| Tolerances | none set at this stage; D-400 says so |
| A range for each open hold, and what changes if it moves (finding A7) | OI-597; there are 101 open holds |

## How far to trust this

- **Three rules failed and are reported as failures** (R1, R3 and R4 of E-487).
- **A blind reader caught a real mistake before release.** I had first written that one backup battery carries the survival loads for over 2 hours. I had used the battery's full rating, not the part that can be used. It is about 1.3 hours. The drawings and this report are corrected (E-488, amendment 3).
- **Five control or input slips on the way, all kept in the folder.** E-486: I typed rounded floor areas and the control caught it. E-487: I ran one water value before I found the record held two. E-488: my feeder control pointed at the wrong table twice. The drawing check first expected loop B's pipes to be drawn on D-311, where the sheet names them in words; I corrected the check, not the sheet.
- **I had seen some answers before I froze the rules.** The preregistrations say which.
- Maturity: one look each, on paper, by the same author. No outside check, no hardware.
- The breaker, cable and chiller numbers are planning values. The 350 A breaker's trip was judged by the 600 A one's highest setting [CL].
