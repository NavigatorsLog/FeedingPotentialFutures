# E-322 preregistration: walkthrough fixes from outside review R-11

Date 2026-12-07. Under DR-101. Design and checklist by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## Changes
1. The browser title, heading and part-list label name the module shown (R11-02); the "not shown" note names the right module (R11-05).
2. Drawing questions: each OI-417 item that touches a part on a module's sheets is attached to those parts in the data (exceptions list, built by build_exceptions.py). Affected parts carry a red marker; their panel says "Open drawing question" with the item text and a link to OI-417; a list of the module's open drawing questions sits in the side panel (R11-03).
3. Off-sheet ends whose sheet is in the other module open that module with the matching part selected (?m=&sel=) (R11-04).
4. A connections table lists every record of the module as text, without 3D (R11-06); the panel is announced to screen readers and the canvas is labelled.
5. Every part panel says: "Ratings, size and material: not established in the reviewed records." (R11-07).

## Acceptance checklist (frozen before building)
- B1 for ?m=1 and ?m=2 the browser title and heading name that module; module 2's "not shown" note does not say "first module".
- B2 every OI-417 exception in a module's data names a part present in that module and cites OI-417; every named part shows the marker state and its panel contains "Open drawing question" and "OI-417".
- B3 a validator rejects exception data that names a part not in the module (decoy).
- B4 the connections table of each module has one row per record (48 and 98).
- B5 from module 1, the off-sheet end "D-310 (HX-Gn)" links to ?m=2&sel=HX-Gn, and opening that link selects HX-Gn; from module 2, "D-300 (TK-CD-Gn)" links to ?m=1&sel=TK-CD-Gn and selects it.
- B6 every part panel contains "not established in the reviewed records"; the panel has aria-live and the canvas has an aria-label.
- B7 regression: E-321's checks A1 to A4 and A6 pass for both modules.
PASS only if B1 to B7 all hold. Reported either way.
