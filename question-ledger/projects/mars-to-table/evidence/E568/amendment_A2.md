# E-568, amendment A2: what the first runs showed, what moves, and a rule that did not exist

Written 2027-01-02 after the first runs and before the new layout is judged. AI safety gate not yet passed; human review required (DR-25). Numbers in `inputs_E568_A2.json`.

**1. What came out.**
- Control: without the new rule both old tests pass on the model of Rev GY, as in E-565.
- With the rule, 9 things in each room are not reached: the carbon monoxide alarm of the outside heater (AT-Gn-148) by both bodies, and eight valves of the far racks (four by both bodies, four by the short woman). All the other places that were closed off found another spot. P1 and P2 are right.
- The planted cabinet makes everything behind it fail, as it should.

**2. Why.** `map568.py` draws the free floor. The two cables to the end lamps close the way to the valves behind the end racks. The alarm hangs over a space behind the end racks and the cooler that is closed on all sides, cables or not. Nobody can get in there.

**3. What moves.** (a) The two cables cross 2.19 m up, over the heads, go to the top plug first and from there down along the rack to the lower one. (b) The alarm hangs 1.50 m up on the right side of the cooler, in the air that comes back to the fans. Makers ask for 1.0 to 1.5 m for carbon monoxide; it hung at 2.73 m. Its cable comes from the strip on the right wall and along the top of the end rack, and not from the ceiling through the air.

**4. Rule 2 of the plan was wrong.** It says that E-561 asks for a clip at least every 1.0 m. E-561 has no such rule, and sheet D-424 shows no clip. I looked (`held568.py`, `held_before.json`): in every room about half of all cables go more than 1.15 m from one thing that carries them to the next, the longest 5.5 m. That is what E-567 had asked of the commons and nobody of the rooms. So the rule of DR-246 (at most 1.15 m) now goes for every cable of the growth rooms, not for the moved ones alone.

**5. How they are held.** `holds568.py` walks along each cable and sets a clip with a short bar to a rack, the wall, a cabinet, a tray, a floor beam or the cooler's case, at most 1.0 m on. Not to pipes, ducts, tanks, lamps or anything that moves. Where nothing stands within 0.45 m, the cable lies in a channel between two things that carry it.

**6. Judged by** `held568.py` (1.15 m), `judge568.py` (the room test of E-561: 10 mm free, room for robot, lifts, doors and people; new: the way behind the end racks is a way for people), both reach tests with the rule, then the page tests. Planted: the clips of one cable taken away; a clip put into the new way.

**7. What I expect.** P6: the clips weigh 5 to 15 kg a room. P7: at least one clip lands in the way of somebody or something and has to move. P8: no other cable has to be laid anew but the two fan cables, which hang 2.3 m through the air in front of the cooler.
