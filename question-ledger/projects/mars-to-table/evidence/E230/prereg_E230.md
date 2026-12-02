# E-230 preregistration: P10 restatement of the Moon and Mars mass totals (OI-270, step 1)

AI safety gate not passed; human review required (DR-25). Written 2026-12-02 before running.

**Disclosure.** Before writing this I worked the Moon figure roughly by hand while reading the inputs (about 205.7 t). The script and the decision rule are frozen before the run.

**Question.** The published totals are on the old crop plan: Moon 201.0 t and Mars 208.6 t of launch-equivalent mass (ESM), from the P9 crop plan (E-157). What are they on the current P10 plan?

**Instrument.** e230_run.py, hashed in FROZEN_HASHES_E230.txt before running. It uses E-157's chain unchanged:
- the base system;
- plus the DR-44 vessels;
- plus the rack tier;
- plus the E-156 power hardware and losses;
- minus the power-system charge, plus the DR-61 reactor fleet, minus the power-loss charge.

Three inputs change:
- the base becomes E-213 option O1 (P10);
- the vessels add E-214's lengthening (+0.33 t);
- the DR-44 credit for the old volume charge scales with growing area, and power losses scale with P10 design power (283.4 kW against 267.8 kW) [CL].

**Controls and decoy.**
- C1: with the P9 inputs the chain must give exactly 201.0 and 208.6 t (E-157).
- Decoy: E-213's 50%-grown option must come out below the P9 totals, since it has less growing area.

**Decision rule.** Valid (PASS) only if C1 and the decoy pass. The P10 totals, the change from P9 and the change in each line are reported either way. If the change exceeds 5%, flag it to Christopher [CL].

**Not in scope [CL].**
- DR-91's 30-day Earth food margin (about 369 kg per Moon crew flight) is food carried, not system mass. It sits outside the ESM boundary and is reported as a separate logistics line.
- A full line-item register (boundary, source, maturity, uncertainty and owner for every mass line) remains OI-270's main task.

**Limits.**
- Desk restatement, maturity 1.
- The power hardware is not re-sized for P10; only its losses are scaled.
- Switchboard weights are stand-ins (E-156).

**Independent unit.** One total. **Report either way.**
