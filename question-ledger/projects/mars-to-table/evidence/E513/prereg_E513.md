# E-513: is the 3D walkthrough sound? Floating parts, flicker, and a robot that passes through things
Written 2026-12-29, about 09:50 PT, before the measuring tools were written. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Why.** Christopher, 2026-12-29 09:38, with nine phone pictures and a recording: "I see some floating objects. The robot harvester phases through some structures. There is pretty intense flicker ... Looks like it has to do with the lights." **Seen before this plan:** his pictures and recording, and the code. In them: the arm goes through the seeder's green bar and through white duct outlets; its cable ends in mid-air; gas bottles, extinguisher and kit hang free; the white tops of the light fixtures lie in the same plane as the dark top of the rack, so the phone draws one or the other from frame to frame.

**What is measured:** the running model's own triangles, not the numbers it was built from.
- **F1, floating.** All drawn surfaces are put on a 15 mm grid. Every connected lump bigger than 5 cm must join the room's shell or floor (outside: the ground). Crew, plants and light beams are left out. Rule: no loose lump in any growth room, the commons, the corridor or outside.
- **F2, flicker.** Two flat faces that point the same way, lie within 3 mm of each other, overlap by 20 cm2 or more and have different materials. Faces covered by something else within 20 mm do not count. Rule: none.
- **F3, the robot.** The robot runs its whole 34 s round in steps of 0.1 s, on the Moon's plan with a robot in every room. No point of the bridge, carriage, arm, tool or tray may be more than 15 mm inside anything that stands still. Allowed: the tray resting on the shelf or station it is set down on, to 15 mm.
- **F4, the recording.** The view he recorded, with the camera moved 2 mm between pictures: the share of picture points that jump by more than 18 of 255 and back. Rule: at least ten times less than in the released version.

**Decoy:** the released version must fail F1 to F4, and F1 and F3 must name the parts in his pictures.
**What I will do with it.** Fix the drawing where the drawing is wrong. Where the clash is in the design itself, say so, fix it on the sheets and open an item.
**My guess:** the flicker has one cause in all rooms. The arm needs a real design change, because a stiff arm 1.6 m long cannot rise under a duct at 2.8 m.
