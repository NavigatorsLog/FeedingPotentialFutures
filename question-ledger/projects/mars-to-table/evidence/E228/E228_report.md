# E-228: late or failed resupply flights on the Moon (OI-306)

AI safety gate not passed; human review required (DR-25). 2026-12-01. Desk analysis, maturity 1.

**Plain-language summary.** If a Moon crew and food flight is late, the crew keep eating the Earth half of their diet from the 2.0 t reserve. With all reactors working, that reserve covers a flight up to 162 days late. With one reactor out it covers 116 days; two out, 54 days; one left, only 17 days; none left, 7 days. If no regular flight comes at all and only one reactor is left, the extra food flight (72-day best documented lead, no service yet) would have to be called by day 117 of the outage. All three checks on the model passed, so the result stands (PASS). My prediction that one reactor out would tolerate under 100 days was wrong: it is 116.

**Preregistration.** prereg_E228.md, e228_sim.py and inputs_E228.json, hashed in FROZEN_HASHES_E228.txt before running. The grown-food model is E-220's, unchanged. Added rule [CL]: each flight brings the Earth half for exactly the 171.2-day gap; while the next is late, the Earth half (12.29 kg/d for 15 crew) comes from the reserve; the outgoing crew stays until relieved.

**Checks.**
| Check | Expected | Result |
|---|---|---|
| C1: no late-flight draw reproduces E-220 | 898, 314, 206, 185 days | 898, 314, 206, 185 (pass) |
| C2: full-power delay against hand calculation | 2,000 / 12.29 = 162 days | 162 (pass) |
| Decoy: Earth-half draw switched off | any delay tolerated | 2,000-day cap reached (pass) |

**R1: longest tolerated delay (reactor failure on day 0 of the gap).**
| Power state (crop light) | Days late the reserve covers |
|---|---|
| Full power (100%) | 162 |
| One out (84%) | 116 |
| Two out (48.8%) | 54 |
| One left (13.5%) | 17 |
| None left (0%) | 7 |

**R2: reserve left when the late flight arrives (kg; "out day N" means it ran out on day N of the gap).**
| State | on time | 15 d late | 30 d late | 60 d late | 90 d late |
|---|---|---|---|---|---|
| Full power | 2,000 | 1,816 | 1,631 | 1,263 | 894 |
| One out | 1,712 | 1,492 | 1,272 | 833 | 394 |
| Two out | 1,076 | 779 | 482 | out day 226 | out day 226 |
| One left | 442 | 66 | out day 189 | out day 189 | out day 189 |
| None left | 198 | out day 179 | out day 179 | out day 179 | out day 179 |

**R3: if no regular flight comes, latest day to call a 72-day extra flight.** Full power day 262; one out 216; two out 154; one left 117; none left 107.

**Verdict: PASS** (C1, C2 and the decoy all pass). The findings are measurements, not a pass or fail of the design.

**What it means for the design [CL].** A one-month slip is absorbed at full power or with one reactor out. With two reactors down a slip of more than 54 days empties the reserve, and with one or none left almost any slip does. In those states the DR-52 extra flight is not optional, and it must be called early: by day 117 to 107 of the outage, which leaves only weeks if the failure happens late in a gap.

**Limits.** Failure on day 0 only (a failure later in the gap leaves less time to call the flight); the Earth stock per shift is assumed exactly sized to the gap, and any margin adds day for day to the tolerated delay; E-220's harvest-lag model is the optimistic one (the no-lag view, E-216, gives one left 157 days, so under it even an on-time flight is short); the light-yield rule is untested (TP-26, OI-280); Mars has no resupply plan in the record, so nothing here covers Mars.

## Review notes (post hoc, after blind review P075, 2026-12-01)

These were found by the reviewer and checked afterwards with e228_posthoc_review.py (posthoc_review_E228.json). They are disclosed additions, not part of the frozen run.
- **One reactor out runs a little worse than reported.** ~~The frozen run used the robots-paused light (84%); plan v8 and DR-78 keep the harvest robots on (80.8%).~~ The frozen run used E-216's P10 robots-paused tier (84%); DR-78 keeps the harvest robots on, and E-216's P10 robots-on tier is 80.8%. (Plan v8 and DR-78 give 84 to 88.8% with robots on on the earlier P9 basis; the P10 tiers are the current ones. Corrected after review P078.) With robots on, a flight can be 109 days late, not 116, and the call-by day is 209, not 216.
- **None left is worse than the harvest-lag model says.** With no light, standing crops die within days (E-220 limits), so the no-lag floor applies: the reserve runs out on day 135 of the gap, 36 days before an on-time flight. In that state the extra flight is needed even with no delay, and must be called by about day 63 of the outage.
- **The decoy proves less than claimed.** With the Earth-half draw off, full power has no shortfall at all, so the reserve cannot fall whatever the code does. The two real checks are C1 (reproducing E-220) and C2 (the hand calculation).
- **Still open under OI-306:** crop failure combined with a late flight, failure later in the gap, the Earth stock margin per shift, and a Mars resupply plan.
