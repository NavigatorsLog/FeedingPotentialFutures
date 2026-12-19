# E-440 preregistration: T0 crew-absent automation and off-site monitoring with a crew go/no-go (DR-165, OI-553)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## Part 1, automation
**Routes for each hands-on event:**
- **W, remote water-start:** sowing from seed cassettes loaded during a crew stay. This has heritage: Veggie starts germination by adding water.
- **H, crew hands:** done only on days crew are present.
- **T, teleoperated arm from Earth:** Moon only; no plant-harvest heritage, so it is flagged unproven.

**Search:** for every run start day (crew-cycle offset; day 0 must be a crew day), plan the schedule so that every H event falls on a crew day:
- **Zone S, speed-cycled Apogee:** harvest any day from 14 to 28 days after flowering. Harvest and cassette loading are H. Drying, chilling and the water-start sowing are automated: W, plus a dryer and chiller in the cassette [CL, unproven].
- **Zone F, full maturity:** harvest at 75 to 90 days, held at most 7 days.
- **Zone L, lettuce:** harvest at 28 ± 3 days (H). Resowing is W.

**R1:** report the best start offset with W and H only: generations completed (G2 seed harvested by day 135), F harvested yes or no, and lettuce harvests.

**R2:** compare with the E-439 full schedule (2 generations, 1 F, 4 lettuce). Anything lost is what T, or continuous presence, would buy back.

## Part 2, off-site monitoring and the crew go/no-go
**Classifier (fixed now):**
- Each channel is GREEN, AMBER or RED against fixed limits.
- The overall state is RED if any channel is RED, otherwise AMBER if any is AMBER.
- **UNKNOWN** if the newest data are older than 24 h, or the link is in a planned blackout. UNKNOWN is never treated as GREEN.
- A channel that is perfectly flat for 24 h (a stuck sensor) is AMBER.

**Scenario test, six synthetic telemetry sets:**

| Scenario | Expected state |
|---|---|
| Healthy | GREEN |
| Leak of 15% a day | RED |
| Nutrient pump stopped | RED |
| Lights failed | RED |
| Stuck CO2 sensor | AMBER |
| **Decoy:** perfect-looking values with the last data 5 days old | UNKNOWN |

The rule is that all six match their expected states, else the classifier FAILS and is fixed before release.

**Crew go/no-go rule (any tier that crew will rely on for food):**
- **GO** only if the state was GREEN on every day of the last 14 days [CL] and a camera view of the canopy was checked by the ground team.
- Otherwise: **NO-GO, or GO with a collapse reserve** aboard. The reserve is enough Earth food to cover replanting from seed on arrival, 33 kg per person (E-047).
- T0 is research only, so its state never gates a launch. It is logged and reported.
