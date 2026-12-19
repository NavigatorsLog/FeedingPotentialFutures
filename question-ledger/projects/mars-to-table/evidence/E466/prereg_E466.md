# E-466 and E-467 preregistration (DR-184): ready cargo kit contents; loss of one Mars cargo landing
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before the run.

## E-466: ready cargo kit contents
- **Question:** what goes in the ready cargo kit (DR-183), and how heavy is it?
- **Instrument:** masses already in the record: seed and culture kit 0.05 t [CL]; spare power chain 0.3 to 1.41 t (E-456); one full set of base spares 1.24 to 1.56 t (E-233); food for a stranded crew from the next ship's landing to the next departure window (514 d), full diet in Earth food = 12.29 kg/d / (1 - crop share 0.42 to 0.45) [CL]. Each module tagged CROP, BASE or BOUNDARY (DR-156).
- **Rule (completeness):** every failure in the record that the base cannot recover on site before the next crew lands has a module; a failure the record shows is repaired on site gets none.
- **Control C1:** module masses reproduce their sources. **Decoy D1:** heater-out (E-417, repaired on site in hours) must get no module.
- **Prediction P1:** the kit without stranded-crew food is 1.6 to 3.0 t; the stranded-crew food alone is over 10 t.

## E-467: loss of one Mars cargo landing
- **Question:** what happens if one cargo landing fails, under three arrangements: A1 cargo flies in the crew's own window; A2 it flies one window ahead and is confirmed landed before the crew launches; A3 A2 with the ready kit split over two landers.
- **Instrument:** the DR-183 timing (next help lands 780 days after a loss in the crew's window; a pre-deployed cargo lands about 505 days before the crew launches), the reserve options (M4 2.0 to 2.5 t, M2 3.5 to 4.2 t) drawn at 12.29 kg/d, and the E-456 repair limits (248 to 330 d).
- **Cases:** lost stay food, lost spares or spare power chain, lost ready kit.
- **Pass rule:** an arrangement passes if no single lost landing leaves a crew on Mars without food to the next help, or without a spare power chain within the E-456 repair limit.
- **Control C2:** the reserve days at 12.29 kg/d reproduce E-457's 162 to 163 d for 2.0 t.
- **Prediction P2:** A1 fails (a lost stay-food landing leaves the crew short before the stay ends with every reserve option); A2 passes for stay cargo because a loss is known before launch; the ready kit passes only under A3.
- **Reported either way;** both reserve options (DR-176).
