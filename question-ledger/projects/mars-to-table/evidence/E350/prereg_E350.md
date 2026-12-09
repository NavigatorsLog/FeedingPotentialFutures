# E-350 preregistration: decision-number sweep and record fixes

AI safety gate not yet passed; human review required (DR-25).

Written 2026-12-09 after one collision was found while drafting the Solution Summary (the 2026-12-03 pre-planting decision is labelled DR-93 in E-258's folder, the readiness page and four ledger answers, but DR-93 in the decision log is the 2026-12-05 oxygen-floor decision, and the pre-planting decision is not in the log). Written before the sweep is run.

## Instrument (fixed now)
sweep_E350.py: every file named DR-*.md under the research folders, and every "# DR-nn:" heading in them, compared with decisions.json by number and title. A decision counts as matched when the log has that number and its title shares at least half of the file title's content words [CL]. Also: every decision number cited in a ledger answer must exist in the log.

## Rule
- A decision file whose number holds a different decision in the log is a collision. The decision is added to the log under the next free number, with a note naming the old label; the log's existing entry is not edited (answers cite it).
- Ledger answers that use the old label for the other decision are re-answered (old label struck), and go to blind review.
- Pages that use the old label are corrected with strike-through.

## Controls
- Known positive: E258/DR-93.md must be flagged as a collision.
- Known negative: a decision file that matches the log (the first one found that does) must not be flagged.

## Also in this release (recorded, not tested)
- DR-108: Christopher's 2026-12-09 decision on outreach timing.
- The NASA and ASI habitat module agreement (2026-12-08) logged as an outside source, with a new open item to check the habitat interface requirements against it when its specifications are published; OI-278 itself is not edited, so the answers that cite it stay current.
