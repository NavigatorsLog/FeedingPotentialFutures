# E-397 report: two loose ends (Q-1499 and C-253's survival load)

AI safety gate not yet passed; human review required (DR-25).

Release: 2026-12-11-RevFI-E-397. Preregistration: prereg_E397.md (sha256 352a97ad...), frozen before any change.

## Plain-language summary
- **Q-1499 now points to the right open item.** The question asks whether pressure, fire, electrical and mechanical reviews are assigned to qualified people. They are not.
  - The answer used to point to the item that sets code and qualification paths. That item assigns no one and leaves out fire and mechanical.
  - It now points to the item that finds and names qualified reviewers, the same change made to Q-0172 earlier tonight.
  - Both blind reviewers agreed with it and caught the decoy.
- **The old 32 to 43 kW survival-load figure is struck.** It failed on Mars, the Moon and the Earth twin. Claim C-253 now shows it struck through and gives the itemized values for each site:
  - Mars 35 to 48 kW;
  - Moon 35 to 43 kW;
  - Earth twin 36 to 63 kW.

  No drawing prints the old range, and no answer rests on it, so nothing else had to change.
- **OI-523 is closed.** Everything it asked for is done: the Earth list, the generator rating and drawing, and the C-253 decision.

## Choices
- I treated striking C-253's survival-load clause as a correction, not a design decision, because the value was disproven at every site [CL].
- The rest of C-253 (the P9 power and water figures) is unchanged. Drawings still cite it for those.
- Q-1499 first surfaced in the rejected packet P304. Its verdicts were not used as evidence. The change rests on the open-item texts.

## Result
- PASS. Review P306 accepted Q-1499.
- Release gates passed, and the reopen queue is empty.
