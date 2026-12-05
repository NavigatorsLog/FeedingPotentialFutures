# E-281 development log

AI safety gate not passed; human review required (DR-25).

1. Probe (dev_probe.py, 132 d precursor plus 3 mission days): O2_Store is about 44,000 mol and rising, and O2_To_Habitat delivers its full 16.4 mol/h, so oxygen supply is not short. The residue oxidizer takes 8.5 mol/h from the same store. VCCR air in minus out is 0.08 mol/h (mostly CO2 removed). The habitat dehumidifier was idle. Crew records carry O2Consumed.
2. The E-280 slide as a flow: about 0.244 mol/h.
3. Catalog search for a habitat O2 setpoint: none recorded as a number. The constraints are the 16 to 23 kPa rule and E-192's 35.0% trip. The 19.0 kPa setpoint is chosen [CL].
4. Dev controller run (30 mission days): habitat O2 held at 19.02 kPa, maximum 33.97%, crew O2 use 16.64 mol/h, O2 store rising about 720 mol/day. Added reporting of growth-room O2 and the day the store fills.
5. Preregistration frozen; three confirmatory runs launched.
