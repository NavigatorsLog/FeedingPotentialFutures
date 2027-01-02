# E-568: growth rooms: a way to every place where somebody has to stand

Preregistration, written before the tests run with the new rule. AI safety gate not yet passed; human review required (DR-25). [CL] = Claude's choice.

## Why
E-567 found that the reach tests of E-563 and E-564 looked for a free spot for a body and never asked whether a person can walk to it. Known before this plan: of the 1,660 standing places those tests chose (four rooms, two bodies), 145 do not join the aisle. 96 of them join when two cables of E-561 in each room are taken away. The other 49 are spread over about ten spots (OI-653). Not known: whether another spot, which a person can walk to, serves the same hand.

## Question
Can a short woman and a tall man walk to a spot from which they reach every thing on the lists of E-563 and E-564? If not, what has to move?

## Instrument, fixed here
- The programs of E-563 (`run_E563_A8.py` with `reach563_A8.py`, `pole563_A8.py`) and E-564 (`reach564.py` with `reach563_A10.py`), unchanged, with one rule more: the spot where the feet are must join the centre of the aisle by free floor. Free means a path 0.40 m wide between 0.06 and 1.60 m above the floor (DR-246), on a 4 cm map, spots within 0.10 m of it allowed.
- The stored steps count as taken away, because somebody is using them. Nothing else is taken away.
- The model is that of Rev GY (the page as released), both growth seasons as the old programs had them.
- Control: the same programs without the new rule on the same model must pass what they passed in E-565. If they do not, the model changed and that is looked at first.

## Rules
1. Every thing on the lists (`things`, `pole`, `top_lamps` of E-563; every valve and joint of E-564) is reached by both bodies from a spot that can be walked to. Cases of the old layout (`as_was`, `floor_only`) and planted ones do not count.
2. What moves keeps the rules of the experiment that placed it: cables 10 mm free, a clip at least every 1.0 m, drop at most 3%, halves apart (E-561); pipes their holds (E-562); lamps and heads their reach (E-563).
3. The ways of the visitors, the escape light, the signs and the hatch ways pass as before.
4. The fix that moves the fewest parts is taken. Within the same number the one with less added weight [CL].
5. If a thing cannot be reached by a way, it is said on the sheet, with what has to come down first.

**Planted faults:** a closed cabinet across the cross aisle at the far end must make the places behind it fail; a valve put 0.9 m behind the last free spot must fail.

## What I expect
P1. Of the 49 other places at least half find another spot without any change. P2. The gas detector at the far end (1.5, 2.73, 7.80) fails for both bodies, because the space behind the end racks is closed. P3. With the two cables moved, every valve and joint of E-564 passes. P4. Moving the cables adds less than 5 kg a room. P5. At least one thing turns up that neither test had on its list.

## What counts as a win
Rule 1 holds for all things in all four rooms after the fix, and the planted faults are caught. Anything less is reported as it is.
