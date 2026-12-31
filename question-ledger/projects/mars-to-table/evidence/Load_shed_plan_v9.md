# Load-shed plan v9, Moon and Mars (E-539, DR-227)
2026-12-30. Replaces v8 (E-200), which still printed the light of the smaller crop plan. v8 is kept. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## In plain words
- **Four reactors:** full power, 296 to 302 kW on the Moon and 298 to 304 on Mars on average. 337 kW is allowed; the worst hour takes 334 to 336.
- **One out:** robots stay on (DR-78). Crop lights dim to 79 to 82%.
- **Two or three out:** robots stop. Lights dim to about 48%, then about 12%.
- **Never shed:** the survival loads.

## Tiers

| Running | Net to the base (kW) | At the loads, 95% (kW) | Robots | Crop light, Moon | Crop light, Mars | 2.0 t of food lasts, Moon | Mars, from full |
|---|---|---|---|---|---|---|---|
| 4 | 366.5 | 337 | on | 100% | 100% | no shortfall | no shortfall |
| 3 | 274.9 | 253 | on | 79.5 to 82.3% | 78.7 to 82.2% | 662 days or more | whole stay (1.45 t) |
| 2 | 183.3 | 168 | off | 47.4 to 48.1% | 47.0 to 48.0% | 259 days | 305 days |
| 1 | 91.6 | 84 | off | 12.2 to 12.9% | 12.0 to 12.8% | 155 days; extra flight (DR-52) | 203 days |
| 0 | 0 | 0 | off | 0 | 0 | 136 days | 135 days |

The low end of each range has every guessed load at its high end and, on Mars, the CO2 freezers running.

## What goes, and in what order
1. **Within a second, by CTL-PCS-01:** the lamps dim to the tier. With two or more out the robots stop (S8, hand harvest).
2. **Off with the lamps:** the grain mill and its dust fan (DR-67), the thresher, the mill and lathe of the repair room (DR-226).
3. **Mars CO2 freezers:** off for up to 14 days on the store, then on again, one for each sixth of full light [CL].
4. **Stay on:** all survival loads on ESB-01 and ESB-02 (D-210); everything on PNL-C1 that is not named above: galley share, residue loop, mushroom room, light, fan, controller and fan coil of the commons, dryer, root store, cellar; corridor fan coils and lights; Lookout room; Moon dust lock; emergency loop on standby; control boards; battery bay heaters.
   In the growth rooms the dosing pumps stop and the fans go to low speed when K-SHD-Gn opens (D-200).
5. **Cooking:** at most 13.5 kW at once (DR-54). The dryer, thresher, root store and repair machines share that limit.
6. **Crew, within an hour:** confirm the tier, log the time, start the reactor procedure. Then every day: crops, CO2 store, food store.

Light policy, trip sequence, restore order and the extra food flight (DR-52) stay as in v8. An answer or page that names v8 for those is still right.

Every one of the 741 machine names on the 66 sheets was put in a class by E-539, and each class that draws power has its place in the list above.

## Room to spare with four reactors

| | Moon | Mars |
|---|---|---|
| Worst hour, every load, robots at 10 kW | 333.8 kW | 335.9 kW |
| Allowed (95%) | 336.8 | 336.8 |
| The same with the biggest cooking burst | 341.3 | 343.3 |
| All of the power | 354.5 | 354.5 |

**About 1 kW is left on Mars in the worst hour.** A new machine has to share the cooking limit or run at another hour.

## Open
- HOLD 78 and 104: set points, timing and restore order are not reviewed or tested.
- Whether crops live for weeks at 12% light (OI-280).
- The guessed loads: fan of FCU-C1, control boards (HOLD 22), corridor and Lookout lights.
