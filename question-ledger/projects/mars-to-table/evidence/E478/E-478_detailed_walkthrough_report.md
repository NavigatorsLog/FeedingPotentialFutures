# E-478: a detailed 3D walkthrough of the Mars and Moon base

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. A picture of the drawings, not evidence that the design works.

## Plain-language summary

- **You can now walk through the base.** Four growth rooms with their racks, trays, crops and lights, the harvest robot at work, the tanks under the floor, the corridor, the galley, the stores, the waste loop, the Lookout, and the ground outside on both worlds.
- **Tap any part** to see what it does, its size, which drawing the size came from, and whether its place is on a drawing or is my choice.
- **All 114 sizes I measured in the running model match the record** within 1%, and nothing solid runs into anything else.
- **One rule failed, and it is a finding about the design:** ~~the racks hold 256 trays a room. The crop plan needs 259 in G1 and in G3. So G1 is three potato trays short and G3 is three wheat trays short.~~ **Corrected 2026-12-28 (E-482):** I counted from the wrong column. The racks as drawn are 7 places short in all, and Rev FT fixes that with four more bays at the far end of each room.
- **My rules missed something.** The first checked version put a harvest robot in all four rooms on Mars. The drawings give Mars one, in G1, shared by all four (D-415). I found it after the first pictures had gone out, fixed it, and added a rule for it.

## Against the old page

| | Old Mars page | New page |
|---|---|---|
| Kinds of part you can open | 25 records | 86 |
| Crops, lights, robot, galley, tanks, cabinets | none | drawn, with sizes |
| Sizes measured in the model against the record | not done this way | 114 of 114 within 1% |
| Walk, tour, tap a part | orbit and panels | all three, on a phone too |

The old page stays as the record view, and is still the only one for the Earth twin.

## Rules

| Rule | Result |
|---|---|
| W1 sizes within 1% | **Pass**, 114 of 114. First run: 104 of 110; the six wrong ones were fixed |
| W2 sources | **Pass.** Every part drawn has a source; every size marked "on record" was found as text on the sheet it names |
| W3 counts | **Fails on two crops.** 256 trays, 8 lifts, 4 shelves and 8 stations are right in every room; G1 potato and G3 wheat are 3 trays short (the limit was 2) |
| W4 fit | **Pass**, no overlaps. First run: three cabinets went 0.10 m through the corridor wall, because I had read the plan view (see below) |
| W5 honest places | **Pass.** Each panel says "as the drawing shows it", "chosen by Claude" or "by others" |
| W6 runs | **Pass.** No errors; at most 928,000 triangles and 486 draw calls on a desktop, 589,000 triangles on a phone. The draw calls leave out the shadow pass, which I had not said when I fixed the rule |
| W7 looks | **Pass, by my own eye only.** Every view looked at on a desktop and a phone screen size, not on a real phone |
| W8 decoys | **Pass.** A tray made 5% too long and a part with no source were both caught |
| W9 right parts on the right world (added, A1) | **Pass.** The version before the repair fails it with 33 faults |

**Predictions:** W4 would find a real clash or gap (right, below); the first version would be too heavy for a phone (right: 775,000 triangles, cut to 589,000); W1 to W3 would pass after fixes (wrong for W3: the shortfall is in the design).

## What building it showed about the drawings

1. ~~**G1 and G3 are three trays short.** 256 trays give 84.5 m2 against 85.3 m2 in the crop plan (E-340). It is under 2% of either crop, but the plan and the racks should agree. G4 has 17 empty places, so moving six trays there may be the fix (OI-577).~~ **Corrected (E-482):** 7 places short in all; see that report.
2. **D-206 shows the cabinets in two places.** Its section puts them where they fit, with the top corner at the wall. Its plan view draws them hard against the widest part of the wall, about 0.54 m further out, where they could not stand (added to OI-571).
3. **The two floors don't meet.** The corridor floor is 0.195 m above the room floors, so every room door needs a ramp or step. None is drawn. Carts and tray carries cross it (OI-578).
4. **Nobody has drawn the joint between the two halves of a room** (DR-39, OI-496). The walkthrough shows a plain ring there.
5. **G4's main ducts only just fit** between the upper racks: 0.02 m each side.
6. **No sheet gives the volume** of the nutrient or condensate tank, or the place of anything in the commons beyond the galley.

## Limits

- Plant shapes are illustrations. Only their heights come from the record, and only for wheat, potato, bean and peanut.
- Ground, colours, directions and the shapes of the reactors, landing pad and main radiators are for viewing only.
- The person in the picture is 1.75 m tall [CL]. Nobody has checked reach or comfort.
- No light, air or heat is calculated.
- Maturity 1: one build, checked by its builder.

## Files

prereg_E478.md, amendment_A1_E478.md, FROZEN_A1.txt, build_base.py, src/, build.sh, verify_E478.py, results_first_run.json, results_before_A1.json, W9_before.json, results_E478.json. Page: site/walkthrough/base.html.
