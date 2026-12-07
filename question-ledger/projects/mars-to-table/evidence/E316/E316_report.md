# E-316 report: walkthrough phase 0, connection extraction v2

Date 2026-12-07. Desk experiment by Claude [CL]; build route decided by Christopher 2026-12-07 (built here, finished files committed to the site). AI safety gate not yet passed; human review required (DR-25). Preregistration f86aa89c and instrument 50d42224, decoys DA f6bc8c37 and DB 0a2788b4, hashed before any output.

Verdict: FAIL (R1, R2).

## Plain-language summary
The second version added two ways to follow a pipe across a gap: a shared line number, and a "to X" label. Neither fired. The decoys behaved (DA broke the condensate run; DB lost the damper), but the real run reproduced none of the three fresh air connections on D-310 and still missed the condensate run on D-300. Three D-310 tags with descriptive words ("CTL-Gn controller") were also counted missing.

## Rules
| Rule | Result |
|---|---|
| R1 coverage | FAIL: D-300 34 of 34; D-310 25 of 28 (CTL-Gn controller, DFR-Gn fail-on, GR-Gn growth room: descriptive words not stripped) |
| R2 truths | FAIL: K2, K3 pass; K1, F1, F2, F3 fail |
| R3 decoys | PASS: DA fails K1; DB misses BDD-Gn-A and fails F1 |
| R4 | joins added by shared id or label: 0 and 0; loose ends 14 (D-300), 11 (D-310) |

## Post hoc diagnosis (disclosed)
1. Container boxes: on D-310 the fans, dampers and coil sit inside the AHU-Gn box. A line end touching a fan is also inside AHU-Gn (distance 0), and the tie went to AHU-Gn, so the inner connections were swallowed.
2. Side branches: on D-300 the condensate line's top end is 0.14 in from the vacuum breaker VB-CD-Gn (a side branch), so it snapped there instead of being loose, and the "to TK-NS-Gn" label rule never ran.
3. Tag text with descriptions needs the tag itself taken from the start of the text.

## What follows
E-317: v3 reads "to X" labels before snapping, skips container boxes and prefers the closest, smallest box, takes tags from the start of tag text, and is tested on fresh connections from D-320 and D-330, with K1 to K3 and F1 to F3 kept as regressions.
