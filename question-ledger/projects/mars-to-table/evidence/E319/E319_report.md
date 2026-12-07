# E-319 report: walkthrough module 1 (one growth module's water side, D-300)

Date 2026-12-07. Built by Claude [CL] under DR-101 (Christopher: build the walkthrough; built here, finished files committed to the site). AI safety gate not yet passed; human review required (DR-25). Checklist frozen before building (prereg_E319.md e98862f3); build, validator and test scripts hashed before the test run.

Verdict: PASS (second attempt; the first stopped on a page error, fixed before any check ran).

## Plain-language summary
The first piece of the 3D walkthrough is live at walkthrough/ on the site. It shows one growth module's water, nutrient and condensate loops, with the water supply and the links to the commons, as a model you can turn and zoom. Every part and pipe comes from the water drawing D-300 and the 48 reviewed connection records from E-318; nothing was drawn by hand. Click any part to see what it connects to, on which line, and where that comes from. Every panel says plainly that this is design, reviewed by AI and not by a human, and that nothing in it is measured. The layout follows the drawing, not the real room. Control wiring and heat trace are not shown yet.

## Checklist
| Check | Result |
|---|---|
| A1 every end of the 48 records is selectable | PASS: all 54 items (parts, the header, off-sheet ends, points on lines) |
| A2 every pipe carries its drawing source and line id | PASS: 55 pipe runs, each "D-300 Rev EG, drawing line n" with its id or "unlabelled on D-300" |
| A3 each record listed from both of its ends | PASS: 96 of 96 |
| A4 status line on every panel; schematic layout stated | PASS |
| A5 validator rejects a planted part with no reviewed record | PASS: real data accepted, decoy rejected ("node P-FAKE-Gn has no reviewed record") |
| A6 headless Chrome from disk: no console errors, canvas not blank | PASS: 0 errors; pixel spread 27.1 against a floor of 8.0 |
| A7 release gate and manifest pass; no other page content changed in this step | PASS: the only other changes are the standard release records (catalog row, report page, release id) [CL reading of A7] |

Attempt 1: the page stopped on "Cannot assign to read only property 'position' of object GridHelper"; fixed in app.js; the acceptance test was not changed.

## Built with
three.js 0.187.0 (MIT licence, vendored in walkthrough/vendor with its licence), plain JavaScript modules, no build step on deploy. Data: walkthrough/data/module1.json and module1.js, made by build_module1.py.

## Next
Module 2 should add the air side (D-310) and the heat rejection loop (D-320), each through the same route: explicit records, blind review with decoys, then the 3D view. Labels are crowded in the upper left at the default view; a label toggle is a small follow-up.
