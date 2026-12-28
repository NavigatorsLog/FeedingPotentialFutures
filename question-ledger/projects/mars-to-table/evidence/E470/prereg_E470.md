# E-470 preregistration (OI-282, DR-191): can past experiments be rerun from the repository?
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before the run.

- **Question:** after the workspace reset, which recorded experiments can still be rerun from the GitHub repository alone, and what is missing?
- **Instrument:** a static scan of every experiment in the catalog (E-001 to E-469). It looks for evidence folders in the repository, run scripts in them, and every experiment file those scripts reference (paths like m2t_research/ENNN/file).
- **Classes (fixed now):**
  - **A:** script present, and every reference resolves in the repository;
  - **C:** script present, but a reference is missing;
  - **D:** evidence present, but no script (documents or desk records only);
  - **N:** no evidence folder in the repository.
- **Control C1, actual reruns:** 5 class-A experiments drawn with seed 470 are rerun in a scratch copy, never in the repository. A rerun reproduces if every results JSON it writes equals the repository copy.
- **Control C2:** the E-453 chain must come out as class C, listing E043, E047, E136, E213 or E216 among its missing files (DR-189 found these missing by hand).
- **Decoy D1:** a planted script that references a file that does not exist must be classed C.
- **Prediction P1:** fewer than half of all 469 experiments are class A, because the repository holds evidence only from E-220 on.
- **Prediction P2:** at least 4 of the 5 sampled reruns reproduce exactly.
- **Follow-up:** where missing files may be on Drive or D:, they are looked up by name only. Nothing is copied into the public repository without Christopher's go-ahead.
- **Reported either way.**
