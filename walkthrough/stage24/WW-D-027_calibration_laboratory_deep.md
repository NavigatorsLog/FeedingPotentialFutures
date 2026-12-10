# WW-D-027: Calibration laboratory, deep walk (QUARANTINE, v4)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v4 deep walk, not part of the design record (PROTOCOL_v3.md, PROTOCOL_v4.md). Written by Claude [CL] after the test list was sealed (e592238f). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-019.

## Capability card (WW-C)
- **Touches (L2):** O2, CO2, pressure, temperature and gas sensors; alarm margins of one sensor error [D-612, E-192].
- **Checks the trade makes (L3):** calibration gas, conditions and traceability; stated uncertainty [CL].
- **Numbers those checks need (L4):** each sensor's error band and the conditions it was calibrated at [CL].

## Chains
### 1. Calibrate a growth-room O2 analyser (Process)
- **L1 Task:** Calibrate a growth-room O2 analyser.
- **L2 Thing:** AT-Gn-108 and its partners, 2 of 3 voting [D-612].
- **L3 Check:** an O2 sensor reads partial pressure; calibration at sea level must be corrected for 56.5 kPa [CL].
- **L4 Basis needed:** the calibration gases and pressure for sensors used at 56.5 kPa and 34% O2.
- **Finding:** D-612 sets alarms one sensor error from normal; the record does not say how sensors are calibrated for the low-pressure, enriched air. (WW-N-0121, L4, Process)

### 2. Set a recalibration interval for flight sensors (Curiosity)
- **L1 Task:** Set a recalibration interval for flight sensors.
- **L2 Thing:** the same analysers over a long stay.
- **L3 Check:** drift over months must stay inside the one-error margin [CL].
- **L4 Basis needed:** each sensor's drift rate and the stay length.
- **Finding:** not pursued to a need in this walk; the basis may already be in the record [CL].

### 3. Issue a calibration certificate (Obligation)
- **L1 Task:** Issue a calibration certificate.
- **L2 Thing:** any instrument.
- **L3 Check:** the certificate states uncertainty and traceability [CL].
- **L4 Basis needed:** the uncertainty each alarm margin assumed [D-612, E-192].
- **Finding:** not pursued to a need in this walk; the basis may already be in the record [CL].
