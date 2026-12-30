# E-525: does every pipe end at something, and is every walkway clear?
Navigator's Log R&D. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Frozen 2026-12-29 21:02 PT.

Christopher, 2026-12-29 21:00, two phone screenshots of G1 on Mars: a blue, an orange and a teal pipe stick up through the floor behind the fans and stop in the air.

**Not blind.** Before this was written I had read the code: the three pipes stop 0.13 m short of the cooling unit, in the walkway at the far end, and at their lower ends the two cooling pipes start between the two pumps and join neither. The floating check (E-524) passes them because they go through the floor. D-320 has two separate cooling loops a room, A and B; the model shows one.

## Rules
- **P1** Every pipe ends at something: over the last 150 mm, its skin comes within 30 mm of another part. The floor plate does not count, because a pipe can go through it. Open by design, and listed before the run: water taps and spouts (HW-C1, SAN-C1, HWS-C1).
- **P1b** Every other thin round piece (up to 60 mm radius, at least 200 mm long) ends at something, the floor counted. Whatever fails is looked at one by one.
- **P2** Nothing stands in a walkway: in the strips where a person can walk (the page's own list), no part between 20 mm and 2.0 m above the floor. Left out: hatch doors and their frames, the moving robot, people, leaves.
- **P3** The pipes under the floor match the sheets: loops A and B each run from their own coil section through their own pump (D-320), and condensate runs from the coil to its tank and on to the nutrient tank (D-300).
- **P4** The checks of E-524 still pass: taps, floating, sizes, page load under 500, trays, robot.
- **Control:** the version now online must fail P1 at these three pipe tops and P2 at the far end of every growth room.
- **Decoy:** a pipe cut 100 mm short, put in on purpose, must be caught.
Reported either way. Whatever else P1 to P2 finds in any room, the corridor or outside is fixed or listed.
