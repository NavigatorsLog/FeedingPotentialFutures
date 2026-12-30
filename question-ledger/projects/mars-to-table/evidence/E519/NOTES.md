# E-519 (OI-605) design notes, not frozen, written 2026-12-29 13:58 while P409 was with its first reader
Room: HW 1.3667 (half work area), RUN 4.867 per half-row (8 x 0.608), row width 0.575, rows |x| 0.7875, 1.3625, 2.9375; posts 0.036 x 0.042 set inside the tray's own outline.
Faults: two 0.60 trays need 1.20 + gaps, clear between posts 1.175. Tray 0.55 between posts 0.503. Lift carriage 0.26 deep for a 0.60 tray; handoff shelves 0.25.
Ideas:
1 Lower racks: turn the tray, 0.55 along the run (2 x 0.55 + 3 x 0.01 = 1.13 <= 1.175), 0.60 across. Rows then |x| 0.80, 1.41, 3.01 (outer face 3.31; shell at floor 3.472, check ducts, pipes, liner). Lanes stay 1.0 m.
2 Upper tier: tray as now (0.60 along, 8 x 0.60 = 4.80 in 4.867; 0.55 across). Hangers 0.015 rods, outside 0.57, inside 0.60. Tray slides along the row to its end, nothing in the way.
3 Lift carriage 0.62 deep. Free length between carriages 2.733 - 2 x 0.66 = 1.41. Join wash and reseed in one 0.7 station (gantry busy 1 to 3%), so WSH/RSD 0.7 + PCK 0.6 = 1.3 one side, TSD 1.2 the other.
4 Handoff shelves 4 -> 2 (2 to 3 trays a day), 0.62 deep; outer columns then have 2.11 m: CUT 1.0 + BIN 0.65; BNC 1.15 + BIN-R 0.55.
5 Fork must turn 180 degrees (tray hangs 0.345 in front of the arm), so the arm always stands toward mid room.
6 Arm telescopes in four parts, closed length to clear the return duct at 2.80; no air outlet in the path.
Checks: control = today's sizes must fail; every place's tray swept out to the lane and along the tier; lanes 1.0; places >= 1,031; lit area same; shell clearance; E-513 sound test over the whole robot round; gantry time; lift duty with fewer shelves; mass.
7 Better: turn the tray EVERYWHERE (0.60 across, 0.55 along the room), so the arm always meets it the same way. Upper pair of rows: rod .015 + .01 + .60 + .01 + rod + .01 + .60 + .01 + rod = 1.285 wide, |x| 0.500 to 1.785; supply duct inner edge about 1.85 on G4 (0.20 clear of 1.65, E-502), return duct |x| <= 0.48. Lower rows 0.500-1.100, 1.110-1.710 (or aligned under 1.785 with lane 1.785-2.785 and outer row 2.785-3.385; shell 3.472 at floor).
8 Lift carriage then 0.57 deep: free length between carriages about 1.53. WSH .7 + RSD .7 = 1.4 fits. Drum turned a quarter (1.2 across, 0.8 along) + PCK .6 = 1.4 fits. No merging of stations needed.
Options to enumerate: A today (control, must fail), B smaller tray (too few places), C turned below only, D posts at the back only, E turned everywhere. Choose: passes all, least added mass, fewest tray directions.
