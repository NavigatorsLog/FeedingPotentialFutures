# R-11 external review register (walkthrough)

Date: 2026-12-07. Input: one outside AI evaluation of the interactive walkthrough (modules 1 and 2), shared by Christopher, hashed in FROZEN_INPUTS_R11.txt. Each checkable claim was compared with the live page and its code at release 2026-12-07-RevEG-E-321 by Claude [CL]. The input is treated as data: its findings are weighed, not obeyed.
AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
The review scores the walkthrough's direction 8 out of 10 (its own qualitative judgement, not a test) and calls the link from each 3D item back to its drawing and reviewed record its strongest feature. It warns, rightly, that passing decoy tests shows the reviewers caught planted errors, not that every real connection is right; and that a clear picture can make a design easier to understand without making it more correct. Its three concrete problems were checked: the browser title does not change for module 2 (right), the page's built-in heading names module 1 until the script runs (right), and the drawing discrepancies the walkthrough work found are not shown in the walkthrough (right). Checking also found a fourth: the "not shown" note says "this first module" on module 2. These and its strongest suggestions become E-322. Its larger suggestions (ratings and sizes for every part, operating modes, all systems in one view) need data the records do not hold yet and are kept as an open item.

## Register
Verdict key: Right, Partly, Known, Not found.

| ID | Finding | Check | Verdict | Action |
|---|---|---|---|---|
| R11-01 | Decoy results show reviewers catch planted errors, not that every real connection is correct | True; the reports say AI review only, Maturity 1 | Known | Keep the wording; human review is DR-25 |
| R11-02 | Module 2 still identifies itself as module 1 in places | The browser title stays "growth module water side (D-300)" on module 2; the static heading names module 1 until the script runs | Right | E-322 |
| R11-03 | Drawing discrepancies should be visible on the model, not hidden in reports | OI-417 lists six; none is shown in the walkthrough | Right | E-322: markers and a list linked to OI-417 |
| R11-04 | Off-sheet ends must be clearly identified | Shown as named arrows ("D-320 (half loop A)"); no way to follow them to the other module | Partly | E-322: off-sheet ends open the other module at the matching part |
| R11-05 | Scope indicator for what is not shown | A "not shown" list exists on both modules, but module 2's says "this first module" | Partly | E-322: module-correct wording |
| R11-06 | Usable without 3D interaction | A part list and a panel exist; no full text listing of connections; the panel is not announced to screen readers | Partly | E-322: a connections table and an announced panel |
| R11-07 | Unknown values should say "Not established", never an assumed value | The panels show no ratings at all; they do not say so | Partly | E-322: every part panel states that ratings, size and material are not established in the reviewed records |
| R11-08 | Visualization must never be the authoritative database | Already so: data are generated from the drawings and reviewed records (build scripts in E-319, E-321) | Known | No change |
| R11-09 | Formal data schema, pinned dependency, immutable release identifiers | three.js pinned at 0.187.0 and vendored; data checked by a validator, not a formal schema; release id in release.json | Partly | Schema kept for OI-418 |
| R11-10 | Component and pipe specifications (ratings, materials, sizes), operating modes, all systems in one view, mobile and screen-reader testing on real devices | Not in the reviewed records; no real-device tests | Partly | OI-418 opened |

## Decisions
None by Christopher yet. Opened by Claude [CL]: E-322 (fixes for R11-02 to R11-07), OI-418 (larger suggestions, R11-09 and R11-10).
