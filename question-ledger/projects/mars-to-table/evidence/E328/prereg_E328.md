# E-328 preregistration: Moon structures walkthrough (DR-102, OI-423)

Date 2026-12-08. Written before any code. Plan by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## What is built
walkthrough/structures.html?site=moon, built only from E-327's reviewed records (structures_moon.json), with E-324's drawing rules. Moon specifics fixed now:
- The vessels and spine are drawn at D-400's printed sizes and layout (M01). Nothing is drawn inside them, because the Moon records hold only the outer arrangement; the page links to the Mars base and modules 1 and 2 for the inside.
- The regolith cover (75 g/cm2, thickness not printed) is a dashed outline labelled so. The Lookout room and window are drawn at the far head of C1 with the -10 to 12 degree field in the panel.
- Reactors at 3.06 km and the pad at 2,000 m from the base centre, bearings illustrative; the emergency radiator drawn at 144 m2 (the top of the printed range), position illustrative; the CO2 buffer as a marker in C1.
- The dust lock at the spine's habitat end (HT-SP-01): 1.6 m long, 2.2 m across. The habitat beyond it is an empty labelled box; the connection between lock and habitat (not drawn on the sheets) is a dashed line.

## Checks (headless Chrome, file://)
- A1 traceability both ways.
- A2 sizes within 0.02 m: vessels 7.70 outside, growth 17.52 and commons 16.52 overall, spine 3.44 and 26.1, bay pitch 8.70; dust lock 1.6 long and 2.2 across.
- A3 distances from the base centre: reactors 3.06 km, pad 2.0 km, within 1%.
- A4 status on every panel; illustrative placements labelled; partner volumes empty.
- A5 decoy: the validator rejects a scene with the dust lock 3.6 m long and an object with no record.
- A6 regression: the Mars and Earth twin pages (E-324, E-326 checks) and modules 1 and 2 (E-322).
- A7 no console errors on all three sites at 1280 and 390 px.
- PASS only if all pass. Reported either way; at most two attempts.
