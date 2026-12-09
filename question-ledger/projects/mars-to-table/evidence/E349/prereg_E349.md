# E-349 preregistration: the electrical mass roll-up on the bigger crop plan (HOLD 155)

AI safety gate not yet passed; human review required (DR-25).

Written 2026-12-09 before the new totals are computed or drawn.

## Plain-language summary
HOLD 155 has one piece left: D-205's electrical mass table and the two "total now" figures still carry the panel-converter mass from the earlier crop plan and Moon and Mars totals from E-182, before the bigger plan's cables and the tenth battery string. E-349 re-totals them by the same arithmetic the record already uses.

## Disclosure: two checks were seen while scoping, before this file
While finding out what the roll-up covers I ran two sums. They are recorded here as scoping checks, not blind controls:
- S1: D-205's ESM rows (total before 158.8 t, heat-rejection losses, reactor fleet, power share removed, fan coils, radiator growth) plus the Rev EL hardware total 15,115 kg give 201.2 t, exactly E-182's Moon total.
- S2: E-179's converter rule (1.8 kg per kW above the 337.1 kW drawn before DR-68) on DR-69's rows gives 301.8 kg, against the published 277 + 25 = 302 kg (DR-68, DR-69, each rounded).

## Instrument and rule (fixed now)
1. Panel converters on the bigger plan: 612.8 kg + (sum of normal, A and B converter kW in E-344's bigger-plan rows - 337.1 kW) x 1.8 kg/kW (E-179's frozen input).
2. Electrical hardware (Moon base) = the Rev EP total (15,512.4 kg, registered in E-348) - 302 kg (the DR-68 and DR-69 converter additions it holds) + the rule-1 converter addition.
3. Totals now: E-182's Moon 201.2 t and Mars 209.1 t, each plus (new hardware - 15,115 kg) / 1000. The same equipment goes to both sites [CL].
4. Kept as they are, named on the sheet: heat-rejection losses (E-156, not re-costed for the bigger plan's power); every non-electrical line (the whole-base re-total on the bigger plan is OI-270).

## Decision rule
HOLD 155 is resolved if: every electrical hardware row on D-205 traces to bigger-plan or later results; the totals are re-totalled by rule 3; the drawing checks (D1 to D20, frame, stricter source check) pass. The sheet must say the totals cover electrical changes only.

## Control and decoy (new, not seen)
- Control: rule 3 applied to the Rev EL hardware (15,115 kg) must return exactly 201.2 and 209.1 t.
- Decoy: the stricter source check must reject the old Moon total 201.2 if it were drawn as "total now".

## Report
Every number either way, with what stays outside the roll-up.
