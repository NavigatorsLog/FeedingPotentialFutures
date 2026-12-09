# E-345 preregistration: triage and clear the blind-review reopen queue

AI safety gate not yet passed; human review required (DR-25).

Written 2026-12-09 before the triage is run.

## Plain-language summary
The reopen queue lists every answer a blind reviewer disagreed with: 152 entries are open. Many have since been re-answered and re-reviewed, but were never marked closed. E-345 closes those by a mechanical rule. It then re-answers the ones that are genuinely still open, on the reviewers' reasons, with two new blind reviewers on every first look.

## Instrument (fixed now)
For each open entry, take the packet item for that question (answer, basis, fix as the reviewers saw them) and the current release's answer.
- **Superseded:** answer, basis or fix differs. Close with: date, "superseded: re-answered after <packet>", and the current answer's review packet if it has one.
- **Genuinely open:** all three are identical. The reviewed text is still the published answer.
- **Packet item missing:** listed as such and left open.

## Controls
- **C1:** three entries I know were re-answered and re-reviewed (Q-1721 from P248, Q-1061 from P252, Q-0359 from P257) must come out superseded.
- **C2 decoy:** on a copy of the queue, an entry pointed at a question whose answer has not changed since its packet (the most recent second-look entry, Q-0006 from P256, which I have not touched) must come out genuinely open.

## Decision rule
- Superseded entries are closed in the queue file. Nothing else in them changes.
- Genuinely open entries are re-answered on their merits. A reviewer's reason is evidence to weigh, not an instruction.
- If more than 40 are genuinely open [CL], I take them in queue order up to 40 in this round. The rest stay open, counted in the report.
