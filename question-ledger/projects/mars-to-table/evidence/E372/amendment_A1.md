# E-372 amendment A1, written before any portioned result was looked at

**What happened.** The control failed on the totals file. e144_run.py on model v4 did not reproduce results_E148_model.json:
- its G7 flags the galley inverter and panel as never used;
- it has no G8.

The published file was made by E-145's check_e145g.py. That is the E-144 rules with G7 exempting infrastructure, plus G8, a drawings check that runs only when given a drawings folder.

**Change.** The totals script is E145/check_e145g.py, unchanged; its hash is recorded below.
- The control must reproduce results_E148_model.json exactly, except checks.G8, findings.G8 and PASS. G8 is a drawings-presence check, and without a drawings folder it gives None.
- PASS is compared with G8 left out: G1 to G7 all zero.
- G8 is not a galley rule and is not judged here.

The rev5-portioned and P10-portioned arms were already produced with e144_run.py. Their outputs are moved to void_e144_run/, not looked at, and both arms are re-run with check_e145g.py.

Everything else in prereg_E372.md (5a7e50182c4208d2) stands.
