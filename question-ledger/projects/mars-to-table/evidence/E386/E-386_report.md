# E-386: itemized survival load and ride-through hours (OI-520, DR-125)

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- **The survival load, built device by device:** the record already had a device list (E-188, rerun on the bigger crop plan in E-374). With it, the lights-off survival load at the start of an outage is:
  - **Mars:** about 48 kW in the worst case, 35 kW in the low case;
  - **Moon:** about 43 kW worst, 35 kW low.
  - The published 32 to 43 kW was a rough ratio, and it is low for Mars.
- **Battery hours today (the published order):** 2.63 h on Mars in the worst case (E-380 said 2.89) and 2.90 h on the Moon. Both still clear the 1-hour requirement.
- **Your new battery order (DR-124) still helps, but less than I told you.**
  - The nutrient pumps run about 4.45 h on Mars and 4.50 h on the Moon, against 2.6 to 2.9 h today.
  - E-383 said 6.6 h on Mars and 36 h on the Moon. That came from my mistake: I wrote that pump power wasn't in the record, guessed it far too low, and used a tiny controls figure.
  - The rooms stay cool enough: at most about 26 degC, against the 30 degC limit.
- **What eats the battery in that mode:** the room controls (about 3.2 to 3.5 kW per room) and the nutrient pumps (about 2 kW per room). Both are rough allowances, not designed figures. A low-power controls mode is the biggest lever left.
- **Drawings:** three sheets still print 32 to 43 kW. They need redrawing (OI-522, queued first).

## Method (freeze, rule, control, report)
- **Instrument:** prereg_E386.md, inputs_E386.json and run_E386.py (FROZEN_E386.txt, hashed before running).
- **Devices per room:** fans at low speed (50 to 70% [CL]), one nutrient pump duty and one coolant pump duty, condensate pump, controls and trace heat.
- **Outside-room essentials:**
  - commons, spine fan coils, emergency-loop standby and battery-bay heaters;
  - system boards, 0.5 to 1.0 kW [CL].
- **Room model:** E-068 and E-383. Every device heats its own room. The published order cools any excess, so rooms are held at 20 degC. Battery mode has no cooling, and room heat starts at 12 degC.
- **Rules (fixed first):**
  - R1: the bottom-up load is CONSISTENT only if every case is within 32 to 43 kW.
  - R2: the published order lasts at least 1 h in the worst case.
  - R3: DR-124 is SOUND only if, in the worst case on both sites, battery mode runs the pumps at least as long and keeps rooms at or below 30 degC.

## Results
| Case | Order | Load at start (kW) | Pumps run (h) | Reach 5 degC (h) | No flow before 5 degC (h) | Peak room (degC) |
|---|---|---|---|---|---|---|
| Mars worst | published | 47.7 | 2.63 | 9.38 | 6.75 | 20.0 |
| Mars worst | DR-124 | 28.2 | 4.45 | 9.20 | 4.75 | 20.0 |
| Mars low | published | 35.2 | 3.63 | 13.85 | 10.22 | 20.0 |
| Mars low | DR-124 | 27.7 | 4.63 | 14.05 | 9.42 | 20.0 |
| Moon worst | published | 43.3 | 2.90 | 108.1 | 105.2 | 20.0 |
| Moon worst | DR-124 | 27.9 | 4.50 | 143.8 | 139.3 | 25.1 |
| Moon low | published | 34.9 | 3.67 | beyond 240 | n/a | 20.0 |
| Moon low | DR-124 | 27.4 | 4.68 | beyond 240 | n/a | 25.8 |

- **R1 OUTSIDE:** Mars worst 47.7 kW and Moon worst 43.3 kW are above 43.
- **R2 PASS.**
- **R3 SOUND.**
- **The 28 degC ceiling option** never triggered, so it changes nothing.
- **My prediction was half wrong:** I expected the Moon rooms to overheat in battery mode. They didn't, because the batteries run out after about 4.5 h.
- **One small cost:** on Mars in the worst case, battery mode reaches 5 degC about 2% sooner than the published order.

## Controls
| Control | Required | Result |
|---|---|---|
| C1: E-188 device list rerun unchanged | identical | identical |
| C2: E-383's assumptions | 6.60 h within 2% | 6.60 h |
| C3: energy balance | within 0.5% | FAILED as frozen: 0.58% overdraw (the last 60 s step overshoots) |

**Post hoc** (labelled, not part of the frozen run): the same model at a 6 s step passes C3, and every result moves by 0.02 h or less. The failure is a step-size artifact, but it stays on the record as a failure.

## Corrections made
- **E-383:** its catalog row is struck and corrected. Its pump and controls assumptions were wrong, and its claim that pump power was "not in the record" was false.
- **E-380:** its catalog row gains a note: 2.63 h, not 2.89 h, on Mars.
- **DR-124:** its record gains a correction paragraph. You chose it on the larger E-383 numbers. It still holds, but its gain is smaller.
- **C-253:** its caveats gain the itemized range.
- **OI-520:** closed.
- **OI-522:** opened for the three drawings that still print 32 to 43 kW.
- **Answers:** none cite these records, so none change.

## Limits
- **Device figures:** allowances (W per m2 times lit area), not equipment designs.
- **Brackets:** fan low speed and the system boards are [CL] ranges.
- **Earth:** not computed. Its survival loads run on the standby generator.
- **Scope:** a desk model, one look, maturity 1.
