# WW-D-035: Logistics and manifest planner, deep walk (QUARANTINE, v4)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough v4 deep walk, not part of the design record (PROTOCOL_v3.md, PROTOCOL_v4.md). Written by Claude [CL] after the test list was sealed (e592238f). Trade practice is marked [CL]; it is general knowledge, not a design claim. Role WW-R-034.

## Capability card (WW-C)
- **Touches (L2):** each Moon crew and food flight carries the Earth half of the diet for the 171.2-day gap plus 30 days, about 369 kg more per flight [DR-91]; the 2.0 t reserve [DR-91].
- **Checks the trade makes (L3):** manifest mass by flight, shelf life against use date, spares by flight [CL].
- **Numbers those checks need (L4):** food shelf life, spares mass per flight [CL].

## Chains
### 1. Plan the Earth food on a Moon flight (Curiosity)
- **L1 Task:** Plan the Earth food on a Moon flight.
- **L2 Thing:** the Earth half of the diet plus 30 days [DR-91].
- **L3 Check:** each food must still be in date when eaten, up to the 192-day late case [DR-91].
- **L4 Basis needed:** the shelf life of each Earth-supplied food.
- **Finding:** DR-91 sizes the margin by mass and time; the shelf life of each food against that time is not given. (WW-N-0133, L4, Curiosity)

### 2. Allocate spares to flights (Process)
- **L1 Task:** Allocate spares to flights.
- **L2 Thing:** spares (OI-464 covers the twin only).
- **L3 Check:** each flight carries a spares allowance [CL].
- **L4 Basis needed:** the spares mass per cargo flight.
- **Finding:** The record has no flight spares mass allowance. (WW-N-0134, L4, Process)

### 3. Track what is on the base (Responsibility)
- **L1 Task:** Track what is on the base.
- **L2 Thing:** the reserve and arrivals [DR-91].
- **L3 Check:** the planner needs a stock count each sol [CL].
- **Finding:** not pursued to a need in this walk; the basis may already be in the record [CL].
