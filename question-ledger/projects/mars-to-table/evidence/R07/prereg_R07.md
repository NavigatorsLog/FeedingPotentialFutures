# R-07 preregistration: checking the DeepSeek audit of D-501 to D-800 (Rev EA)

AI safety gate not passed; human review required (DR-25).

Written 2026-12-05 before any sheet text for this review was extracted or read.

**What is being checked.** DeepSeek's audit (98 numbered findings, 11 cross-sheet items) of Rev EA sheets D-501 to D-800. It says itself it worked from OCR text, and that some findings may be reading errors.

**Instrument (what I measure with).** pdftotext -layout text of the Rev EA sheet PDFs (the revision DeepSeek was given), searched by match_R07.py with the normalization written in that file. The values each finding quotes from the sheet were copied from the audit into quoted_values_R07.json before matching. Both files are hashed below and not changed after the run.

**Decision rule, per finding.**
1. *Not on the sheet:* if any value the finding quotes is missing from the named sheet, I look at the sheet text by hand to see whether the value is there in another form. If it is not, the finding is classed **not on sheet** (a reading error; nothing to fix), whatever its severity.
2. *On the sheet:* I judge it by hand as **confirmed error** (the sheet is wrong as the audit says, checked by recomputing), **correct as drawn** (the audit's reasoning is wrong or uses the wrong basis), **already held** (an existing hold or open item covers it), or **design question** (not an error, a choice worth review).
3. Severity labels from the audit do not change the class.
4. A confirmed error on a sheet already corrected in Rev EB is noted as such.

**Controls.**
- Positive: each sheet's own number and a title word (must all be found, else extraction failed and the run is void).
- Negative: 10 made-up values of the same shape (the matcher must miss at least 9, else it over-matches and the run is void).
- Calibration: the same matcher, run on Rev EB, should give the same classes except where E-298 changed a sheet.

**Reporting.** Every finding is reported with its class, including the ones that hold up. Results go to the R-07 register, the site and the catalog whichever way they land.

**Expectation, stated in advance [CL].** Because the audit's scenario details (crew of about 4, 14.7 psia cabin, 12 V batteries) do not match this design (15 crew, 56.5 kPa cabin), I expect many findings to be **not on sheet**. This is a guess and does not change the rule.

Amendment A0 (before any matching): the positive control first used two values added in Rev EB; replaced with sheet numbers and title words.
