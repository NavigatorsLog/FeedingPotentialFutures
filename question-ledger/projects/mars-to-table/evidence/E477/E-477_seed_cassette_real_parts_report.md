# E-477: what the seed cassette fixes cost, and whether real parts are good enough (OI-565, TP-37)

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Prices and a desk model only: nothing is bought and no spending is approved.

## Plain-language summary

- **The fixes add about $40 to each cassette,** and up to $65 if you buy at the high end. TP-37 now costs about $1,410 to $2,890 in all, before tax and shipping. It was $1,170 to $2,850.
- **The outside cooler has to be better than E-474 said:** 0.15 K/W or less, not 0.25. An older version of a common $35 to $40 cooler beat that in a published test. I found no such test for the versions on sale today. So test the cooler first, before building anything around it.
- **The small inside fins that come with the kit can stay.** The better inside cooler I first picked doesn't fit. Making room for it needs a bigger box, and a bigger box is harder to keep cold.
- **A smaller heater alone does not protect the seed.** Damp seed should stay under about 32 C, not the 45 C I assumed. A 10 watt pad stuck on would settle at 32 to 40 C. No single pad is strong enough to dry the seed and also too weak to overheat it.
- **So each cassette gets a second temperature sensor that can cut the heater by itself.**

## Prices for one cassette

| Part | Low | High | Seen at |
|---|---|---|---|
| 12 V 10 W heater pad, 60 x 60 mm | $8.30 | $13.98 | eBay, three listings |
| Outside cooler with 120 mm fan (Cooler Master Hyper 212 family) | $34.97 | $39.99 | Newegg; Best Buy |
| Vent tube, 6 mm bore (one 5 m length shared by six) | $2.77 | $4.60 | Amazon; eBay |
| Second sensor and a relay | $12.50 | $25.00 | Adafruit for the sensor; the rest is my allowance [CL] |
| Take off the 50 W pad | -$18.95 | -$77.41 | E-447 |
| **Net change** | **+$39.58** | **+$6.16** | |

The high-end net looks small only because the dearest old pad cost $77. Set against the cheapest old pad it is $64.62, which is the fairer worst case.

## The first design did not fit (amendment A1)

I first chose a stronger inside cooler (Dynatron K666, $24.99 to $56.92), the only one I found with a printed rating (0.297 K/W). It passed on cooling but failed my gate on size and fan power. The gate also missed the bigger problem: the seed tray already fills most of the box.

| Design | Inside box | Holds 4 C, with outside cooler at 0.12 / 0.20 / 0.25 K/W | Net cost |
|---|---|---|---|
| ~~K666 inside~~ | needs about 215 x 95 x 95 mm | 97% / 88% / 78% | +$63 to +$122 |
| **Version 2: kit fins inside** | stays 160 x 90 x 60 mm | 98% / 94% / 88% | +$40 to +$65 |

**Read these with care.** The kit fins' rating (0.3 to 1.0 K/W) is my estimate; nobody prints it. If they turn out worse than about 0.9, the box needs better ones.

## Holds 4 C, by how good each set of fins is (version 2)

| Outside cooler | Inside 0.3 | 0.5 | 0.7 | 0.9 | 1.2 K/W |
|---|---|---|---|---|---|
| 0.12 K/W | 100% | 99.9% | 99% | 96% | 87% |
| 0.15 K/W | 100% | 99.7% | 98% | 93% | 82% |
| 0.20 K/W | 99.8% | 98% | 94% | 87% | 71% |
| 0.25 K/W | 98% | 94% | 87% | 77% | 59% |

The mark to reach is 95%. This is why the outside cooler's limit drops to 0.15 K/W.

## What is known about the outside cooler

| Test | Result |
|---|---|
| Hyper 212 and Hyper 212 Evo on a heated copper block, 30 x 30 mm | 0.11 to 0.14 K/W |
| Several Hyper 212 versions on running computer chips, two review sites | 0.19 to 0.41 K/W, including the chip's own resistance |

The block test is closer to our cooler module. But those two models are old, and the chip tests can't be separated from the chip. **Not shown for any cooler on sale now.** Whether its contact face covers the whole 40 x 40 mm module isn't printed either.

## How warm may damp seed get?

| Source | Limit |
|---|---|
| Assumed in E-474 | 45 C |
| Seed technology lecture, seed at 18 to 30% water | 32 C |
| SRC-276, wheat heads picked 14 days after flowering | dried 5 days at 35 C and still sprouted |
| Harrington 1972, all cereals, as quoted in a later paper | 45 C |

The rule I set beforehand takes the lowest, 32 C. The sources disagree, and none gives a limit for seed as wet as ours (45 to 70% water). The 35 C result is for the right kind of seed.

With version 2, a 10 W pad stuck on stays under 32 C in only 7 of 100 cases. A 5 W pad does better (79 of 100) but is too weak to dry the seed in about 3 of 10.

**Why not a cheap thermal switch?** The common one (KSD9700, from about $1 each) comes in steps of 5 C, and one seller quotes an error of up to 15 C on when it resets. A 30 C switch could cut out during normal drying, and a 35 C one opens too late for a 32 C limit. Fit one as a last backstop if you like; it does not replace the second sensor [CL].

## Rules and predictions

| Rule | Result |
|---|---|
| R1 fixes add $50 or less at the high price | First design: **fails**. Version 2: passes by the rule ($6), but $65 on the fairer reading. **I don't call it cheap** |
| R2 real parts hold 4 C in 95% or more | Version 2 passes at the published 0.11 to 0.14 K/W. Not shown for coolers on sale |
| R3 seed limit | Drops from 45 to 32 C; 10 W stuck on then fails, so a cut-out is added |
| Control: two old prices | Pass: both unchanged ($24.95 and $12.50) |
| Decoy: old pad and kit fins | Both turned down by the gate |

- **Right:** the inside fins were the hard part, the seed limit came down, and 10 W then fails.
- **Right for version 2, wrong for the first design:** $25 to $60 for each cassette.
- **Wrong:** I expected the outside cooler to pass. It isn't shown for the ones on sale.

**Not blind.** Version 2 and the table by fin rating came after I had seen the first results. The gate turned the kit's inside fins down for having no printed number, and version 2 uses them anyway, so the bench check on them matters.

## Still open (OI-565)

- **The outside cooler on a heated block** before building: 0.15 K/W or less passes.
- **Eight-day wheat shoot height.** Free to measure at home: ten seeds on wet paper in a tall glass.
- **Apogee seed** still has no published price (E-447).

## Maturity

Level 1. Listings change, and most ranges in the model are still my estimates.

## Files

prereg_E477.md, inputs_E477.json, run_E477.py, results_E477.json, FROZEN_E477.txt; amendment_A1_E477.md, run_A1_E477.py, results_A1_E477.json, FROZEN_E477_A1.txt; TP-37_amendment_1.md (its wording was edited after FROZEN_E477_A1.txt was written, before anyone used it; FROZEN_TP-37_A1_final.txt has the final fingerprint). Model: run_E474.py, unchanged.
