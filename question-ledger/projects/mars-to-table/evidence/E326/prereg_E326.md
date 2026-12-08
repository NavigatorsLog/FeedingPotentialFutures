# E-326 preregistration: Earth twin structures walkthrough (DR-102, OI-423)

Date 2026-12-08. Written before any code. Plan by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## What is built
The structures walkthrough gains a second site: walkthrough/structures.html?site=earth, built only from E-325's reviewed records (structures_earth.json, 66f4b604). Same page, same drawing rules as E-324 (prereg_E324.md), with these Earth specifics fixed now:
- The vacuum chamber VC-E-01 is drawn at its printed sizes: 7.64 m inside, 8.00 m over the rings, 13.6 m cylinder, rings every 1.0 m. Its heads are undecided (HOLD 115): the ends are shown as dashed outlines, not solid heads.
- The growth room inside the chamber is drawn as a flight room: 7.40 m room circle, 6.94 m floor, with the floor placed at the height D-400 prints (4.97 m below the liner crown), and the racks of E-324. The 13.6 m chamber against the 13.67 m room (HOLD 160) is shown in the panel text.
- The building BLD-E-01 has no printed size: dashed outline only, labelled "size not printed (HOLD 87)", drawn round the normal-air rooms. The normal-air rooms are D-400 vessels at their printed sizes, arrangement illustrative.
- Outside items with printed values and no position (chillers, dry cooler bank, vacuum pump, oxygen cylinders) are placed near the buildings and labelled "position illustrative"; the generator and the site (HOLD 87) are markers only.

## Checks (headless Chrome, file:// as before)
- A1 traceability both ways, as E-324.
- A2 sizes within 0.02 m: chamber inside 7.64, outside 8.00, cylinder 13.6, ring spacing 1.0; room circle 7.40; floor 6.94; normal-air vessels 7.70 outside, growth 17.52 and commons 16.52 overall.
- A3 undecided items not drawn solid: the building, the chamber ends and the generator have no solid shape.
- A4 status on every panel; illustrative placements labelled; no partner objects.
- A5 decoy: the validator rejects a planted scene with the chamber 8.64 m inside and an object with no record.
- A6 regression: E-324's A1 to A4 on the Mars page, and E-322's checks on modules 1 and 2.
- A7 no console errors at 1280 and 390 px, on both sites.
- PASS only if A1 to A7 all pass. Reported either way; at most two attempts.
