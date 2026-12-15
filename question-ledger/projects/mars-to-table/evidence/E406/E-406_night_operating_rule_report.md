# E-406: the night operating rule for growth rooms

AI safety gate not yet passed; human review required (DR-25).

Date 2026-12-15. Decision DR-138. Closes the choice in OI-541. Release 2026-12-15-RevFL-E-406.

## Plain-language summary

Christopher chose all three: portable oxygen monitors always, a night air boost, and an entry check every time. This run turned that into numbers the design can carry.

- **The boost works.** 450 m3/h of spine air into one growth room lets 4 people work its whole dark period without the breathed oxygen dropping below 127 mmHg, in every room.
- **The entry check works.** Without the boost, the room analyzer must read at least 34.1% for up to 2 people. With the boost running, at least 33.9% for up to 4. (Both include the analyzer's 0.1 point error.)
- **The boost cannot run during meals.** The boost plus the commons meal air plus the normal spine flow add up to 1,287 m3/h, more than the 1,164 m3/h spine duct. So the two are interlocked: one or the other.
- **The room's air branch has to get bigger:** from 0.06 m to at least 0.18 m across. It fits under the 0.29 m overhead limit.
- **CO2 is fine.** The crops' night CO2 that the boost pushes to the habitat is about 15% of what the crew breathe out, under the 20% limit.
- **The monitors have a catch.** Ordinary oxygen monitors read "percent" but really sense partial pressure. At our 56.5 kPa cabin, a monitor set up at sea level would show about 19% in our 34% air and could alarm all the time, or be "fixed" by someone in a way that hides real danger. So the monitor must display partial pressure, be rated for 56.5 kPa, and alarm at 142.8 mmHg of room oxygen (which equals 127 mmHg breathed).

Drawings were redone (Rev FL): D-310 has the boost note and a new hold (HOLD 168) for picking the damper, branch duct and fan; D-612 has the entry check and the monitor rule.

## Decision (DR-138)

Christopher, 2026-12-15 15:25: "The portable oxygen monitor should be a requirement no matter what. But I think that the night time boost could actually be a good thing as well. And there should always be an entry check anyways. That's just sensible living under extreme requirements."

## Method

Preregistered in prereg_E406.md and frozen (FROZEN_E406.txt) before running. Every input is in inputs_E406.json with its source (DR-136; tools/check_inputs_rule.py v1.1 PASS). E-405's frozen room model was reused unchanged.

Choices by Claude [CL]: boost design flow 450 m3/h (E-405's largest post hoc need, 423, plus about 6%); entry readings set at the true value plus one analyzer error; crew CO2 1.04 kg/d per person; crop CO2 out equal to O2 in at night.

## Results

| Check | Rule | Result | Verdict |
|---|---|---|---|
| Control | Reproduce E-405 (limit 0, empty G2 127.04 mmHg) | 0, 127.04 | PASS |
| R1 boost air | 450 m3/h holds 4 crew from 33.8% in all rooms | 4, 4, 4, 4 | PASS |
| R2 entry check | Unboosted true 34.0% gives 2 crew; boosted true 33.8% gives 4 | 2 in all rooms; 4 in all rooms; read at least 34.1% and 33.9% | PASS |
| R3 ducts | Boost + trunk within spine duct less 20% | 617 of 931 m3/h | PASS |
| R3 ducts | Boost + meal boost + trunk within 1,164 m3/h | 1,287 m3/h | Does not fit: interlock required |
| R3 branch | 450 m3/h at 5 m/s under 0.29 m | 0.178 m (now 0.06 m) | Fits; branch must grow |
| R4 fan | Power at the E-404 bands | 0.05 to 0.28 kW per room | Reported |
| R5 CO2 | Crop night CO2 to habitat at most 20% of crew CO2 (E-189 K10) | 0.096 of 0.130 kg/h allowed (14.8% of crew CO2) | PASS |
| R6 monitors | Sea-level percent display at 56.5 kPa; alarm point | Shows 19.0% in 34% air; cabin is 0.558 of sea level, outside the 20% normal range; alarm 142.8 mmHg (19.04 kPa) ambient | Monitor must read partial pressure and be rated for 56.5 kPa |

## What it means

- The three-part rule is sound on this model. The entry check is the everyday guard; the boost lifts the limit from 2 to 4; the monitor is the backstop if the room or the analyzer is wrong.
- The meal interlock is a real constraint, not a paperwork one: if both ran, the spine duct would be over capacity.
- The monitor finding generalizes: any oxygen display in this base that shows percent must be checked for which pressure it was set at.
- The portable monitor alarm sits exactly at the 127 mmHg act point (as D-612 already does for room alarms, E-303). It does not sit one sensor error above it; whether it should is left to the monitor selection in OI-542 [CL].

## Limits

- One model, one run: maturity 1. The boost has not been checked for draught on crops or crew, noise, or what the extra air does to room humidity and the HX-Gn coil.
- The room analyzer and portable monitors are specified, not chosen products.
- E-405's limits carry over (crop dark uptake scaled, work factor 1.5 [CL], 8 h shift).

## Follow-up

- **OI-542 (new):** choose the boost damper, the 0.18 m branch duct and the boost fan; pick a portable monitor that displays O2 partial pressure and is rated for 56.5 kPa; decide whether its alarm sits one sensor error above 142.8 mmHg; add the meal interlock to the D-600 functions; check boost draught, noise and humidity.
- Still worth asking the habitat (IR-09) whether its band can sit higher, which would loosen every one of these limits.

## Files

prereg_E406.md, inputs_E406.json, run_E406.py, FROZEN_E406.txt, results_E406.json. Drawings: Rev FL (D-310, D-612, register and history sheets).

## Sources

- SRC-205: Teledyne Analytical Instruments, Model 3290 manual, section 2.2.4 (electrochemical O2 sensors respond to partial pressure; percent display shifts with pressure); RAE Systems by Honeywell, Technical Note TN-152 (normal operating range within 20% of ambient pressure).
- E-189, E-192, E-301, E-404, E-405; DR-75, DR-94, DR-137, DR-138.
