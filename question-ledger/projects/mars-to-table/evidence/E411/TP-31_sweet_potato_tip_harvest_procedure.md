# TP-31: does harvesting sweet potato vine tips as greens cost root yield?

AI safety gate not yet passed; human review required (DR-25). Written under DR-141 (option B, after A). Open item OI-544. Frozen before any planting; hash in FROZEN_TP31.txt. [CL] marks Claude's choices.

## Plain-language summary
- The design already trims sweet potato vines (E-407 counts the pruning). E-408 found the trimmings could be harvested as tip greens: about 5.7 kg a week across the plan, about the same as all the kale. If that holds, the kale trays could go to staple crops and a chore becomes food.
- The risk could go either way. A NASA-supported hydroponic test lost about 12% of roots, not significant (SRC-210). A field trial lost 37 to 54% (SRC-211).
- This test grows sweet potato in paired channels, one with the design's ordinary pruning and one with tips harvested every two weeks, and weighs the roots blind.
- **Cost:** not estimated. Channels, tanks, lights and cuttings cost money and need Christopher's approval. It can share the stand-alone bench room proposed for TP-29 (option B of the TP-29 run plan).

## What is compared
- **Control:** the design's ordinary vine pruning, as counted in E-407 (vines cut back where they leave the tray), clippings weighed and discarded.
- **Tip harvest:** shoot tips (the top 15 cm of each vine with its leaves [CL]; SRC-210's abstract does not give its tip length) taken every 14 days from day 42 after planting, as in SRC-210, until 3 weeks before root harvest [CL]. Tips are weighed fresh. Ordinary pruning still applies where vines leave the tray.
- **Cultivar:** Georgia Jet, the cultivar in SRC-210 [CL]. The design has not fixed a cultivar; if it does before planting, that one is used and this line is amended before planting.

## Test setting
- Channels built to the approved tray specification (OI-529). Until that exists, results are labelled "bench channels, not yet to the design tray".
- One tank and one pump per channel, as TP-29 amendment A1 requires, so the channel is the independent unit.
- The same solution, light recipe, temperature and day length in both arms. The crop cycle length is the plan's sweet potato cycle (85 days, E-400 plan).
- **Pairs:** 12 pairs of channels [CL]. Each pair is two neighbouring channels on the same bench; which one gets tip harvest is decided by a coin-toss record made before planting.

## Measures
| Measure | When | Who |
|---|---|---|
| Storage root dry mass per plant (primary) | at harvest; oven-dried to constant mass | Scorer, blind to arm |
| Storage root fresh mass and count per plant | at harvest | Scorer, blind |
| Tip fresh mass per plant per cut, and total per plant | each cut | Operator |
| Crew minutes per tip harvest per channel | each cut | Operator, logged |
| Clipping mass in both arms | each pruning | Operator |
| Tip greens acceptability (look, smell, taste, 1 to 5) [CL] | 3 cuts | 5 tasters; reported, no pass rule |

- **Blinding:** at harvest the operator bags roots under coded labels made by the test director. The scorer weighs coded bags only.
- **Decoy:** the test director adds two coded bags of known root mass (weighed on a separate balance). Each must be weighed within 1% of the known mass. If not, every bag is reweighed by a second scorer.

## Decision rule (fixed now)
Root ratio = tip-harvest dry mass / control dry mass, per pair. The result is the mean ratio with a one-sided 90% lower bound (t on the 12 pair ratios) [CL].

| Verdict | Rule | What it means for the design |
|---|---|---|
| **ADOPT** | mean ratio at least 0.95, lower bound at least 0.90, and tip yield at least 80 g fresh per plant per cycle | tip harvest replaces ordinary pruning; E-408's kale replacement is re-sized with the measured tip yield |
| **ADOPT WITH OFFSET** | lower bound 0.80 to 0.90 and mean ratio at least 0.90, with the same tip yield | the root loss is sized against the area freed from kale; adopted only if the freed area covers the lost roots, worked out in the report |
| **REJECT** | mean ratio below 0.85, or tip yield below 50 g per plant per cycle | ordinary pruning stays; kale stays |
| **NOT SHOWN** | anything else | 6 more pairs are planted once; then the rule is applied to all pairs |

- Reported whichever way it lands, with every pair's numbers.
- A pair is void if its control channel fails to set storage roots; void pairs are listed, not replaced, except under NOT SHOWN.

## Maturity
- One campaign: maturity 2 at most.
- The design may say tip harvest "does not cost root yield" only after a second campaign from a different cutting lot, planted at least one cycle later, gives the same verdict.

## Gate
Nothing is planted until Christopher approves the bench and its cost. If TP-29's lettuce shakedown room is approved, TP-31 can share it.
