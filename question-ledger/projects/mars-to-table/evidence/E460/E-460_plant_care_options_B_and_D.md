# E-460: the two remaining plant-care choices (OI-543 options B and D)

Date 2026-12-19. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Arithmetic from recorded values only (inputs_E460.json, DR-136: PASS; calc_E460.py; control PASS: 45 - 26.25 - 9.79 gives the 9.0 h allowance).

## Plain-language summary

- **Option B (two crop tests: wheat on seed mats, kale picked once) doesn't change the crew-time gap either way.**
  - With the robot harvest cell doing the sowing and picking, both changes save nothing.
  - If the cell doesn't work out, they're worth about 4.9 hours a week.
  - So they make a useful backup. Dropping them frees 48 test trays under the brightest (wheat) light.
- **Option D (the tight staffing case) can't be met.** REQ-007's conservative case leaves 9 hours a week for plant care.
  - Even the best combination needs about 36 hours, so it's 27 hours short.
  - The plan that only relies on tests is 40 hours short.
  - The galley changes only trim 1 to 3 hours off that.
  - Closing it would take about one more food specialist, or about 2 to 3 hours a week from each of the other 13 crew.

## Option B: TP-32 modules W (wheat seed mats) and K (kale harvested once)

| | Value |
|---|---|
| Crew time saved with the robot cell | 0 h (E-421) |
| Crew time saved without the cell | 4.9 h a week (W 4.4, K 0.5; E-408 central, still CHECK) |
| Bench cost of running both | 48 trays under crop light, W under the design's heaviest light (TP-32) |
| Existing condition | K runs only if TP-31 (sweet potato tips) does not reach ADOPT |

**Choices:**
- **B1:** drop both.
- **B2 [CL recommended]:** park both as backups. Run them only if TP-30 shows the cell can't take over sowing and harvest, or an adopter builds without the cell. K keeps its TP-31 condition.
- **B3:** keep both as planned.

## Option D: REQ-007's conservative case

| Plant-care path | Needs | Short of 9.0 h by | After the galley pairs (DR-177) | Extra specialists (22.5 h each) | Hours per other crew member |
|---|---|---|---|---|---|
| Best combination (E-421, incl. camera review by rooms and upkeep 1.0) | 36.41 h | 27.41 h | 24.56 to 26.17 h | 1.22 | 2.11 h a week |
| Test path (E-443) | 48.64 h | 39.64 h | 36.79 to 38.40 h | 1.76 | 3.05 h a week |

**Choices:**
- **D1:** record the shortfall only. REQ-007's conservative case is not met by this design.
- **D2 [CL recommended]:** record it, and list the ways to meet it as the adopter's options:
  - add a food specialist;
  - share plant care with the other crew (about 2 to 3 h each a week);
  - automate further;
  - accept the nominal case only.

## Limits

- **Paper only:** no new model was run. The B values are E-408 screens (CHECK, untested), and every path in D includes untimed levers.
- **Assumed crew split:** "other crew" assumes 15 crew with 2 food specialists.

AI safety gate not yet passed; human review required (DR-25).
