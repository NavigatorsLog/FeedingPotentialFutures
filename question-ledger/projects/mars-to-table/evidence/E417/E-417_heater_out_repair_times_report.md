# E-417: heater-out repair cases and times on Mars (OI-548, DR-146, DR-147)

AI safety gate not yet passed; human review required (DR-25).

Date 2026-12-17. Preregistration prereg_E417.md frozen before any search (FROZEN_E417.txt); inputs and script hashed before the run.

## Plain-language summary
- **By the rule fixed before the run, the answer is 75 mm.** The longest repair is swapping a gas tank outside, at about 5.1 hours. Add the 2-hour margin and it is 7.1 hours, longer than the coldest room's 6.7-hour hold at 50 mm. It is shorter than the 10.1 hours 75 mm gives, so 100 mm is not needed.
- **The verdict is thin and rests on my guesses.** Of the 5.1 hours, only the outside-access part (about 1.1 hours) and the prebreathe (about 20 minutes) come from NASA sources. The tank-swap time (2 hours), diagnosis, wake-up and checks are my estimates [CL]. With every step at its high end, even 100 mm would be needed (9.5 h + 2 h > 10.1 h).
- **Without the tank case, 50 mm would pass.** The next-longest repairs (a pilot light or igniter, or a regulator or valve, both outside) are about 4.1 hours, and 4.1 + 2 = 6.1 hours, inside the 6.7-hour hold.
- **So there is a lighter way out than more insulation (found after the run, not part of the rule).** Each heater already has two tanks, A and B. An automatic changeover that switches to B when A runs low, with a gas-level gauge read from inside, would mean running out of gas never needs an emergency trip outside. If that holds, the tank case drops out and 50 mm passes. That is a design change, not a result, and it needs your decision. 75 mm costs about 4.6 to 5.0 t per base.
- **What decides "heater out":** most heater faults need someone to go outside, because the burner, tanks and valves sit outside the shell (D-340). That trip outside is most of every repair.

## Results against the rules
| Check | Result |
|---|---|
| C1 control: reproduce the coldest-room holds | 6.74 h (50 mm), 10.12 h (75 mm): PASS |
| D1 decoy: room power lost, heater working | excluded by the case filter: PASS |
| H1 pilot or igniter (outside) | 1.82 / 4.12 / 7.51 h |
| H2 gas-line part (outside) | 1.82 / 4.12 / 7.51 h |
| H3 gas tank swap or refill (outside) | 2.33 / **5.12** / 9.51 h |
| H4 heat loop inside | 1.6 / 3.5 / 7.0 h |
| H5 flue blocked (outside) | 1.57 / 3.62 / 6.51 h |
| H6 planned heater service | excluded by a proposed operating rule: never service the heater while room power is down |
| **Rule:** longest central + 2 h = 7.12 h | above 6.74 h and below 10.12 h: **75 mm** |
| Same test on the high estimates (9.51 h + 2 h) | 100 mm (reported, not the rule) |

## How each outside repair adds up (central)
| Step | Hours | Basis |
|---|---|---|
| Diagnose | 0.5 | [CL] |
| Crew woken, EVA pair assigned | 0.25 | [CL] |
| Prebreathe | 0.33 | NASA validated a 20-minute prebreathe for the 56.5 kPa, 34% O2 cabin (SRC-219); planetary range 0 to 30 min (SRC-218) |
| Get outside | 0.79 | Half of NASA's 95-minute airlock overhead per EVA (SRC-220); suitport-airlock 57 min, airlock with gas saving 121 min [half taken, CL] |
| Suit checks | 0.5 | [CL]; may overlap the line above (conservative) |
| Walk to the module end | 0.25 | [CL] |
| Fix | 1.0 part swap; 2.0 tank | [CL] |
| Check heat is flowing | 0.5 | [CL] |

## Limits
- Maturity 1. Most step times are Claude's estimates [CL], listed in inputs_E417.json.
- How crew get outside on Mars is not set by this food-system design. NASA's lunar habitat access study stands in for it.
- The two-person EVA rule, night-time and dust storms are not modelled. Each could lengthen any outside case.

## Options for Christopher
| Option | Mass | What it needs |
|---|---|---|
| A. 75 mm aerogel, as the rule says | +4.6 to 5.0 t per base | Drawing change to D-400 and D-340 |
| B. Automatic A-to-B tank changeover with a gas gauge read inside, keep 50 mm [CL] | small (a changeover regulator and a gauge per heater; not yet sized) | A re-run of this rule with H3 as a planned refill, not an emergency; still 50 mm only if no other case exceeds 4.74 h |
| C. Both | +4.6 to 5.0 t | The largest margin |

## Sources
- SRC-218 NASA Exploration Atmospheres prebreathe overview (NTRS 20220011152): planetary prebreathe 0:00 to 0:30 at 8.2 psi, 34% O2.
- SRC-219 Garbino et al., development and approval of a planetary EVA prebreathe protocol (NTRS 20230015380): 20-minute prebreathe before each simulated EVA.
- SRC-220 Evaluating EVA access options for a lunar surface habitat (NTRS 20230002484): EVA overhead per EVA by access type.
- E-401, D-340, DR-146.
