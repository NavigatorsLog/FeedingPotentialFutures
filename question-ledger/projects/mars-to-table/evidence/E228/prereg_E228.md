# E-228 preregistration: late or failed resupply flights on the Moon (OI-306)

AI safety gate not passed; human review required (DR-25). Written 2026-12-01 before any run.

**Question.** How late can a Moon crew and food flight be before the 2.0 t Earth food reserve runs out, at full power and with one, two or three reactors down? And if the reserve will run out, by what day must the DR-52 extra flight be called, given its best documented 72-day lead (E-099, OI-199)?

**Instrument.** e228_sim.py and inputs_E228.json, hashed in FROZEN_HASHES_E228.txt before running. The grown-food model is E-220's, copied unchanged (cohort harvest lag, P10 light tiers from E-216, 2.0 t reserve, 15 crew, 1.8 kg Earth food per person-day, grown share 0.5449). The only addition: while a flight is late, the Earth half of the diet (12.29 kg/d) also comes from the reserve [CL].

**Controls and decoy.**
- C1: with no late-flight draw and no arrival, the run-out days must equal E-220's dynamic Moon results exactly (898, 314, 206, 185).
- C2: at full power the tolerated delay must match the hand calculation 2,000 kg / 12.29 kg/d = 162 days, within one day.
- Decoy: with the Earth-half draw switched off, full power must tolerate any delay (the draw is what the result measures).

**Decision rule.** The experiment is valid (PASS) only if C1, C2 and the decoy all pass; otherwise FAIL and no result is used. Results reported either way:
- R1 longest tolerated delay for each power state;
- R2 run-out day and reserve left at arrival for delays 0, 15, 30, 60 and 90 days;
- R3 for states where the reserve runs out with no flight, the latest day to call a 72-day extra flight (run-out day minus 72).

**Prediction, recorded before running [CL].** Full power tolerates about 160 days; one reactor out tolerates under 100 days; one left tolerates no delay worth planning on.

**Limits.** Failure on day 0 only; Earth stock exactly sized to the gap (an unknown that dominates the result: any margin in the shift's Earth stock adds directly to the tolerated delay); grown-food yield rule untested (TP-26, OI-280). Desk analysis, maturity 1.

**Independent unit.** One power state and delay. **Report either way.**
