# E-558, amendment A3 (written after the judge had refused the first layouts)

Written 2026-12-31. The rules stay the same. The instruments had flaws, found by looking at why things were refused or passed:

1. **Thirteen lines were never checked for touching.** Their path in the model holds the same point twice, a length of zero, and the distance to the line itself came out as "not a number", so that everything near them was taken for the line itself. The placer, the rack search and the judge all had this. Repaired in all of them, and in the frame program, whose own check still gives the same four numbers.
2. **The judge took the 24 nearest points of the model**, which could all belong to the pipe that is held. What a piece holds or stands on is now taken out first.
3. **Distances between sampled points** can miss a thin foot that runs through a thin tube. The judge now measures the true distance of every model point to the box or ring.
4. **Pieces on the edge of two slices** of the corridor were left out. The judge now counts the pieces it has judged, and that number must be the number of pieces.
5. **The lock at the habitat door** has a hull and a floor of its own (part DL-M-01); a foot may stand on them. A foot may also stand on the plate round a room's door, and a 12.7 mm tube may hang under a cable tray.
6. **The placer** now tries every clamp as the solids that will be drawn, with all doors in all positions. A rack post stood in the way of the door of G1 and was moved. Places that the judge refuses are taken away and the placer starts again, until nothing is refused.
7. **Low points of the fire pipes under the ceiling.** They dip 15 cm where they pass under a branch duct, 2.2 m above the floor, out of reach. Rule 7 allows a line to be blown empty from a place a hand reaches: the ends of the fire pipes get cocks at hand height. The judge takes the lines so served from the layout's own list.

AI safety gate not yet passed; human review required (DR-25).
