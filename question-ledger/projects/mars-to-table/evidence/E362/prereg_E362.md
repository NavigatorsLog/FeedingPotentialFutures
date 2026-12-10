# E-362 preregistration: design-basis consistency report, first run (OI-494)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before the report script is run. Claude's choices marked [CL].

## Plain-language summary
We want a list of every place where a drawing or a site page shows a number from an older design (mostly the earlier crop plan) as if it were current. Rather than picking old numbers from memory, the list of old numbers comes from the drawing checker's own value registry, which records where each number came from. Two blind judges then look at every hit and say whether it is a real stale value, an old value correctly labelled as old, or a coincidence. That tells us how trustworthy the report is before anyone relies on it.

## The instrument (fixed now)
1. **Superseded values.** From E331/checker/registry_e331.json: normalise each label by dropping leading segments that name a crop-plan rerun and its run qualifiers (any segment containing "P10", then R1/R2/totals/partA/modules) [CL]. A value is superseded if another value carries the same normalised label from a source with a higher experiment number, and differs from it by more than 0.5%. Values from the same source with several values (ambiguous labels) are skipped.
2. **Distinctive only.** Keep superseded values that print with at least 3 significant figures and do not equal, at the printed precision, any value that is current under any label (to limit coincidences) [CL].
3. **Where it looks.** Every text line on the 53 Rev EQ sheets (evidence/drawings) and the live text of every site page (struck text removed, as the release gate does).
4. **A hit** is a number token equal to a superseded value at the token's printed precision (rounded to 0 to 3 decimals as printed).
5. **Output:** for each hit, the sheet or page, the line, the old value and its source, the current value and its source, and whether the line itself says it is on an earlier basis (words "earlier", "P9", "stays on", "superseded", "until re-sized").

## Controls
- Positive: D-310's note "Crop O2 14.76 kg/d" (earlier plan, R-14) must be found. If not, the instrument is broken and the run is void.
- Negative: struck text on pages must not be scanned (struck old values are correct history).

## Judging (DR-114 spirit)
Two blind judges, run apart, each with the full record and the current drawings, classify every hit: "stale as current" (a real fault), "labelled as earlier" (shown, but correctly marked as old), "coincidence" (same digits, different quantity). A hit counts as a real fault only if both judges say so.

## Decision rule
- The report is the deliverable whichever way it lands: every hit both judges call a real fault becomes a line in the Rev EQ discrepancy register (R-14's request).
- Precision = real faults / all hits. If precision is at least 50% [CL], the report runs before every release as a listed warning (not a blocking failure, because some stale values are held on purpose under D-005's holds). If below 50%, it is not added to the release, and the instrument is reworked.
- Judge agreement is reported.

## Amendment A1 (written after run 1 output was seen; disclosed as post hoc)
Run 1 gave 172 hits; 127 are numbers that are part of identifiers (E-245, OI-233, HOLD 155 and so on), which the frozen tokeniser did not exclude. The judging is changed as follows, before any judge sees anything [CL]:
- The 45 hits that are not identifiers go to both judges in full.
- The 127 identifier hits are counted as coincidences by rule; to check that rule, a seeded random 20 of them (seed 362) are mixed blind into the judge packet. If either judge calls any of the 20 a real stale value, the identifier rule is reported as broken.
- Run-1 precision is reported over all 172 hits. A run-2 tokeniser that skips identifier numbers is the obvious rework; its precision over the 45 is reported separately and labelled as post hoc.
