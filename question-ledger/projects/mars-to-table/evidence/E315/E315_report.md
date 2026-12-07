# E-315 report: walkthrough phase 0, water-module inventory from the drawings

Date 2026-12-06. Desk experiment by Claude [CL]. Decision behind it: DR-101 (Christopher: build the 3D walkthrough). AI safety gate not yet passed; human review required (DR-25). Preregistration hashed before any output (prereg_E315.md 4deee455); instrument extract_E315.py 5c234feb, decoy generator 282fba32, Rev EG generator draw_eg.py 8e9e3f6f and lib_draw.py b7fa15b5.

Verdict: FAIL (R2). The register cannot yet be used unchecked.

## Plain-language summary
The walkthrough must show only what the drawings say, so the first step was to pull the water module's parts and pipes straight out of the program that draws the sheets. The parts came out completely: all 34 equipment tags on D-300 were found. A planted fault in a decoy copy (one part removed) was caught. But one of the three pipe runs that D-300's notes describe in words did not come out: the condensate return from the pump through the UV unit to the nutrient tank. The drawing ends that line at a text label, "to TK-NS-Gn", and starts it again at the tank. A person reads that as one pipe; a geometry rule sees two loose ends. So pipe connections cannot be taken from geometry alone.

## Rules
| Rule | Result |
|---|---|
| R1 every D-300 equipment tag extracted | PASS: 34 of 34 |
| R2 three note-described runs reproduced | FAIL: K2 (LCV-SP-208 to TK-W-RES) and K3 (P-W-RES through CV-W-RES to a water line) pass; K1 (P-CD-Gn, CV-CD-Gn, UV-CD-Gn to TK-NS-Gn on CD-Gn-02) fails |
| R3 decoy (UV-CD-Gn removed) fails R1 and K1 | PASS: UV-CD-Gn reported missing; K1 fails |
| R4 reported | 59 derived connections; 14 loose line ends |

## Post hoc finding (after the verdict, disclosed)
K1 breaks between VB-CD-Gn at about (3.55, 7.75) and the tank inlet stub at (2.32, 5.9): the generator draws no line there; a "to TK-NS-Gn" text carries the connection, and both pieces carry the line id CD-Gn-02. So at least some connections live in text and shared line ids, not geometry. The 14 loose ends are candidates for the same convention or for real gaps; they are not yet sorted.

## What follows
E-316 (to be preregistered): instrument v2 joins segments that share a line id and reads "to X" continuation labels, tested on fresh connections from notes not used here (D-301, D-302 and other D-300 notes), with a decoy, and every loose end listed for a human or blind reviewer. Until then the water module's pipes are shown as "from drawing geometry, not reviewed" and the K1 run is entered from the note, marked as such.

## Files
prereg_E315.md, extract_E315.py, decoy/draw_eg_decoy.py, run_real/register_D300.json, run_real/rules.json, run_decoy/rules.json, d300_crop.png, FROZEN_HASHES_E315.txt.
