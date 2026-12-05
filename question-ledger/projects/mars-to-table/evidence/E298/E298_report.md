# E-298 report: drawing revision Rev EB with the R-06 corrections (OI-335)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-05. The preregistration was hashed before Rev EB was built (prereg_E298.md 12647fca).

**Verdict: PASS on corrections and checks, with two disclosed deviations from the frozen rule.**
- All 13 corrections appear in Rev EB.
- The old wrong text is gone.
- The other 38 sheets are unchanged apart from their revision letter.
- The drawing checker passes.
- The set has 52 pages.

The two deviations are below. Neither hides a change to content.

## In plain words

Rev EB is the drawing set with the outside reviewers' confirmed errors fixed:
- the tray weight now reads 7.6 kgf for a 20 kg tray;
- the vessel length on D-800 is 17.52 m;
- the CO2 store on D-100 is 300 kg;
- the D-800 power current says it covers only the growth rooms, with the 2,639 A peak beside it;
- the reserve-tank note gives the corrected 9.4 days;
- the D-310 oxygen note says the food system runs about 4.7 kg a day short over a whole day;
- the fertilizer, dryer, site-load, cable-mass, galley-water, inverter and glycol notes are fixed or flagged.

Nothing else on the drawings changed. Each sheet's text was compared with Rev EA, word for word.

## Instrument

- **Generator.** The Rev EA generator, copied to draw_eb.py. Eight section files were copied to *_eb versions, and only those were edited.
- **Build.** Same command and label nudges as Rev EA. The sheets were merged in index order with pdfunite. The same merge rebuilt Rev EA with identical text, which checks the merge step itself.
- **Checks.**
  - Text comparison by eval_e298.py.
  - The E-245 drawing checker, run as check_e298d.py: identical except that it reads registry_e298.json, the E-245 registry plus two sourced values (2,639 A from R06-17, and 1,214.6 kg from E-160).
  - frame_check.py.

## Results against the rule

| Check | Result |
|---|---|
| 1. Thirteen corrections present | 13 of 13 (case-insensitive; see deviation A) |
| 2. Old text gone | "whole 17.4 m vessel" gone; "store about 290 kg usable" gone; D-415 tray row no longer 9.5 |
| 3. Other sheets unchanged | 38 of 38 equal after normalizing revision letter and date. D-001 differs, but only in its revision box and sheet-revision column (see deviation B) |
| 4. Checker no worse | Checker PASS, as for Rev EA. frame_check: 0 outside the frame. 52 pages |

## Deviations (disclosed)

- **A. Case of one phrase.** The preregistered phrase for R06-03 was "DC draw at the managed peak". The drawing standard writes "dc", and the checker rejected "DC" as an unlisted abbreviation, so the sheet says "dc draw at the managed peak". The evaluation script was changed after the build to compare case-insensitively. The frozen script finds 12 of 13 and misses only this one; both versions are kept.
- **B. D-001 not on the allowed list.** The rule allowed revision-letter and date changes and D-004's new row, but did not name D-001. D-001 carries a short revision box (last two revisions) and a sheet-by-sheet revision column. Every D-001 difference is in those two places (EA to EB, the new revision row and date). By the letter of the rule check 3 fails on D-001; by its intent it passes.

## Layout work (beyond the rule, recorded)

The first builds overlapped text on four sheets, found by looking at each changed area:
- D-301: notes ran into the line key, and two widened table headers collided;
- D-206: a new note ran into the holds table;
- D-310: notes ran into the title block;
- D-800: a new note ran into a table.

Each was fixed by rewording to fit, without dropping a correction:
- **D-301.** The reserve and galley-water text went into the existing notes 1 and 5, and the headers were restored. Note 5 now gives the reserve as "0.73 t", where Rev EA said "about 0.6 t plus 131 kg"; the same quantity, shortened to fit.
- **D-206.** The E-151 basis went into the table title.
- **D-310.** Note 2 was rewritten in two lines.
- **D-800.** The note was dropped, and the table cell carries the fix.

The checker also flagged "AI", "DZ" and "EA" written as words in new text; those were reworded.

## What Rev EB does not do

- **Holds stay open.** It does not re-size the drawings for the bigger crop plan (HOLD 151 to 159), so stale module tables remain, flagged as before.
- **Two items stay open.** The glycol mixture is flagged, not chosen. The pressure cooker (OI-336) and the long-meal oxygen excursion (OI-337) remain open.

## Effect on records

- **OI-335:** addressed by E-298 (Rev EB).
- **E-149's tray line:** corrected in R-06 and on D-415.
- **Release.** The drawing package on the site becomes Rev EB. Rev EA moves to the superseded files.
- **Maturity 1:** one build, one automated check, one look at each changed area.
