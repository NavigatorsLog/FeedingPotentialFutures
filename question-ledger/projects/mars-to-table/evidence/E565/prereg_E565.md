# E-565: do the escape lamps still light every way out? (OI-649)
2027-01-01. AI safety gate not yet passed; human review required (DR-25). [CL] = Claude's choice. Written and hashed before the lamps are moved.

## Where this starts
E-547 chose 93 escape lamps so that every way out keeps the light rule in every space by itself. Since then the base got clamps, cable trays, lamp water and more, and nobody ran the sums again until E-564. That run had a mistake: it added the height of the corridor floor twice, so the corridor lamps hung above the ordinary lamps and the corridor looked dark. OI-649 and the report of E-564 say so, and that part is wrong. Run again at the true height (`light565.py`), on the model of Rev GV: the commons, the cellar, G2 and two of the three corridor stretches pass. **Known before I start:** in G3 and G4 two lamps each, beside the hatch lane, sit 1 cm over a clamp of E-562 and light nothing; in G1 a spot goes dark if one certain lamp is dead, because of the pipes of E-564; in the corridor's first stretch one point has no light.

## What I measure with
- **Light:** `light565.py`, rays in the walkthrough page itself, rules and sums of E-547.
- **Second program:** `ray565.py`, rays against the triangles written out from the page, with another ray tracer (Embree). It also does the search for places. So the page's own rays are the judge of what the search finds.
- **Fit:** `fit565.py`, exact distances of every moved lamp.

## Rules
1. **Light, every space by itself, Mars and Moon:** on average at least 10.8 lux, nowhere less than 1.1, most to least at most 40 to 1, and at least 0.55 anywhere with any one lamp dead.
2. **Both programs agree:** the same verdict for every space, averages within 5%.
3. **A lamp hangs on something and is free:** it touches what holds it, and keeps 10 mm from everything else; its lowest part is at least 2.2 m up; it stands in nobody's way (people, robot, lifts as in E-561).
4. **It can be reached** by both people of E-563.
5. **As few changes as possible:** lamps that do their work stay where they are. First move, then add.
6. **Nothing else breaks:** page tests as for Rev GV.

**Control:** the spaces that pass now must still pass with the same numbers. **Planted:** a lamp back over the clamp in G3; the corridor lamps 0.195 m too high (my own mistake). Both must fail in both programs.

## What I expect
P1 G3 and G4 pass after two lamps in each move by less than 0.3 m. P2 G1 passes with one lamp moved, none added. P3 the corridor point is hidden by something at the edge of the way and needs one lamp moved. P4 at most 95 lamps in the end.

## After this
The light check joins the page tests that run before every release, so this cannot stay unseen again. OI-649 and the report of E-564 are corrected whichever way this comes out.
