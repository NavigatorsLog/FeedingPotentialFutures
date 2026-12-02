# E-229: the rest of OI-306 on the Moon (crop loss with a late flight, later failures, Earth food margin)

AI safety gate not passed; human review required (DR-25). 2026-12-02. Desk analysis, maturity 1.

**Plain-language summary.**
- **Crop loss and a late flight together:** losing the whole wheat crop and also having the next flight late is the worst combination. The 2.0 t reserve then covers a flight:
  - 107 days late with all reactors working;
  - 69 days late with one reactor out;
  - 26 days late with two out;
  - 1 day late with one left;
  - not at all with none left: it runs short even if the flight is on time.
- **Failure later in the gap:** a reactor failure later in the gap is easier, because less time remains before the flight. With one reactor left, a failure on day 160 of the gap still leaves room for a flight 97 days late. A failure on day 0 leaves only 15 days.
- **Extra Earth food per flight:** each extra day of Earth food a flight carries buys about one more day of delay at full power. It buys a little less once reactors are down.
- **Verdict:** all four model checks passed, so the result stands (PASS). Two of my four predictions were wrong.

**Preregistration.** prereg_E229.md, e229_sim.py and inputs_E229.json, hashed in FROZEN_HASHES_E229.txt before running. The grown-food lines are E-220's, unchanged. The late-flight rule is E-228's [CL]. Light tiers have the harvest robots on (DR-78), as E-228's review found.

**Checks.**
| Check | Expected | Result |
|---|---|---|
| C1: reproduce E-228 R1 (robots paused, no crop loss) | 162, 116, 54, 17, 7 | same (pass) |
| C2: reproduce E-220 (wheat use over gap; wheat loss plus one out) | 674 kg; 1,095.9 kg left | 674.4; 1,095.9 (pass) |
| C3: full power with wheat lost, hand figure (2,000 minus 674) / 12.29 | 107 days | 107 (pass) |
| Decoy: "lose" a crop that is not on the menu | same as no loss (109) | 109 (pass) |

**Results: days late the reserve covers** (-1 means short even with an on-time flight).
| Reactor state | Robots on, no crop loss | R1: wheat lost | R2: white potato lost |
|---|---|---|---|
| Full power | 162 | 107 | 124 |
| One out | 109 | 69 | 81 |
| Two out | 50 | 26 | 33 |
| One left | 15 | 1 | 5 |
| None left | 7 | -1 | -1 |

**R3: failure later in the gap** (robots on, no crop loss; days late covered).
| Failure on day | Full | One out | Two out | One left | None left |
|---|---|---|---|---|---|
| 0 | 162 | 109 | 50 | 15 | 7 |
| 57 | 162 | 120 | 72 | 44 | 38 |
| 114 | 162 | 130 | 95 | 74 | 69 |
| 160 | 162 | 139 | 113 | 97 | 94 |

**R4: extra Earth food per flight** (days late covered).
| Margin carried | Full | One out | Two out | One left | None left |
|---|---|---|---|---|---|
| 0 days | 162 | 109 | 50 | 15 | 7 |
| 14 days | 176 | 120 | 58 | 21 | 13 |
| 30 days | 192 | 133 | 68 | 29 | 13 |

**Verdict: PASS** (C1, C2, C3 and the decoy all pass).

**Predictions against results.**
- Wheat loss with one reactor out under 60 days: wrong (69).
- Wheat loss with one left short even on time: wrong, but only just (1 day).
- A later failure tolerates more: right.
- About one day of tolerance per margin day: right at full power, ~~less once reactors are down~~ less once reactors are down (a 30-day margin adds 30 days at full power, 24 with one out, 18 with two out, 14 with one left). With none left the reserve empties from the crop shortfall alone, so the margin stops helping after 13 days.

**What it means for the design [CL].** Day 0 is the worst time for a failure, so ~~E-228's figures stand as the planning case~~ the day-0 robots-on row stands as the planning case: 162, 109, 50 and 15 days (none left is not usable for planning; see Limits). ~~A crop loss on top of a reactor failure roughly halves the slack.~~ A wheat loss on top of a reactor failure cuts the slack by 34% at full power, 37% with one out, 48% with two out and 93% with one left (15 days to 1). A 30-day Earth food margin per flight would cost about 369 kg per flight (30 days at 12.29 kg/d). It would raise the one-reactor-out tolerance from 109 to 133 days and one-left from 15 to 29. Whether to carry it is a design choice for Christopher.

**Limits.**
- The light-yield rule is untested (TP-26, OI-280).
- None-left uses the harvest-lag rule, which fails in darkness (E-220), so those figures are optimistic.
- Crop loss and reactor failure are only tested on the same day.
- Moon only: Mars has no resupply plan in the record.

## Review notes (after blind review P077, 2026-12-02)

- Wording corrected above under strike-through (planning case, crop-loss effect, margin effect).
- The decoy proves little: a crop name not on the menu never reaches the crop-loss lines. C1, C2 and C3 carry the result.
- None-left figures are not for planning: with no light the reserve runs out on day 135 of the gap even with an on-time flight (E-228 review notes).
- DR-78 gives one-out crop light as about 84 to 88% on the earlier basis; the E-216 P10 tier used here is 80.8%.
- Decision since this run: DR-91 (Christopher, 2026-12-02) puts a 30-day Earth food margin on each Moon flight (R4 30-day row).
