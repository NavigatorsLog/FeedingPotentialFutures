# E-481: where the crossover tunnels can really go

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. A check of the drawings and a search on the model. Nothing is redrawn yet.

## Plain-language summary

- **The second way out of every room is blocked as drawn.** The three crossover tunnels are the emergency exits between neighbouring rooms. All six ends open onto a rack, a handoff shelf, a bin or the digester.
- **When it matters:** if the corridor outside a room's own door is on fire, the crossover is the only way out. The first fire study (E-061) already showed this: with the second connector alone, 5 of 15 single-fire cases leave a room with no route. Until the tunnels move, those five fall back on sheltering in the room, which holds four crew for about 16 hours (E-376).
- **There is a clear place for each one,** farther along the wall and 13 to 14 m from the room's main hatch.
- **It costs 20 of 1,024 tray places, about 2%.** ~~With the six trays already missing in G1 and G3 and the 17 empty places in G4, the crop plan would be nine trays short.~~ **Corrected 2026-12-28 (E-482):** the plan would be 27 places short; the nine came from the wrong column. That needs a fix in the crop plan or the racks before anything is redrawn (OI-579).
- **The hatch there can be small:** 0.76 by 1.22 m, a recognized aircraft emergency exit size. It is for escape only.

## Result

| Tunnel | In the way as drawn | Clear place | Cost |
|---|---|---|---|
| XO-01, C1 to G2 | C1: digester. G2: produce bin, handoff shelf, rack | 4.91 m past the middle of C1, 4.41 m past the middle of G2 | 4 trays in G2. In C1 the mushroom room, thermal step and nitrifier move 0.05 to 0.25 m and a dining table 0.30 m. This is the only place that passes |
| XO-02, G2 to G4 | shelf and rack at both ends | 5.63 m past the middle of both | 4 trays in G2, 4 in G4 |
| XO-03, G1 to G3 | shelf and rack at both ends | 5.63 m past the middle of both | 4 trays in G1, 4 in G3 |

## Rules

| Rule | Result |
|---|---|
| X0 as drawn | 6 of 6 ends blocked |
| X1 straight wall, clear of the bolted joint | Pass |
| X2 clear at both ends | Pass after an amendment: my first script let only two commons items move, though the rule allowed all of them, and found no place for XO-01 |
| X3 far from the main hatch | Pass: 13.0 to 14.3 m; the building code's half-diagonal is 9.0 to 9.4 m |
| X4 size | 0.76 x 1.22 m. The smaller 0.61 m decoy fails for a crew member with a breathing set |
| X5 cost | 20 places, 2.0%; the plan needs ~~1,013~~ 1,031 (E-482) and 1,004 would be left |
| X6 escape time | Pass by a simple bound: 23.7 min becomes at most 24.0; the limit is 30 |

**Prediction:** two bays and four trays at each growth-room end, and small moves in C1: right.

## Which way those hatches open [CL]

Into the room, at both ends. In a leaking room the tunnel's air then pushes the door open for you, so no jack is needed. The tunnel holds only about 3 m3 of air and works like a small airlock: shut the first hatch, even out the pressure with the valve, then open the second.

## Limits

- The blocked ends were half seen before the rules were written, so X0 is a confirmation.
- The model's shelves, bins and commons machines partly stand where I put them. The racks and the tunnels are where D-400 draws them, and those alone block five of the six ends.
- Not checked: a 1.6 m tunnel through each side wall as a pressure vessel, the ducts and pipes behind the racks, frames every metre, a timed drill, a stretcher (it can't make the turn; a person would be dragged).

Files: prereg_E481.md, room_solids.json, run_E481.py, amendment A1, both results. Exit sizes: 14 CFR 25.807 (SRC-359).
