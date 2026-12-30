# E-524: does the walkthrough work under a thumb, and does anything float?
Navigator's Log R&D. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Frozen 2026-12-29 18:48 PT.

Christopher, 2026-12-29 18:45, on his phone: the yellow handrails float, and "Open the hatch" does nothing at any door.

**Not blind.** Before this was written I had read the page's code: the button has no tap handler at all, only the E key opens a hatch; and the handrails in the corridor hang about half a metre from the wall. I also know why my checks missed both: the hatch check pressed the key, and the floating check counts any loose piece as attached if it carries the shell's name.

## Rules
- T1 On an emulated phone, with taps only, every one of the 10 hatches opens when "Open the hatch" is tapped, from both sides where a person can stand.
- T2 Every other control on the page that is shown on a phone changes something when tapped: places, rooms, sites, walk, tour and its three buttons, names, night, soil, the build steps, the parts list, the close buttons.
- T3 No piece floats, in any room, the corridor or outside, when only the shell itself counts as an anchor: a piece named after the shell must be at least 1 m long in two directions to count [CL].
- T4 The checks of E-523 still pass: 1,023 trays, sizes, page load, walk, robot.
- Control: the version now online (Rev GC, E-518) must fail T1 at every hatch and T3 in the corridor.
Reported either way. Emulated phone, not his; a real thumb on a real phone is the last word.
