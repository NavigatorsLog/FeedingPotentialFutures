# E-477 preregistration (OI-565, TP-37, DR-194): what do the seed cassette fixes cost, and do real parts meet the specification?
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed 2026-12-28 before any listing or source was looked up.

- **Why:** E-474 found three faults in the priced parts list and fixed them on paper with parts described only by a range ("tower-type fins, 0.15 to 0.25 K/W"). Nobody has checked that parts you can buy meet those ranges, or what they cost. The 45 C ceiling for damp seed was an assumption.
- **Instrument:** published listings and maker data sheets for the parts; the E-474 model, unchanged (run_E474.py, box of version 1), for what the chosen parts do.
- **Independent unit:** a listing from a named seller. Two sellers for each part where two can be found; if only one, the report says so. No listing, no price.

## Specification gate (a part passes only on a number printed by its maker, seller or a published test)
| Part | Must have |
|---|---|
| S1 heater pad | 12 V, 8 to 15 W, flat, fits a 160 x 90 mm floor. 15 W is the bottom of E-474's 15 to 23 W limit |
| S2 outside fins and fan | 120 mm fan, 0.25 K/W or less, and a contact face that covers the 40 x 40 mm cooler module |
| S3 inside fins and fan | 0.40 K/W or less with a fan of 1 W or less, and it fits the 160 x 90 x 60 mm base |
| S4 vent tubes | 6 mm bore, two lengths of 100 mm, a material sold for food, water or air |

## Rules
- **R1 "Cheap":** E-474 called the fixes cheap. That stands if they add no more than $50 to one cassette at the high price, after taking off the parts they replace [CL].
- **R2 Works with real parts:** put the printed resistances and watts of the parts that pass into the E-474 model. J1 (hold 4 C) must stay at 95% or more. If S3 has no part that passes, J1 is reported at the best printed value and the design goes back to "marginal" if it falls below 95%.
- **R3 Seed ceiling:** if a published seed-drying source gives a limit for damp seed (above 18% water) lower than 45 C, that limit replaces it and J5 (heater stuck on) is rerun. If 10 W then fails, a thermal cut-out is added to the parts list and priced.
- **Control:** reprice two unchanged E-447 parts (Adafruit 1150 pump, $24.95; SHT45 sensor, $12.50). If either moved more than 10%, every E-447 price is marked as needing a fresh look.
- **Decoy:** the old 50 W pad and the small fins that come with the cooler kit go through the same gate. Both must be turned down.
- **Reported whichever way it lands.** Nothing is bought.

## Predictions
- S1, S2 and S4 pass; S3 is the hard one and may have no part with a printed number.
- The fixes add $25 to $60 for each cassette, so R1 could go either way.
- The seed ceiling comes down (I recall drying advice below 40 C for damp seed), and 10 W stuck on then fails.

## Not covered
Shipping and tax, whether seed sprouts, how fast heads dry, and eight-day shoot height (still to be measured at home, OI-565).
