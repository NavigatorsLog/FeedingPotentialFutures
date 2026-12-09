# E-338 preregistration: Rev EK small fixes (OI-434, OI-435, OI-431 F3, F6, F7)

AI safety gate not yet passed; human review required (DR-25).

Plain-language summary: five small corrections found by E-332 and E-333, each a place where a drawing, the 3D scene or a concept-image caption says more than its record supports, or rounds a value differently from the drawings. These checks say what must hold before anything is published.

Fixes:
1. OI-434: D-201 prints the 272.7 kW food-system load from before DR-87 with no sign it is due for re-size. Place HOLD 151 (module table, peaks and panel loads re-sized for DR-87) beside that row [CL choice of hold]. Correct OI-434's text: D-204 does not print the load (checked in Rev EJ); E-333's side finding was wrong on D-204.
2. OI-435: D-700 prints "about 48 m (DR-15)" and D-400 "about 48 m" for the second connector; DR-15 gives no length. Both labels name HOLD 64 instead of a source.
3. OI-431 F3: the Mars scene derives the cylinders from the rounded head depth (1.93), giving 13.66 and 12.66 m. Derive the head as D / 4 = 1.925 m, as the drawing generator does, so the cylinders are 13.67 and 12.67 m and overall lengths stay 17.52 and 16.52 m. Same rule for every 7.7 m vessel in every scene.
4. OI-431 F6: EA-03's check text adds that the image shows about 9 rings where D-407 puts T rings every 1.0 m on a 13.7 m cylinder (about 14).
5. OI-431 F7: every concept image states the experiment that checked it and the drawing revision current then (from D-001's revision table by rule: the latest revision whose entry cites an experiment not later than the checking one), or "not recorded"; the page shows the current revision beside it, so an image not rechecked since is visible as such. Recorded as a standing rule.

Checks, fixed before running:
- R1 drawing: Rev EK passes D1 to D20 and the frame check; content changes only on D-001, D-003 or D-005 (register row of HOLD 151), D-006, D-201, D-400, D-700. Hold counts unchanged (164 / 67 / 97).
- R2 scene: validate_geo G1 to G6 zero for all three scenes; a new check G7 (every vessel: cylinder + 2 x head = overall within 0.005 m, and head = D / 4 within 0.005 m) passes on the new scenes and fails on a planted copy using 13.66 m; growth cylinders 13.67 m, commons 12.67 m. The browser acceptance accept_E329 passes.
- R3 images: every one of the 26 images carries a checked-in field (experiment and revision, or "not recorded"); three mappings checked by hand against D-001's table; EA-03's text names the ring count.
- R4 consistency after publishing: no current page, data file or unstruck ledger answer gives Rev EJ as the current set, apart from history; a planted line is flagged.
- Verdict: publish only if R1 to R3 pass. Reported either way.
