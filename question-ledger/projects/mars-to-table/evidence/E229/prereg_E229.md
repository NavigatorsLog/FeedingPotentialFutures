# E-229 preregistration: the rest of OI-306 on the Moon

AI safety gate not passed; human review required (DR-25). Written 2026-12-02 before any run.

**Question.** OI-306 still lists three gaps after E-228:
- crop failure combined with a late flight;
- a reactor failure later in the gap;
- the Earth food margin each shift carries.

How late can the next flight be in each case, by reactor state?

**Instrument.** e229_sim.py and inputs_E229.json, hashed in FROZEN_HASHES_E229.txt before running.
- The grown-food lines are E-220's run(), unchanged.
- The late-flight rule is E-228's, with a margin added: the Earth stock lasts the gap plus a margin.
- Light tiers have the harvest robots on (E-216 avg_high), as E-228's review found the plan does.
- A failure on day t is modelled as a shorter remaining gap.

**Controls and decoy.**
- C1: with no crop loss and the robots-paused tiers, the tolerated delays equal E-228's R1 (162, 116, 54, 17, 7).
- C2: with no late-flight draw, the wheat loss uses 674 kg over the gap and wheat loss with one out leaves 1,095.9 kg (E-220 R3, R4), each within 1.
- C3: at full power with wheat lost, the tolerated delay matches the hand figure (2,000 minus wheat use) / 12.29, within 1 day.
- Decoy: "losing" a crop name that is not on the menu gives exactly the no-loss result.

**Decision rule.** Valid (PASS) only if C1, C2, C3 and the decoy pass; otherwise FAIL and no result is used. Results are reported either way:
- R1: tolerated delay with the worst crop (wheat) lost on day 0, by reactor state.
- R2: the same with white potato (second worst) lost.
- R3: tolerated delay when the reactor failure comes on day 0, 57, 114 or 160 of the gap.
- R4: tolerated delay when each shift carries 0, 14 or 30 days of extra Earth food.

**Prediction, recorded before running [CL].**
- Wheat loss with one reactor out tolerates under 60 days.
- Wheat loss with one left is short even on time.
- A later failure tolerates more delay.
- Each margin day adds about one day of tolerance.

**Limits.**
- Crop loss and reactor failure are both on day 0 unless stated.
- The light-yield rule is untested (TP-26, OI-280).
- None-left uses the harvest-lag rule, which E-220 says fails in darkness.
- Desk analysis, maturity 1.
- The Moon only.

**Independent unit.** One case. **Report either way.**
