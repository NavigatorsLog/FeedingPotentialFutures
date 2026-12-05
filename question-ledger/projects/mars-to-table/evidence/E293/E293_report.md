# E-293 report: site glossary built, and every prefix and abbreviation on the site is covered (OI-332)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-05. The completeness rule was frozen before any token was classified: prereg_E293.md, a byte copy of GLOSS/rule_GLOSS.md, sha256 4c4f9f99 (FROZEN_HASHES_E293.txt).

**Verdict: PASS on completeness.** The scan finds no prefix and no abbreviation used twice or more that the glossary neither defines nor excludes with a reason. Both controls caught their plants. Whether each meaning is *right* is not tested here; that needs a person (see Limits).

## In plain words

- **What was missing.** The site uses hundreds of letter codes (E-292, DR-87, TRL, PFAL) and explained almost none of them outside the drawings.
- **What now exists.** One page, glossary.html, linked from the footer of every page and from the site map. It lists:
  - 67 record and tag prefixes, each with where its records live;
  - every abbreviation, each with its source;
  - the capital-letter words that are not abbreviations, with the reason.
- **Two meanings.** Where one set of letters means two things, both are listed. For example, E- is an experiment record, and E inside a drawing tag is the electrical service code.
- **How it is checked.** A separate program rescans every page and compares it with the glossary page itself. It ignores the data file the page was built from.

## Instrument (frozen)

- **Token scan.** The visible text of every site page (style and script removed). It counts:
  - capital-letter tokens of 2 to 7 characters;
  - letters followed by a hyphen and a number (prefixes).
- **The glossary itself is not scanned,** because it would count itself.
- **Checker.** tools/check_gloss.py (e6567b9f) reads only the data-tok rows of the built glossary.html.
- **Builder.** glossary_page.py (e4139218) builds the page from:
  - tools/d001_abbr.json (5168e52c, D-001 Rev EA's own abbreviation table, 257 entries, read verbatim from draw_ea.py);
  - tools/gloss_data.py (b9d62d0c).

## Decision rule (preregistered)

- **Yes:** if no token used 2 or more times is left outside the three classes (defined with a source, prefix with its record location, excluded with a reason), OI-332 can close and Q-0284 can be answered Yes.
- **No:** otherwise.

## Controls

| Control | Expected | Result |
|---|---|---|
| C1: planted token "ZQXV" (and ZQXV-12, ZQXV-13) in a copy of why.html | flagged as a missing abbreviation and a missing prefix | flagged both. Pass |
| C2: TRL row removed from a copy of glossary.html | TRL flagged | flagged. Pass |

## Results

- **First checker run: FAIL.** It found 15 tokens that my own hand inventory had silently skipped:
  - AND, DO, FALSE, IN, IS, IT, NEW, OK, TRUE, WE (plain words);
  - US, VS, SC, SR28 (real abbreviations);
  - PHARMS (a source name).

  This is the separate check doing its job. Each was then classed: the plain words as excluded, the rest defined.
- **Final run: PASS.** 67 prefixes used twice or more, all defined. 538 tokens used twice or more, none left.
- **What is in the glossary:**
  - 67 prefix entries, with D-001's meaning added where the same letters are also a drawing code;
  - 375 abbreviation entries: 161 carry a D-001 meaning, and 214 come only from project records or standard names;
  - 7 excluded groups holding 199 tokens, each group with its reason: plain word, D-001's 71 revision letters, revision letters after D-001's table, maker's model code, page-local label, Roman numeral, author initials.
- **Not yet traced: none.**

## Limits (reported, not deciding)

- **Completeness only.** The check proves every token has an entry, not that every entry is correct.
- **Standard names from Claude's knowledge.** Entries marked "std" were written from Claude's general knowledge of standard names (NASA review names, agencies, units). They were not checked against a source one by one.
- **Expansions inferred by Claude.** Three are marked [CL inferred] because their sources give only the letters: MRES, SDSU and RII.
- **Names only, no expansion.** LAM-GTD and PHARMS are given as the names their sources use (SRC-61; E-036), without expanding the letters.
- **Rule written after the first scan.** The rule was written after the first inventory scan had been seen, but before any token was classified.
- **Definitions added after the first run.** They were added to clear the FAIL. That is the purpose of a completeness check, and the first-run FAIL is reported above.
- **Tokens used once are not covered,** by the frozen rule.
- **Some D-001 entries do not match site use.** Some D-001 meanings are drawing-tag meanings that differ from how the site uses the same letters (C, M, F, W, P, A, AQ, CQ). The glossary lists both senses so readers are not misled.
- **Maturity 1:** one desk build, one check.

## Effect on records

- **OI-332:** addressed by E-293. The glossary exists and the completeness rule passes. Correctness of the "std" and [CL inferred] entries needs human review (DR-25).
- **Q-0284** ("Are acronyms and identifiers explained?"): can move to Yes, with evidence glossary.html and E-293.
