# E-321 preregistration: walkthrough module 2 (air side D-310 and heat rejection D-320)

Date 2026-12-07. Under DR-101. Design and checklist by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## What is built
The walkthrough page gains a module switch (?m=1 water side, ?m=2 air and heat) and a label switch (labels crowd at the default view, E-319). Module 2 shows D-310 and D-320 side by side as schematics, each sheet in its own drawing coordinates; parts from the E-317 registers, pipes from the drawings' own lines, connections only from E-320's reviewed records; ends that are not parts (off-sheet arrows, named points on a line) are placed at coordinates read from the drawing code and listed in the data. Data: site/walkthrough/data/module2.json and module2.js, made by build_module2.py, checked by validate_module.py (extended to more than one sheet).

## Acceptance checklist (frozen before building)
- A1 every distinct end named in E-320's 98 records is a selectable item.
- A2 every pipe carries its source: sheet, drawing line, and line id or "unlabelled".
- A3 for each of the 98 records, selecting either end lists that record.
- A4 every panel shows: "Design, from drawings D-310 and D-320 Rev EG. Connections reviewed by AI (E-320), not by a human. Nothing here is measured." and the page says the layout is schematic.
- A5 decoy: the validator rejects module 2 data with one planted part that has no reviewed record.
- A6 headless Chrome from disk: no console errors; canvas not blank (pixel spread above 8.0).
- A7 release gate and repository manifest pass.
- A8 regression: module 1 still passes A1 to A6 of E-319, unchanged.
PASS only if A1 to A8 all hold. Reported either way.
