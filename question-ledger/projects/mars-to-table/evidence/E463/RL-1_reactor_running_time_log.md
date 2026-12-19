# RL-1: reactor running-time log, so the Moon units' record can count toward Mars (OI-559)

Version 1, 2026-12-19 (E-463, DR-181). AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. A plan only: nothing is logged until there are units, and no spending is approved.

## Plain-language summary

- **E-461 found that nobody knows how often our reactor units will fail.** Running time on the real units is the only way to find out.
- **This plan sets the rules for counting that running time before any of it exists.** The Moon record can then be trusted for Mars, rather than read in whatever way looks best afterwards.
- **How much running time is needed:** to show that a unit fails rarely enough for the 2.0 t Mars reserve (M4) to sit at NASA's 1-in-270 scale, the units need about 63 unit-years without a failure. With 1 failure it's about 107, with 2 about 146, with 3 about 183.
- **Four Moon units over a 10-year life give only 40 unit-years.** That isn't enough on its own; it needs more units, ground-test units of the same design, or a second base.
- **Until the record is long enough, M2 (more food) is the option the evidence supports.** Both stay in the record (DR-176).

## 1. What counts as one unit-hour

- **A unit-hour counts** when a unit is at or above 50% of rated power [CL] and connected to the base load.
- **Logged separately, not counted as running:** hours at low power, in standby, or shut down for planned work.
- **Ground-test units** of the same design (same reactor, convertors, controllers, radiator and cable type) are logged in the same format. They are reported both ways: counted, and not counted (see section 4).

## 2. What to log, per unit (append-only)

- Unit ID, design revision, serial numbers of the convertors, controller cards, radiator panels and cable runs.
- Hour meter at power, power level (hourly mean), coolant and radiator temperatures, and dust events at the radiators (Moon only).
- **Every event, with its time:**
  - trips and automatic shutdowns;
  - convertor pair losses;
  - controller card swaps;
  - cable or converter faults;
  - planned outages;
  - restarts and their outcomes;
  - repairs, with what was changed.
- Who logged it and when; a daily hash of the log, with an off-site copy (the off-site monitoring path, DR-165).

## 3. What counts as a failure (fixed now)

- **Failure:** the unit cannot deliver at least 50% of rated power [CL] for more than 72 hours [CL] and is not restored by a restart or a planned swap kept on site.
- **Out of the count:**
  - planned shutdowns;
  - trips that clear on restart within 72 hours;
  - faults caused by an outside event the base caused (a cut cable from a vehicle, for example). Those are logged and reported separately.
- **Repaired failures still count as failures.** The repair time is logged; it feeds the E-456 repair limits.
- **Classification is done blind [CL]:** a reviewer who hasn't seen the unit's running total sorts each event from its log entry into failure, not-failure or unclear. Unclear events are reported both ways.

## 4. Counting toward Mars

- **Moon-only causes are reported both ways:** counted, and not counted. Examples are lunar dust on radiators and the 14-day night thermal cycle. No result may lean on one reading without showing the other (the same rule as DR-158 and DR-166).
- **Common cause:** if two or more units fail from one cause within 30 days [CL], that is logged as one common-cause event and reported separately. Treating failures as independent, as E-461 did, would then be wrong, so E-461 is rerun.
- **Failure rate:** the one-sided 90% upper bound on the failure rate, from the exact Poisson method, recomputed at each logged failure and every 4 unit-years [CL].

## 5. Decision rule (fixed now)

| Failures logged | Unit-years needed to show the rate is at or below 0.0365 a year (90% bound) | With 4 Moon units |
|---|---|---|
| 0 | 63.1 | 15.8 years |
| 1 | 106.6 | 26.6 years |
| 2 | 145.8 | 36.5 years |
| 3 | 183.0 | 45.8 years |

- **When the bound reaches 0.0365 a year or lower** (both readings of section 4), the record may say M4 is at the 1-in-270 scale for Mars on this evidence, at maturity level 2 (one independent body of evidence).
- **Before that,** the record says the likelihood is not yet shown, and M2 stays the option the evidence supports. Both stay in the record (DR-176).
- **If the observed rate's point estimate goes above 0.0365 a year** with at least 2 failures, the record says M4 is not supported on this evidence, and reruns E-461 with the measured rate.

## 6. Limits

- **The 0.0365 target is exploratory:** it comes from E-461's after-the-run calculation, and it is set by the 1-in-270 scale I chose as a reference [CL], not by any requirement.
- **The 50% power and 72-hour thresholds are my choices [CL].** Changing them later needs a decision record, and the old counts stay visible.
- **Moon and Mars differ:** gravity, dust, thermal cycles and dose. Section 4 reports the record both ways for that reason.

AI safety gate not yet passed; human review required (DR-25).
