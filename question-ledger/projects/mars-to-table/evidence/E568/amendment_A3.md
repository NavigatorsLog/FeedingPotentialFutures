# E-568, amendment A3: what was decided while the clips were set

Written 2027-01-02, after the new layout was judged and before the page tests were done. AI safety gate not yet passed; human review required (DR-25).

1. **Metal pipes across the hatch.** Two cables change from one half of the supply to the other above the hatch, in two metal pipes of their own (D-424, note 2). A pipe carries itself. They are judged as trays are, at most 2.5 m between holds (E-567), and not at 1.15 m. The thin cable of the smoke detector over the lamp drivers goes the same way, 6.7 m long; it lies in a thin metal pipe from now on [CL]. This turns three fails into passes: 2.2 to 2.3 m each.
2. **Angled bars.** A clip may sit on a bar with one bend, 0.62 m long at most. The first version knew straight bars only and left 20 cables without a hold.
3. **Channels.** Where no bar reaches anything, seven cables in each room lie in a channel for 1.2 to 1.6 m: three under the floor and the four of the light curtains. The two fan cables stand in channels of 2.3 m between tray and cooler.
4. **An old fault.** The cable of plant food pump A came down right through the hanger of its own tray. The test of E-561 leaves out the first 0.25 m of a cable and so did not see it. It comes down 6 cm further on now.
5. **The room test** (`judge568.py`) finds 19 places in each room that are nearer than 10 mm to something. All 19 were there before (`judge_before.json`): trays and frames in the floor under the cabinets, where they belong; the detector's cable at its cabinet; and five cables at the edge of the box that stands for the robot in this test. E-563 looked at those five. Only new ones count here, and there is none.
6. **Two places of E-563** in some rooms were refused by the second judge, by 2 mm, or because the head came too near to the shell. They were looked for again 3 cm further from everything, as in E-564. All 594 places and bodies pass then.
7. **P8 was wrong:** the fan cables stay where they are and got channels; the pump cable of point 4 had to move.
