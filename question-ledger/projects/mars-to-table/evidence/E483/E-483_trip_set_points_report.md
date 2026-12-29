# E-483: set points for 14 safety trips that had none

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Paper values, not tested on hardware. Not for construction.

## Plain-language summary

- **Fourteen automatic safety actions said "trip when high" without saying how high.** A drawing review on 2026-12-21 found that. They now have numbers, all by one rule: the alarm sits clear of normal running, the trip sits clear of the alarm, and one sensor error still leaves the trip inside the danger limit.
- **Nine have every value.** Five still need one thing from whoever makes the machine: the digester gas trip, the off-gas analyzer, the mill bearing, the heater element, and the thermal step's normal exhaust. Those wait under HOLD 172. I didn't invent them.
- **The room heater now comes on at 16 degC, not 15.** Its old setting could let warm crops drop below the 15 degC they need. It protects crops. Crew comfort is covered by the 18.5 degC alarm.

## Values

| Function | Signal | Normal | Alarm | Trip | Limit | Why that limit |
|---|---|---|---|---|---|---|
| SF-05 | half-loop coolant flow, % | 100 | 90 | 80 | 74 | the coil still covers its duty [CL] |
| SF-06 | digester gas pressure, kPa | 0.3 | 1.5 | 3.0 | 5.0 | the relief valve opens there |
| SF-07 | carbon monoxide at the thermal step, ppm | 15 | 25 | 50 | 100 | NASA 24 h crew limit (SRC-307) |
| SF-07 | sulfur dioxide there, ppm | 0.5 | 1.0 | 1.5 | 2.0 | NIOSH workday limit (SRC-361) |
| SF-16 | carbon monoxide in the commons, ppm | 5 | 12 | 50 (leave) | 55 | NASA 7 d limit; the alarm is under the 15 ppm 180 d limit |
| SF-19, SF-39 | oxygen in digester gas, % | 0.5 | 2 | 5 | 11.1 | methane needs that much to burn (SRC-362) |
| SF-26 | both coolant outlets, degC | 8 | 10.5 | 13 | 14 | above it the room heads for its heat trip [CL] |
| SF-27 | emergency loop flow and level, % | 100 | 75 and 80 | alarm only | | [CL] |
| SF-28 | enclosure below the room, Pa | 30 | 20 | 10 | 2.5 | air still flows inward [CL] |
| SF-34 | heater gas in a room | 5 ppm CO | 12 ppm; methane 10% of its burning limit | alarm only | 15 ppm | NASA 180 d limit; as SF-43 |
| SF-37 | airflow over the heater, % | 100 | | 50 | 30 | never on in still air [CL] |
| SF-38 | mill extraction, m3/h | 60 | 54 | 48 | 42 | 80% of design [CL] |
| SF-41 | battery cell, degC | 45 | 50 | 55 | 60 | top working temperature of that cell type (SRC-363) |
| SF-44 | oxygen in the corridor, % | 34.2 | 34.5 | 35.0 | 35.5 | keeps every room under 36% (DR-26) |
| SF-12 | room getting cold, degC | 19 | 18.5 | 16.0 | 15.0 | warm crops (D-340) |

## Rules

T1 order: **pass** on all 18 lines. T2 basis: **pass**, every limit has a source or [CL]. T3 hardware: **pass**. T4 complete: **pass**, 14 of 14. **Controls:** the checker passes three rows already on D-612 and fails the old heater row, as it must. **Decoys:** three trips set too close to their limit all fail.

**Prediction:** ten complete, the rest on HOLD. **Slightly wrong:** nine.

## What went wrong on the way

- **Two of my limits rested on weak facts (amendment A1).** I used 12% oxygen for methane from older tables; newer NIOSH tests give 11.1%. And I called 57 degC the earliest reported battery self-heating, while another source gives about 50. No alarm or trip moved, but the reasons were wrong and are corrected.
- **I drafted the values while reading the limits,** so this is a check of a rule, not a blind test.

## The same revision also fixes, from the 2026-12-21 review

- **F3, emergency stop:** the wash, pick and reseed stations weren't cut by it. They now have their own hardwired contactor, K-STO2-HV-Gn, opened by the emergency stop, a fire or leak trip, or a controller fault. It stays closed when someone just walks in, so the wash still works by hand [CL].
- **F18:** D-600 now shows two-out-of-three voting where other sheets had it. **F19:** the heater, above. **F20 (part):** the ethylene filter has one tag, F-TC-Gn. **F24:** five notes that contradicted drawn work. **F26:** heater gas gauges are read once a sol on every sheet.

## Still open

HOLD 172 (OI-582). A human safety review of every value (OI-103). Values for the 66.2 kPa cabin (HOLD 145).

Sources: SRC-307, SRC-361 to SRC-363. The carbon monoxide limits were read through a page reader and should be checked against the printed table. Files: prereg_E483.md, run_E483.py, amendment_A1.md, run_E483_A1.py, both results, FROZEN_E483.txt.
