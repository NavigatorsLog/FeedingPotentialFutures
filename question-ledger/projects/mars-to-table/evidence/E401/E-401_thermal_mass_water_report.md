# E-401 report: thermal-mass water and better insulation (DR-134, OI-530)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-13. Decision DR-134. Preregistration prereg_E401.md with two disclosed amendments; final hashes in FROZEN_E401.txt, earlier ones kept.

## In plain language
- Each growth room gets about 40 L of water per m2 of crop, 3.1 to 3.6 m3 per room and 13.7 t per base, in new tanks TK-TM-Gn. With tanks that is 14.4 to 16.9 t per base.
- **Moon:** an unpowered room again stays above 5 °C for more than 100 hours: 105 to 120 h at today's blanket basis. If the blanket is installed better (half today's real-world heat leak, which needs a test), that rises to 158 to 180 h. It would also leave about 6.4 t of the water free to use as a reserve, about 108 days at the present reserve rate.
- **Mars:** the water brings the hold back to 6.7 to 7.7 h on paper. But Mars loses heat about 16 times faster than the Moon, and still air can't carry heat out of the tanks fast enough, so the real figure is lower. The power-free heater remains what protects the crops on Mars.
- **Thicker Mars aerogel:** 75 or 100 mm passes the fair test (per tonne it buys more hours than water would). It still adds 4.6 to 10.4 t per base net, so it is offered as a choice, not adopted.
- **Where the water sits:** under the floor is simplest. On the Moon it only couples well enough with the better blanket. A jacket on the inner wall couples well on the Moon either way but is a bigger change to the vessel. That choice is Christopher's (OI-534).

## Results against the rules
| Rule | Outcome |
|---|---|
| R1 Moon 100 h at 3× lab flux | PASS: 105.2 h (G4) to 119.7 h (G2, G3) |
| R2 better blanket | 2× accepted as a planning value needing a workmanship test; lab-flux decoy rejected; minimum water for 100 h falls from 47.4 to 31.1 L/m2 |
| R3 Mars aerogel | 75 mm: +5.7 to 6.0 t aerogel, less 1.0 to 1.1 t heater, net 4.6 to 5.0 t for +3.4 h (water for the same: 8.0 t); 100 mm: net 9.8 to 10.4 t for +6.7 h (water: 16.0 t). Both pass |
| R4 coupling at h = 2 W/m2 K | Under-floor: Moon 3× 3.6 K (fail), Moon 2× 2.4 K (pass). Wall jacket: Moon 0.75 K and 0.5 K (pass). Mars 50 mm: 58 K and 12 K (both fail) |
| R5 volume | PASS: 2.1% of the space under the floor |
| R6 report | Mass +14.4 to 16.9 t per base; usable reserve 0.87 t (15 d) at 3×, 6.4 t (108 d) at 2× |

Controls: the first run crashed before any result (a source note read as a room; amendment 1). The second run's controls C1 and C2 failed: the inputs carried lit areas rounded to 0.1 m2, a 0.05% mismatch with the frozen model, so as preregistered those results were not used (amendment 2). The final run reads E-049's exact areas, and all three controls pass.

## Accounted for elsewhere (OI-535)
- **Mass roll-up:** Moon about 221 to 226 t and Mars about 230 to 234 t, from E-241's totals, once the tanks are designed. To check: whether the roll-up already counts any BioSim tray water.
- **Floor:** 3.1 to 3.6 t per room if under the floor (noted on OI-102).
- **Reserve rule:** never draw below the Moon minimum (47.4 L/m2 now, 31.1 with the better blanket).
- **Water quality:** stored water needs treatment to stay usable.
- **Source:** water from Earth, or made from local ice.
- **Not restored:** D-330's tray-water bridge (0.5 to 0.7 h). Under-floor water can't absorb the emergency loop's heat fast enough by still air.
- **Earth twin:** not included, since it has no vacuum sink.

## Drawings (Rev FK)
D-400's freeze note carries TK-TM-Gn and the restored holds. HOLD 166 is resolved (DR-134); HOLD 167 (OI-534) covers placement and the blanket test. Checker: D1 to D20 all 0 after one rewording, because a number in a resolved-hold note had no source link.

## Limits
Lumped heat capacity. The convection band, 3 K limit, tank mass band, 2× blanket target and 100 mm cap are Claude's choices [CL]. The Mars heater mass is assumed to scale with shell loss.
