# E-324 preregistration: Mars structures walkthrough (DR-102, OI-423)

Date 2026-12-08. Written before any code. Plan by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## What is built
site/walkthrough/structures.html (or a mode of the existing walkthrough): an orbit-and-click 3D view of the Mars base, built only from the reviewed records in E-323's structures_mars.json (final hash in FROZEN_HASHES_E323.txt). Static files committed under site/walkthrough/ (DR-101 addendum); same three.js copy as modules 1 and 2.

Drawing rules (fixed now):
- Every object carries its record id. Clicking it shows the item, the stated values, the sheet, and the status in plain words.
- dimensioned: drawn at the printed size. drawn, not dimensioned: drawn at the proportion on the sheet, labelled "size not printed". distance only, direction illustrative: placed at the printed distance from the base, at a bearing chosen by Claude [CL], labelled "direction illustrative". value printed, position not given: placed near the base, labelled "position illustrative". not established: drawn only as a marker or outline, labelled "not yet decided" with its HOLD. partner volume, not defined, and partner item, size printed: a translucent shell with nothing inside, labelled "partner layout, not defined by Mars to Table" (the habitat is given an obviously schematic box, labelled "size not defined").
- Nothing is placed inside a growth room or the commons except what the records state (floor, racks, upper tier); the systems modules stay where they are.
- A status legend and a link from each growth room to the systems walkthrough (modules 1 and 2).

## Checks (run in headless Chrome, file:// as before)
- A1 traceability: every scene object has a record id present in structures_mars.json; every in-scope record has at least one object. Pass: 100% both ways.
- A2 dimensions: measured from the scene, vessel outside diameter 7.70 m, growth overall 17.52 m, commons overall 16.52 m, spine outside diameter 3.44 m and 26.1 m long, bay pitch 8.70 m, vessel gap 1.0 m, floor width 6.94 m. Pass: each within 0.02 m.
- A3 distances: fission units 3.06 km and pad 2.0 km from the base centre. Pass: within 1%.
- A4 status shown: every object's panel shows its status; every partner object has no child objects; every illustrative placement carries its label. Pass: 100%.
- A5 decoy: the validator rejects a planted scene file with a growth module 19.52 m long and an object with no record. Pass: both rejected.
- A6 regression: the E-322 checks still pass on walkthrough modules 1 and 2.
- A7 loads with no console errors at 390 px and 1280 px widths.
- PASS only if A1 to A7 all pass. Reported either way; at most two build attempts, both reported.
