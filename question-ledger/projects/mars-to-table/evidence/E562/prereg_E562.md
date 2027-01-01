# E-562: what holds the pipes, gutters and ducts of a growth room, and can they move when it gets cold?

Written 2027-01-01, before any hold was placed or any sum was run. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## Why
OI-642: the 3D model shows half a kilometre of pipe in every growth room with nothing that holds it. OI-425: nobody has worked out what heat and cold do to the pipes of the rooms. E-558 did both for the corridor.

**Seen before this was written** (so it is no prediction): the room's own cooling pipes are drawn 52 mm thick in every room. D-321 and E-529 make them 38.1 mm with 13 mm of foam in G1 and G2 (64 mm) and 57.2 mm with foam in G3 and G4 (83 mm). Two of them lie 80 mm apart. Rule 1 is there because of this.

## What I measure with
The lines of the live 3D model, every one with its path (dump_lines.py on the page of Rev GS), and the list of routes of D-303. The frame program of E-558 (frame.py) for weight, heat and cold, unchanged but for its list of walls, which a room does not have. A judge that measures every new piece as a solid against the triangles of the model, and against every other new piece, in all four rooms.

**Two ways to hold a pipe**
- **H, hard:** every clamp grips.
- **G, guided:** every line has one clamp that grips; all others hold it sideways and let it slide.

The simpler one, H, is taken if it passes everything. Otherwise G.

## Rules
1. **True size.** Every line is in the model at the size its sheet gives, foam included, and still touches nothing. Lines that don't fit get another way.
2. **Close enough.** A hold at least every 1.0 to 3.5 m by size (maker's table), drains every 1.05 m. A free end is at most half a span from the last hold. Every gutter has a hook at both ends. A drip hose hangs free for at most 0.30 m.
3. **On something firm:** rack post, rack arm or shelf edge, floor beam, floor post, the cross bars of the water panels, or a frame of the shell. Not on a tank, a tray, a duct, a cable tray or another pipe.
4. **Weight.** Full of water on the Earth twin a pipe sags at most 5 mm between holds and stays under the code's stress.
5. **Drains still run.** Between two holds a drain keeps at least half of its drawn fall at every place, full of water, on the Earth twin. (On the Moon and Mars it sags less.)
6. **Heat and cold.** Stress range at most 172 MPa in all three cases, and no hold is pushed or pulled by more than 500 N [CL].
7. **Room.** 5 mm to everything else, with robot, lifts, rows of trays, cabinet doors and people in every position. The ways of people stay free to 2.03 m.
8. **What must come out can come out:** no hold crosses in front of a tray, a pump, a filter or a water panel on its way out. Trays by rule 7; for pumps, filter and panels a box above each, as far as the floor.
9. **Reported, no rule:** weight; the lowest frequency of every span against 48 Hz of a pump; the pull on a hold at 6 g at launch with the pipe empty; how cold a room may get before rule 6 fails.

**Planted faults:** a hold taken out where the span then is longest; a bracket in the way of a row of trays; one hold of a collector set 15 mm too low.

## What I expect
P1. Way H fails rule 6 on the collectors by more than ten times. P2. Way G passes. P3. 250 to 450 holds in a room, 25 to 60 kg. P4. In G3 and G4 the cooling pipes need another way; in G1 and G2 they fit as drawn. P5. At least one pipe has nothing firm within reach and needs a rail of its own. P6. The tightest fall is that of the collectors of the wall racks.
