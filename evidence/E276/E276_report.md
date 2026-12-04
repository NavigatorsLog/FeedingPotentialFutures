# E-276 report: crop O2 return line at the design rate

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E276.md (05159a67), frozen before the runs with the runner, both configs, parameters and the E-275 results (FROZEN_HASHES_E276.txt).

**Verdict: FAIL, as preregistered** (every run). **Mechanism test T9: NOT CONFIRMED.**
- **The old 19.2 mol/h cap was binding:** at its cap in 30% of hours in the logged control run.
- **Removing it did not stop the oxygen crash.** One run still lost all 15 crew to lack of oxygen on day 192.
- **My E-275 explanation for the crash is withdrawn** (E-275 addendum A).

## In plain words
- **The crops' oxygen now reaches the store freely**, at its cap in only 1.7% of hours. But that was not what killed the crew.
- **Water decides almost everything:**
  - In one run the precursor crops used every drop before the crew arrived (0 litres of drinking water) and the crew died of thirst on day 3.
  - In the others the crew arrived with about 2,980 litres. Drinking water then hovered near 15 litres from day 60.
- **The oxygen loss has a simple cause.** The crops take up less CO2 than the crew and the residue burner make, so less oxygen comes back than is used. CO2 piles up in its store (about 370 mol a day), and oxygen falls until the crew suffocate.
- **The design already plans for this.** It supplies the extra oxygen by splitting water (E-193, IR-10) and plans make-up water of about 60 kg a day (C-290). The model has neither a make-up water supply nor water for the oxygen maker.

## Runs (P10, 132-day lead, precursor mode)
| Run | O2 line maximum | At cap (share of hours) | Water at arrival (potable / grey, L) | First death | Cause | Lowest O2 while alive | Grown share (safe measure) |
|---|---|---|---|---|---|---|---|
| B r1 | 46.9 | 1.7% | 0 / 1 | day 3 | thirst | 19.1 kPa | n/a (died before day 60) |
| B r2 | 46.9 | 1.7% | 2,983 / 0 | day 192 | lack of oxygen | 3.3 kPa | 20.1% |
| B r3 | 46.9 | 1.7% | 2,983 / 0 | day 226 | starvation | 15.9 kPa | 17.6% |
| K (logged control) | 19.2 | 30.5% | 2,118 / 0 | day 221 | starvation | 15.9 kPa | 16.6% |
| E-275 r1 to r3 | 19.2 | not logged | about 2,140 / 0 | days 192, 231, 192 | | | 16.6 to 20.3% |

**Timeline, B r2:**

| Mission day | Potable (L) | Grey (L) | Habitat O2 (kPa) | CO2 store (mol) |
|---|---|---|---|---|
| −131 | 9,996 | 21,703 | 19.2 | 7,048 |
| −60 | 16,964 | 0 | 19.2 | 11,214 |
| 0 | 2,983 | 0 | 19.2 | 4,985 |
| 60 | 18 | 0 | 18.3 | 8,168 |
| 150 | 16 | 0 | 17.0 | 42,433 |
| 185 | 14 | 0 | 8.4 | 55,303 |
| 191 | 14 | 0 | 4.0 | 56,772 |

**Run r1 precursor water:** potable plus grey went from 31,699 L to 0 by mission day −1.

## T9: NOT CONFIRMED
- **The cap was binding** (K: 30.5% of hours at the cap; at least 10% needed).
- **But habitat O2 fell below 16 kPa in two of three B runs** (3.3 and 15.9 kPa).

## H1 (frozen): the O2 line delays the first death: FALSE
B runs died on days 3, 192 and 226, against E-275's 192, 231 and 192.

## Rules
R2 and R5 passed in every run (CO2 at most 0.26 kPa while alive). R3' passed only in r1, which died on day 3. R4 passed only in r2. R1 failed in every run.

## Either way
- **One logged control run, three B runs.**
- **The CO2-surplus reading of the oxygen loss is an interpretation of the trace.** It matches E-193's desk finding that the food system alone is short of oxygen.
- **The precursor uses about 29,000 L of water in 132 days.** About 17,000 L fills the BioSim crop shelves. The rest is the same unexplained loss seen since E-269 (open).

## Next [CL]
**E-277: make-up water at the design figure,** a stand-in for Mars water supply (C-290, about 60 kg/d).
- It is added to the grey store from the precursor start and through the mission. It is labelled as an allowance.
- It also gives the backup oxygen maker the water the design assumes for IR-10.
- One change, three runs, against E-276.
