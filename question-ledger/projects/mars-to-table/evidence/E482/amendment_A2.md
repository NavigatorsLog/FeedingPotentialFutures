# E-482 amendment A2: does moving wheat into G4 overload G4? (written after A1, before any load was computed)
AI safety gate not yet passed; human review required (DR-25). 2026-12-28. The room tables on D-200, D-205, D-310, D-311, D-321 were read first.

- **Why:** the plan that fits puts at least 14 more places of wheat in G4. G4 already sizes the fans and the coil. The first preregistration did not list this. It should have.
- **Plan checked [CL]:** as A1, with one tidy-up: the last single tray of sweet potato in G1 also goes to G2, one more peanut to G3, one more wheat to G4. G1 259, G2 256, G3 260, G4 256 of 260, 256, 260, 260. It must still pass C1, C2 and C4 or the A1 plan is used.
- **Method:** each crop's light, heat, water and oxygen per lit m2 stays as in E-340. A room's load moves with its crop area. One place is 0.350 m2; crops keep their exact planned total area. Non-light loads scale with the room's light (E-340's split), air flow with heat to air, fan power with the cube of flow for the same ducts, duct area as drawn.

| Rule | Pass, every room | Source |
|---|---|---|
| L0 control | today's plan gives today's printed light, air, fan and duty numbers within 1% | D-200, D-311, D-321 |
| L1 wires | peak current at most 80% of the breaker, breaker at most the wire's rating in thin air | D-205 |
| L2 fans | running load within the essential allowance as drawn; canopy air 0.2 to 0.7 m/s; ducts at most 25% of the room section | E-188 |
| L3 cooling | exchanger at least 1.2 times the half-loop peak, as drawn. If not, that item is resized and listed | D-321 |
| L4 plant total | total light, heat, water and oxygen change by less than 0.5% | conservation |
| L5 decoy | 30% more wheat in G4 must fail at least one of L1 to L3 | |

- Anything that fails is listed for the drawing revision as "resize", with the size needed. A failure of L1 or L2 sends the plan back.
- **Prediction [CL]:** wires and fans pass; the G4 exchanger misses 1.2 times by a little and needs about 6% more area.
