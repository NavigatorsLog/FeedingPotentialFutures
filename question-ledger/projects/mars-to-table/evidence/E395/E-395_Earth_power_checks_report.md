# E-395 report: closing the Earth power checks (DR-130)

AI safety gate not yet passed; human review required (DR-25).

Release: 2026-12-11-RevFI-E-395. Decision behind it: DR-130. Preregistration: prereg_E395.md (sha256 236fdc58...), frozen with the inputs and script in FROZEN_E395.txt.

## Plain-language summary
All three checks are closed, and two of them found that my last round (E-394) sized things too small.
- **Main bus: the station was too small.**
  - The rectifier station's current is well inside the main bus breaker: 2,500 A against 4,000 A.
  - But E-394 sized it against the food system's 288 kW connected load. The bus schedule says the main bus peaks at 357 kW. With one of four channels down, the station falls 57 kW short of that peak.
  - It now has five 100 kW channels: 400 kW with one down, and 3,125 A with all five, still inside 4,000 A.
- **Standby rectifier: also too small once recharge is counted.**
  - After a long outage the ride-through batteries need recharging from the generator.
  - Capping the recharge so the generator stays at 80% leaves about 15 kW for it. One standby channel would then carry 58 kW, not 43.
  - The channels are now 60 kW instead of 50. A full recharge from empty on the generator takes about 9 hours.
- **Standby chiller: named.** The chiller sheet already tagged three chillers, CH-E-01 to CH-E-03. My E-394 report was wrong to say it named none. What it lacked was which one is the standby. It now says CH-E-01, soft start, fed from the standby panel on D-202.

E-394's two passes and its chiller remark are corrected in the record, with the old text struck.

## Results against the preregistered rules
| Rule | Result |
|---|---|
| R1a: station current within the 4,000 A frame | PASS: 2,500 A as drawn; 3,125 A after resizing |
| R1b: one channel out carries the 357 kW peak | FAIL as drawn (300 kW). Resized to 5 x 100 kW: 400 kW |
| R2: one standby channel carries survival plus recharge | FAIL as drawn (needs 58.4 kW against 50). Resized to 2 x 60 kW. Generator with recharge: 80.0 kW. Full recharge about 8.8 h |
| R3: Rev FI drawing | PASS on the second build. The control matched Rev FH, and only D-202, D-409, D-001 and D-006 changed. The first build failed D10 because the revision entry contained numbers; it was reworded |
| R4: review P303 | PASS. Q-0023, Q-0056, Q-1498 and Q-1855 were agreed by both reviewers, and both caught the decoy. A second look, Q-0131, was split. Opus says the BioSim full-stay runs on P10 already carry oxygen, CO2 and water ledgers together, so only nutrients and true closure remain open. It went to the reopen queue, which is now Q-0038, Q-1956, Q-1150, Q-0561, Q-0172, Q-0923 and Q-0131. |
| Controls | C1 (D-205 values read back) PASS; C2 (E-394's 300 kW and 2,500 A reproduced) PASS |

## What the record now says
- **D-202:** PCS-E-01 "rectifiers, 5 x 100 kW to 160 V dc"; REC-E-SB "2 x 60 kW, 160 V dc".
- **D-409:** "CH-E-01: standby chiller (DR-128)" and "soft start, fed from PNL-E-SB (D-202)".
- **E-394's catalog row:** R1, R2 and the D-409 limit are struck through and corrected.
- **Drawings page:** the D-202 explanation is updated, with the old channel sizes struck.

## Limits
- These are my choices [CL]:
  - the charge efficiency (95%);
  - the recharge cap (keep the generator at or below 80%).
- The batteries' own charge-rate limit is not in the record.
- The cap assumes the chargers can be set to a power limit.
- The 357 kW peak comes from the flight design's bus schedule (D-205). I used it for the Earth twin because D-200 and D-210 apply below MDP-01 on both.
- Recharge on utility power runs through PCS-E-01. It fits inside the station's margin but is not itemized.
