# E-294 preregistration: discrepancy register (OI-333)

AI safety gate not passed; human review required (DR-25). Claude [CL], 2026-12-05. Written and hashed before the classifier was run.

**Question.** Can every known discrepancy be given an explanation or an open item?

**What counts as a known discrepancy (scope, fixed now).** A recorded finding that two project records, or a record and its source, disagree. Two sets:
- **Part A.** Review-register findings that disagree with the record and carry no fix, no record and no resolution. I found these by a scan of R-01, R-03, R-04, R-05 and R-05-loop before this file was written: R-01 #3 (the Q&A mass figure), R-01 #8 (menus page thin), R-03 C8 (nitrogen bottles not in the hazard register) and R-05 F37 (the robot page describes the earlier architecture). Rows that are suggestions, strategy or opinion are not discrepancies and are listed as such.
- **Part B.** The 385 Rev EA drawing numbers E-247 left as "mismatch" (e247_revEA_items.json, a copy of E-247 run1b.json). The 8 "gap" items are counted too (393).

**Instrument for Part B (classify_e294.py, hashed here).** For each item, take the cited sources' text:
- an E- record: its report page text;
- a DR- record: decisions.json text;
- a catalog record (REQ-, DV-, SRC-, OI-, C-): its catalog row.

Normalize numbers (drop thousands commas). Then:
- **A1 (registry gap):** the number appears as a number in a cited source's text.
- **B (citation incomplete):** not in a cited source, but present in some other record's text.
- **C (unexplained):** in no record text, or the cited source has no text here (external source).

**Explanation or open item.**
- A1 is an explanation (the value is in its source; the checker's registry lacks it, already under OI-314).
- B and C each go to one new open item that lists every item by sheet and number.
- Each Part A row gets a recorded check against the current site.

**Hand check of A1.** A seeded sample of 20 A1 items (seed 294) is checked by reading both texts: is it the same quantity? A1 is accepted as an explanation only if at least 18 of 20 are the same quantity. Otherwise all A1 items join the open item as "matched by number only".

**Control.** 20 planted items are added to a copy of the list:
- 10 use a number taken from the cited source's own text (expected A1);
- 10 use a number that appears in no record (for example 4837.19, expected C).

The classifier must place all 20 correctly. If not, the result is VOID.

**Decision rule.**
- **Yes:** if every Part A row and every Part B item ends with an explanation or an open item, and the control passes, OI-333 is addressed and Q-0565 can be re-answered Yes.
- **No:** otherwise, with the rest named.

**Disclosed.** Before writing this I had seen 12 random Part B items (all looked like plausible source values) and E-247's note that a 10-item sample mostly showed registry gaps.
