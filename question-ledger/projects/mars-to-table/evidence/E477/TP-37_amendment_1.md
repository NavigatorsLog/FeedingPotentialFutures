# TP-37 amendment 1: parts and added checks (E-474, E-477, OI-565)

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

TP-37 itself is unchanged. No hardware exists and no data has been taken, so this changes the plan before the test, not after a result. Its decision rules, batch counts, comparison and planted faults all stay as frozen. **Nothing here approves spending.**

## Parts (each cassette)

1. **Heater:** ~~12 V 50 W pad~~ 12 V 10 W silicone pad, 60 x 60 mm.
2. **Heater cut-out (new):** a second temperature sensor with its own relay that switches the heater off at 32 C, whatever the controller is doing. The working range stays 28 to 30 C.
3. **Outside of the cooler module:** ~~the small fins in the kit~~ a tower cooler with a 120 mm fan, 0.15 K/W or less on check A.
4. **Inside of the cooler module:** the small fins in the kit stay, with the inner fan of 1 W or less.
5. **Vent (new):** two tubes, 6 mm bore, 100 mm long, open to the room. The inner fan pushes about 1 litre a minute through them while drying.
6. **Box:** ~~140~~ 160 x 90 mm inside, base 60 mm high, clear top 160 mm high.

## Checks before any seed goes in (new)

| Check | Pass |
|---|---|
| A. Outside cooler on a heated copper block, 30 to 60 W | 0.15 K/W or less. If it fails, change the cooler before building |
| B. Empty cassette, chill stage, 24 h | holds 4 C, within 1 C, in the warmest room planned. If it fails with a good outside cooler, fit better inside fins |
| C. Empty cassette, heater wired on for good, controller off | the cut-out holds the air at or below 32 C for 12 h |
| D. Vent flow while drying | 0.8 L/min or more |
| E. Eight-day shoots, ten seeds on wet paper | tallest shoot under the clear height of 160 mm; if not, raise the top |

A cassette that fails B, C or D is repaired and checked again before it joins a batch. All results are kept and reported.

## Cost

About $1,410 to $2,890 for the whole test, before tax and shipping (E-477). It was $1,170 to $2,850 (E-447).
