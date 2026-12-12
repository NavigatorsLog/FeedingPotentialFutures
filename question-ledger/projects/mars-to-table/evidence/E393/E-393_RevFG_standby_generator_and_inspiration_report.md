# E-393 report: Rev FG, the Earth standby generator on D-202 (DR-128), and the home-page inspiration section

AI safety gate not yet passed; human review required (DR-25).

Release: 2026-12-11-RevFG-E-393. Preregistration: prereg_E393.md (sha256 6cbb789e...), frozen before the build. Decision: DR-128.

## Plain-language summary
- **The generator decision is recorded as DR-128 and drawn.** The Earth power sheet now shows:
  - a 100 kW diesel standby generator;
  - soft starters on the standby chiller's compressors;
  - a fuel store of about 935 litres, enough for 48 hours at the worst survival load.
- **The open question on the generator is closed.** It stays numbered as HOLD 84, now marked resolved.
- **The drawing checker failed on the first build.** The three new table rows ran into the notes. I moved the notes down and the second build passed.
- **Review:** four answers that cite the changed pages were re-recorded and sent for blind review.
- **Home page:** it now has a separate "inspiration" section, clearly marked as not part of the design.

## Rev FG: what changed
| Where | Before | After |
|---|---|---|
| D-202 GEN-E-01 label | standby generator | standby, 100 kW diesel |
| D-202 table | (no generator rows) | Standby generator, diesel: 100 kW (DR-128); fuel store for 48 h at worst survival load: 935 L (E-392); standby chiller compressors: soft start (DR-128) |
| D-202 HOLD 84 | open (OI-200) | resolved; DR-128 marks its place |
| D-003 register | HOLD 84 open | HOLD 84 RESOLVED (DR-128, E-392) |
| D-001, D-006 | Rev FF | Rev FG entry |
| Hold count | 78 resolved, 87 open | 79 resolved, 86 open (of 165) |

The checker registry gained 935 L (src E-392). The drawings page explanation for D-202 was updated, with superseded text struck.

## Results against the preregistered rules
1. Control rebuild equals Rev FF: PASS.
2. Only D-202, the hold register (D-003) and the revision records (D-001, D-006) changed: PASS. D-005 did not need to change.
3. Checker D1 to D20 all 0: PASS on the second build.
   - The first build failed three checks: D9 (the new rows overlapped the notes), D20 (notes outside the frame) and D10 (the resolved note had numbers with no source).
   - Fixes: notes moved down; the note reworded as "two days of fuel".
4. HOLD 84 shown resolved: PASS on the register (D-003). On D-202 itself, a resolved hold leaves the sheet's open list and the DR-128 marker takes its place. That is how the drawing generator handles resolved holds.
5. Review P301: PASS. Q-0023, Q-0056, Q-0296 and Q-1855 were agreed by both reviewers, and both caught the decoy. Two second looks went to the reopen queue: Q-0561 (both disagree: the cited 0.5 t food bridge is not the startup inventory of a resource balance, and DR-09 was superseded by DR-107) and Q-0172 (split: sonnet says OI-369, naming qualified reviewers, fits better than OI-273). The queue is now Q-0038, Q-1956, Q-1150, Q-0561 and Q-0172.

## Home page: inspiration section (a site change, not an experiment)
Christopher asked for the home page to say where some of the inspiration came from, kept clearly apart from the working information.

**What was added:** a section at the foot of the home page, inside a dashed border, headed "INSPIRATION FOR CONCEPTUAL EXPLORATION · NOT PART OF THE DESIGN". It names two books:
- Donella H. Meadows, *Thinking in Systems* (2008);
- Nassim Nicholas Taleb, *Antifragile* (2012).

Each gets one line, in our own words, on the kind of question it prompts.

**What the section says plainly:**
- the books are inspiration only;
- no number, decision, drawing or answer rests on them or cites them;
- the ideas are prompts for questions, not claims that the design achieves them.

**Choices [CL]:**
- *The Limits to Growth* was left out. It was the chat's own suggestion, not a book Christopher named.
- Kept out entirely:
  - the chat's audience list and its suggested design principles;
  - the book-cover images and the chat's links.
- The books are not in the Sources catalog, which holds working sources only.

The pasted ChatGPT text was treated as data. Nothing from it was quoted.

## Limits
- 935 L and the soft-starter sizing come from E-392's post hoc analysis, on a generic fuel chart and rules of thumb. A vendor sizing run is still needed.
- The ac-to-dc conversion is still not drawn (OI-527).
- In P301 the sonnet reviewer reported that one broad search briefly printed review-outcome lines (question, packet, outcome) from older evidence files. Those files are earlier triage records kept in the repository, not this packet's key. The reviewer says it did not use them.
