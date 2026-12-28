# E-471 preregistration (OI-563, OI-282, DR-191): do the recovered files let past experiments be rerun?
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before any rerun.

- **Why:** E-470 searched one folder on the D: drive and the repository only, and reported files as missing that survive elsewhere. This experiment repeats the check after a wider search, by actually rerunning.
- **What was seen beforehand:** the recovered file list, the recorded results, and the script text. No recovered script has been run.
- **Instrument:** (1) sha256 fingerprints recorded in the project's own FROZEN files at the time each experiment was frozen; (2) reruns in a scratch copy, compared with the recorded results file.
- **Outcome of each rerun (fixed now) [CL]:**
  - **Exact:** every value in the new results JSON equals the recorded one.
  - **Same within 0.1%:** same structure, same text and yes/no values, and every number within 0.1% (or 1e-9 absolute).
  - **Different:** it ran, but something is outside that.
  - **Did not run:** with the reason (missing file, missing library, error, over 300 s).
- **Part A, the E-220 chain:** E-220, E-453, E-456, E-462 are rerun with recovered E-043, E-047, E-213 and E-216 files. Two inputs (E-136, E-200) were not found by fingerprint. They are REBUILT from values quoted in surviving frozen records: crew 15 and 1.8 kg per person-day (E-220 frozen inputs), reserve 2,000 kg (DR-36, E-200 catalog row), gap 171.2 d (E-220 frozen inputs), margin 30 d (E-200 rule "at least 201 d"). Rebuilt files are labelled rebuilt and never described as originals.
- **Rule A:** the chain counts as recovered only if all four come out Exact or Same within 0.1%.
- **Decoy A:** the same chain with 1.7 kg per person-day must come out Different.
- **Part B, census:** every recovered experiment before E-220 with a run script and a recorded results file is rerun once (62 found). No selection.
- **Control B1:** E-444, which reproduced in E-470, must come out Exact again.
- **Decoy B2:** five experiments that come out Exact, drawn with seed 471, are rerun with every number in their frozen inputs raised 10%. Each must come out Different. One that does not is reported as not reading its frozen inputs.
- **Prediction P1:** all four chain experiments reproduce.
- **Prediction P2:** at least 70% of the census comes out Exact or Same within 0.1%.
- **What a pass means:** the arithmetic can be repeated. It says nothing about whether the inputs or the design are right.
- **Publication:** recovered files stay in a private folder. Only this record, the counts and the file fingerprints are published.
- **Reported whichever way it lands.**
