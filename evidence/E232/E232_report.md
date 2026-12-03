# E-232 report: mass register v1 reconciliation (OI-270 step 2)

AI safety gate not passed; human review required (DR-25). Desk compilation by Claude [CL], 2026-12-02. Maturity 1.

## Plain-language summary

The mass total from E-231 is now broken into 19 lines, each saying whether it is inside the mass boundary, where the number comes from, how mature it is, how uncertain it is, and who owns it. The lines add back to the published total (Moon 204.76 t, Mars 213.44 t against 204.8 and 213.4). Nine lines inside the boundary have never been given a mass anywhere in the record, so the true total is higher by an amount nobody knows yet. The run itself **failed** one of its own rules: the file had a summary row mixed in with the lines, and that row has no line number or record source. The fix (v1.1, summary row removed) is disclosed as post hoc.

## What was measured, and how it was kept honest

- Instrument: mass_register_v1.csv and e232_check.py, hashed before the run (FROZEN_HASHES_E232.txt).
- Rules committed in advance (prereg_E232.md): R1 lines M-01 to M-06 reconcile to E-231 within 0.05 t; R2 every line has boundary, source, maturity, uncertainty, owner and status; R3 no mass on a "Not costed" line, and every mass cites an E-, DR- or OI- record; R4 report the uncosted in-boundary lines.
- Controls: C2 decoy line D-99 (0.5 t, no source) must fail R3; C3 M-06 sign flipped must fail R1.

## Result (preregistered)

| Check | Result |
|---|---|
| R1 reconciliation | Pass: Moon 204.76 t, Mars 213.44 t |
| R2 fields complete | **Fail**: the summary row has blank fields |
| R3 honest blanks | **Fail**: the summary row has a mass with source "sum" |
| R4 uncosted in boundary | 9 lines: M-08 to M-15, M-19 |
| C2 decoy caught | Yes (D-99 failed R3) |
| C3 sign flip caught | Yes (R1 failed, 207.18 / 216.22 t) |

Verdict: **FAIL** (controls valid; the register file as frozen breaks R2 and R3).

## Post hoc, disclosed (not a preregistered result)

With the summary row removed (mass_register_v1_1.csv), R1, R2 and R3 pass and R4 is unchanged. The register is published as v1.1; v1 is kept in the evidence folder as the frozen record. M-07 (commons panel, +19.6 kg from E-182) is costed but was never added to the published total; with it the costed total is 204.78 / 213.46 t.

## Limits

- Nine in-boundary lines have no mass: condensate treatment (E-187), ethylene filters and dust purge (E-189), crop CO2 store tankage (E-190, DR-74), thermal oxidation step (E-194), module coolant loops (E-195), freeze protection (E-196), standby condensate pumps (DR-79), residue dryer (E-203), and spares for the current design (E-066 was sized on Rev P).
- M-01 is still one lump (the E-157 to E-181 chain); it is not yet split by subsystem, so the ledger questions on subsystem assignment stay No.
- No uncertainty ranges are propagated; E-034's ESM equivalency spread (power 29 to 749 kg/kWe on the Moon) dwarfs most lines.
- Nutrient salts (M-16) may already sit inside M-01; not traced.

## What would make this stronger

Cost the nine lines from the hardware each experiment sized, split M-01 by subsystem, and run the same reconciliation on a second independent pass (another reviewer recomputing from the cited records) before any total is called more than a desk estimate.
