Independent calculation task (blind). Do not read any file under /home/claude/m2t_research except /home/claude/m2t_research/E243/agent_prompt_E243.md, and do not read /home/claude/feedingpotentialfutures. Work only from the inputs below. Show your arithmetic in a Python script saved as /home/claude/m2t_research/E243/work/indep_E243.py and write results to /home/claude/m2t_research/E243/work/independent_E243.json.

Setting: a growth room at total pressure 56.5 kPa, 34% O2 (dry fraction), air temperature 295 K, gas volume 251.4 m3. A freeze-protection system vents nitrogen into the room: 0.32 kg N2 per half loop, two half loops per room. Nitrogen leaves the vent at 275 K. Ideal gas, R = 8.314 J/mol/K, N2 molar mass 0.028 kg/mol. 1 mmHg = 133.322 Pa.
Inspired oxygen: PIO2 = (PB - 47 mmHg) x FIO2, PB in mmHg.

Compute:
1. Room O2 % and PIO2 (mmHg) after both half loops' nitrogen is fully mixed into the room air (moles of room air from 295 K; add the nitrogen moles; no gas removed). Also PIO2 before the release.
2. The lowest starting O2 fraction (%) for which PIO2 after the same release is still at least 122 mmHg (the dilution ratio is the same as in step 1).
3. For ONE half loop: the nitrogen volume at 56.5 kPa and 275 K (m3). Then, treating the puff as nitrogen mixed with room air (34% O2) into a well-mixed half-sphere, the total volume and the half-sphere radius at which the mixture's PIO2 equals 127, 122 and 79 mmHg. Volumes add (air volume plus nitrogen volume at the same pressure).
4. Air-equivalent altitude (m) for each PIO2: find the sea-level-air barometric pressure PB such that (PB - 47) x 0.2095 equals the PIO2, then altitude = 44330.8 x (1 - (PB/101325)^(1/5.25588)), PB in Pa. Do this for: the cabin before release, the room after release, 127, 122, 79 mmHg.
5. Check: sea-level air at 760 mmHg and 21% O2 gives what PIO2?

Write JSON keys: room_o2_pct_after, pio2_before, pio2_after, min_start_o2_pct, n2_m3_half_loop, radius_m_127, radius_m_122, radius_m_79, total_m3_127, total_m3_122, total_m3_79, alt_m_cabin, alt_m_room_after, alt_m_127, alt_m_122, alt_m_79, sealevel_check. Keep full precision. Reply with a two-line summary.
