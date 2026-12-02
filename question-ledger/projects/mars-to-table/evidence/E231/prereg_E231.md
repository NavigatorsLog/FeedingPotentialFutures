# E-231 preregistration: corrected P10 restatement of the mass totals (replaces E-230)

AI safety gate not passed; human review required (DR-25). Written 2026-12-02 before running.

**Why.** The blind reviewer of packet P079 found two faults in E-230. I checked both against the record and both are confirmed.
- (1) It started from E-157's chain (201.0 / 208.6 t). The record had moved on through E-158 to E-181, which ends at Moon 201.2 t and Mars 209.1 t (Rev CX).
- (2) It removed the per-kilowatt power charge only at the P9 design power. That left the charge on the extra P10 kilowatts in the total, alongside the fixed DR-61 reactor fleet: about 1.2 t on the Moon.

**Disclosure.** From the reviewer's report I already expect a Moon total near 204 to 205 t. The script and rule are frozen before running.

**Instrument.** e231_run.py, hashed in FROZEN_HASHES_E231.txt.
- It starts from E-181's published totals and adds only the P10 differences:
  - the base system (E-213 O1 minus O0);
  - the old volume credit scaled by growing area;
  - the room lengthening (E-214);
  - the habitat and thermal losses scaled by design power;
  - the DR-61 power-share removal scaled by design power (the fix for fault 2) [CL].

**Controls and decoy.**
- C1: the starting totals read from E-181's results equal the published 201.2 and 209.1 t.
- C2: the same differences on E-230's old start, without the share scaling, reproduce E-230 (205.8 / 214.3 t) within 0.1 t.
- Decoy: E-213's 50%-grown option comes out below the E-181 start.

**Decision rule.** PASS only if C1, C2 and the decoy pass. Totals and each line are reported either way. E-230 is struck and points here.

**Limits.**
- Hardware added after E-181 (for example the mill purge, the thermal step, the standby condensate pumps and the dryer) was never costed into the chain; it is listed as missing, not added [CL].
- Desk restatement, maturity 1.
- The converters and battery packs are still stand-ins (HOLD 135).

**Independent unit.** One total. **Report either way.**
