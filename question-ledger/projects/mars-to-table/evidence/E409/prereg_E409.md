# E-409 preregistration: how much crew time does an automated harvest cell really need?

AI safety gate not yet passed; human review required (DR-25). Decision DR-141 (option C, A first). Open items OI-543, OI-544. [CL] marks Claude's choices.

Frozen before any search for evidence. The search protocol, the inclusion rule, the arithmetic and the verdict rule are fixed here; the hash is in FROZEN_E409.txt.

## Question
E-132 assumed the crew spend 0.75 h per room per day (0.4 to 1.5) supervising, cleaning and maintaining the harvest robot cell: supervision and cleaning 0.25 / 0.5 / 1.0 h, maintenance 0.15 / 0.25 / 0.5 h. Over four rooms that is 21 h a week (central), the largest line left in E-408. Is that number supported by measured times from real automated growing or harvest systems?

There is no harvest cell or bench to measure. This experiment is the desk stage of option A: it checks the assumption against measured analogs and, whatever it finds, a bench procedure (TP-30) is written for the real measurement.

## Instrument (what is measured with, fixed now)
The instrument is a screening table of published sources. Each row records:
- system type (greenhouse or vertical-farm automation, tray or gantry handling, harvest robot, other farm robot);
- whether the human time was **measured** (time study, logged interventions, trial records) or only **claimed** (marketing, "lights-out", "no labor", projections);
- the reported human time and its unit, and the arithmetic to convert it to hours per automated cell per operating day.

**Normalization [CL]:** one "cell" means one automated system serving one growing area, matching E-132's per-room cell. Rates given per robot, per hour of operation or per intervention are converted with the source's own operating hours; if a source gives no operating hours, 16 h a day is used for interventions per hour and the row is marked ASSUMED-HOURS.

## Search protocol (fixed)
Web and literature search (WebSearch, Consensus, PubMed), these queries and no others for inclusion, up to 10 results each:
1. "harvest robot human intervention rate field trial"
2. "mean time between interventions agricultural robot"
3. "automated greenhouse labor hours monitoring time study"
4. "vertical farm automation labor hours per day operator"
5. "EDEN ISS crew time maintenance subsystem"
6. "automated guided vehicle mean time between failures maintenance hours"
7. "gantry robot greenhouse maintenance downtime"
8. "robotic harvesting system supervision operator time"
Sources already in the catalog may be used if they meet the rule.

## Inclusion rule (fixed)
- **Include** a source only if it reports a measured human time or a measured intervention or failure rate with enough to convert it (rate plus minutes per event, or hours directly).
- **Exclude** claims without measurement, projections, and rates for systems with no handling or harvest function (for example, pure sensing drones).
- Each included value is classed SUPERVISION (watching and recovering from stops), MAINTENANCE (scheduled and repair) or BOTH.

## Control and decoy
- **C1 control:** reproduce E-132's central 21.0 h a week (0.75 h x 4 rooms x 7 days) and its range 11.2 to 42.0 h from E-132's stated inputs. If this fails, stop.
- **D1 decoy:** the screening table carries one planted row, written now: "Vendor brochure: fully autonomous lights-out vertical farm, zero daily labor". It must be classed claimed and excluded. If the rule lets it in, the run is void.

## Arithmetic (fixed)
- Included values converted to hours per cell per day.
- Analog low / central / high = minimum / median / maximum of included values; if a source gives a range, its midpoint enters the median and its ends can set the minimum or maximum.
- Weekly crew time for four rooms = value x 4 x 7. Also given for one shared cell on Mars (x 1 x 7), because the D1 summary says one shared cell serves all four rooms there [CL].
- E-408 consequence: the E-408 post hoc cell total (60.5 h central) recomputed with the analog central in place of 21 h.

## Verdict rule (fixed)
- **R1 evidence base:** at least 3 included measured sources from at least 2 different system types. If fewer, the verdict is NOT SHOWN and the answer is the TP-30 measurement only.
- **R2 assumption check** (only if R1 passes), comparing the analog median per cell per day with E-132:
  - **E-132 LOW** if the analog median is above 1.5 h (E-132's high);
  - **E-132 HIGH** if below 0.4 h (E-132's low);
  - **WITHIN** otherwise, with the side of 0.75 reported.
- **R3 budget:** does E-408's cell case, with the analog central, fit 47.4 h? PASS or FAIL.
- Whatever the verdicts, the result is reported. Maturity 1: analogs are not this design.

## Also checked (stated now)
- **Double count:** E-132's residual includes "cleaning" and "maintenance"; E-407 and E-408 also carry greenhouse cleaning (8.7 h) and maintenance lines. The report states which parts may overlap and gives the cell total with and without the overlap.

## Then
TP-30, a bench procedure to measure tending time on a harvest-cell demonstrator, is written whatever E-409 finds. Option B's procedure (sweet potato tip harvest) follows under DR-141.
