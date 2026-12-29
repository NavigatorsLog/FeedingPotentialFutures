# E-483 preregistration: set points for the 14 trips that had none, and the room heater trip
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed 2026-12-28 before the checker was run. The limits and sources were read first, and I drafted the values while reading, so this checks them against a rule. It does not discover them.

**Why:** the 2026-12-21 drawing review (F10) found 14 safety functions with no value and no HOLD, and (F19) a heater trip that breaks the rule printed on its own sheet.

| Rule | Pass |
|---|---|
| T1 order (E-192) | an alarm sits at least one sensor error past normal running; a trip at least one error past its alarm; a trip plus one error stays inside its limit |
| T2 basis | every limit has a source on file or on the web, or is marked [CL] |
| T3 hardware | where only the chosen unit can set the value, no number is made up: it goes to HOLD 172 with what is needed |
| T4 complete | all 14 functions end with a value or HOLD 172 |
| Control | the same checker passes D-612's printed rows for room O2 high, room CO2 and room temperature high, and fails the printed heater row (15.0 degC against 18) |
| Decoys | battery trip at 57 degC and spine O2 trip at 35.9% must fail |

**What the heater trip is for [CL]:** it protects crops, not crew comfort. The limit it must hold is 15 degC for warm crops (D-340). The crew limit of 18 degC is held by the 18.5 degC alarm.

**Prediction [CL]:** ten functions get a full value; the digester, mill bearing and heater element values need HOLD 172.
