# E-269 development log

- Dev 1: setting the injector rate without naming its connection returned HTTP 400; setting the producer side returned HTTP 500 (array element type mismatch). Setting only the consumer side with ["CO2_Store"] works; the injector moves only what it gathers.
- Dev 2 (30 days, controller on): growth-room CO2 1,095 to 1,197 umol/mol; potato wet biomass 14 kg on 18.3 m2 at day 30; transpiration 4,298 L; CO2 store rose from 6,833 to 22,421 mol.
- Runner adapted from run_e268.py; not run before freezing.
