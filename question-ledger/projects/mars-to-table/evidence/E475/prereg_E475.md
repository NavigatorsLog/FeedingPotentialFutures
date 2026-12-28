# E-475 preregistration: escape times at the drawn room sizes

AI safety gate not yet passed; human review required (DR-25). Written by Claude [CL] 2026-12-28, before run_E475.py was run.

**Question.** D-611 gives the time until the oxygen reaches the escape floor for a 1,000 m3 room and a 5,000 m3 base. D-400 draws 743 m3 and 3,903 m3. What are the times at the drawn sizes, and which printed rules stop working? This answers finding F1 of the 2026-12-21 drawing review.

**What I already knew (so this is not a blind test for these).** Earlier today I ran the same script at 743, 520, 3,903 and 2,732 m3 to check Duet's plan, so I have seen those times and know the "3 minutes" rule fails for the 100 mm hole. Not yet seen: the commons, the time to leave one room, the corridor case with the real valve, the liner sensitivity and the floor openings.

**Instrument, fixed.** e299_blowdown.py (ba9ac623), unchanged from E-299 and E-300. Floor 100 mmHg inspired at 34% O2 (DR-93). Each time is the shortest and longest over hole coefficient 0.6 to 1.0 and the two heat cases. Rounding as in e300_values.py.

**What counts as the air in a room.** Nobody has measured how much space equipment takes. So every room and base time is a range from 70% of the drawn volume (shortest) to all of it (longest). Spine segments stay at 78 m3.

**Controls.**
- **C1:** at 1,000, 5,000 and 78 m3 the script must give all nine times printed on D-611 Rev FR, to the character. If not, the run is void.
- **C2:** my own two-volume corridor model must give E-134's 5.08 and 3.81 min within 0.05 min at E-134's inputs. If not, the corridor result is void.
- **C3:** a second calculation (step by step, other gas constants) must agree within 3%.
- **C4, decoy:** one old time (1.7 to 3.9 min) is planted in the new table. The read-back check that will be used on the drawing must catch it, and must pass the clean table.

**Rules.**
- **R1 (leave one room):** for each hole, the crew "clears" if the conservative time to leave (alarm, reaction, walk, one hatch) is no longer than the shortest time to the floor. Same for one spine segment.
- **R2 (the 3 minute rule):** D-611's "never later than 3 min after the alarm" stays only if, for every hole on the sheet, 3 min plus the conservative time to leave fits inside the shortest time. If it fails for any hole, the line is struck and DR-93 (leave at the alarm) stands alone.
- **R3 (walk to the habitat):** report whether each hole leaves 23.7 min. This is the fire route. It decides nothing for a leak, because the room hatch isolates the leak.
- **R4 (D-400 note 10):** the note takes the corridor range, room and segment together, on the DR-93 floor.
- **R5 (openings):** report the opening area needed so that air under the floor and above the ceiling can reach the crew without loading the floor by more than 0.5 kPa. Without those openings the crew only has the air in the room box.

**Predictions.** Leaving one room takes about 2.5 min conservative, so 10 and 25 mm clear and 100 mm does not. R2 fails. The corridor time lies between 1.0 and 3.2 min. Openings needed: under 0.1 m2.

**What would change on paper.** D-611, D-400 note 10, the pages and answers that quote the old times. DR-93 itself does not change.

**Maturity before the run:** 1. It can reach 4 for the times (two calculations and a control) and no higher than 1 for the time to leave a room, which rests on assumed walking, reaction and hatch times. No drill has been done (DV-162).
