# E-547 and E-548, amendment 2 (written before the model checks were run)

*AI safety gate not yet passed; human review required (DR-25).*

1. **Lamps.** The first sum hung a lamp every 3.0 m at 2.2 m above the floor, wherever that was. A lamp has to hang on something. For every half metre of way the model was asked what is overhead (lampspots.py), and the fewest lamps that keep the same rule were chosen from those places (lamps_choose.py), counting the shadows of racks and machines and only light within the same space. The rule (10.8 lux on average, 1.1 at least, 40 to 1, 0.55 with any one lamp dead) is unchanged and is now asked of each space by itself, which is harder. Floor points under furniture are left out, because nobody walks there. The same choice is checked again on the Moon.
2. **Signs, how "in view" is counted [CL].** The way points are the places on the walkable floor, 0.25 m apart, in the same space, within the reading distance (a hundred times the sign's height, 6 m at most) and at most 50 degrees to the side of the sign's face. Eyes are 1.62 m up. The sign passes if its middle can be seen from at least eight in ten of them and from at least one. Crew figures, plants and carts are not counted as hiding it, because they move.
3. **Low beams.** The rule names them; no sign for them was drawn. One is added at each escape door, whose opening is lower than a standing person, and at both ends of the cellar.
4. **The lamps of the hatches' number plates.** The number of a hatch moves up and gets smaller where safety signs hang below it, so that neither hides the other.
5. **Robot.** The robot in the model stops when somebody's middle is 0.05 m short of the middle of the striped line, 2.25 m from the work area.
