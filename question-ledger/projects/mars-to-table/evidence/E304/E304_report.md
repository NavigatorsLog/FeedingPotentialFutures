# E-304 report: scope statement v1 (OI-341) and a card-title check in the release gate

AI safety gate not yet passed; human review required (DR-25). Written by Claude [CL], 2026-12-05. Preregistration and checker hashed before the checker was run on the statement (prereg_E304.md 0248f429; scope_check_e304.py 77af0014).

**Verdict: PASS on both parts.**

## Plain-language summary

- **There is now one scope statement** ([Scope statement v1](SCOPE-1.html)). It says in one place:
  - what the food system covers;
  - what the habitat and others provide;
  - what this design does not use;
  - what does not apply yet because nothing is built.

  It sets no new boundary. Every line points to the drawing, decision or answer that already set it, and a checker confirms each pointer exists.
- **The ledger helped write it.** Of the 129 questions answered "not applicable", 14 are true scope items: medical care belongs to the habitat, parts are not made on site, and no model uses a spatial mesh. The other 115 are "not yet", because nothing has been built or tested. The statement keeps these two kinds apart and cites every one of the 14.
- **Controls passed.** The checker rejected a copy with a made-up record (E-999) and a copy missing one covered question.
- **The release gate now checks sheet-card titles (T1).** The Rev EE deploy check had found an untitled card that the gate let through. The new check fails on that broken page and passes on the current build.

## Results

| Check | Result |
|---|---|
| Statement: every bullet cites at least one existing record | PASS (18 bullets) |
| Statement: every scope-type N/A answer cited | PASS (14 of 14; 115 others are "not yet") |
| Statement: section 4 cites DR-25 | PASS |
| Control: made-up record E-999 rejected | PASS (caught) |
| Control: removed Q-2627 rejected | PASS (caught) |
| T1 on known-bad page (D-006 title removed) | fails, as it should |
| T1 on the current build (all pages) | passes, 0 untitled cards |

**What follows.**
- Q-0023 ("are out-of-scope items defined?") is re-answered Yes on the statement.
- OI-341 is addressed.
- Where the statement and a drawing disagree, the drawing governs until the statement is corrected.

## Maturity

- Statement: level 2 (sourced; each line traced to its record).
- Checks: recomputed.

## Files

- **Preregistration and checker:** prereg_E304.md, scope_check_e304.py, FROZEN_HASHES_E304.txt.
- **Statement and check results:** Scope_statement_v1.md, scope_check.json, ctl1.json, ctl2.json.
- **Gate as changed:** release_gate_e304.py.
