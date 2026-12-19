# E-440: T0 crew-absent automation, off-site monitoring and the crew go/no-go

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-165. Christopher, 2026-12-18 18:39: "Automate T0's crew-absent days the B-D. It will need to be able to be monitored off site as well so we dont land a crew on the moon with a collapsed food system and no plan"

**Instrument:** prereg_E440.md, inputs_E440.json and run_E440.py, frozen in FROZEN_E440.txt before running. DR-136 inputs rule: PASS.

## Plain-language summary
- **No robot arm is needed if T0 starts on the right day.**
  - Sowing can happen remotely: seed is loaded into cassettes while crew are there, and the ground adds water later. NASA's Veggie already starts seeds by adding water.
  - Harvests are timed to land on crew days. Wheat can be picked any day from 2 to 4 weeks after flowering, and lettuce within 3 days of ready, which gives enough slack.
  - Started on day 3 to 8 or 15 to 27 of a crew stay, a run keeps everything E-439 promised: 2 generations, the full-ripeness harvest and 4 lettuce harvests.
  - Started in the first 3 days of a stay, it loses both generations. Started on days 9 to 14, it loses the full-ripeness harvest.
- **One new piece of kit is unproven:** a seed cassette that dries and chills seed on its own before the ground waters it. It needs a bench test before anyone relies on it.
- **Everything T0 does can be watched from Earth.** A fixed rule turns the data into GREEN, AMBER, RED or UNKNOWN. Old or missing data is never read as fine. It passed all six test cases, including a decoy: perfect-looking numbers that were five days old.
- **No crew lands on a food system in an unknown state without a plan.** Crew launch normally only if the food system was GREEN on every one of the last 14 days and the ground has looked at the plants on camera. Otherwise it is no-go, or go with a collapse reserve: enough Earth food to replant from seed on arrival. That is 33 kg per person, 0.13 t for 4 crew or 0.50 t for 15.

## Part 1: automation (R1, R2)
| Start day in the crew stay | Seed generations | Full-maturity harvest | Lettuce harvests |
|---|---|---|---|
| 0 to 2 | 0 | yes | 4 to 5 |
| 3 to 8 | 2 | yes | 4 |
| 9 to 14 | 2 | no | 4 |
| 15 to 27 | 2 | yes | 4 |

**Best case**, start on day 3 of a stay:
- G1 seed is harvested on day 53, 28 days after flowering, which gives full viability (SRC-276).
- G2 seed is harvested on day 109.
- Full-maturity wheat is harvested on day 75.
- Lettuce is harvested on days 53, 78, 109 and 134.
- All hands-on events fall on crew days. Nothing is lost against E-439 (R2).

| Event | Route | Heritage |
|---|---|---|
| Sowing (all zones) | Remote water-start from cassettes loaded in a stay | Veggie water-start germination (SRC-279) |
| Seed drying and chilling | Automatic dryer and chiller inside the seed cassette [CL] | **None found: needs a bench test** |
| Harvests | Crew hands, timed into stays | Veggie and APH crew harvests |
| Backup | Teleoperated arm from Earth (Moon only) | Rover teleoperation planned (SRC-257); none for plants |

## Part 2: off-site monitoring
**Channels sent to Earth:** chamber CO2, O2, temperature, leak rate, nutrient pump flow, light level, daily canopy images, and data age.

**Rule, fixed and tested:**
- RED if any channel is outside its red limit.
- AMBER if any channel is outside its green band, or flat for 24 h (a stuck sensor).
- UNKNOWN if the newest data are older than 24 h or the link is in a planned blackout.
- Limits are in results_E440.json [CL].

| Scenario | Expected | Got |
|---|---|---|
| Healthy | GREEN | GREEN |
| Leak rising to 15% a day | RED | RED |
| Nutrient pump stopped | RED | RED |
| Lights failed | RED | RED |
| Stuck CO2 sensor | AMBER | AMBER |
| Decoy: healthy-looking but 5 days old | UNKNOWN | UNKNOWN |

All six matched: PASS.

**Moon vs Mars:**
- On the Moon, data arrive within seconds and the ground can act daily.
- On Mars, delay is up to 21 to 23 minutes one way, and conjunction blacks out the link for about 13 to 21 days (SRC-268). The system must run itself through those days, and its state is UNKNOWN until the link returns.

## The crew go/no-go (new standing rule, DR-165)
- **GO:** the food system was GREEN on every day of the last 14 days [CL] and the ground team has checked the canopy images.
- **Otherwise: NO-GO, or GO with the collapse reserve aboard.** The reserve is Earth food to cover replanting from seed on arrival: 33 kg per person (E-047), 0.13 t for 4 crew, 0.50 t for 15.
- **Mars:** the decision has to be made before departure, since aborts can take months (E-435).
- T0 is research only: its state is reported, and it never gates a launch.

## Limits
- The schedule uses Apogee's flowering time measured at 23 C under continuous light. A slower crop would shift the harvest windows.
- The alternating 28-day stay pattern is Claude's reading [CL].
- The classifier's limits are Claude's choice [CL] and are untested on real hardware.
- The collapse reserve covers only the replant gap modelled in E-047.
- Maturity 1.
