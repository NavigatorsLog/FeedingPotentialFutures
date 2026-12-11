# E-384: Rev FC, battery mode after loss of both sources (DR-124)

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- **The decision:** you adopted the new battery order (DR-124). If the main bus and the habitat backup are both lost, the batteries now keep only the nutrient pumps and the controls running. The fans and cooling pumps stop. The room heaters stay off until a room cools to 12 degC, then hold it there.
- **The drawings:** they are redone as Rev FC. D-210, the essential-power sheet, now states this order and its result: nutrient pumps run 6.6 hours on Mars instead of 2.9 (E-383).
- **New hold:** the switching hardware that makes this work isn't designed yet. It has to stop the fans and cooling pumps while the nutrient pump on the same supply keeps running, and change the heater set point. That is now HOLD 165, tracked as OI-521.
- ~~**Answers:** none change.~~ **Answers:** no answer changes its verdict because of DR-124. Five answers that cite the changed sheets were re-recorded. One of them, Q-0056, was reworded because it still named Rev FA. Blind review P295 accepted all five.
- **"Never shed" answers:** five answers say life support is "never shed". They refer to the load-shed steps when reactors are lost, which this decision doesn't touch, and crew life support isn't on these buses.

## What changed
- **D-210, note:**
  - With MDP-01 and BKP-HAB both lost, CTL-Gn stops the fans and coolant pumps and keeps room heat off until 12 degC.
  - Nutrient pumps run 6.6 h on Mars, not 2.9 h (E-383; values read from results_E383.json).
- **D-210, HOLD 165:** "Battery mode switching and control logic (DR-124)", tracked as OI-521.
- **Registers and dates:** D-001, D-005 and D-006 follow the change, and every sheet's date moves to 2026-12-11.
- **Decoy sheet:** D-450 renumbers its decoy hold.
- **Hold count:** 165 numbered, 77 resolved, 88 open.

## Method and checks
- **Patch:** patch_fc.py makes six counted exact replacements from draw_fb.py.
- **Control:** a rebuild of Rev FB with the same settings is identical to the published Rev FB.
- **Drawing checker (E-331, D1 to D20):** PASS.
  - The first attempt failed six rules: a hold title too long for the register tables (D9, D10, D13, D20), sheet dates behind the revision history (D15), and D-210 notes pushed into the frame (D18).
  - Fixed by shortening the hold title and the note, moving the dates, and dropping a table row whose content the note already carries.
- **Published:** 53 sheets, the package PDF, and evidence copies, with Rev FB moved to superseded.

## Answers checked and unchanged
- Q-2029, Q-2309, Q-2420, Q-2436 and Q-1937 say life support is never shed. That refers to the load-shed tiers on reactor loss (plan v8), which DR-124 does not change. DR-124 acts only after both sources are lost.
- Q-2358 and Q-2470 describe the 1-hour ride-through duty (DR-60). That duty is unchanged.

## Ledger
- **Why answers had to be re-recorded:** carry-forward stopped at five answers whose cited sheets changed (D-001, D-005, D-210): Q-0023, Q-0056, Q-0438, Q-1855 and Q-3187.
- **Four re-recorded unchanged.** Q-3187 still holds: both buses are still fed from MDP-01 and BKP-HAB.
- **Q-0056 re-answered:** its basis named Rev FA, stale since Rev FB. It now names no fixed revision letter (Rev FC dated 2026-12-11 at this release).
- **Blind review P295:** 12 items, decoys caught 2 of 2, accepted.
- **Reopen queue:** three older second looks were flagged as naming the wrong fix. They join Q-2435:
  - Q-2462: water supply without recovery should name OI-383;
  - Q-1313: one reviewer says Yes overclaims, because many data values carry no units (OI-442);
  - Q-2689: one reviewer says its follow-up still cites nine battery strings (DR-63) and E-161, where the current figures are ten strings (DR-106) and E-348.
- The base-pressure yield item (Q-0448) was the planted decoy, and both reviewers caught it.

## Still open
- **OI-521 / HOLD 165:** the battery mode switching and logic, which must be checked against the single-failure list (E-067) and the safety functions (D-600).
- **OI-520:** an itemized survival load.
- **OI-519:** crop tolerance, which waits on TP-29.
