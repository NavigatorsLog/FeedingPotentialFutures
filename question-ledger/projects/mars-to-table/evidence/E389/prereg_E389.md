# E-389 preregistration: Earth twin survival load, bottom-up (OI-523)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-11. Work direction: "Proceed in the order most suited to be the next logically significant order" (14:53). Claude chose OI-523 before the reopen queue [CL]: the Earth standby generator (OI-200) and the pump-stop test (TP-29, run on the Earth twin) both rest on it. Recorded as a work direction, not a DR (OI-509).

## Question
With grid power lost and lights off, what must the Earth twin's essential buses carry? Is that inside C-253's 32 to 43 kW, inside the Mars worst case drawn on D-210 (48 kW), and covered for the 1 h ride-through duty?

## What we measure with (fixed before running)
- **Room devices:** E-386's device list (same rooms and same devices), published order O0.
- **Heat rejection:**
  - E-138's chiller model, as used by E-339;
  - free cooling (dry-cooler fans only) at or below 5 °C outdoors.
- **Climate:** Fresno design temperatures from ASHRAE (SRC-176): 39.8 °C hot and -0.3 °C cold.
- **Envelope:** two brackets, because the Earth twin's room envelope is not recorded [CL]:
  - the Mars 50 mm aerogel;
  - a bare shell with still air on both sides, 1.5 to 2.5 W/m2 K.
- **Allowances [CL]:** plant-side pumps 0.5 to 1.5 kW, and system boards 0.5 to 1.0 kW (as E-386).
- **Files:** inputs_E389.json and run_E389.py, hashed in FROZEN_E389.txt.

## Decision rules
- **R1:** report the range of the total over the 8 cases (envelope, hot or cold, fan speed), and the range for the insulated bracket alone.
- **R2:** consistent with C-253 only if every case is within 32 to 43 kW.
- **R3:** PASS if the ride-through batteries cover at least 1 h in every case.
- **R4:** PASS if every case is at or below 47.7 kW (the Mars worst case D-210 is rated on). If not, D-210's rating note does not bound the Earth twin and the drawings must be redone (DR-116).
- **R5:** report whether a chiller compressor must run on the standby generator.

## Controls
- **C1:** the same device function, with E-386's Mars terms added, reproduces E-386's Mars worst 47.7 kW within 0.05 kW.
- **C2:** heat balance holds in every case.
- **C3:** with surroundings at room temperature, the coolant takes exactly the device heat and no heater runs.

If a control fails, the results are reported but not used.

The outcome is reported whichever way it lands.
