# E-384: Rev FC, battery mode after loss of both sources (DR-124)

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- **The decision:** you adopted the new battery order (DR-124). If the main bus and the habitat backup are both lost, the batteries now keep only the nutrient pumps and the controls running. The fans and cooling pumps stop. The room heaters stay off until a room cools to 12 degC, then hold it there.
- **The drawings:** they are redone as Rev FC. D-210, the essential-power sheet, now states this order and its result: nutrient pumps run 6.6 hours on Mars instead of 2.9 (E-383).
- **New hold:** the switching hardware that makes this work isn't designed yet. It has to stop the fans and cooling pumps while the nutrient pump on the same supply keeps running, and change the heater set point. That is now HOLD 165, tracked as OI-521.
- **Answers:** none change. Five answers say life support is "never shed". They refer to the load-shed steps when reactors are lost, which this decision doesn't touch, and crew life support isn't on these buses.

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

## Still open
- **OI-521 / HOLD 165:** the battery mode switching and logic, which must be checked against the single-failure list (E-067) and the safety functions (D-600).
- **OI-520:** an itemized survival load.
- **OI-519:** crop tolerance, which waits on TP-29.
