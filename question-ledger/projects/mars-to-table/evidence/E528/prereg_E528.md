# E-528: do the two views of the base show the same base?
Navigator's Log R&D. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Frozen 2026-12-29 22:32 PT. From Christopher, 2026-12-29 22:30, with eight phone screenshots: "We've got some inconsistencies."

**Why.** "How it is built" and "Outside" were made at different times from separate code. Each was checked against the sheets, never against the other.

**Not blind.** From his pictures and a first look at the code I already know these differ: beds and corridor stands (none in Outside), insulation (none in Outside), doors (blank discs in the build view), the racks and what is under the floor (blocks in the build view), gaps between soil bags, cables that seem to break, captions that ignore the soil switch, and five rooms against three with no word of why. The checks below are written to find those and any others.

## What I measure with
The live page, release E-525 (the control), and the changed page, both read by one script on a phone-sized and a desktop-sized screen, on Mars and the Moon: every part that can be seen, with its box and its triangles. States: Outside with the soil cut, removed and on; every build step. **The control must fail** on beds, stands, insulation, doors and racks, or the script is no good. **Decoy:** a copy of the new page with one bed moved 0.3 m must fail.

## Rules
- **R1, same parts.** Every fixed part of the first phase (beds, stands, shells, joints, insulation, the Moon's deck, hatches, necks, crossover, racks, floor, tanks, soil, cables, radiators) that is drawn in one view is in the other wherever it would be in sight, within 10 mm, in the same colour. A part left out of a view on purpose is named in its words.
- **R2, same as the sheets.** Beds 6.0 m wide (D-802), corridor belly 2.13 m up on stands (D-801), insulation 75 mm on Mars growth rooms and 50 mm on the commons and corridor (D-802), corridor joints at 8.7 and 17.4 m (D-801), a hatch in every doorway (D-404).
- **R3, soil has no holes.** Rays sent straight at the shells from outside, 20,000 a site: at most 0.5% may get through between bags, the Lookout's window left out [CL].
- **R4, cables run unbroken** from the reactors to the wall of the base: the top of each cable or its ridge stands 0.05 to 0.60 m out of the ground at every point drawn, with no jump [CL].
- **R5, true words.** Each caption is true in every state it can be shown in, and says how many rooms and corridor pieces are there.
- **R6, labels.** Each name dot lies within 0.3 m of the part it names, and the part is in sight from where the view opens.
- **R7, nothing lost.** Every earlier page check still passes inside the old limits (under 500 draw calls and 600,000 triangles on a phone).

## Limits known now
Only what is drawn is checked. Steps for the second phase (G3, G4 and the third corridor piece) have never been worked out, so no days can be given for them.
