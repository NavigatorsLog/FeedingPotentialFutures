# E-386 preregistration: itemized survival load and ride-through hours (OI-520, DR-125)

AI safety gate not yet passed; human review required (DR-25). Written and hashed before running.

## Question
- **Load:** what is the lights-off survival load device by device, and does it agree with the published 32 to 43 kW (C-253)?
- **Hours:** how long do the ride-through batteries last in the published order (O0) and in the DR-124 battery mode (O1, room heat from 12 degC)?
- **DR-124:** does the battery mode still make sense once the real device loads are used? That means pumps running at least as long as before, and rooms kept at or below the 30 degC emergency limit (E-064).

## Instrument (fixed now)
- **Device list:** E-188's knock-on equipment list on the bigger crop plan (E-374).
  - Per room: fans (each rated for full duty), one nutrient pump duty and one coolant pump duty shared by A and B, condensate pump, controls, trace heat.
  - Shed and not counted: canopy fans, dosing and UV-C.
- **Fans at low speed:** 50 to 70% speed, cube law [CL].
- **Outside-room essentials:**
  - commons (E-177);
  - spine fan coils and TCS-EM standby (E-368);
  - battery-bay heaters (E-348);
  - system boards, 0.5 to 1.0 kW [CL]. These are not itemized in the record.
- **Room model:** the E-068 / E-383 lumped model. Every device in a room heats that room.
  - O0: the coolant loop removes any excess, so rooms are held at 20 degC.
  - O1: no cooling. Room heaters start at 12 degC, rated 12.5 kW (DR-69).
- **Batteries:** as E-380.
- **Files:** inputs_E386.json, run_E386.py (sha256 in FROZEN_E386.txt).

## Decision rules (fixed now)
- **R1:** the O0 bottom-up load at the start of the outage is CONSISTENT with C-253 only if every case falls within 32 to 43 kW. Otherwise OUTSIDE, reported with the number.
- **R2:** in the worst brackets, O0 lasts at least 1.0 h on Mars and on the Moon (DR-60 duty).
- **R3:** DR-124 is SOUND only if, in the worst bracket on Mars and on the Moon, both hold:
  - (a) battery mode runs the nutrient pumps at least as long as O0;
  - (b) battery mode keeps every room at or below 30 degC.
- **If R3 fails on a site:** DR-124 needs an amendment there, and it goes back to Christopher.
- **Reported, not a rule:** battery mode with a 28 degC ceiling. A room that reaches 28 degC gets its fans and coolant pump back until it falls to 24 degC.

## Controls
- **C1:** E-188's knock-on script, rerun unchanged, reproduces the device list.
- **C2:** with E-383's own assumptions, the new model reproduces E-383's 6.60 h Mars battery-mode pump time within 2%.
- **C3:** battery energy used matches usable energy within 0.5% wherever the batteries empty.

## Prediction [CL]
- R1 is OUTSIDE: Mars above 43 kW.
- R2 passes.
- R3 fails on the Moon: rooms overheat with the fans and coolant pumps off, because pumps and controls put out about 6 kW in a room that loses under 1 kW.
- On Mars the battery-mode gain shrinks.

## Disclosure
E-383 said nutrient pump power was "not in the record" and used 0.3 to 2.0 kW in total. That was wrong: E-188's list gives about 2.0 to 2.2 kW per room. Those figures are allowances (W/m2 x lit area), not a hydraulic design.
