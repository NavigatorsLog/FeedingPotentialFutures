# E-446: TP-37 design check (automatic seed cassette bench test)

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-169. Instrument: prereg_E446.md, inputs_E446.json and run_E446.py, frozen in FROZEN_E446.txt before running. DR-136 inputs rule: PASS.

## Results (1,000 simulated tests per truth)
| True cassette effect | PASS | FAIL | NOT SHOWN |
|---|---|---|---|
| Equal to hand processing | 99.9% | 0% | 0.1% |
| 15 points worse | 0% | 96.1% | 3.9% |
| 10 points worse (edge) | 0.3% | 13.4% | 86.3% |

- **R1 PASS:** an equal cassette passes at least 80% of the time.
- **R2 PASS:** a cassette 15 points worse passes at most 5% of the time.
- **At the 10-point edge,** the test mostly says NOT SHOWN, which is the honest answer there.

## Disclosure
- The prereg lists 4,000 simulations. The frozen code ran 1,000 per truth (4,000 divided by four), fixed in the code before running.
- The 5-point batch spread is assumed [CL].
- 10 batches may be more than needed. It is kept as is, because the batch spread is unknown.
- Maturity 1.
