# E-448 preregistration: the food store's red level (DR-170, OI-554)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**What the channel measures:** the food cover ratio r = B / C.
- **B** is the on-site food the crew could eat if the farm stopped today and had to be replanted from seed. It counts all stores, minus the Earth food already scheduled for the rest of the stay. It includes any collapse reserve and any preserved grown food.
- **C** is the food needed to bridge a replant. C = 33 kg per person x share / 0.507 (E-444), scaled down by remaining stay / 132 d when fewer than 132 days of the stay remain [CL].

**Bands (fixed now) [CL]:**
- RED if r < 0.5.
- AMBER if 0.5 <= r < 1.0.
- GREEN if r >= 1.0.

**Report (DR-166, both ways):** for each tier at the start of a stay, B and the band with and without the collapse reserve, and with no preserved surplus.

**Scenario test (must match):**

| Case | Expected |
|---|---|
| Full design with the reserve, day 0 | GREEN |
| Full design without the reserve, no surplus | RED |
| Full design without the reserve, preserved surplus equal to 60% of C | AMBER |
| Full design with half the reserve eaten | AMBER |
| Late in the stay (40 days left) with 0.2 t on hand | GREEN, because C shrinks to 40/132 of its size |

**Control:** C at full share and 15 crew must equal 495 kg (E-444).

**Overlap check (report as it lands):** the existing 2.0 t Moon reserve (DR-36) is a separate store sized for partial crop loss, not total collapse. State whether the collapse reserve is in addition to it or part of it. That is Christopher's call.
