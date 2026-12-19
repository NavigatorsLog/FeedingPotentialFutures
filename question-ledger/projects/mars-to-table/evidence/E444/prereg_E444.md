# E-444 preregistration: off-site monitoring and the crew go/no-go for the full design and tiers T1 to T3 (DR-167, OI-554)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## Part 1: system classifier (extends E-440)
**Inputs:** each of the 4 growth rooms reports as T0 does. The shared systems are power, water (thermal mass and potable), nutrient stock, residue loop, heater gas bank, harvest cell, and the food store (days of food on hand).

**Rule (fixed now):**
- **UNKNOWN** if the newest system data are older than 24 h, or the link is in a planned blackout.
- A room that stops reporting while the others are current counts as RED for that room [CL].
- **RED** if any shared system is RED, or 2 or more rooms are RED, or the food store is below its RED level.
- **AMBER** if exactly 1 room is RED, or any channel is AMBER, including any channel flat for longer than its expected change interval. For the food store with crew present, that interval is 7 days.
- **GREEN** otherwise.

**Scenario test, eight synthetic cases:**

| Case | Expected |
|---|---|
| Healthy | GREEN |
| One room's lights failed | AMBER |
| Two rooms failed | RED |
| Main power bus fault | RED |
| Data 5 days old | UNKNOWN |
| Mars conjunction blackout | UNKNOWN |
| **Decoy:** food-store count unchanged for 30 days with crew present (stuck counter), all rooms GREEN | AMBER |
| **Decoy:** one room silent, others GREEN and current | AMBER |

All eight must match, else FAIL.

## Part 2: go/no-go by destination and tier, with and without the collapse reserve (DR-166)
**Reserve per person for a tier growing share f:** 33 kg x f / 0.507 [CL: proportional to E-047's full-design figure]. Control: f = 0.507 must give 33 kg.

**For each case, report:**
- (a) reserve with and without;
- (b) whether the food system's state 14 days before launch tells the crew its state at arrival;
- (c) what "GO without reserve" would require.

**Mars:** transit each way = (850 - 300) / 2 days (SRC-268). If the farm must be GREEN for 14 days before crew launch, it has to be planted and running uncrewed at least transit + 14 days before arrival. Compare that with E-047's pre-planting lead of 107 to 132 days, and report whichever way it lands.
