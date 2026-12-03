# E-245 preregistration: drawing Rev EA, drain-tank vent outlet on D-321 (G216)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03, before Rev EA was built.

Plain-language summary: hazard G216 says each drain tank's nitrogen must vent where nobody breathes. This revision draws that control on D-321 Detail A: the open tank, its vent line, a vent outlet at the room's return-air inlet at least 1.7 m from any work or walk position, the entry rule after a power loss, and a new hold for what is still unknown (are the room oxygen analyzers powered through a room power loss, and where exactly the outlet sits in the room). Nothing else in the design changes.

Instrument (frozen with this file): the standing drawing checks, the same as every revision: check_e245d.py (a copy of E-218's checker, rules D1 to D20 unchanged; registry_e245.json adds one value, 1.667 m from E-243, and the sources E-242, E-243 and DR-92), frame_check.py.

Decision rules:
- R1 every automatic check D1 to D20 at zero and the frame check passes.
- R2 D-321 carries: the vent line from TK-DB-Gn-A to a vent outlet VO-DB-Gn-A; the 1.7 m clearance; the entry rule; the new hold (HOLD 161, OI-303).
- C1 control: every other sheet's manifest is unchanged from Rev DZ apart from its title block (revision letter, date, checked-by) and the register and history sheets D-003, D-004 and D-005, which must change only by the new hold and the new revision row.
- C2 decoy: the checker must fail a copy of the D-321 manifest with the 1.7 m value changed to 1.9 m (D8, number not in the registry) [CL: the rule letter is taken from the checker's own number test].
Reported either way.
