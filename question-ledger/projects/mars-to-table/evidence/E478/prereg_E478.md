# E-478 preregistration: a detailed 3D walkthrough built from the records (Christopher, 2026-12-28 14:55)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed 2026-12-28 before any model code was written; the drawings had been read for sizes.

- **The ask:** "The 3D walkthrough visuals need a serious upgrade. We have the information to model far more than what is currently showing."
- **Baseline (fair comparison):** the current pages. The Mars page draws 135 plain objects from 25 records, with no crops, lights, harvest cell, galley, tanks or cabinets.
- **What is built:** the Mars and Moon base in one model you can orbit, walk through or be led through: four growth rooms with their real racks, trays, crops, lights and harvest cell, the underfloor tanks, the spine with its cabinets, the commons with the galley as drawn, and the ground outside. The Earth twin keeps its current page for now.

## Rules
| Rule | Pass |
|---|---|
| W1 Sizes | every size tagged "printed" and measured in the running model is within 1% of the record |
| W2 Sources | every part you can tap has a source; every size tagged "printed" is found as text on the sheet or record it names |
| W3 Counts | trays per room 256 (192 lower, 64 upper); each crop within 2 trays of the crop plan (E-340); 8 elevators, 4 shelves, 8 stations per room |
| W4 Fit | solid parts in the same room do not overlap. Any clash that comes from the drawings is reported as a finding, not hidden |
| W5 Honest places | a part whose size is printed but whose place is not says so in its panel |
| W6 Runs | no errors; under 1.5 million triangles and 500 draw calls at desktop detail, under 600,000 triangles at phone detail |
| W7 Looks | every fixed view is looked at on a desktop and a phone screen: nothing floating, cut off or unreadable |
| W8 Decoys | a planted wrong size and a planted part with no source are both caught |

- **Reported whichever way it lands.** The old pages stay as the record view until this one passes.
- **Predictions [CL]:** W1 to W3 pass after fixes; W4 finds at least one real clash or gap in the drawings; the first version is too heavy for a phone.
- **Not covered:** nobody has checked the model by hand; crop shapes are illustrations, not measurements; no lighting or airflow physics.
