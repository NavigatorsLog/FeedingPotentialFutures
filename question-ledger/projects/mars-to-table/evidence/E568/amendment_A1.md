# E-568, amendment A1: how the new rule is put into the old programs

Written 2027-01-02, before the first run. AI safety gate not yet passed; human review required (DR-25).

1. `joinrule.py` holds the rule. `run563j.py` and `reach564j.py` are the two old programs with two lines changed each: they load the rule and tell it the room. With `JOINRULE=0` they are the old programs again; that is the control.
2. The free floor is worked out from the triangles of the page without what moves (robot, doors, hatches), as in `joined567.py`, where the 145 cases were counted. The plan said that nothing but the steps is taken away; this is the one thing more, because the robot can be sent away and a door opened.
3. The planted cabinet stands across the cross aisle at the far end of a room (z 6.45 to 6.85), `PLANT=cabinet`.
4. The model is the page of release 2027-01-02-RevGY-E-567 as dumped on 2027-01-02 (`/tmp/dl_567`, clouds of 04:16).
