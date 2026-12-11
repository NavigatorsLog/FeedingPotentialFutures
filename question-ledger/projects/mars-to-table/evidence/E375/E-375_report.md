# E-375: power-free heater gas on the current growth room and the bigger crop plan (HOLD 159 resolved, Rev EZ)

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
- **The heater was sized for a room that no longer exists.** E-069 sized the no-electricity heater (methane burned in stored oxygen, DR-18) for an early room 4.2 m in radius and 15.5 m long. The rooms became smaller at DR-46 and then 13.67 m long at DR-88.
- **On the current room the heater needs about a fifth less gas.** The shell is 459 m² instead of 562 m², so it loses less heat:
  - Mars, conservative case, 100 hours: gas 2.01 to 1.63 t;
  - Mars composite tanks for four modules: 3.0–3.4 t becomes 2.4–2.8 t;
  - Moon: added mass 0.28 to 0.17 t.
  - Almost all of the change comes from the room shape. The bigger crop plan adds a little tray water, which stores heat, and moves the result much less.
- **Nothing that passed now fails. HOLD 159 is resolved, and D-340 is redrawn.** Every re-size hold for the bigger crop plan (151 to 159) is now resolved.
- **Two things for you:**
  - **Mars still misses E-069's own limit.** At 6.6 t (was 8.1 t), the heater is still over the 5 t limit in E-069's frozen rule. That rule's Mars outcome is unchanged; the design rests on DR-19 and the sourced tank masses, as before.
  - **One choice changed, in a sensitivity case.** In the Moon's nominal 14-day case, a radioisotope heater (GPHS) now fits and is the lightest. The design case (conservative, 100 hours) still chooses methane and oxygen at both sites, so the design is unchanged. By the preregistration, a changed choice is reported to you.

## What was frozen
- prereg_E375.md, frozen as 550db4a6 before any run.
- **Amendment A1** (a2981743) was written before E-069's tank-mass script ran on new inputs. It adds that script, because D-340 held one hard-coded row from it.
- The scripts are unchanged and their hashes match.
- **Controls:** all three outputs were reproduced exactly. The heat script ends with an overflow in its printed summary after writing its file, as it did in E-069.
- **Legs:** G is the current room only; P is the current room plus the bigger plan.

## Results
| | E-069 | Current room (G) | Plus bigger plan (P) |
|---|---|---|---|
| Shell area (m²) | 561.7 | 459.2 | 459.2 |
| Mars cons. 100 h, gas (t) | 2.01 | 1.63 | 1.63 |
| Mars cons. 100 h, added mass (t) | 8.12 | 6.60 | 6.58 |
| Mars composite-tank mass (t) | 3.0 to 3.4 | 2.4 to 2.8 | 2.4 to 2.8 |
| Moon cons. 100 h, added mass (t) | 0.28 | 0.19 | 0.17 |
| Mars heat per room to hold 10 °C (kW) | 12.4 | | 10.1 |

- **Must-keep rules:** no pass-to-fail.
  - Fail-to-pass: GPHS is feasible in the Moon nominal 14-day case, so that case's choice moves from combustion to GPHS.
  - The decision (Mars none within 5 t, Moon combustion) and PASS (false, as in E-069) are unchanged. The K4 decoy stays infeasible.
  - K3 (E-068's figure for the old room) is not judged on the new room.
- **Rev EZ against Rev EY, differing sheets:** D-001, D-005, D-006 and D-340, inside the frozen list.
  - D-005's package note now says every per-room re-size is done.
  - The control rebuild of Rev EY is identical. The checker passes, after 1,279 values were registered from leg P's files.
- **Predictions:**
  1. Partly: heat lost fell by about a fifth, not a quarter (shell area −18%).
  2. Held.
  3. Wrong: GPHS in one sensitivity case.
  4. Did not happen: Mars stays over 5 t.
  5. Held.

## New finding, answers and blind review
- **OI-517 opened.** The early pre-DR-46 room geometry, sizing_e059, is still read by six older experiments: E-060, E-061, E-062, E-068, E-071 and E-105. Some of their results reach the drawings, for example D-100's radiator note and the E-068 egress and freeze figures.
- **Q-0388** (are dimensions and interfaces synchronized?) stays No. Its reason moves from the per-room re-size holds, now all closed, to OI-517.
- **Q-0438** stays No, on OI-261, D-100's notes and OI-517.
- **Packet P289 was accepted:** both reviewers caught the planted item, all six changed answers were reviewed, and they agreed on every real item. During its review one reviewer had a single repository search blocked by the session's safety check. It completed its checks against the catalog and the cited files instead.
