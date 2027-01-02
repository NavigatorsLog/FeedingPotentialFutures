# E-566: is everything that the sheets put in the commons in the 3D model, and can a person work on it?
2027-01-01. AI safety gate not yet passed; human review required (DR-25). [CL] = Claude's choice. Written and hashed before the list is judged and before any place is chosen.

## Where this starts
OI-642 asks what holds the pipes and cables of the commons and the cellar. Before anything can be held it has to be there. A first look shows that it is not: most machines have no cable, and the sheets of the waste loop (D-500, D-501) name machines that the 3D model does not have. **Known before I start:** the scrubber, the screw press, the ash tank, the catalyst and the extraction fan are missing; the nitrifier stands right in front of the burner's door; nobody can get past the two to the digester; the ducts of the cooking hood and the mill run up into the vault and end there, while D-500 sends that air back into the room.

Three pieces of work follow from it: this one (machines, pipes, ducts), then the cables of the commons, then what holds all of it.

## What I measure with
- `list566.py`: every tag with -C1 on the 80 sheets, each put in a class by hand before the model is asked (`classes_E566.json`), then looked up in the model by program.
- `pack566.py`: a search for places on the floor.
- `fit566.py`: exact distances in the finished model.
- The reach programs of E-563, the way programs of E-525, E-531 and E-537, the page tests.

## What I choose between
How the digester corner gets its missing machines:
- **L1** in the space it has now (1.62 m along the room);
- **L2** the corner grows toward the corridor, food racks there go to the back row of the cellar;
- **L3** the two tanks (nitrifier, ash tank) go under the floor, the rest stays up.

The first in this order that passes. L2 and L3 take the smallest growth, in steps of 0.05 m.

## Rules
1. **Complete.** Every machine, pipe, duct and vent in the list is in the model under its tag. Every line begins at what feeds it and ends at what it serves, within 5 mm.
2. **Fits.** 10 mm free of everything else (9.8), nothing floats, doors open all the way, the main way stays 0.96 m wide.
3. **Room to work.** In front of each machine's working side a free place of 0.69 x 0.69 m (squatting, FAA guide), reached from the main way by a path at least 0.66 m wide (E-537). Handles, lids and valves within reach of both people of E-563.
4. **Air around the digester.** EN-C1-03 is a box close around BR-C1 and its gas pipes. With the 60 m3 an hour of FN-C1-02 its air changes at least 12 times an hour (NFPA 820). The biggest gas flow on D-501 leaking into it stays under a quarter of what can burn.
5. **Flame arrestor** at most 50 pipe diameters from the burner (EN ISO 16852).
6. **Vents.** Each relief goes outside by its own line with a shut-off inside (D-620 note 4).
7. **Food.** 42.44 m3 still fit inside, boxes 0.5 m from a nozzle (E-537).
8. **Floor.** Beams, rings, posts and sag within the limits of E-537 with the new loads.
9. Weight goes into the register; loads that are new go on the sheets with what switches them off.
10. **Nothing else breaks:** page tests as for Rev GW, the escape light among them (DR-244).

**Controls:** the list must find the 24 machines that E-536 knew were there. **Planted:** a tag taken out of the list; the nitrifier where it stands today (must fail rule 3); a relief that ends in the room (must fail rule 6); an arrestor behind the scrubber as D-500 has it, if the pipe is longer than rule 5 allows.

## What I expect
P1 at least 12 machines or vessels are missing. P2 L1 fails for lack of floor, L2 passes with 0.9 to 1.3 m. P3 the box around the digester has 3 to 5 m3 of air. P4 the flame arrestor has to move. P5 0.5 to 1.0 t with water. P6 the floor holds on Moon and Mars, the Earth twin needs something more.
