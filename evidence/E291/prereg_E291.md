# E-291 preregistration: does life support run with agriculture shut down?

AI safety gate not passed; human review required (DR-25).
Date: 2026-12-04. Frozen before the run. Hashes in FROZEN_HASHES_E291.txt.

## Plain-language summary
Question ledger Q-2577 asks whether life-support equipment can operate when agriculture is shut down. A blind reviewer sent back the earlier "Yes", because the cited load-shed plan covers food-system loads and never shows a lights-off case. The BioSim model can test that case directly. This experiment shrinks every crop's area, light and food output by 1,000 times, which is effectively agriculture off, and runs 60 days on Earth food with the same life-support equipment. The question is whether oxygen, CO2 and water stay within the rules for a crew of 15 without the crops.

## Setup [CL]
- **params_noag.json:** P10 with every crop's area, lighting, transpiration and calories multiplied by 0.001 (0.36 m² in total).
- **Otherwise as E-289 D1:** fix10, v0.6.5, planting on arrival (no precursor), closed-loop habitat O2 at 19.0 kPa, CO2 controller, make-up water, residue route, design intake.
- **One run over 60 mission days.** BioSim runs of one build are near-identical, so this is one look.
- **The BioSim REST server runs on 127.0.0.1 for computation only.**

## Decision rules (written before the run)
- **T20 (agriculture really off):** crop O2 collected below 0.5 kg/day and total harvest below 50 kg.
- **Life support rules:** R1 all 15 alive at day 60; R3prime habitat O2 16 to 23 kPa; R4 potable water never zero; R5 habitat CO2 at most 1.0 kPa; R6 habitat O2 at most 35.0% by volume. R2 (grown food) does not apply.
- **Verdict:** PASS if T20 and R1, R3prime, R4, R5 and R6 all hold.

## Use
- **If PASS:** Q-2577 can be answered "Yes" on model evidence (maturity 1: one model, one run). The basis will say it is a model result, not equipment shown working.
- **If FAIL:** Q-2577 is answered "No" with the failing loop named.
