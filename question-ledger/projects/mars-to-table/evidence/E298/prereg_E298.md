# E-298 preregistration: drawing revision Rev EB with the R-06 corrections (OI-335)

AI safety gate not passed; human review required (DR-25). Claude [CL], 2026-12-05. Written and hashed before Rev EB is built.

**Question.** Can the 13 corrections in OI-335 be made in a new revision, Rev EB, without changing anything else in the set?

**Instrument.**
- The drawing generator (E071/draw_ea.py, copied to draw_eb.py) and its section files. Only the files named in the build log may change.
- The built PDF, read page by page with pdftotext.
- The E-245 checker (check_e245d.py) and frame_check.py, as for Rev EA.

**Decision rule.** PASS needs all four:

1. **Corrections present.** Each of the 13 corrections shows in its sheet's text in Rev EB, by the expected phrase below. Line breaks and spacing are ignored.

| R-06 | Sheet | Expected phrase |
|---|---|---|
| R06-01 | D-415 | "7.6 (20 kg tray" |
| R06-02 | D-206 | "E-151 layout comparison" |
| R06-03 | D-512 | "DC draw at the managed peak" |
| R06-05 | D-301 | "leaves in food and steam" |
| R06-09 | D-800 | "whole 17.52 m vessel" |
| R06-11 | D-302 | "1.1 to 2.2 t over 500 d" |
| R06-12 | D-310 | "short about 4.7 kg/d over the whole day" |
| R06-13 | D-100 | "300 kg usable" |
| R06-16 | D-301 | "usable 560 L" |
| R06-17 | D-800 | "2,639 A" |
| R06-18 | D-501 | "re-rate with margin" |
| R06-22 | D-409 | "harvest 7.7" |
| R06-23 | D-331 | "glycol type and concentration" |

2. **Old wrong text gone or marked.** The old phrases are absent: "whole 17.4 m vessel" (D-800), "store about 290 kg usable" (D-100). The D-415 tray row no longer reads 9.5 for a tray.

3. **Control: nothing else changed.** Every other sheet's text equals Rev EA once these are normalized:
   - the revision letter (EA to EB) and the date;
   - D-004's new revision row;
   - D-003 and D-005 rows for the new hold, and the HOLD 154 wording.

   Any other difference fails.

4. **Checker no worse.** The checker shows no new frame or ink failure against Rev EA, and the set still has 52 pages.

**Report either way.** If any correction cannot be made cleanly, it is reported and left in OI-335.
