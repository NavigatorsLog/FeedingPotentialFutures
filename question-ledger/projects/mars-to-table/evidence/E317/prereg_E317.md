# E-317 preregistration: walkthrough phase 0, connection extraction v3

Date 2026-12-07. Follows E-316 (FAIL: container boxes swallowed joins; a side branch pre-empted the label rule; descriptive tag text). Plan by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## Instrument v3 (frozen before any output)
extract_E317.py, sheets D-300, D-310, D-320, D-330, Rev EG generator unchanged. Joins at each line end, in order:
1. label: a text of role "ref" ending "to X" (X a symbol tag on the sheet) within 0.3 in of the end joins the end to X, and nothing else [CL; widened from "to X" to "... to X" after reading D-320's drawing code, which writes "CW-Gn-18 to TK-CT-Gn"];
2. symbol: among symbols within 0.15 in, skipping container boxes (a box that wholly holds another symbol's box), the closest wins; ties within 0.01 in go to the smallest box [CL];
3. junction: within 0.03 in of another line;
4. shared id: a loose end joins other loose ends of lines with the same non-empty id.
Tags are taken from the start of tag text (the first token shaped like a tag), so "CTL-Gn controller" counts as CTL-Gn.

## Fixed truths
Regressions (seen before): K1 to K3 (D-300), F1 to F3 (D-310), as in E-316.
Fresh, from notes of sheets whose geometry has not been extracted:
- G1 PSV-Gn-306 reaches TK-CT-Gn; G2 PSV-Gn-316 reaches TK-CT-Gn (D-320: "relief valves PSV-Gn-306 and PSV-Gn-316 discharge to closed catch tank TK-CT-Gn"); other symbols allowed between.
- G3 TCV-EM-506 and HX-EM-01 are joined in the emergency loop (D-330: the bypass "shuts and all loop flow passes through HX-EM-01").

## Decision rules
- R1 coverage on all four sheets, 100%.
- R2 all of K1 to K3, F1 to F3 and G1 to G3.
- R3 decoys: DA (from E-316) must fail K1; DC, a copy with TK-CT-Gn not drawn, must miss TK-CT-Gn and fail G1 and G2.
- R4 reported: joins by each rule, loose ends per sheet.
- PASS only if R1 to R3 pass. Reported either way.

## Stopping rule [CL]
If E-317 fails, connections will be written explicitly into the drawing generator (a from-to record on each line), not inferred again; that becomes a drawing revision with its own review.
