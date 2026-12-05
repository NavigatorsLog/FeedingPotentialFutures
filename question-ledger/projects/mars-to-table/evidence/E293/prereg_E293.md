# Glossary completeness rule (OI-332), frozen before classification

AI safety gate not passed; human review required (DR-25). Claude [CL], 2026-12-05.

**Instrument.**
- Every capital-letter token of 2 to 7 characters, and every identifier prefix (letters followed by -digits), in the visible text of every site page (site/**/*.html). The scan is inventory.json, from d001_abbr.json and the script in the dev log.

**Complete means every token used 2 or more times is in exactly one of these classes:**
1. **Defined in the glossary,** with a source: D-001 Rev EA's abbreviation table, a catalog table, a project record, or a named external standard or organisation.
2. **An identifier prefix,** defined in the glossary with the file or page where its records live.
3. **Excluded,** with the reason shown in the glossary:
   - an ordinary English word written in capitals (status words such as PASS, PARTIAL, ASSUMED, or headings);
   - a drawing revision letter (AA to EA);
   - a product model code;
   - a label local to one page and explained on that page (for example SP1, TF2, WP1).

**Decision rule.**
- **Yes:** if the final scan leaves no token in none of the classes, OI-332 can close and Q-0284 can be re-answered Yes.
- **No:** if any remain, it stays No and lists them.

**Control.**
- A second scan by a separate check (check_gloss.py) recomputes the inventory from the built site and compares it with the glossary file. A token I wave through by hand is caught there.
- A planted fake token ("ZQXV") is added to one test page copy; the check must flag it.
