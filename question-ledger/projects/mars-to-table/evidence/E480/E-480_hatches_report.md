# E-480: how the hatches open, close, latch and seal

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Hand calculations and a model, no hardware. Not for construction.

## Plain-language summary

- **How does a hatch open? By hand, mechanically.** One lever on each face, joined through the door. Electricity runs only the display, the alarms and the release that lets the habitat hatch (HT-SP-01) swing shut. With the power out, every hatch still works.
- **Swinging the lever down does three things in order:** it opens a round valve so the air pressure evens out, pulls back five bolts, and works a small jack that eases the door off its seal. Then the door pulls open. Let go, and a spring shuts it and the bolts snap home.
- **The hard case is leaving a leaking room.** Corridor air then presses on the door with about 2,100 N, roughly 210 kg. Nobody could pull that. With the valve and the jack, the lever needs 47 to 55 N, about the weight of a 5 kg bag on Earth.
- **The opening is 1.02 m wide and 2.03 m high.** It is the smallest size tried that passes a building-code escape door, a stretcher and a repair crew in pressure suits.
- **The walkthrough was wrong, and Christopher was right.** The corridor wall and the room ends had no openings, so you walked through metal. That is fixed. You now open each hatch yourself, and a shut hatch stops you.
- **Nothing here has been built or pushed by a person.** The forces rest on assumed friction. A mock-up with a force gauge comes first (OI-580).

## The hatch [CL]

| Part | Choice | Why |
|---|---|---|
| Type | Hinged plug door on the corridor side (as D-400 says) | Corridor air presses it onto its seal if the room leaks |
| Opening | 1.02 x 2.032 m | Smallest of seven sizes that passes everything on the list below |
| Door | 1.08 x 2.09 m, 61 mm thick, about 84 kg | Ribbed aluminium. A flat plate would weigh about 131 kg |
| Lever | 0.65 m, swings 160 degrees: 60 for valve and bolts, 100 for the jack | 47 N at 56.5 kPa, 55 N at 66.2 kPa; limit 58 N |
| Jack | pushes the latch edge out 110 mm | Shorter strokes leave too much air pressure on the door |
| Bolts | five sprung bolts on the latch side, five fixed hooks on the hinge side | If the corridor loses its air, they hold about 165 kN, 16.5 kN each |
| Closer | spring, 12 N m, with a damper | Shuts in 6.6 to 9.5 s on a floor 1 degree out of level, in all three gravities |
| Squeeze grip | must be squeezed before the lever moves | NASA asks for two separate actions to unlatch |
| Window, gauge | 0.22 m glass, and a dial that needs no power, on both faces | NASA asks for a real window and prefers a gauge that isn't electronic |
| Grips | a bar beside the lever on both sides | On the Moon a light person can push only about 42 N before their shoes slip |
| Place | at the room end of a short neck, 1.27 m in radius, hinged 0.11 m out from the frame | An open door then leaves 1.88 m of corridor clear. Flush with the corridor wall it would leave 1.33 m |
| Step (OI-578) | ramp of 1 in 8, 1.56 m long, inside the room | Takes up the 0.195 m between the floors and ends 0.8 m before the racks |

**A size must pass:** an upright person and the escape width in the building code, a crew member with a breathing set, a stretcher with two carriers turning into the corridor, a tray tote, a 0.6 x 0.9 m cart, and a repair crew in pressure suits (NASA tested 40 by 60 inches).

## Rules

| Rule | Result |
|---|---|
| H0 control | **Pass.** 2.22 kPa for the old 0.20 m valve (on record 2.3 to 2.4) and 0.93 for 0.25 m (0.96), inside the 5% allowed |
| H1 opening | **Pass:** 1.02 x 2.032 m. The planning value 0.80 m fails on four items. The 2.20 m decoy doesn't fit the wall |
| H2 way past | **Pass**, for both layouts |
| H3 leaving a leaking room | **Failed as first fixed.** No stroke up to 40 mm was enough. Passes with 110 mm and a longer lever (amendments A1, A2) |
| H4 everyday use | **Pass:** 37 N on the lever, 16 to 23 N on the door |
| H5 closes itself | **Pass:** 12 N m is the weakest spring that does |
| H6 shutting out a corridor leak | **Failed at first, passes with A1.** Control: with the valve shut the lever would need 1,745 N, so it can't be done |
| H7 holds the other way | **Pass:** 61 MPa in the skins (limit 138), 34 MPa in the bolts (limit 100) |
| H8 time | **Pass on estimates:** 27 s on an ordinary day, 42 s in a leak; the limit is 60 |
| H9 no power | **Pass** |
| N1 to N5 layout | **Pass** after a correction (A4). A hinge pin at the frame fails, as it should |

**Sliding, "Star Trek" door:** fails. It needs power or a second, hand-worked drive. Its pocket would run into power board ESB-01. Air pressure doesn't seat it, so its bolts would have to carry the full 165 kN both ways. A hinged door with a motor works, but it still needs the lever, the valve and the jack for a dead base, so the motor adds parts and takes none away.

## What went wrong on the way

- **My first guess for the jack, 15 to 25 mm, was wrong by a factor of five.** The rule caught it.
- **The first passing design passed by 0.3 N.** I made the lever longer instead of accepting that.
- **I turned the door's thickness the wrong way in the layout script.** I found it while building the model. The open door would have stood in its own doorway and cut the clear width to 0.91 m. Moving the hinge out by 0.11 m fixes it.
- **If the linkage loses half the effort instead of 40%,** the lever needs 56 N at the lower cabin pressure (passes) and 66 N at the higher one (fails).

## The walkthrough's doors

| Rule | Result |
|---|---|
| Control: the version released as E-478 | **Fails, as it must:** 604 crossings of drawn surfaces (hatch, corridor wall, room end caps, a power board) |
| P1 nothing solid is crossed | **Pass:** none, on a route through every room, both corridor hatches and the Lookout, and on eight random wanders |
| P2 the door is open first | **Pass:** 15 of 15 crossings with the door at 90 degrees |
| P3 the leaf swings free | **Pass:** all ten hatches. It first caught the Lookout door cutting its dome, and the far corridor hatch hidden behind a wall |
| P4 a shut door stops you, P5 it closes again | **Pass** |
| P6 sizes | **Pass:** every hatch's opening and leaf within 1% |
| E-478's own rules | **Pass**, except the tray count, which fails for the same design reason as before (OI-577) |

The test route and the random wanders were extended while I was fixing the model. The pass rules were not changed. People step out of the way, so they are left out of the test. Two fan coils hung in front of doors and were moved; their places were my choice.

## Still open

- A mock-up: force gauge, seal leak in both directions, bolts, closer, pinch points, real times, in gloves and with full hands (OI-580).
- The corridor has facing openings 2.54 m across in a tube 3.44 m across, at two places. A pressure-vessel engineer has to design the reinforcement (OI-581).
- Window glass, fire rating and seal material (OI-150, OI-113).
- The hatch drawing itself, with Rev FT (OI-113).
- The crossover tunnels open onto racks where they are drawn: see E-481.

## Sources read

NASA-STD-3001 Vol 2 section 8.4 (SRC-355); NASA OCHMO-HB-004 Rev A tables 16 to 18, crew strength (SRC-356); NFPA 101 and IBC door rules as quoted by trade pages (SRC-357); NASA ICES-2025-294, suited hatch size (SRC-358). SRC-355 and SRC-356 were read through a page reader, not page by page. Files: prereg_E480.md, inputs_E480.json, run_E480.py, layout_E480.py, amendments A1 to A4, prereg_walk_E480.md, walk_check_E480.py, all results including the failed first runs.
