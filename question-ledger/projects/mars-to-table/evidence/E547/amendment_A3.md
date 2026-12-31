# E-547 and E-548, amendment 3 (written after the first sign check)

*AI safety gate not yet passed; human review required (DR-25).*

**First run of the sign check (results_signs_first.json).** 122 signs, none too small, no kind missing; 40 of them could not be seen from eight in ten of the places counted. One was a plain mistake: the sign for the breathing sets in the lock sat inside the wall. Two more are really hidden (the power panel's sign in the commons behind the stores, the corridor's second power panel behind a fan coil). The rest came from what I counted: every place on the floor within 6 m, also in the next aisle behind a rack, and for markings on the floor also from 5 m away, past a dining table.

**What changes.**
1. The rule set in advance says "from each way people come". The places are now the ways people walk (src/escape.js, the same lines the escape lights follow), every 0.25 m, in the middle and 0.25 m to each side, in the same space. Reading distance, angle and the eight in ten stay.
2. A marking on the floor speaks to whoever is about to step or put something there: it is judged from 2.5 m.
3. Signs that still fail are moved or repeated, not excused.
4. A sign that is repeated for one and the same thing (hung over the corridor for the habitat, the oxygen-rich air, the way out and "no air outside"; over the floor cover; the commons' way out) counts together with its twin: each place must see at least one of them.
5. The four stop buttons of a room stop the same robot, so a place counts when it sees the sign of at least one of them.
