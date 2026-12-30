# E-527: where the pipes run, how the water gets back, and rails a person can hold
Navigator's Log R&D. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Frozen 2026-12-29 22:29 PT. Open items OI-617 and OI-618, from Christopher's screenshots of 2026-12-29.

**Why.** Our sheets say what joins what (D-300, D-320) but not where a pipe runs. The 3D model shows plant-food lines going up to the trays and nothing bringing the water back. The corridor handrails came from no standard.

**Not blind.** While reading I noticed that the model's first plant-food main is 56 mm across for up to 8.3 L/s, which looks too small, that its rails stand 50 mm off the wall at 1.02 m, and that no drain is drawn. I expect all three to fail.

## What I measure with
The live model's own list of pipes (release E-525); flows from E-490 (4.4, 8.27, 6.61 and 4.53 L/s for G1 to G4); tube sizes and rules of D-301 (at most 1.2 m/s in pumped lines; drains half full at the drawn fall, on the Moon); rough-pipe sums (Manning for drains, with speed going as the square root of gravity; Darcy for pumped lines). **Control:** the drain sum must give back D-301's own 1 1/2 in line, 0.024, 0.039 and 0.069 L/s for a 1 in tube at 1% half full on the Moon, Mars and Earth, within 10%. **Decoy:** drains sized for Earth must fail on the Moon.

## Rules
- **P1.** Every pumped plant-food line in every room at most 1.2 m/s, with one pump carrying the whole room.
- **P2.** Pump power, lift and friction together, inside the 2.14 kW of E-386 at every site.
- **D1.** Every tray's water has a way back to TK-NS-Gn by gravity alone, no pipe more than half full, on the Moon.
- **D2.** The drains fit: no clash with panels, tanks, beams, ducts, walkways or trays being lifted out, and they enter the tank above its normal level.
- **H1.** Corridor rails: gap to the wall at least 57 mm (NASA gloved hand, partial gravity; OSHA), at least 100 mm free each side of a grip, grip length at least 150 mm, top 76 to 97 cm above the floor (OSHA), and they hold 1,370 N (NASA, a person swinging or falling in partial gravity) at mid-span with 1.25 on yield and 2.0 on breaking [CL factors, NASA practice for parts not load tested].
- **H2.** A hold within 305 mm of each corridor hatch opening, both sides (NASA, egress).
- **S.** After the change, all page checks pass inside the old limits (under 500 draw calls and 600,000 triangles on a phone), and the sheet is drawn from the same list the model uses.

## Limits known now
Suited-hand numbers are for work outside; inside, a bare hand needs less (38 mm). No flow test. Drips, gutters and root mats can clog. Where a rail's bracket meets a frame of the shell needs the shell's own drawing.
