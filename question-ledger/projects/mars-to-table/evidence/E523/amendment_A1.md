# E-523 amendment A1 (2026-12-29 17:34 PT), after the first model check
The first check of the robot's new round (robot_round_first.json) found two faults in the harvest cell as adopted in E-519, both real:
1. The fork that carries a tray from below has no way to let go of it on a lift without sliding back out, and the stations stand in the way.
2. At the two lifts beside the tuber drum the arm would cut 35 mm into the drum's frame. E-519 had checked only the lifts by the wash station.
Change [CL]: the robot takes a tray by its side wall, with two hooks and a pad, and its arm stands in the walking lane beside the lift. Every lift has one lane next to it. The wrist still turns 180 degrees.
Rule G1 (added now, after seeing the faults): at all 8 lifts and both handoff shelves the arm must come down, take a tray, lift it, set it down and leave without touching anything by more than 5 mm; and in the whole round no moving lift may come within 50 mm of the bridge, the carriage or the arm.
Nothing else in the plan changes.
