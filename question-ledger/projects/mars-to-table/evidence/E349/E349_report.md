---
title: "E-349: the electrical mass roll-up on the bigger crop plan; HOLD 155 resolved"
date: 2026-12-09
author: Christopher Blake Head, Navigator's Log R&D (drafted by Claude [CL])
status: AI safety gate not yet passed; human review required (DR-25)
---

# E-349: electrical mass roll-up; HOLD 155 resolved

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- **The last piece of HOLD 155.** D-205's electrical mass table still carried the panel-converter mass from the earlier crop plan, and its Moon and Mars totals still came from E-182, before the bigger plan's cables and the tenth battery strings.
- **Re-totalled by the arithmetic the record already uses.** The electrical hardware for the Moon base is now 15,556 kg (was 15,115 kg at E-182's totals). The totals move by 0.44 t: Moon 201.6 t, Mars 209.5 t (were 201.2 and 209.1).
- **Where the 441 kg comes from:** the tenth strings, 346 kg; panel converters on the bigger plan, 44 kg; aluminium cable on the bigger plan, 51 kg.
- **HOLD 155 is resolved** (Rev EQ). The sheet now says plainly that these totals cover electrical changes only: the heat-rejection losses and every non-electrical line are still on the earlier plan (OI-270, the whole-base re-total).

## Instrument and rule (prereg_E349.md)
1. Panel converters: 612.8 kg + (bigger-plan converter kW - 337.1 kW) x 1.8 kg/kW (E-179's frozen rule).
2. Electrical hardware = Rev EP total - the 302 kg of DR-68 and DR-69 converter additions it held + the rule-1 addition.
3. Totals now = E-182's totals + (new hardware - 15,115 kg) / 1000, the same for both sites [CL].

## Checks
| Check | Result |
|---|---|
| S1 (scoping, seen before the prereg): D-205's cost rows plus 15,115 kg give E-182's 201.2 t | exact |
| S2 (scoping, seen before the prereg): rule 1 on DR-69's rows gives 301.8 kg vs published 302 | within rounding |
| Control (prereg): rule 3 on 15,115 kg returns 201.2 and 209.1 t | pass, but **tautological by construction**: it checks the code, not the record. S1 is the substantive check |
| Parts add up to the change (51.0 + 346.4 + 43.6 = 441.0 kg) | pass |
| Drawing checks D1 to D20; frame | PASS; 0 outside |
| Stricter source check (D-205, D-210, D-003, D-005, D-001; 11 numbers) | 1 flag: "155" in "HOLD 155 resolved" on the revision history, a hold number, not a value (checked by hand; the check only skips 1 to 2 digit numbers) |
| Decoy: the old Moon total 201.2 must be rejected | rejected |

## Results
| Line | Before | After |
|---|---|---|
| Panel converter kW (normal + A + B), all panels | 504.75 (DR-69) | 529.09 (E-344 rows) |
| Panel converters (kg) | 915 | 958 |
| Electrical hardware, Moon base (kg) | 15,512 (Rev EP) | 15,556 |
| Total now, Moon (t) | 201.2 | 201.6 |
| Total now, Mars (t) | 209.1 | 209.5 |

## Kept as they are, named
- Heat-rejection losses (E-156 losses, not re-costed for the bigger plan's power).
- Every non-electrical ESM line: total before (E-128), reactor fleet and power share (DR-61), spine fan coils, radiator growth. The whole base on the bigger plan is OI-270.
- The 1.8 kg/kW converter figure (E-159, middle of three looks).
- **Two different totals, named so they are not confused.** D-205's "total now" is the equivalent-system-mass cost table for the electrical and reactor scope (201.6 t Moon). The base mass restated on the bigger plan in E-231 to E-241 (Moon about 207.0 to 208.6 t, Mars 215.7 to 217.3 t, quoted in Q-0388) is a different boundary. Reconciling the two is OI-270's whole-base re-total.

## Ledger
~~All answers carried forward. None quotes the old totals or HOLD 155 as open (searched).~~ None quotes the old totals (searched). But 33 answers cite OI-262, whose status line now records HOLD 155 resolved, so they did not carry forward. All 33 were re-recorded: 30 unchanged with a note; Q-0088, Q-0388 and Q-0905 had their hold lists corrected (struck, not deleted), all still No. They went to blind review in P265 and P266.

## Blind review (P265 to P267; every reviewer caught every planted decoy)
- **P265 and P266** (33 re-records, 7 second looks): 28 agreed by both reviewers. Five were questioned, and every point held up in the record. They were stale reasons from earlier releases that the re-record had carried over unchanged:
  - CQ-03 and Q-2505: they still said the startup ramp and D-100 were on the earlier plan, but E-258 and E-340 had moved both to P10. Both stay No, now resting on the holds still open (152 to 154, 156 to 159).
  - CQ-20: ~~No~~ **Yes (E1)**. The whole-stay share with startup was computed on P10 (E-258); the day-by-day ledger is still OI-399.
  - Q-1641: stays No. Both old examples were out of date; one current example replaces them: D-205's total versus the P10 base mass. Fix moved to OI-270.
  - Q-2521: ~~No~~ **Yes (E1)**. The menu checker reports linoleic 24.3 g and ALA 4.8 g against their adequate intakes (E-046), and E-215 reran it on P10. One reviewer quoted 20.7 g and 5.5 g; those were not found in the record and are not used.
- **P267** (the five re-answers and 5 second looks): all agreed by both reviewers.
- Reopen queue: 1 open (Q-2280, carried from P264).

## Where things stand
- Ledger check PASS: Yes 858, No 2,186, N/A 111.
- Holds: 164 numbered, 70 resolved, 94 open.

## Maturity
One look; desk arithmetic on recorded results. It moves the totals by 0.2%.
