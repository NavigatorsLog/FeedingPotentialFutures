# E-383 preregistration: battery shedding order after a dual-source power loss (OI-519, DR-123)

AI safety gate not yet passed; human review required (DR-25). Written and hashed before running.

## Question
When MDP-01 and BKP-HAB are both lost, can a different battery shedding order keep the nutrient pumps running until the rooms reach 5 degC? What does it cost in time to freezing and in hours of cold for the crops?

## Orders compared
- **O0 (as published, E-380):**
  - all survival loads, 32 to 43 kW (C-253);
  - room heaters hold 20 degC until the batteries are empty;
  - then no power, and the rooms drift down (E-068).
- **O1-f (minimum survival):**
  - kept on: nutrient pumps, module controllers, the commons essentials and the battery-bay heaters;
  - room heaters stay off until a room drifts down to a floor f, then hold it at f until the batteries are empty;
  - fans and coolant pumps off, and the coolant loop isolated from its radiators [CL];
  - f = 12 degC (above most crops' chilling range) or 6 degC (just above the 5 degC freeze limit).

## Instrument (fixed now)
- **Script:** run_E383.py with inputs_E383.json (sha256 in FROZEN_E383.txt). It is a lumped model of each room.
- **Rooms:**
  - heat capacity of each room and shell area from E-068, as rerun on the current room in E-376;
  - Mars heat loss through 50 mm aerogel (k 0.0066 to 0.01) to a -100 degC sink;
  - Moon loss through blankets at 0.5 to 1.5 W/m2, scaled with temperature as E-068 does.
- **Batteries:** 128.4 kWh usable after the load shed (E-380).
- **Nutrient pump power:** not in the record. A hydraulic bracket of 0.3 to 2.0 kW total is used [CL].
- **Heat accounting:** every watt used inside a room (pumps, controllers) is heat in that room.

## Decision rule (fixed now)
The new order is WORTH PROPOSING only if all three hold:
- **R1:** on Mars, worst bracket, O1-12 cuts the hours with no flow before the room reaches 5 degC to half of O0's or less.
- **R2:** on Mars, worst bracket, O1-12 reaches 5 degC no more than 10% sooner than O0.
- **R3:** on the Moon, worst bracket, O1-12 keeps the pumps running at least 24 h.

**Reported either way:** pump hours, time to 5 degC, no-flow hours, hours below 10 degC (chilling), peak room temperature, battery left, and both floors.

## Controls
- **C1:** E-068's freeze script, unchanged, reproduces its published output.
- **C2:** O0 on Mars, worst bracket, reproduces E-380's 2.89 h within 2%.
- **C3 (reported):** the four rooms' heat loss at 20 degC, bottom-up, against the published 32 to 43 kW survival load.
  - If the heat loss alone is above 43 kW, E-380 was optimistic. That is reported as a finding.
- **C4 decoy:** an order that never turns the room heaters on must reach 5 degC within 10% of the unpowered hold of the smallest room. That reference must match E-068's 6.74 h. A "free" extension would mean the model is wrong.

## Prediction [CL]
- R1 to R3 pass.
- On Mars, O1-12 keeps the pumps on until freezing, at about the same time to freezing as O0.
- On the Moon, the pumps run for days.
- C3 shows Mars heat loss near or above 43 kW in the worst bracket.

## Scope
- A desk model, one look, maturity 1.
- It sets no new design and changes no drawing by itself. Any change to the shedding scheme (K-SHD, D-210) goes to Christopher.
