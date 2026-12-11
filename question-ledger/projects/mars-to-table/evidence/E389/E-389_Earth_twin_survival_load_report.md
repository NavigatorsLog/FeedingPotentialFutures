# E-389 report: Earth twin survival load, bottom-up (OI-523)

AI safety gate not yet passed; human review required (DR-25).

Release: 2026-12-11-RevFE-E-389. Preregistration: prereg_E389.md (sha256 d4f11264...), with the inputs and script hashed in FROZEN_E389.txt before the run.

## Plain-language summary
If the Earth twin loses grid power, the rooms still need their fans, pumps and controls. On Earth they also need something to carry the heat out, because the rooms sit inside a building with no cold sky to lose heat to. How much power that takes depends on something the record never decided: whether the Earth rooms are insulated like the Mars rooms. Insulated, the survival load is about 36 to 63 kW. With a bare shell it is about 58 to 96 kW. Either way it is above the old 32 to 43 kW. On a hot day it is also above the 48 kW Mars worst case that the bus sheet is rated on. The batteries still cover the 1-hour duty. The new finding is that on a hot Fresno day the only way to remove the rooms' heat is a chiller. Nothing in the design puts a chiller on the standby generator yet. That is a decision for Christopher (OI-524).

## Instrument (fixed before running)
- **Room devices:** E-386's list for the same four rooms, published order (both fans at low speed, pumps on):
  - 32.6 kW in total at 50% fan speed;
  - 40.4 kW at 70%.
- **Heat rejection:**
  - E-138's chiller model (EER 10.1 at 35 °C, 1.5% per K derating, fans at 2% of condenser heat, as E-339 used it): COP 2.75 at 39.8 °C;
  - free cooling with dry-cooler fans only at 5 °C or colder.
- **Fresno design temperatures (SRC-176):** 39.8 °C hot and -0.3 °C cold. The room surroundings are taken at the outdoor temperature [CL], which is an upper bound.
- **Envelope bracket [CL]:**
  - Mars 50 mm aerogel, k 0.0066 to 0.01 W/m K;
  - a bare shell at 1.5 to 2.5 W/m2 K.
- **Allowances [CL]:**
  - plant pumps 0.5 to 1.5 kW;
  - system boards 0.5 to 1.0 kW.
- **Battery:** 128.4 kWh usable, less the 1-minute pre-shed.

## Controls
- C1: the device function, with E-386's Mars terms added, reproduces E-386's Mars worst case, 47.7 kW. PASS.
- C2: heat balance holds in every case. PASS.
- C3: with surroundings at 20 °C, the coolant takes exactly the device heat and no heater runs. PASS.

## Results (total survival load, kW, and battery hours)
| Case | Fans | Total | Heat to remove | Chiller | Heaters | Battery h |
|---|---|---|---|---|---|---|
| Insulated, hot 39.8 °C | 70% | 63.1 | 47.7 | 17.4 | 0 | 1.99 |
| Insulated, hot | 50% | 49.7 | 37.4 | 13.6 | 0 | 2.58 |
| Insulated, cold -0.3 °C | 70% | 45.1 | 32.9 (free cooling) | 0 | 0 | 2.79 |
| Insulated, cold | 50% | 35.7 | 27.6 (free cooling) | 0 | 0 | 3.60 |
| Bare, hot | 70% (2.5 W/m2 K) | 95.8 | 131.3 | 47.8 | 0 | 1.31 |
| Bare, hot | 50% (1.5 W/m2 K) | 69.2 | 87.1 | 31.7 | 0 | 1.86 |
| Bare, cold | 70% (2.5 W/m2 K) | 92.0 | 0 | 0 | 49.1 | 1.37 |
| Bare, cold | 50% (1.5 W/m2 K) | 58.0 | 0 | 0 | 23.4 | 2.21 |

## Decision rules
- **R1:** range 35.7 to 95.8 kW; 35.7 to 63.1 kW insulated.
- **R2 FAIL:** C-253's 32 to 43 kW does not hold for the Earth twin. It did not hold for Mars either (E-386).
- **R3 PASS:** the batteries last at least 1.31 h in every case.
- **R4 FAIL:**
  - Up to 95.8 kW, above the Mars 47.7 kW, so D-210's rating note ("at most 48 kW, Mars") does not bound the Earth twin.
  - The bus rating basis itself (935 A) still covers it: 95.8 kW at 160 V is about 600 A.
  - No drawing is wrong as printed. D-210 names Mars, and D-202 says "not itemized".
- **R5 YES:** on a hot day a chiller must run on the standby generator, or the rooms have no heat removal after a grid loss.

## What changes
- **OI-524 opened.** It is a decision for Christopher: the Earth twin room envelope and survival cooling.
  - (a) Insulate like Mars and put one chiller on the generator: 36 to 63 kW [CL recommended].
  - (b) Insulate with no chiller on the generator: 35 to 45 kW, but no heat removal on hot days.
  - (c) Leave the shell bare: 58 to 96 kW.
- **OI-523 stays open.** The itemizing is done, but D-202's value, the generator size (OI-200) and the C-253 decision wait for OI-524.
- **SRC-176 added.** It is secondary: a third-party table of ASHRAE values, not checked against the handbook.
- No drawing changed and no answer changed. All 3,155 answers carried forward.

## Limits
- The bracket is wide because the envelope is undecided.
- A real building lags the outdoor temperature, so the bare-shell figures overstate the load.
- Not modelled: chiller minimum load, part-load behaviour and compressor start current.
- The warm-up time of an uncooled room on a hot day was not computed. Option (b) needs it.
- Plant pumps and system boards are allowances.
