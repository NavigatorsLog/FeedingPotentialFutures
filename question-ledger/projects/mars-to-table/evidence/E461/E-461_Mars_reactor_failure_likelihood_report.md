# E-461: how likely is a Mars stay the food reserve can't cover because reactors fail? (OI-559)

Date 2026-12-19. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## Plain-language summary

- **Two honest ways of estimating how often a reactor unit fails give answers about 1,300 times apart. So the true chance is unknown, somewhere in that span.**
- **NASA's design estimate for small surface reactors:** two of the four units failing during a Mars stay is about 1 in 4,000 to 1 in 2 million. The 2.0 t reserve (M4) then runs short about 1 in 14,000 to 1 in 10 million stays.
  - That estimate leaves out the reactor core, radiators, cables and electronics, so it is optimistic.
- **Every space reactor actually flown with a known run time (three, 1965 to 1988):** two of three stopped early. At that rate two units failing during a stay is likely (about 1 in 3 to near certain). Even M2's extra food runs short in about 1 in 55 stays at the low end to most stays at the middle.
  - Those were old satellite reactors of a different type, and there are only three of them.
- **For scale only:** NASA required the crew taxis to the space station to lose no more than 1 crew in 270 missions. The design estimate is far safer than that; the flight record is far worse.
- **What would settle it is running time on the real units.** Showing a unit fails rarely enough for M4 to sit at that 1-in-270 scale takes about 63 unit-years with no failures. Four Moon units would get there in about 16 years. The Moon base could prove the Mars power case. This last figure was worked out after the main run, as an extra.

## What was frozen (FROZEN_E461.txt, before the run)

- prereg_E461.md, inputs_E461.json (every value carries its source text; DR-136: PASS), run_E461.py.
- **Instrument:** the E-456 food model, imported unchanged, fed by two independent looks at the failure rate of one unit.
- **Independent unit:** one 514-day stay with 4 units, failures at a constant rate and never repaired.
- **Disclosure:** I read the sources before writing the rules. The rules were fixed before any probability was computed.

## Controls

| Check | Result |
|---|---|
| C1: both units out from day 0 reproduces E-456 (3,510 kg) | Pass |
| C2: a zero failure rate gives zero probability | Pass |
| C3: Monte Carlo share of 2+ failures matches the formula (rate B low) | Pass (within 2 points) |

## The two looks

| Look | Source | Failure rate per unit-year |
|---|---|---|
| A, design estimate | NASA Kilopower reliability analysis: end-of-life system reliability 95.38% to 99.80% (SRC-330), over 10 years [CL] | 0.0002 to 0.0047 |
| B, flight history | SNAP-10A stopped at 43 days (SRC-331); Kosmos 1818 ran 142 days of a one-year resource; Kosmos 1867 ran 342 days, counted as reaching its life [CL] (SRC-332): 2 failures in 527 unit-days | 1.39 (90% interval 0.25 to 4.36) |

## Results (per 514-day stay, 4 units)

| | Look A best | Look A worst | Look B low | Look B middle | Look B high |
|---|---|---|---|---|---|
| Two or more units fail | 4.8e-7 | 2.6e-4 | 0.34 | 0.99 | ~1 |
| M4 (2.0 t) runs short | 1.1e-7 to 1.3e-7 | 5.9e-5 to 6.9e-5 (1 in 14,000 to 17,000) | 0.12 to 0.14 | 0.89 to 0.91 | ~1 |
| M4 with collapse reserve (2.5 t) | 5e-8 to 7e-8 | 2.7e-5 to 3.5e-5 | 0.075 to 0.090 | 0.81 to 0.85 | ~1 |
| M2 (3.5 to 3.7 t) | 0 in 4,000 samples | 1.3e-7 to 3.3e-7 | 0.017 to 0.018 | 0.58 to 0.59 | ~1 |
| M2 with collapse reserve (4.0 to 4.2 t) | 0 | 7e-8 to 2.6e-7 | 0.009 to 0.010 | 0.42 to 0.46 | 0.99 |

Ranges run from robots paused to robots on. Scale reference: 1 in 270 = 0.0037 (SRC-333).

- **Rule (fixed before the run):** the looks differ by about 1,280 times, which is more than 100, so the record says the likelihood is **unknown within that span** and claims nothing stronger.
- **Predictions:**
  - P1 (look A under 1 in 10,000 for two out; look B above 1 in 2): wrong for look A. Its worst case is 1 in 3,800 (2.6e-4).
  - P2 (the looks differ by more than 1,000 times): right.

**Exploratory, after the run (not preregistered):**
- For M4 to sit at the 1-in-270 scale, each unit must fail no more than about once in 27 years (0.0365 a year).
- Showing that with 90% confidence and no failures takes about 63 unit-years of running, for example 4 Moon units for about 16 years.

## Limits

- **Look A is optimistic:** it is an early design estimate for a 10 kWe Kilopower system, not our 100 kWe units, and it leaves out the core, radiators, cables and power electronics.
- **Look B is pessimistic and thin:** three 1960s to 1980s satellite reactors (thermoelectric and thermionic, not Stirling), two failures, and SNAP-10A's failure was in the spacecraft's electrics.
- **Model simplifications:**
  - Failures are treated as independent and at a constant rate, with no repair.
  - Four units out is run with light 0, which understates the loss.
- **A shortfall is not loss of crew:** rationing and rescue aren't modelled, so 1 in 270 is a scale reference, not a pass mark [CL].

## What changes

- **OI-559:** likelihood stated as unknown within a 1,300-times span.
- **What would resolve it:** operating data from the actual units. The Moon units are the natural demonstration; about 63 unit-years without a failure would put M4 at the 1-in-270 scale.
- **Rescue timing** stays open in the same item.

AI safety gate not yet passed; human review required (DR-25).
