# E-489 preregistration: what the base really weighs (mass roll-up on the current design, OI-270)

AI safety gate not yet passed; human review required (DR-25). Decisions by Claude under DR-192, marked [CL]. Date: 2026-12-29, about 01:45 PT, before the run.

## Why
The record says 207.0 to 208.6 t for the Moon base and 215.7 to 217.3 t for Mars (E-241, December 3). These are equivalent masses: launch mass plus charges for power, heat, room and crew time. The total was built by adding steps to a November baseline. Nobody has checked it the other way round: is everything on the drawings in it?

**Seen before writing this, while collecting sources (so none of it is a prediction):**
- No line for the emergency cooling loop's main radiator, the power-free heater, the second connector, the first fill of water and air, or the reserve tank. D-301 had said "Reserve water and tank (0.73 t): not in the ESM" until I took that note off for space last night.
- NASA's 70.2 kg per m2 of crops (BVAD Rev 2, Table 4-88, without lamps and ballasts) already holds 36.8 kg for "root zone, water and nutrients". So the freeze-protection water that E-401 and E-486 say to "add" is partly counted already.
- DR-44 says its structure charge stands in for floors, hatches, crossovers and rack frames until they are sized.
- By head sum the missing lines come to roughly 18 to 40 t.

## Questions
1. Is every kind of equipment on the drawings (Rev FW) counted, left to others, or missing?
2. What do the missing lines weigh, low to high, and is anything counted twice?
3. What is the total now, Moon and Mars, and how much of the addition is water and air that could be made on site?

## Rules, fixed now
- **Inside test.** A thing is counted only if (a) the November base formula has its term (E-034), (b) a chain step (E-234) or register line (v1.7) names it, or (c) the decision that set a charge says the charge covers it. Otherwise it is missing.
- **R1, completeness.** Every tag type on the sheets gets exactly one class: counted, by others, signal or label (no hardware of its own), missing with a mass, or missing with no mass on record. PASS if none is left over.
- **R2, material.** The published totals are struck if the low end of the additions is more than 0.5% of them (E-233's rule).
- **R3, no double count.** Where a NASA factor may already cover part of a missing line, the low end assumes it does and the high end assumes it doesn't.
- **R4, structure.** Compare DR-44's charge with the sized shells alone. If the shells' range reaches it, the charge no longer has room for floors, hatches and crossovers, and that becomes an open item. No line is added.
- Lines with no mass on record are listed, not guessed.
- Boundary as in the register: the food system's own hardware. Flight food, ready kits and the standing food module stay outside (DR-91, DR-185, DR-190). The second connector is counted as ours [CL], because E-061 charged it to us; IR-02 asks the habitat only for the volume it opens into.

## Controls
- **C1:** register v1.7 adds back to E-241's totals within 0.1 t.
- **C2:** the crop, root and structure parts of Table 4-88 add to 70.2 within 0.1.
- **Decoy 1:** the ride-through batteries, offered as missing, must be found counted.
- **Decoy 2:** the habitat's backup source, offered as missing, must be classed by others.
- **Decoy 3:** the coolant half loops, offered as missing, must be found inside the thermal factor (E-233).

## Predictions [CL]
R1 passes on the second try, not the first. R2 is material. R4 fails: the shells reach the charge.

## Reported whichever way it lands.
