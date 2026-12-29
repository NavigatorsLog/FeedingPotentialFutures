# E-482 preregistration: does the crop plan fit the racks once the crossover tunnels move?
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed 2026-12-28 before the search was run. Already known from reading: the numbers I used in E-478 and E-481 for "trays the plan needs" came from the wrong column (see below), a hand sum says the far end of each room could take four more rack bays, and the total is close to the number of places drawn. So the predictions are not blind.

**The error being corrected:** E-478 divided the column "crops" of the room plan (E-340) by the tray area, 0.33 m2. That column is not crop area. It is old floor area with aisles counted in (E-049). The lit crop area is that floor times the growing levels times 0.535. OI-577 ("three trays short") and the "nine trays short" of E-481 rest on it.

**What counts as growing area:** a rack bay's shelf, 0.575 by 0.608 m = 0.350 m2, not the 0.33 m2 tray inside it. The rooms were sized that way (E-115, E-214). NASA counted its chamber the same way: rooting trays of 0.25 m2, but yields divided by 0.3125 m2 a tray, gaps and overhang included (SRC-360).

## Rules
| Rule | Pass |
|---|---|
| C0 Control | the plan's lit area comes out as 355.3 m2 and its rack footprint as 179.10 m2 (E-214), within 0.1%. The column used in E-478 must not |
| C1 Places | after the 20 places are taken out, the rooms hold every crop, each rounded up to whole places in each room |
| C2 Same food | no crop loses area; the 4.8% harvest margin of DR-87 stays |
| C3 New bays, if any | inside the wall lining with 20 mm to spare, 0.70 m of cross aisle left, clear of a 2.7 m wide space for the cooling coil, and touching nothing drawn |
| C4 Crops move only to a room that already grows them | so no room needs a new plant-food recipe |
| C5 Works on the Moon and on Mars | the empty work areas on Mars don't count |
| C6 No new promise | no change to the vessels and no new assumption about how tall a plant grows |

- **Options scored on the same rules:** trim the plan; lengthen rooms by a whole bay; pepper on two levels; sweet potato on three levels; keep the top shelf over each emergency hatch; four more bays at the far end of each room, beside the coil. The one that passes all rules with the least added mass wins. If none does, that is the finding.
- **Prediction [CL]:** the far-end bays win.
- **Not covered:** the real size of the cooling coil and its air path, light and water connections to the new bays, a mock-up of the aisle.
