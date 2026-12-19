# E-461 preregistration (OI-559): how likely is a Mars stay that the food reserve cannot cover because reactors fail?
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before the run. Disclosure: sources were read before this was written; the rules below were fixed before any probability was computed.

**Instrument:** two independent looks at the failure rate of one reactor unit, fed into the E-456 food model, unchanged.
- **Look A (design estimate):** NASA's Kilopower reliability analysis, end-of-life system reliability 95.38% to 99.80%, spread over 10 years at a constant rate.
- **Look B (flight history):** every space reactor with a sourced run time (SNAP-10A, Kosmos 1818, Kosmos 1867): 2 failures in 527 unit-days, with an exact 90% Poisson interval.

**Independent unit:** one 514-day Mars stay with 4 units, failures independent at a constant rate and never repaired (FSP is not built for repair, E-456).

**Method:**
- R1: probability that two or more units fail during the stay.
- R2: probability that the reserve runs short, for M4 (2.0 t, 2.5 t with the collapse reserve) and M2 (3.5 to 3.7 t, 4.0 to 4.2 t). This is the R1 probability times the share of simulated two-or-more-failure stays whose shortfall exceeds the budget. Failure times are drawn exactly, given that at least two fall inside the stay.
- Four out is run with light 0 on the day-by-day model, which understates the loss (crops die); flagged.

**Controls:**
- C1: the model reproduces E-456 (both units out from day 0 uses 3,510 kg to departure, paused).
- C2: a rate of 0 gives probability 0.
- C3: the Monte Carlo share of at least two failures matches the binomial formula within 2 points at a mid rate.

**Rules:**
- Results are stated for each look separately. If the looks differ by more than 100 times, the record says the likelihood is unknown within that span and claims nothing stronger (maturity gate).
- 1 in 270 per stay is shown only as a scale reference [CL].

**Predictions:**
- P1: look A gives below 1 in 10,000 per stay for two out; look B gives above 1 in 2.
- P2: the looks differ by more than 1,000 times.
