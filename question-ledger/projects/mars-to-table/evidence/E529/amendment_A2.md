# E-529 amendment A2, 2026-12-30 08:06 PT, written after the second run
AI safety gate not yet passed; human review required (DR-25).

The water check of A1 failed. With thinner walls, 746 L would come back in G2 and 755 L in G3 against an overflow at 736 L. **G3 was already over by 3 L in E-527 (228 + 511 = 739) and I had not said so.** G3 cannot run a lower level: 228 L is its least for 2 h of use.

**Change [CL]:** three kinds of pumped line get smaller, so they hold less. Risers of the inner racks 31.75 to 28.58 mm outside (1 1/8 in); mains of the inner racks 63.5 to 60.33 mm (2 3/8 in); mains of the wall racks 38.1 to 31.75 mm (1 1/4 in). No route moves.

**Must hold, all of E-527's rules again:** every pumped line at most 1.2 m/s with one pump; pump at most 2.14 kW at every site; drains at most half full on the Moon; every pipe joined; no clash; and now, in every room, water in the tank plus everything that runs back in a freeze at most 736 L. If one fails, this change is dropped and the tank grows instead.

**Bookkeeping after both amendments (same file, 08:07):** run_E529.py now reads the new sizes, checks that the walls it picks are the walls in the pipe list, and adds up the mass register. The stands under the corridor (E-505: 45 kg in aluminium, 130 in steel) become aluminium, 45 to 65 kg each [CL].

# Amendment A3, 2026-12-30 08:19 PT
Two things changed because of E-531 (escape doors that fit between the shell's ribs). The pipe list now leaves out the rack bays beside the new door places; all rules were run again and pass with the same figures. In the materials list the escape tunnels move from the doors' line (6061-T6) to the corridor's line (Al-Li 2195-T8), because E-531 sizes them as welded shell. The number of kinds stays 80.

# Correction A4, 2026-12-30 09:15 PT
A blind reader found a wrong test number. TP-03 is the flour dust test. Flame tests of cabin materials are TP-01, whose list already names ETFE cable insulation; motors and cables run to fault are TP-10. The sheet, the results and DR-216 now say TP-01. No choice changes.
