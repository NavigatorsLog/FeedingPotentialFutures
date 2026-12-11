# E-380 preregistration: both essential-bus sources lost together (OI-128, DR-120)

AI safety gate not yet passed; human review required (DR-25). Written and hashed before any run.

## Question
If MDP-01 and BKP-HAB are lost at the same time, do the two ride-through batteries (RT-ESB-01 and RT-ESB-02) keep every growth module's survival functions running? These functions are cooling, an air fan, the controller, the heater and the nutrient pump. And how long do the batteries last, measured against the one-hour duty set in DR-60?

## Instrument (frozen)
- **Topology:** E-065's `e065_power.py`, unchanged (sha256 in FROZEN_E380.txt), as built (T-P, the split supply).
  - Only its function definitions are loaded. Its `bus_live` rule is wrapped, not edited: a bus is live if E-065's rule says so, or if its own ride-through battery still holds energy and the bus itself has not failed.
- **Energy:** inputs_E380.json. Each source is named there:
  - 10 strings, 105.6 kWh nameplate (E-348);
  - usable fraction 0.608 (E-154 and E-161);
  - pre-shed load 156.4 kW for 1 to 60 s (E-344 and E-154);
  - survival load 32 to 43 kW (C-253);
  - bay heater 281 W on Mars and 18 W on the Moon (E-348).
- **Even split:** both units share the load evenly. This is the conservative bound. If one unit empties first, its bus's paired loads stop and the total load falls.
- **After the batteries run out:** the unpowered module hold times from E-376 (Mars 5.6 to 6.7 h, Moon 105 to 316 h) are added to give a time to freezing.

## Decision rules (fixed now)
- **R1 PASS** only if all three hold:
  - (a) with both batteries live, every module (G1 to G4) passes E-065's survival check;
  - (b) with only one battery live (either one), every module still passes;
  - (c) in the worst bracket (43 kW, 60 s pre-shed, Mars heater, end-of-life usable energy), the two units last at least 1.0 h (DR-60).
- **R2 (report):** hours with both units, and with one unit, for Mars and the Moon in the worst and low brackets.
- **R3 (report):** time from the loss to freezing (battery hours plus the unpowered hold).
- **R4 (report):** the time needed to restore a source.
  - No record gives this. It is reported as unknown and not assumed.
  - A PASS on R1 means the batteries meet the duty they were given. It does not mean they cover a real restore time.

## Controls
- **C1:** dual loss with no batteries. Every module must fail.
- **C2:** E-065's script, run unchanged in the sandbox, must reproduce its published output exactly.
- **C3:** an independent hand formula must agree with the worst Mars hours within 0.5%.
- **C4 decoy:** a single-string unit (the E-153 design) must fail on current or on hours.
- The result counts only if all four controls behave.

## Prediction [CL]
R1 passes: with both units, about 2.9 h in the worst case. R4 stays unknown, so OI-128 stays open.

## Scope
- Growth-module survival loads on ESB-01 and ESB-02 only.
- Crew life support in the habitat is not on these buses and is not assessed.
- A desk model, one look.
