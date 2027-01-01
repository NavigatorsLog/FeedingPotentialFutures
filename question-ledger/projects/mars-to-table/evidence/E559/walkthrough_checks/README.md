# Checks of the finished 3D page (Rev GR)
2026-12-31. AI safety gate not yet passed; human review required (DR-25).

All checks ran on one build. After them one thing changed: ends.py found that the left rod of the "fire" sign in each growth room ended 33 mm below the ceiling. The rod is longer now. ends, water, lock and floats were run again on the last build; the others were not, because nothing else changed.

- ends.json: many pipes of the corridor "run through" CLP-SP. Those are their own clamps and bellows. Against Rev GQ nothing else is new.
- floats.json: what the program lists as loose is in a door, a belt of the thresher or the gate, or is a crumb of clay of size zero that the page does not draw.
- verify.json prints false for three of its nine rules, and did so in the last release too.
  - W1, sizes: 12 of the sizes it compares with are old. Later experiments changed the parts, the checker's list was not changed.
  - W3, number of trays: it counts six trays more than it expects in G2, G3 and G4. The crops on them match the plan.
  - W6, drawing calls: the limit was 500. The cut view from outside needs 709 on a desktop and 606 on a phone. The limits on triangles hold. This one is real: the page has grown past a limit I set.
- To do next: bring the checker's list up to date, and bring the drawing calls down.
