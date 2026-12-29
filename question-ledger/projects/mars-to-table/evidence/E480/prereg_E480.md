# E-480 preregistration: how the hatches open, close, latch and seal
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed 2026-12-28 before the run. Hand sums done while reading (about 1 kPa across the door, a jack stroke near 20 mm, about 41 N of foot grip on the Moon) were known, so the predictions below are not blind.

- **The ask (Christopher, 2026-12-28 17:15 and 17:16):** "Beware access and egress points though (hatches). How does it open? Mechanically, electrically, both? In the walkthrough the hatch slides away like star trek. But then you walk through the wall." "And if there isn't a solution, you work out the solution."
- **What the record already fixes:** crew open hatches by hand; they close themselves; the door is a plug on the corridor side, seated by corridor pressure; a valve evens out the pressure from either side; a "seal-break assist" is named but never described (D-400 notes 4, 7, 10; D-700).
- **What it does not fix:** opening size (HOLD 162), hinge side and swing, latch, closer, seal-break assist, forces, door mass, sill and step (OI-578).

## Rules
| Rule | Pass |
|---|---|
| H0 Control | the leak model gives the recorded 2.3 to 2.4 kPa for the old 0.20 m valve and 0.96 kPa for 0.25 m, within 5% |
| H1 Opening | take the smallest candidate that passes every must-pass item and fits the corridor wall. Decoy: 1.02 by 2.20 m must not fit the wall |
| H2 Way past | with one door open at 95 degrees, at least 0.813 m of corridor stays free; the door never touches a cabinet; with both facing doors open, the way between them is at least 0.813 m |
| H3 Leaving a leaking room | with the valve held open and a 100 mm hole, the lever needs no more than 58 N, and once the jack has done its stroke the door needs no more than 40 N at the handle. Take the shortest stroke that passes. Controls: no jack must fail; the old 0.20 m valve is reported |
| H4 Everyday use | lever at most 58 N; door at most 40 N at the handle against its closer, in Moon, Mars and Earth gravity |
| H5 Closes itself | with no power, from 95 degrees, within 10 s on a floor out of level by 1 degree, edge no faster than 0.30 m/s. Take the weakest spring that passes |
| H6 Shutting out a corridor leak | a person in the room can pull the door shut and latch it against a 100 mm hole in the corridor with at most 58 N, using the valve and the lever. Control: with the valve shut it must fail |
| H7 Holds the other way | with the corridor at vacuum and the room at 73.0 kPa, leaf stress is under half of yield and each bolt under its shear limit |
| H8 Time | one person, either side: at most 60 s on an ordinary day and in a leak (estimates) |
| H9 No power | every step works with both power boards dead. Control: a powered sliding door is scored on the same rules |

- **Fair comparison:** a powered sliding door ("Star Trek") and a hinged door with a motor are scored on the same nine rules.
- **Reported whichever way it lands.** If no candidate passes, that is the finding and the hold stays.
- **Predictions [CL]:** 1.02 by 2.032 m; jack stroke 15 to 25 mm; no jack fails; the sliding door fails H9 and the fit beside the power boards.
- **Not covered:** seal leak rate, wear, dust, cold, fingers and pinch points, fire rating, real crew timing, vessel stress around the opening. A pressure-vessel engineer, a human-factors reviewer and a mock-up must check this before anyone relies on it.
