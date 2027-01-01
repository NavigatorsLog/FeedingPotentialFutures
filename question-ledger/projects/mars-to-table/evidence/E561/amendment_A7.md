# E-561, amendment A7: cables against each other

Written 2027-01-01 after the walkthrough with the cables had been built, when ends.py (E-525) had read it. AI safety gate not yet passed; human review required (DR-25).

judge561.py compared every piece with everything that was in the model before, but not the new pieces with each other. ends.py found what it missed, in every room alike: two places where one cable ran through another, one where a cable ran through the edge of its own tray, and three cables that began up to 0.15 m beyond the end of their tray. The judge now compares cables with cables (2 mm) and with trays and hangers that are not theirs (1 mm). The old layout fails it at six places, three of them the one cable that ends in a tray on purpose. Four cables moved by 5 to 20 cm and two trays grew by 0.13 and 0.20 m. Lengths, sizes and weights change by less than 0.5% and are not run again.
