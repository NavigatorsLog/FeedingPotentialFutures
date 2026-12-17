# TP-32: grow tests for four small plant-care changes (wheat seed mats, kale harvested once, pepper unpruned, sweet potato stuck straight into the growing tray)

AI safety gate not yet passed; human review required (DR-25). Written under DR-144 for OI-544. Frozen before any planting; hash in FROZEN_E414.txt. [CL] marks Claude's choices.

## Plain-language summary
- E-408 found four small changes that save crew time, about 7.0 hours a week together (central). Each might cost food, and none can be adopted until that is tested.

  | Change | Saves (h a week) |
  |---|---|
  | Wheat on pre-seeded mats | 4.4 |
  | Kale harvested once | 0.5 |
  | Pepper not pruned | 0.6 |
  | Sowing straight into the growing tray | 1.4 |

- This procedure tests each one against the way the design does it now, in paired trays. Yield is weighed blind and the crew minutes are timed. The rule for adopt or reject is fixed now.
- For "sow straight into the tray", sweet potato is the crop tested, because it is 57% of that saving: its slips take 3.5 minutes each to move, against 1 to 1.5 for the other crops.
- Kale is tested only if TP-31 does not already replace kale with sweet potato tips. If tips replace kale, the kale test is not needed.
- **Cost:** not estimated, and nothing is approved. Each module needs 24 trays under crop light. Wheat's light is the heaviest in the design (115 mol/m2/d).

## Common rules (all four modules)
- **Independent unit:** the tray, built to the tray specification v1 (0.55 x 0.60 m) for its crop. Each tray has its own tank and pump, so no solution is shared between trays (as TP-29 A1).
- **Pairs:** 12 pairs of neighbouring trays per module [CL]. Which tray gets the change is decided by a coin-toss record made before planting. If NOT SHOWN, 6 more pairs are planted once.
- **Fair comparison:** the other tray of each pair is grown exactly as the design does now. Both trays get the same light, solution, temperature and schedule.
- **Blind weighing:** produce is bagged under coded labels made by the test director; the scorer weighs coded bags only. Mass is weighed fresh, and dry mass where the module says so.
- **Decoy:** in each module the test director adds 2 coded bags of known mass. Each must weigh within 1% of the known mass, or every bag is reweighed by a second scorer.
- **Crew time:** every task on every tray is timed by the operator (start and stop on the event form) in both arms. This checks E-408's savings.
- **Ratio:** for each pair, the yield of the changed tray divided by the yield of the design tray. The result is the mean ratio with a one-sided 90% lower bound (t on the pair ratios) [CL].
- **Verdicts:**

  | Verdict | Rule |
  |---|---|
  | **ADOPT** | Mean ratio at least 0.95 and lower bound at least 0.90 |
  | **ADOPT WITH OFFSET** | Lower bound 0.80 to 0.90 and mean ratio at least 0.90. Adopted only if the time saved is worth more than the food lost, worked out in the report against REQ-007 and the menu, and decided by Christopher. |
  | **REJECT** | Mean ratio below 0.85 |
  | **NOT SHOWN** | Anything else; 6 more pairs once, then the rule is applied to all pairs |

- **Reporting:** every result is reported whichever way it lands, with every pair's numbers. A pair is void if its design tray fails; void pairs are listed.
- **Maturity:** one campaign gives maturity 2 at most. A change may be called "no yield cost" only after a second campaign from a different seed or cutting lot gives the same verdict.

## Module W: wheat on pre-seeded mats
- **Change:** each tray is sown by laying one pre-seeded mat carrying 264 seeds (800 per m2, the design density). The mat is a cellulose paper [CL] cut to the flat channel (0.53 m wide).
- **Design arm:** 264 seeds sown by hand into the same flat channel.
- **Yield (primary):** grain dry mass per tray at harvest (90-day cycle).
- **Also measured:**
  - plants standing per tray at day 14, counted by the scorer;
  - crew minutes to sow each tray;
  - the dry mass of one mat before sowing, weighed on 10 mats;
  - whether the mat slows or blocks the solution film, logged as drain flow at days 7, 21 and 42;
  - mat residue left at harvest, which is reported for the residue loop (E-373).
- **Extra rule for W:** ADOPT or ADOPT WITH OFFSET also needs a mean sowing time of 5 minutes a tray or less (E-408's high value). Mat mass is reported as a mass-budget number for the stay (mats a year x dry mass), not as a pass mark.
- **Decoy addition:** one tray hand-sown by the director with a known 200 seeds. The scorer's day-14 count must be within 5% of 200.

## Module K: kale harvested once
- **Condition:** run only if TP-31 does not reach ADOPT. If tips replace kale, module K is cancelled and the cancellation is reported.
- **Change:** each tray's 6 plants are harvested whole, once, at day 85.
- **Design arm:** cut-and-come-again, 4 leaf harvests at days 43, 57, 71 and 85 [CL], matching E-407's central 4 harvests.
- **Yield (primary):** total edible leaf fresh mass per tray over the 85 days.
- **Also measured:** dry mass of a weighed 100 g subsample per tray per harvest [CL], and crew minutes per harvest.

## Module P: pepper not pruned
- **Change:** each tray's single pepper plant grows without pruning, with one support stake [CL].
- **Design arm:** pruned twice per cycle (E-407's central 2 prunings) at days 30 and 55 [CL].
- **Yield (primary):** total ripe fruit fresh mass per tray over the 85 days, picked as each fruit ripens.
- **Also measured:** fruit count, crew minutes per pruning and per pick, and whether the unpruned plant goes beyond the tray footprint or the tier clearance (OI-533), measured as plant height and width at day 85.
- **Cultivar:** one compact cultivar, the same in both arms, chosen and recorded before planting (the design has not fixed one).

## Module D: sweet potato stuck straight into the growing tray
- **Change:** cuttings are stuck straight into the growing tray and occupy it for the 85-day cycle.
- **Design arm:** cuttings rooted for 21 days in a nursery tray [CL, the TP-29 run plan's seedling slot], then moved to the growing tray for the 85-day cycle. The nursery is started 21 days earlier, so both arms enter their growing trays on the same day.
- **Yield (primary):** storage root dry mass per tray after 85 days in the growing tray. Both arms occupy the growing tray for the same time, so the ratio is food per tray-day, which is what the design needs.
- **Also measured:** fresh root mass and count, crew minutes for sticking and for moving, and losses (cuttings that fail).
- **Cultivar:** Georgia Jet, as TP-31.
- **Pruning:** ordinary pruning in both arms, as TP-31's control arm.
- **Not combined with TP-31 or TP-30:** TP-30's supply trays share tanks and are not independent units, and TP-31's arms are frozen.

## Order and gates
- Nothing is planted until Christopher approves the bench and its cost.
- **Suggested order [CL]:**
  - D first: sweet potato, the same bench setup as TP-31.
  - Then W, which saves the most time but needs the heaviest light.
  - Then P.
  - Then K, only if TP-31 has not removed kale.
