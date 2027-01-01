# E-560: lighter walkthrough, checker up to date
AI safety gate not yet passed; human review required (DR-25). The report is ../E561/E-560_E-561_lighter_walkthrough_and_room_cables_report.md.

- `lite.js` is the change itself. `compare.py` opens every view twice, the old way (`lite=0`) and the new way. `cmp_phone-*.json`, `cmp_desk-*.json`: results. `cmp_ctl.json`: old against old. `cmp_hide.json`: the planted hidden part.
- `verify_E560.py`: the old checker with its list of sizes renewed. `walkthrough_checks/`: every check on the page of Rev GS, with the cables of E-561 in it. Before the records were written the checker named sources it did not know yet (D-424, E-561, DR-240).
- For new checks: use `__fpf.T.Raycaster`, which sees parts that are drawn together, and open the page with `lite=0` when you read the model.
