# E-338 report: Rev EK small fixes, and hold numbers pinned

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary

- Five small places where a drawing, the 3D scene or an image caption said more than its record supports are fixed:
  - D-201 now flags its 272.7 kW food-system load as due for re-size (HOLD 151).
  - D-700 and D-400 no longer credit DR-15 for the second connector's 48 m. The length is HOLD 64's.
  - The 3D scenes now show the growth cylinders at 13.67 m instead of a rounded 13.66 m.
  - EA-03's caption now notes its ring spacing.
  - Every concept image now says which drawing revision it was checked against, beside the current one.
- The biggest finding was an accident. My first build of these fixes silently renumbered six holds, because holds were numbered in the order the drawing program first met them. That is almost certainly how the old numbering drift started. Every hold number is now pinned, and the build refuses a hold that has no pinned number.
- Two of my own advance rules failed their purpose and were replaced openly. One was a check tolerance too loose to catch its planted error, fixed before running. The other was an image-dating rule my hand check showed wrong, fixed after the check.

## Checks (prereg_E338.md, amendment 1)

| Check | Result |
|---|---|
| R1 drawing | Pass after a fix. The first build put HOLD 64's item earlier in the program, so it took HOLD 59 and the holds numbered 59 to 63 each moved up one; caught by comparing the registers before anything was published. Now every number is read from Rev EJ's register (164 pins), the build stops on an unpinned hold (it did so on its first run, for the decoy sheet's hold, which is the one place left to number freely), and an end check refuses duplicates or numbers that differ from their pins. Final: D1 to D20 pass, frame 0, 164 / 67 / 97, register changes only in the sheet lists of HOLD 64 (adds D-700) and HOLD 151 (adds D-201); content changes on D-001, D-003, D-005, D-006, D-201, D-400, D-700 only |
| R2 scene | Pass. As preregistered, G7's 0.005 m tolerance could not tell 1.93 from 1.925, so the planted copy would have passed; amended to 0.001 m before any run (amendment 1). The old scene fails G7 on all five Mars vessels; the new scenes pass G1 to G7; every 7.7 m vessel in all three scenes has a 1.925 m head and 13.67 m (growth) or 12.67 m (commons) cylinder; overall lengths unchanged. Browser acceptance: see the release check |
| R3 images | Pass after a rule change. The preregistered rule (the latest experiment cited in the check text) took later correction notes for the check: LB-03 and LB-08 name Rev AH yet mapped to AX; EA-01 was checked with E-097 yet mapped to E-118. Replaced by: read only the first sentence, the "Checked against..." clause; a revision named there wins, else an experiment cited there mapped through D-001's table, else "not recorded". Hand checks repeated: LB-08 Rev AH (named); EA-01 E-097 maps to Rev AL (AL cites E-095, AM cites E-102); MO-07 E-100 maps to Rev AL. 19 images mapped, 7 not recorded. EA-03's text names about 9 rings against about 14 drawn |
| R4 consistency after publishing | See the release check |

## Also corrected

- OI-434: E-333's side finding said D-204 prints the 272.7 kW load; it does not (checked in Rev EJ). Struck through.
- OI-436's root cause is now recorded (first-use numbering).

Files: E338 folder (prereg, amendment, draw_ek.py, hold_pins_RevEJ.json, provenance_ek.py, check_g7.py, images_f7.py and its log).
