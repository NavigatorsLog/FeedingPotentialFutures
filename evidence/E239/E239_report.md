# E-239 report: vented drain tanks (DR-92), room air check and new freeze-protection mass

AI safety gate not passed; human review required (DR-25). Desk check by Claude [CL], 2026-12-03. Maturity 1.

## Plain-language summary

Christopher chose open drain tanks that let the pushing nitrogen out into the growth room (DR-92). This check shows that is harmless to the room's air: even if both coolant loops in the smallest room (about 251 m3) drain at once, oxygen drops from 34.0% to 33.9% and pressure rises 0.4%. With open tanks the freeze-protection line weighs 0.35 to 0.58 t instead of up to 1.5 t, so the top of the mass range comes down about 0.45 t. That is under the 0.5 t line set in advance, so the published range stands (Moon 206.8 to 208.8 t, Mars 215.5 to 217.5 t); with open tanks the honest working range is Moon 206.7 to 208.4 t and Mars 215.4 to 217.1 t.

## How it was kept honest

- Frozen before running (FROZEN_HASHES_E239.txt): the preregistration and the script, with every assumption written down first (295 K; the smallest room's share of the 1,280.5 m3 growth volume; both half loops draining at once; no gas removed during the event).
- C1 decoy: the same release into a 1 m3 space must fail the air rule. It did (O2 17%, pressure +99%).
- C2: with E-238's pressure-vessel factor the script reproduces E-238's freeze-protection high end exactly (1,515.1 kg).

## Result (preregistered)

| Check | Result |
|---|---|
| R1 room O2 at or above 33.0% and pressure rise under 1% | Pass: 33.87%, +0.40% |
| M-13 freeze protection, open tanks | 353 to 584 kg (was 353 to 1,515 kg in E-238) |
| Added after E-181, Moon | 1.95 to 3.59 t (E-233: 2.00 to 4.04) |
| Added after E-181, Mars | 1.95 to 3.61 t (E-233: 2.00 to 4.06) |
| R3 shift vs E-233 | -0.05 / -0.45 t: under 0.5 t, published range stands |
| Verdict | **PASS** |

## Limits

- Room volume per room is an even share by drain-tank size [CL]; the real room volumes are in the drawings, not checked here.
- Open-tank masses are Earth stainless tanks (SRC-167, SRC-168); the liners (HOLD 37) are not weighed.
- The nitrogen release still needs a hazard-register entry (OI-303).
