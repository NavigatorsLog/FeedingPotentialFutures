# E-373: residue loop and nutrient return on the bigger crop plan (HOLD 158 resolved, Rev EX)

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
- **The residue loop handles the bigger plan's leftovers with nothing failing.** Dry residue rises from 6.88 to 7.32 kg a day. I re-ran the two residue experiments unchanged with the new figures:
  - methane rises 6%, to 1.32 m³ a day;
  - the air extraction that keeps a leak safe rises to 38.5 m³/h, far under the 300 m³/h allowance;
  - nitrogen returned to the crops rises to 110 g a day;
  - the digester-then-oxidizer route is still the only one that passes all four rules.
  - HOLD 158 is resolved.
- **The daily oxygen shortfall eases slightly,** 5.19 to 4.81 kg a day, because the crops make more oxygen.
  - The figure on D-100 and D-610 (about 4.7 kg a day) comes from a different, newer calculation (E-217) and is left as it is. Both are cited.
- **Drawings (Rev EX):**
  - D-500's schedule now shows bigger-plan residue, straw and power;
  - D-501 shows the new flows;
  - D-300's last earlier-plan line, straw and bran to the mushroom room, now reads 5.07 kg a day.

## What was frozen
- prereg_E373.md, frozen as 8276f5e5 before any run.
- The scripts are unchanged and their hashes match.
- **Controls:** both result files were reproduced exactly.
- **Inputs:**
  - residue 7.32 kg/d (E-372) and crop O2 15.56 kg/d (E-340);
  - E-194's inputs rebuilt from this E-193 run with the original rounding;
  - crop nitrogen 348 g/d, from E-190's 13.2 kg/d crop dry mass scaled by crop O2 [CL].

## Results
- **Must-keep rules:** 37 booleans across both files; none changed.
- **Calibration check:** E-193 C2.within_E020_range reads false on the control, exactly as published, and is not judged on the bigger plan.

| | Earlier plan | Bigger plan |
|---|---|---|
| Dry residue | 6.88 kg/d | 7.32 kg/d |
| Methane, design | 1.24 m³/d | 1.32 m³/d |
| Leak extraction, high case | 36.1 m³/h | 38.5 m³/h |
| Nitrogen in residue | 103 g/d | 110 g/d |
| Daily O2 balance (E-193 method) | −5.19 kg/d | −4.81 kg/d |

- **Rev EX against Rev EW, differing sheets:** D-001, D-005, D-006, D-300, D-500 and D-501. All are inside the frozen list.
  - The control rebuild of Rev EW is identical.
  - The checker passes, after 221 values were registered from result files.
- **Predictions:**
  1. Held (+6.5%).
  2. Held.
  3. Held (small change).
  4. Held.

## Still on the earlier crop plan
- Room air (HOLD 152): D-311.
- Heater gas (HOLD 159): D-340.

## Blind review
Packet P287 was accepted: both reviewers caught the planted item, and all four re-recorded answers were reviewed. Both reviewers disagreed with Q-3060 (a second look). Its fix, OI-285 (recovery times), does not cover oxygen and CO2 limits in double failures; OI-380 does. Q-3060 joins Q-2105, Q-1185 and Q-1551 in the reopen queue.
