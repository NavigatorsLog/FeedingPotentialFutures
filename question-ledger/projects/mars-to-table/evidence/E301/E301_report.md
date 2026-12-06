# E-301 report: commons oxygen through meals (OI-337)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-05. The preregistration and model were hashed before the run (prereg_E301.md c58aa663, e301_meal_o2.py 4fc084b9).

**Verdict: OI-337 is real, and the fix is a meal-time exchange boost to 670 m3/h (option O2, chosen by the frozen rule).** The drawing change goes into the next revision (Rev ED).

## Plain-language summary

- **The worry.** D-612 says long meals take the commons below the 127 mmHg oxygen floor.
- **What I measured with.** A simple mixing model of the commons, fixed before running. It reproduces the earlier E-192 number exactly (0.254 point; control passed).
- **What I found.**
  - Even with today's rule of at most 8 crew per sitting, the commons dips to **126.7 mmHg** during a 137-minute double sitting at the current 300 m3/h.
  - The big contributors are the mushroom room's oxygen use, which was left out before, and the bottom of the habitat's oxygen band (33.8%).
  - At the band bottom, the commons sits only just above 127 mmHg even between meals (about 127.04).
- **The fix (preregistered rule).** Raise the habitat air supplied to the commons from 300 to **670 m3/h during meals**. With the spine trunk that is 837 m3/h, which fits the 1,164 m3/h spine duct with more than 20% margin. The room then stays at 127.0 mmHg or above.
- **Options not chosen:**
  - **Oxygen injection:** about 8.2 mol/h, 0.6 kg per meal. It needs a new oxygen line into the commons and creates a local enrichment zone, which is unanalysed (Q-1789).
  - **Fewer people:** at 300 m3/h only 2 people hold 127, so this does not work.
- **Interface change.** The air comes from the habitat (IR-09, by others), so IR-09 changes from 300 m3/h to "300, raised to 670 during meals".
- **Full-crew meals (15) in the commons** would need 950 m3/h (1,117 total, inside the duct but without the 20% margin). This supports D-610's rule that full-crew gatherings are held in the habitat.

## Results (design case: 10 people for 137 min, 8 diners plus 2 cooks [CL]; habitat at 33.8%; mushrooms 3.41 mol/h)

| Option | Lowest inspired O2 | Notes |
|---|---|---|
| O1 as drawn, 300 m3/h | 126.68 mmHg (33.62%) | fails the 127 floor |
| O2 exchange boost | 127.0 mmHg at 670 m3/h | duct total 837 of 1,164 m3/h; chosen |
| O3 oxygen trim at 300 m3/h | 127.0 mmHg with 8.19 mol/h (0.60 kg per meal) | new oxygen line; enrichment zone (Q-1789) |
| O4 fewer people at 300 m3/h | at most 2 people | not workable |
| Stress case: 15 crew | 126.45 mmHg at 300; needs 950 m3/h | full-crew meals stay in the habitat (D-610) |

## Side observation, logged as OI-339 [CL]

- On D-612, the low-oxygen trips (growth room 33.1%, commons 32.9%, spine 33.2%) sit below the "limit" printed in their own row: 127 mmHg, which is 33.7%.
- Note 1 says a trip plus one sensor error stays within its limit.
- Either the limit column for low O2 should name a different floor (for example DR-93's), or the trips need restating.
- Not changed here.

## Maturity

- Level 3 (recomputed, with the known-answer control).
- The 2 cooks, the mushroom respiration at RQ 1 and the habitat band are planning values [CL].
- Not independently re-derived.

## Files

- prereg_E301.md, e301_meal_o2.py, e301_results.json, FROZEN_HASHES_E301.txt.
