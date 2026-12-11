# E-385 preregistration: battery-mode switching for DR-124 (OI-521, HOLD 165)

AI safety gate not yet passed; human review required (DR-25). Written and hashed before running. "Proceed" (2026-12-11 08:09) is taken as a work direction to do the recommended option; it is not recorded as a decision.

## Design under test (T-BM) [CL]
- **New contactors, per growth module:**
  - K-BM-Gn-A in the fan and coolant pump branch of section A (FN-Gn-A, P-CW-Gn-A), and K-BM-Gn-B the same for section B;
  - normally closed, so a dead coil leaves the loads ON;
  - P-NS-Gn is never switched.
- **When a contactor opens:** only if both of these hold:
  - CTL-Gn commands battery mode;
  - a hardwired permissive in series with the coil is made: ATS-01 "no source" AND ATS-02 "no source" AND K-LED-Gn open (lights off).
- **"No source" relays:** de-energized-to-signal, so a dead transfer switch reads "no source".
- **Heater:** CTL-Gn moves the HTR-Gn set point to 12 degC in battery mode.
- **Leaving battery mode:** a source returning breaks the permissive, the contactors close, and the 20 degC set point returns.

## Instrument (fixed now)
- **Model:** E-067's single-failure functions, loaded unchanged (sha256 in FROZEN_E385.txt), with T-Q as the current topology.
- **Failures screened:** every single failure on E-067's T-Q list, plus these new ones:
  - each K-BM stuck closed or opening spuriously;
  - each "lights off" signal falsely made;
  - each module controller giving a wrong output;
  - each "no source" signal falsely made, or stuck unmade.
- **Two states:**
  - **Normal:** sources live, lights on, judged by E-067's survival functions.
  - **Battery:** MDP-01 and BKP-HAB lost, lights off, each bus live on its own ride-through unit (E-380 rule), judged by nutrient flow, heat and control in every module.

## Decision rule (fixed now)
**PASS** only if all of these hold:
- **R1:** in the normal state, no single failure (old or new) loses a survival function in any module.
- **R2a:** in the battery state with no failure, every module reaches battery mode.
- **R2b:** in the battery state, no single failure stops nutrient flow, heat or control in any module.
- **R2c:** any module that fails to reach battery mode is in the published order or half of each. Nothing else is allowed.

## Controls
- **C1:** E-067's script, rerun unchanged, reproduces its published output.
- **C2:** in the normal state, the old failures alone still leave E-067's T-Q with no failing single.
- **R3 decoy (T-BMS):** the same design with the permissive only in CTL-Gn software must fail R1. A wrong controller output would then stop both half loops with the lights on.

## Prediction [CL]
- T-BM passes.
- Its battery-state degradations are only reversions to the published order or a half-and-half state, caused by a stuck contactor, a stuck "no source" signal or a dead controller.
- T-BMS fails R1.

## Not covered
- The heater set point is software. A controller fault could lower it to 12 degC with the lights on; that is caught by the room temperature alarms (D-612) and reported as residual.
- Natural circulation in the coolant loop with its pumps off is not modelled.
- Desk screen, one look, maturity 1.
