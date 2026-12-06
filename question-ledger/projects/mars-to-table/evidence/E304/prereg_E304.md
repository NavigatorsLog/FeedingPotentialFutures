# E-304 preregistration: scope statement (OI-341) and a sheet-card title check in the release gate

AI safety gate not yet passed; human review required (DR-25). Written 2026-12-05 before scope_check_e304.py was run on the statement and before the gate change was tested.

## Part A: scope statement v1 (OI-341)

**What it is.** One list of what the food system covers, what is outside it because others provide it, what this design does not use, and what does not apply yet because nothing is built. It is written by Claude [CL] from existing records. It sets no new boundary: every line points to the decision, drawing or answer that already set it.

**Instrument.** scope_check_e304.py (hashed below) runs three checks.
1. **Sourced:** every bullet cites at least one record ID, and every cited ID exists. The ID must appear in the ledger evidence index, as a ledger question, as a drawing sheet in Rev EE, or as an interface row IR-01 to IR-14, IR-P1 or IR-P2 on D-610.
2. **Coverage:** every ledger N/A answer whose reason places the item outside the boundary or says the design does not use it is cited by its question ID. Those are answers whose reason contains "outside the food system", "by others", "does not rely", "made locally", "high-fidelity" or "spatial mesh". All other N/A answers count as "not yet" (phase) and are reported as a number.
3. **Section 4** cites DR-25.

**Controls.**
- The checker must reject a copy of the statement with a planted bullet citing a made-up record (E-999).
- It must reject a copy with one covered question ID removed.
- If either control passes, the run is void.

**Rule.** The statement is published only if all three checks pass and both controls are caught. Q-0023 ("are out-of-scope items defined?") is then re-answered on it, and OI-341 is addressed.

## Part B: card-title check in the release gate

**Why.** The Rev EE deploy check found a sheet card with an empty title on the drawings page that the gate let through.

**Change.** release_gate.py gains check T1: every sheet card (data-title="D-nnn ...") on the drawings and location pages has a non-empty title.

**Controls.**
- The new check must fail on a copy of drawings.html with the D-006 title removed (known bad).
- It must pass on the current build (known good).

**Reporting.** Results are reported either way. Maturity: the statement is level 2 (sourced). The checks are recomputed.
