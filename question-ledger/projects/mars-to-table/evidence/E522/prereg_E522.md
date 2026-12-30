# E-522: how much oxygen does a wheat stand really make? (OI-610)
Navigator's Log R&D. AI safety gate not yet passed; human review required (DR-25). Choices are Claude's [CL]. Frozen 2026-12-29 15:36 PT.

E-517 found that BioSim's wheat model gives 96 g of oxygen per m2 a day at NASA's nominal light (115 mol per m2 a day), where our tables plan 56 (NASA's Baseline Values, Table 4-91). Which is nearer to wheat that was measured?

**Not blind:** one figure was seen in the search results before this was written: a 20 m2 stand in NASA's Biomass Production Chamber fixed a net 860 g of CO2 a day over 86 days. Its light had not been read yet.

## What I measure with
Published whole-stand measurements of wheat grown from seed to harvest, or most of it, with the light stated. Two kinds: (a) net CO2 taken up per day in a closed chamber; (b) total dry biomass at harvest, turned into CO2 with 42% carbon. Each is written as **net grams of CO2 per mole of light**, so stands at different light can be compared. Oxygen is taken as 1.0 to 1.1 mole per mole of CO2.

## The comparison
- Our plan: 77 g CO2 at 115 mol, 0.67 g per mole; 50 g of biomass a day.
- BioSim: 96 g O2 at 115 mol.
- Each stand's figure times 115 is what it would make at our light if its efficiency held. Stands above 1,000 micromoles per m2 a second are shown apart, because our wheat gets about 1,600 and efficiency falls with light.

## Rule
Take the lowest and highest measured efficiency among stands at 1,000 micromoles or more if there are at least two, else among all.
- Range at 115 mol holds 56 g O2 and not 96: **keep 56**, state the range.
- Holds 96 and not 56: **our plan is too low**; the oxygen balance and the harvest are worked again before anything is changed.
- Holds both or neither: keep 56, state the range as the uncertainty, and say the answer needs a grow test.

## Second look
Our own numbers must fit together: 20 g of grain and 30 g of straw a day hold a fixed amount of carbon, and the oxygen that goes with it must be within 10% of 56. The same sum on BioSim's own harvest must be within 10% of its 96. If both hold, the two differ in how much wheat they grow, not in how a plant makes oxygen.

## The link to light
If measured stands show how uptake changes with light, that slope (not BioSim's) is written into the what-if chain for wheat, with its range, and E-517's test is run again: oxygen, CO2, water, plant food and harvest of G4 must then move, and nothing may move at the present light.

## Limits known now
Chambers at sea-level pressure or nearly so, other varieties, lamps and CO2 levels. Nothing at 56.5 kPa and 34% oxygen (DV-191 is the test for that).
