# E-320 report: explicit connection records for the air side (D-310) and heat rejection (D-320)

Date 2026-12-07. Desk work and blind review by Claude [CL], same method as E-318, for walkthrough module 2 (DR-101). AI safety gate not yet passed; human review required (DR-25). Preregistration d7c25d53; records and keys hashed before review (FROZEN_HASHES_E320.txt).

Verdict: PASS.

## Plain-language summary
The growth module's air loop, its cooling coil connections, both coolant half loops with their plate exchangers, and the CO2 supply were written down as 98 connection records from the drawing program. Two AI reviewers checked every one against the drawing images without the key; six planted wrong records were mixed in, and both caught all six. Both confirmed 90 real records at once. Both rejected the same eight: the safety-layer room sensors, which the sheet's signal table places in the room ("O2, 2 of 3 at canopy height", "CO2, 2 of 3 at crew height") but which are drawn outside the room outline with signal lines only. Those eight were reworded to say exactly that, and both reviewers confirmed them in a second round while catching two new decoys.

## Rules
| Rule | Result |
|---|---|
| R1 coverage | PASS: D-310 28 of 28 tags, D-320 27 of 27, in a record or the out-of-scope list (10 items: controllers, relays, contactors, lights, trays shown on D-300, the AHU-Gn outline) |
| R2 blind review | PASS: round 1, 6 of 6 decoys caught by both; 90 of 98 confirmed by both; 8 sensor records rejected by both and reworded; round 2, all 8 confirmed by both, 2 of 2 new decoys caught |
| R3 cross-check, reported | 20 records joined in the E-317 registers, 35 not joined, 43 not comparable. The 35 come from two drawing habits geometry cannot follow: the growth room is an outline box that holds its sensors and ducts, and the D-320 valves sit on unbroken lines. All 35 were confirmed by both blind reviewers |

## Findings for the drawing register
- D-310 draws the eight safety-layer room sensors outside the GR-Gn outline, while its signal table places them in the room at canopy and crew height.
- D-320's note says the LED cold plates are fed "A through CW-Gn-15 and CW-Gn-16, B through CW-Gn-17 and CW-Gn-18", but on the sheet CW-Gn-15 and CW-Gn-16 are the pump discharge lines and CW-Gn-17 and CW-Gn-18 are the relief lines to TK-CT-Gn. Note and drawing disagree on these line ids.
- D-310 sends the condensate line CD-Gn-01 from the HX-Gn-E box (tagged "pan A, B, E"), while D-300 labels it "from HX-Gn".
- A reviewer noted that class "PC" fits poorly for sensors with signal lines only; the walkthrough shows them as safety-layer sensors.

## What follows
Walkthrough module 2 can be built from connections_D310_D320.json.
