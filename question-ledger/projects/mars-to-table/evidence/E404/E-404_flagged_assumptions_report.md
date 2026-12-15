# E-404 report: the five flagged assumptions (OI-537), and the new rule (DR-136)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-15. Preregistration prereg_E404.md, frozen with inputs_E404.json and run_E404.py in FROZEN_E404.txt before the arithmetic ran. The sources were looked up before freezing.

## In plain language
- **The rule is in force.** From E-404 on, every input number lives in a sources file with its source. A checker (tools/check_inputs_rule.py) fails a release that breaks this. The assumption audit (tools/assumption_audit.py) now runs each release. E-404 itself passes.
- **Two numbers check out:** commons lighting and robot power.
- **One doesn't matter:** even ten times slower, the tray train stays far under its limit.
- **One could break something:** if the commons fan has to push air through a stiff catalyst, its power could roughly double. That would run the commons emergency feeder past its continuous rating. We need the catalyst's pressure drop.
- **The big one is the crew figure.** The "0.20 crew" turned out not to be the number used. What E-023 actually used is 2 to 6 crew in the growth rooms at once, and that is a choice, so it should become a stated operating limit. Behind it sits a much bigger question. The design budgets 33.6 hours a week of plant care for 355 m2. The one real space-analogue greenhouse we can compare with, EDEN ISS in Antarctica, needed 18 to 24 times more per square metre. At EDEN ISS's rate our crops would take 600 to 800 hours a week, as much as the whole crew of 15 works.

## Results
| | Assumption | Check | Grade |
|---|---|---|---|
| A1 | Crew in the growth rooms at once: 2, 4, 6 (E-023) | An operating choice, not a fact. The plant-care hours behind it: ours 0.095 h per m2 per week; EDEN ISS 1.7 to 2.2 (3 to 4 h a day) | **Replace with a rule** (OI-539); crew time **OPEN** (OI-539) |
| A2 | Commons lighting, 120 lm/W, utilisation 0.6 (E-177) | 120 lm/W sits inside the federal minimum for troffers (120 to 140); worst case adds 0.27 kW to a normal load | **CONFIRMED** |
| A3 | Commons fan: 500 Pa, efficiency 0.5 (E-177) | Efficiency is inside the 0.45 to 0.65 band for small fans, but the pressure drop is unsourced. At 1,000 Pa and 0.45 the fan takes 2.05 kW, and the essential feeder draws about 14.7 A, over 12 A (80% of its 15 A breaker). It flips once the drop passes about 805 Pa | **OPEN** (OI-540) |
| A4 | Robot active power 200 W (E-017) | Battery 1.63 kWh over 8 to 10 h gives 163 to 204 W on average | **CONFIRMED** |
| A5 | Tray train times (E-141) | Ten times slower: duty 0.9%, limit 10% | **BOUNDED** |

Control: the script reproduced E-177's lighting (0.61 kW) and fan (0.92 kW) loads exactly. PASS.

## Why A1 matters
- **Not a like-for-like comparison:** EDEN ISS was a small research greenhouse run by hand, with experiments and record-keeping included.
- **A gap this size is still not noise:** our crew-time figure depends on automation and scale doing 18 to 24 times better than the only measured analogue.
- **What depends on it:** E-017's automation case, the crew workload, and how many people can be caught in the growth rooms by a solar storm.
- **How to settle it:** a sourced crew-time budget per task, or TP-29's shakedown timing the real work on the Earth bench.

## First release audit under the rule
The standing positive control (the 50 L/m2 tray water) still ranks 6th.

The new top entries are mostly E-400 and E-401's own Claude choices, which the rule now makes visible on purpose:
- E-400's pump head
- E-401's 50 L/m2 target, which still traces back to the simulation number, though E-401 shows 47.4 L/m2 is needed
- E-400's tray body mass, already OI-533

## Limits
A1's grade is a judgement, not arithmetic. The EDEN ISS area (about 12.5 m2) is an approximate figure. The 80% continuous rating is common practice, not a cited code clause.

## Sources
- SRC-201 DLR 2018, First harvest in the Antarctic greenhouse EDEN ISS (three to four hours a day); Zeidler et al. 2021, Crew time and workload in the EDEN ISS greenhouse in Antarctica, Life Sciences in Space Research.
- SRC-202 US DOE FEMP, Purchasing energy-efficient commercial and industrial LED luminaires; DOE CALiPER snapshot on LED troffers.
- SRC-203 HPAC Engineering, Fan efficiency metrics (AMCA).
- SRC-204 Mobile Industrial Robots, MiR1350 specifications; Robotics 24/7 launch article.
