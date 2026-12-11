# E-385: battery-mode switching for DR-124 (OI-521, HOLD 165), Rev FD

AI safety gate not yet passed; human review required (DR-25). Christopher's "Proceed" (2026-12-11 08:09) was taken as a work direction to do the recommended option. It is not recorded as a decision.

## Plain-language summary
- **The design:** in each growth room, two new switches (contactors) sit in the supply to the fans and cooling pumps, one for each half of the room's equipment. They are normally closed, so if anything fails, the fans and pumps keep running as they do today.
- **When they open:** only when the room controller asks, and only if hard wiring confirms three things: both transfer switches report no power source, and the room lights are already off.
- **What stays on:** the nutrient pumps are never switched. The heater setting drops to 12 degC.
- **Result:** the design passes a single-failure check against the project's existing failure model (E-067). No single fault stops a nutrient pump, loses heat or control, or cuts cooling while the lights are on. If something fails, the room falls back to today's order, never to anything worse.
- **The trap it avoids:** a version that relies on software alone fails the same check. One wrong controller output there would stop both cooling halves with the lights on. That is why the permission is hard-wired.
- **One weak point, kept honest:** if a transfer switch's "no source" signal sticks, every room stays on today's order, so the battery-mode benefit is lost everywhere at once. That is safe, but it is a shared point. Fitting two signals per switch would remove it.
- **Drawings:** Rev FD. D-210 now names the switches (K-BM-Gn-A and -B). HOLD 165 is resolved (78 resolved, 87 open) and OI-521 is closed.

## Method (freeze, rule, control, report)
- **Instrument:** prereg_E385.md and run_E385.py (FROZEN_E385.txt, hashed before running). They use E-067's failure functions unchanged, on the current topology (T-Q).
- **Failures screened:** every single failure on E-067's list, plus 34 new ones:
  - each switch stuck closed or opening by itself;
  - each "lights off" signal falsely made;
  - each room controller giving a wrong output;
  - each "no source" signal falsely made, or stuck.
- **States:**
  - **Normal:** power on, lights on.
  - **Battery:** both sources lost, lights off, each bus on its own battery.
- **Rule (fixed first):** PASS only if all of these hold:
  - R1: in the normal state, no single failure loses a survival function;
  - R2a: with no failure, every room reaches battery mode;
  - R2b: in the battery state, no single failure stops nutrient flow, heat or control;
  - R2c: a room that misses battery mode is only in today's order or half-and-half.

## Result: PASS
| Check | Result |
|---|---|
| R1 normal state, single failures | none lose a survival function |
| R2a battery mode reached, no failure | all four rooms |
| R2b battery state, single failures | nutrient flow, heat and control kept in every room |
| R2c reversions | room controller dead: that room on today's order; switch stuck closed: half-and-half; "no source" signal stuck: every room on today's order |

## Controls
| Control | Required | Result |
|---|---|---|
| C1: E-067 rerun unchanged | identical | identical |
| C2: old failures, normal state | no failing single, as published | none |
| R3 decoy: software-only permissive (T-BMS) | must fail R1 | fails on each room controller's wrong output |

## Drawings (Rev FD)
- **Patch:** patch_fd.py makes four counted replacements from draw_fc.py.
- **Control:** a rebuild of Rev FC is identical to the published Rev FC.
- **Checker (D1 to D20):** PASS.
  - The first two tries pushed the D-210 notes into the title block (D9, D14, D20).
  - The note was trimmed. The run-time figures stay in the E-383 report.
- **Changed sheets:** D-210, plus the registers D-001, D-005 and D-006.

## Ledger
- **Re-recorded unchanged:** Q-0023, Q-0438, Q-1855 and Q-3187 cite the changed sheets. Q-3187 still holds, since both buses are still fed from MDP-01 and BKP-HAB.
- **Q-0056 reworded again:** it had named Rev FC. It now names no revision letter at all; release.json gives the current one.
- **Blind review P296:** 12 items, decoys caught 2 of 2, accepted.
- **Reopen queue:** unchanged at four (Q-2435, Q-2462, Q-1313, Q-2689).

## Limits
- **Heater setting:** it is in software. A controller fault could set 12 degC with the lights on; the room temperature alarms (D-612) would catch it.
- **Cooling loop:** natural circulation with its pumps off is not modelled.
- **Scope:** a desk screen, one look, maturity 1. No hardware is chosen yet.
