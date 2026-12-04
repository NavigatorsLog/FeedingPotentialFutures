# E-270 report: BioSim food-store bug fixed; the crew now eat what is grown

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E270.md (e24bb9e3), frozen before the run with the runner, both BioSim builds and all patches (FROZEN_HASHES_E270.txt).

**Verdict: FAIL, as preregistered. Mechanism test T4: CONFIRMED.**
- **R2 passes for the first time:** grown food is eaten.
- **The crew now live to day 235.** E-269's crew died of thirst on day 168. This crew dies of starvation on days 235 to 244, after the Earth food runs out on day 204. ~~That is two months longer than E-269.~~ (one run; see addendum A)

## In plain words
- **BioSim had a second bug.** When food went into the grown-food store, the store kept a reference to the food item. The code then emptied that item to track what was left to hand out, so the stored food weighed nothing. The crew could never eat any of it. One line fixes it.
- **With that fixed, the crew eat what the crops produce:** 354 kg by day 165 and about 1,160 kg over their lives, roughly a quarter of all food eaten.
- ~~**They live two months longer**~~ (one run; see addendum A), but the crops do not yet grow enough to replace Earth food. In this model it is still start-up A1 (planting on arrival) and the old P9 layout. That matches E-258, which found A1 too slow for the 50% rule, and is why DR-93 chose pre-planting.
- **Water stays at the edge.** Drinking water sat near 17 litres from about day 165, and oxygen dipped below 16 kPa from day 223, because the backup oxygen generator needs drinking water.

## Rules (B0, full stay)
| Rule | Result | Pass? |
|---|---|---|
| R1 all 15 alive at end | 0; starvation on days 235 to 244 | no |
| R2 grown food rises, then falls | yes, eaten as harvested | **yes** |
| R3' O2 16 to 23 kPa while crew alive | 15.7 to 19.5 kPa; below 16 from day 223 | no |
| R4 potable never zero | about 17 L from day 165; zero on day 334 | no |
| R5 habitat CO2 at most 1.0 kPa while crew alive | max 0.20 kPa | yes |

## T4: CONFIRMED
- **Grown food eaten, days 0 to 165:** 354 kg (rule: at least 100). The store level fell on some days.
- **Over the stay:** 4,486 kg eaten in all, of which 3,324 kg was Earth food (all of it). Grown food was about 1,162 kg, or 26%.

## Control
**C1 (unfixed BioSim):** PASS.
- Grown food eaten over days 0 to 165: 0.8 kg.
- First death day 169 (thirst).
- 548 kg of Earth food left.

## Either way
- **One run per arm; P9 and A1.**
- **The lagging CO2 controller was deliberately left unchanged.**
- **Grown share is not the competition's calorie share.** It is by mass and over the crew's lifetime.
- **Still not touched:**
  - the food processor's unconnected water outlet;
  - the remaining unexplained water loss (E-269).

## Next [CL]
- **The model's last structural gaps,** one per test:
  - the food processor water outlet;
  - a CO2 controller that holds the band.
- **Then the planned step 3:** P10 layout and pre-planting (DR-93), compared with E-258's 52.5%.
- **Both BioSim bugs (exp, food store)** go to the maintainers. The food-store issue draft is in evidence/E270.


## Addendum A (2026-12-04, after E-271)
- **What happened.** E-271's control reran this exact build and settings, and the crew died of thirst on day 169. Here they lived to day 235.
- **Why.** In this run drinking water fell to about 17 L by day 150 and then held there. In the rerun it went to zero. Water is on a knife edge in this model, so BioSim's run-to-run randomness moves the first death by about two months.
- **What is withdrawn.** The survival comparison with E-269 (struck above) is withdrawn as a single-run claim.
- **What stands.** T4 is unaffected: grown food eaten 354 kg against 0.8 kg.
- **From E-272 on,** any claim about survival day uses replicate runs.


## Addendum B (2026-12-04, found while preparing E-277)
- **This was a rediscovery.** The food-store bug was found in November as C-270 (E-052 A1). That run used the same one-line copy fix: the crew drew 0 kg of grown food stock and 423 kg patched.
- **The issue was already drafted.** It is issue 4 in Christopher's issue-drafts Doc (OI-87, OI-90). The draft in evidence/E270 duplicates it and should not be posted separately.
- **This report should have cited C-270.**
