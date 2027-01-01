# E-561, amendment A3: the heat in the cables is in no total

Written 2026-12-31 after the second run of the sums, before this sum was run. AI safety gate not yet passed; human review required (DR-25).

**What came out.** With every cable at the smallest size the rules allow, 5.4 kW turn to heat in the cables behind the four panels when all lamps burn. The power chain counts panel converters (97.5%) and the feeders up to the panels (0.8%), together 96.7% (E-156, used by E-216, E-539 and E-557). The cables behind the panels are in no total. In the worst hour on Mars only 0.46 kW are left under the 95% line (E-557). Prereg rule 9 said that the totals change only if they round differently; they will.

**What I do about it, fixed now:**
1. **Size by weight and heat.** For each circuit take, among the sizes that pass rule 2, the one with the least sum of copper and heat: copper x 1.35 (insulation) + loss x k. k = 0.156 t a kW: 102 kg for taking heat away on the Moon (E-156) plus 54 kg for making power (BVAD, surface nuclear [CL], from memory). k = 0.270 (146 on Mars plus 124, D-205: 44.0 t of reactors over 354.5 kW) is run beside it. I use the lower one, because it asks for less copper; if the higher changes the loss by more than a third, I say so.
2. **Duty.** Lamps: 127.1 kW on average of 173.1 kW all on (0.734); everything else as if always on (high).
3. **Totals.** Losses go into E-557's own sum (run_E557.py with its control): average, worst hour, light with reactors out. In the worst hour all lamps count except what the light schedule leaves dark: 315.2 of 334.4 kW (D-200), so 19.2 kW of lamps are dark. With reactors out the lamps' loss falls with the square of the dimmed power; I keep it at full, which is on the safe side.
4. **If the worst hour goes over the 95% line** (336.8 kW), loads that can wait are moved out of it, in this order, each only if a sheet says that it can wait: the six CO2 freezers on Mars (1.8 kW; they may wait 14 days, E-535), then the dryer, then the lamps are dimmed by what is missing. The choice is the first step that suffices.
5. **Pass:** worst hour at most 336.8 kW with the steps named, burst at most 354.5 kW, one reactor out still at least 78% light. Planted fault: with the smallest sizes and no step taken the line must be crossed.
