# E-552: is every way out really open? (2026-12-31 13:58 PT) [CL]
AI safety gate not yet passed; human review required (DR-25).

**Where it comes from.** Christopher, 2026-12-31 13:56, with four phone pictures: "Insulation is in the way when using the way out hatch. You phase through it". In G3 the escape door XO-03 stands open and the triangle lining of the wall is still behind it.

**Question.** Can a person go through every way the page offers, without crossing anything solid?

**Ruler, fixed now.** through_E552.py (hash in FROZEN_E552.txt). The page's own code moves the camera; nine lines round the head and chest are drawn every 0.05 m. Any visible surface met, from either side, counts. Ways: XO-01, XO-02, XO-03 both ways, both cellar stairs both ways, the surface lock out and back: twelve ways, on a phone for Mars and on a desk for the Moon. The five room doors, the two corridor doors and the Lookout door stay with walk_check_E480.py, which already counts this.

**Rule.** PASS if all twelve ways arrive and no line meets anything, on both screens. One crossing is a FAIL.

**Control.** The page that is live now (release RevGO-E-548) must fail at all three escape doors, on the parts SHL-Gn and SHL-C1. If it passes, the ruler is worthless.

**Planted fault.** After the repair, a panel is hung across one tunnel. The ruler must name it.

**What I expect.** P1: the live page fails at the three escape doors and nowhere else. P2: the lining and the inner hull are both uncut, two surfaces a room. P3: with holes cut in both, all twelve pass. P4: at most 1,000 more triangles a room.

**Why it was missed.** rib_check.py (E-531) reported at every release that all 117 of its lines hit SHL-Gn in every opening. The number was compared with the release before, not read. walk_E548.py checked that one arrives, not what one passes through.

**Also to be looked at with the eye:** pictures from inside each open door, both ways.

## Amendment 1 (14:00 PT, after the first screen of the control, before the repaired page was run)
The route out of the surface lock ended at x = 35.3 m, on the lock's own steps, where the page does not yet say "outside": the way counted as not arrived although nobody was stopped. walk_E548.py goes on to (38, 0) and (40, 6). through_E552.py now does the same. Nothing else changes; the control is run again.
