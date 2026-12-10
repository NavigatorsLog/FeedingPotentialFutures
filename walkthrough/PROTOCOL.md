# Workforce Walkthrough protocol v1 (WW, E-352)

AI safety gate not yet passed; human review required (DR-25). Written 2026-12-09 and hashed before any walkthrough is written. Method by Christopher Blake Head (the idea, the full workforce, no invention, tagging, quarantine); details drafted by Claude [CL].

## Plain-language summary
We follow every person the project needs, from the first design engineer to the last crew member, through a working day: they arrive, read their to-do list, collect tools and materials, talk to the people they depend on, and do the work. Each step must come from the design record. When a person needs something the record does not have (a place to keep tools, a permit, a spare part, a person to ask), the walkthrough does not make it up. It stops and writes down the **need**. Each need is a choice the design still has to make. The needs, and the hand-offs between people, are what we are after. The walkthrough lives in its own folder, every item carries a tag, and nothing enters the real record until a blind reviewer confirms the gap is real.

## 1. What it is for
- Find gaps that system-by-system design misses: tools, materials, space, information, authority, training, spares, time, and above all the **hand-offs between work centers**.
- Map who depends on whom. Each role is a node holding concentrated knowledge; the walkthrough records what flows between nodes, why, and what breaks if it does not.
- It is quality control, not design. It never decides anything.

## 2. Quarantine
- Lives only in `walkthrough/` in the repository (and its copy on D:). The repository is public, so it is visible, but every file carries the quarantine banner.
- The ledger tools, evidence index, drawing generator and site build do not read this folder. Nothing outside cites it except a promoted item's tag (section 7).
- It may read the whole design record. It may not write to it.

## 3. Tags (traceability)
| Tag | What |
|---|---|
| WW-R-nnn | a role |
| WW-D-nnn | a role-day (one walkthrough) |
| WW-N-nnnn | a need |
| WW-H-nnnn | a hand-off between roles |
| WW-K-nnn | a known-gap control |
Every promoted item keeps its tag in the main record ("from WW-N-0042"), so a single search lists everything the method has contributed, for review or removal.

## 4. The no-invention rule
- **R1.** Every thing a person uses, every step and every number must cite the record (drawing, procedure, decision, requirement, experiment, open item, hold). Cited as [D-210], [TP-12], [DR-106] and so on.
- **R2.** When the record has nothing, the person does not get it. The text says what they need, as a need, and logs it: "needs a place to store calibrated probes where their calibration status is visible (WW-N-0007)". It does not name a cabinet, a brand, a size or a number.
- **R3.** No new numbers. A quantity not in the record becomes part of a need ("needs a stated maximum time between calibrations").
- **R4.** Roles the record does not define are needs too (WW-N, type role).
- **R5.** A need may list obvious options only as options for a choice, never as the answer.

## 5. A role-day
Each walkthrough follows the same frame:
1. **Arrive.** Where, when, which shift, what they must check on arrival.
2. **To-do list.** Where it comes from (procedure, plan, work order) and who set it.
3. **Tools and materials.** Where each is kept, its condition, who supplies it.
4. **Team talk.** Who they must speak to before starting, and what must pass between them.
5. **The work.** Step by step, cited.
6. **Interfaces.** Before touching anything another work center owns (a live feeder, a coolant loop, a crop room, a gas line, a data system): who must be told or asked, what permit or lock is needed, why, what happens if it is skipped, and how that reaches the mission.
7. **Hand-over and log.** What they leave for the next person, and where it is recorded.
Ordinary days and abnormal days (a fault, an alarm, a power unit out, a failed batch) are both walked.

## 6. Records
**Need (WW-N):** role, day, step, site (Earth twin, Moon, Mars), the need in one sentence, type (tool, material, space, information, authority or permit, training, communication, time, spare, procedure, measurement, role), record check (where searched, nearest record IDs, result: covered, partly, missing), who else it touches, consequence if unmet (safety, quality, schedule, crew time, mission), the choice it creates, status.

**Hand-off (WW-H):** from role, to role, trigger, what must pass (information, permission, lock, material), why, what if skipped (the failure chain from the work center to the mission), record coverage.

## 7. Promotion gate
A need leaves quarantine only if:
1. a blind reviewer, given the need and the record but not the walkthrough, confirms the record does not already cover it;
2. it is entered as a new open item (existing open items are not edited, so the answers that cite them stay current), carrying its WW tag and status "from the workforce walkthrough".
Rejected needs stay in quarantine with the reason.

## 8. Is it helping? (measured per phase)
- **Confirmed new gaps** per role-day (passed the gate).
- **Duplicates:** needs the record already covers (a sign the record is good, or the walkthrough is not reading it).
- **Invention leaks:** named things or numbers without a citation. A script flags any line that names an object or number without a citation; each flag is fixed or turned into a need. Leaks found after the check count against the method.
- **Known-gap recall:** before each phase, a script draws open items at random from those that a person in that phase would meet; the list is sealed (hashed) before writing. Recall = how many the walkthrough surfaces unprompted. The writer (Claude) has seen the record, so this is not blind; it is disclosed.
- **Decision rule (fixed now) [CL]:** a phase continues to the next if it yields at least one confirmed new gap per role-day on average, known-gap recall is at least 50%, and no invention leak survives review. Otherwise the method is paused and Christopher decides whether to change it or stop.
- **Rollback:** if a later review finds promoted items made the record worse, every item with a WW tag is listed and struck.

## 9. Order of work
1. **Roster (WW-R):** every role from design to deployment, each with what it owns, what it needs from others, and whether the record defines it. Built from the record; undefined roles become needs.
2. **Hand-off map (WW-H):** who must talk to whom, before what, and why.
3. **Role-days by phase,** in this order [CL]: Earth twin build and test (closest to real work), then manufacturing and integration, launch and transit, surface deployment, surface operations (Moon and Mars, ordinary and abnormal days), ground support, end of mission.
4. Gate review and promotion after each phase.
Work is paced in batches so the month's usage stays within limits.

## 10. What it cannot show
It is one author's walk through the record. It finds missing things; it cannot show that the things present are right. Only people who do these jobs can confirm the hand-offs are real, so the roster and hand-off map are also a list of the people the project should ask.
