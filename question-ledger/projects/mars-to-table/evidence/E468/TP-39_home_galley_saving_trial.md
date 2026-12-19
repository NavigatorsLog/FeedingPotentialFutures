# TP-39: home galley saving trial (family-style service)

AI safety gate not yet passed; human review required (DR-25). Written under DR-186 for OI-543 option C (E-459) and as a first step toward OI-249. Fixed before any data (FROZEN_E468.txt). [CL] marks Claude's choices.

## Plain-language summary

- **Question:** E-459 guessed that serving meals family-style (shared bowls, people serve themselves) removes 50 to 100% of the time spent plating and serving. This trial measures that share in a real kitchen.
- **Cost:** nothing. It uses your own kitchen, a phone stopwatch and the meals you already cook.
- **What it can and can't show:**
  - **can:** the share of serving and cleanup time family-style saves. That share carries over to the base, because plating is the same work at any air pressure.
  - **can't:** cooking times at the base's low pressure. Those stay with the full kitchen trial (OI-249).

## How it runs

- **Fair comparison:** 8 home menus, each served once plated and once family-style. The order is fixed in advance (TP-39_log.csv), so the easier way never gets the easier nights.
- **Independent unit:** one meal.
- **What is timed (phone stopwatch):**
  - **plating and serving:** from "food is ready in the pots" to "everyone has their first serving";
  - **serving-ware cleanup:** washing and putting away the plates, bowls and serving dishes. Family-style may add serving bowls, so this counts against it as well as for it;
  - **food prep before serving, the placebo check:** this should not change between the two ways.
- **Also logged:** the number of people eating, and anything unusual (a guest, a rushed night).
- **Who times:** whoever is free. Where possible, not the person cooking.
- **Optional dough-press arm (E-459 L3):** only if a tortilla or dough press is already on hand or can be borrowed. Nothing is bought for this trial. Time pressing 8 flatbreads against rolling 8 by hand, 4 rounds each.

## Decision rule (fixed now)

- **Measured share f** = 1 minus (family-style plating, serving and cleanup minutes per person) divided by (plated minutes per person), paired by menu. Report the median and a 90% interval, by bootstrap over menus (10,000 draws).
- **Credit to the base:** f (lower 90% bound) × 1.43 to 1.47 h a week (E-459's plating and serving base for 15 crew).
- **SUPPORTED:** the lower bound of f is at least 0.50, E-459's low end. The galley saving then counts at the measured value.
- **NOT SUPPORTED:** the upper bound of f is below 0.50. No credit, and E-459's L1 range is struck.
- **UNCLEAR:** anything else. Run 4 more menus once, then report as it lands.
- **Placebo check:** the median food-prep time must differ by no more than 10% between the two ways [CL]. If it differs by more, the nights weren't comparable, and the result is reported as confounded.
- **Context for the result:** family-style alone closes the 0.83 to 1.24 h plant-care gap only if f is 0.56 to 0.87 or more. Below that it needs a partner, the dough press (DR-177).

## Limits

- One home kitchen and one household, at sea-level pressure.
- Plating minutes per person at home may differ from a crew of 15. The share f is what carries over, not the minutes.
- Maturity on a pass: one measured look (E4 at component level for this lever only).
