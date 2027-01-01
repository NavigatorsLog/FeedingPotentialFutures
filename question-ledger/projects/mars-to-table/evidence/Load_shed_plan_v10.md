# Load-shed plan v10, Moon and Mars (E-561, DR-240)
2027-01-01. Replaces v9 and its three addenda, which are kept. New: the small loads and the heat in the cables of the growth rooms are in every figure, and there is a rule for the busiest hours. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## In plain words
- **Four reactors:** full power, 297 to 307 kW on the Moon and 300 to 309 on Mars on average. 337 kW is allowed. The busiest hours would ask for 339 to 341, so a few things wait and the lamps dim a little.
- **One out:** robots stay on (DR-78). Crop lights dim to 77 to 82%.
- **Two or three out:** robots stop. Lights dim to about 47%, then about 11%.
- **Never shed:** the survival loads.

## Tiers

| Running | Net to the base (kW) | At the loads, 95% (kW) | Robots | Crop light, Moon | Crop light, Mars | 2.0 t of food lasts, Moon | Mars, from full |
|---|---|---|---|---|---|---|---|
| 4 | 366.5 | 337 | on | 100% | 100% | no shortfall | no shortfall |
| 3 | 274.9 | 253 | on | 77.6 to 81.5% | 76.8 to 81.4% | 606 days or more | whole stay (1.58 t) |
| 2 | 183.3 | 168 | off | 45.6 to 47.4% | 45.1 to 47.3% | 250 days | 297 days |
| 1 | 91.6 | 84 | off | 10.3 to 12.1% | 10.1 to 12.0% | 152 days; extra flight (DR-52) | 200 days |
| 0 | 0 | 0 | off | 0 | 0 | 136 days | 135 days |

The low end of each range has every guessed load at its high end and, on Mars, the CO2 freezers running.

## With four reactors, in the six busiest hours (DR-240)
The light schedule has six hours in which the base is busiest. In those hours, in this order, and only as far as it is needed:
1. The six CO2 freezers on Mars wait (1.8 kW). They may wait 14 days.
2. The dryer waits (0.4 kW).
3. CTL-PCS-01 dims the crop lamps by what is still missing: at most 1.5 kW on the Moon and 1.8 kW on Mars, about 1% of the lamps, or a third of a percent of the day's light.

Life support is never part of this. The figures count every heater, fan and pump in the rooms as if it never stopped. With the heaters at rest, as they are while lamps burn, Mars dims by 0.5 kW.

## With reactors out: what goes, and in what order
1. **Within a second, by CTL-PCS-01:** the lamps dim to the tier. With two or more out the robots stop (S8, hand harvest).
2. **Off with the lamps:** the grain mill and its dust fan (DR-67), the thresher, the mill and lathe of the repair room (DR-226).
3. **Mars CO2 freezers:** off for up to 14 days on the store, then on again, one for each sixth of full light [CL].
4. **Stay on:** all survival loads on ESB-01 and ESB-02 (D-210); everything on PNL-C1 that is not named above: galley share, residue loop, mushroom room, light, fan, controller and fan coil of the commons, dryer, root store, cellar; corridor fan coils and lights; Lookout room; lock at the habitat door on both worlds; heating of the outside pipes; drip pumps and small dampers of the corridor; escape lamps on charge; emergency loop on standby; control boards; battery bay heaters.
   In the growth rooms the dosing pumps stop and the fans go to low speed when K-SHD-Gn opens (D-200).
5. **Cooking:** at most 13.5 kW at once (DR-54). The dryer, thresher, root store, repair machines and the pump of the surface lock share that limit.
6. **Crew, within an hour:** confirm the tier, log the time, start the reactor procedure. Then every day: crops, CO2 store, food store.

Light policy, trip sequence, restore order and the extra food flight (DR-52) stay as in v8. An answer or page that names v8 or v9 for those is still right.

Every one of the 771 machine names on the sheets has a class (E-557), and each class that draws power has its place in the list above.

## Room to spare with four reactors

| | Moon | Mars |
|---|---|---|
| Worst hour, every load at once, robots at 10 kW | 338.7 kW | 340.7 kW |
| The same after freezers and dryer wait | 338.3 | 338.5 |
| The lamps then dim by | 1.5 | 1.8 |
| Allowed (95%) | 336.8 | 336.8 |
| Every load with the biggest cooking burst | 346.1 | 348.2 |
| All of the power | 354.5 | 354.5 |

**Nothing is left in the worst hour.** A new machine has to share the cooking limit, run at another hour, or cost some light.

## Open
- HOLD 78 and 104: set points, timing and restore order are not reviewed or tested.
- Whether crops live for weeks at 12% light (OI-280).
- The guessed loads: fan of FCU-C1, control boards (HOLD 22), corridor and Lookout lights.
