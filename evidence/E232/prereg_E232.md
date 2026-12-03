# E-232 preregistration: mass register v1 reconciliation (OI-270 step 2)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-02 before the check script was run.

Plain-language summary: E-231 gave one total per body. This step lists the lines behind it, says which are inside the mass boundary, and checks that the lines add back to the published total. Lines the record never costed are listed as "Not costed" instead of being guessed.

Instrument (frozen): mass_register_v1.csv and e232_check.py, hashed in FROZEN_HASHES_E232.txt before the run.

Decision rules (committed in advance):
- R1 reconciliation: lines M-01 to M-06 sum to the E-231 published totals (Moon 204.8 t, Mars 213.4 t) within 0.05 t.
- R2 completeness of fields: every line has a boundary, source, maturity, uncertainty basis, owner and status.
- R3 honesty of blanks: every line with status "Not costed" has empty mass fields, and every line with a mass has a source citing an E-, DR- or catalog record.
- R4 count: the number of in-boundary lines with no mass is reported, whatever it is.

Controls:
- C1 (positive): the checker run on the register as written.
- C2 (negative, decoy): the same register with a planted line D-99 (in boundary, mass 0.5 t, status "Costed", source blank). The checker must fail R3 on it. If the decoy passes, the run is void.
- C3 (negative): the register with M-06 sign flipped. R1 must fail.

Outcome reported either way. Maturity: this is a desk compilation (maturity 1). It does not cost the missing lines.
