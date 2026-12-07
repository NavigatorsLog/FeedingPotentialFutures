# E-317 report: walkthrough phase 0, connection extraction v3

Date 2026-12-07. Desk experiment by Claude [CL]. AI safety gate not yet passed; human review required (DR-25). Preregistration 724b8dda, instrument d7716ae0, decoy DC 3ec1c853 and decoy DA f6bc8c37, hashed before any output.

Verdict: FAIL (R2: F3). Stopping rule triggered.

## Plain-language summary
Version 3 fixed both E-316 problems and passed nearly everything: all tags on four sheets, all three fresh connections from sheets never extracted before (both relief valves to the catch tank, the emergency bypass valve to its heat exchanger), the water runs on D-300, and both decoys were caught. One check failed: the fans reaching the cooling coil through the air path. The drawing joins them with a connector 0.05 in long, shorter than the snapping distance, so both ends of it landed on the same coil. Three runs, three different drawing habits that defeat geometric guessing. As preregistered, the next step is to write each connection down explicitly instead of inferring it.

## Rules
| Rule | Result |
|---|---|
| R1 coverage, D-300, D-310, D-320, D-330 | PASS, 100% on each |
| R2 truths | FAIL: K1, K2, K3, F1, F2, G1, G2, G3 pass; F3 (fans to HX-Gn over air) fails |
| R3 decoys | PASS: DA fails K1; DC misses TK-CT-Gn and fails G1 and G2 |
| R4 | label joins: D-300 4, D-320 1; loose ends: 14, 15, 8, 8 |

## Post hoc diagnosis (disclosed)
D-310 line from (5.7, 6.08) to (5.7, 6.03) is 0.05 in long; both ends lie within 0.15 in of HX-Gn-E, so it joined HX-Gn-E to itself and never reached the fan header line.

## Decision (preregistered stopping rule)
Connections will be written explicitly in the drawing generator as from-to records emitted to a separate file per sheet, so the published sheet records (D-xxx.json) and the drawings themselves do not change. Each record cites its sheet and line id and is checked against the PDF sheet by blind review before the walkthrough uses it. The v3 extractor stays as a cross-check that flags disagreements.
