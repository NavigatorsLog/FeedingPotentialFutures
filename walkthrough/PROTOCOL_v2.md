# Workforce Walkthrough protocol, version 2 (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Decided by Christopher 2026-12-09 (DR-110) after phase 3 failed its recall bar (E-353). Version 1 (PROTOCOL.md, hash a037c97f) is kept unchanged; this file lists what changes. Everything not named here stays as in version 1. Frozen and hashed before the new control list is drawn and before any new walkthrough text is written. Claude's choices marked [CL].

## Plain-language summary
Two fixes. First, a walkthrough now looks past one shift: it also follows the work over a month, a year and a program decision, plus one bad day, because the first run missed upkeep and stop-or-change decisions. Second, the hidden test list is now picked fairly: a separate reviewer, who has not seen the walkthrough, picks which open items a person in that phase would really meet, and the list is drawn from those. The pass marks do not change.

## Changes

### C1. Time horizons (adds to section 5)
~~Each role-day follows one working day.~~ Each phase now has role-days **and horizon pieces** [CL]:
- **Upkeep month:** what wears, what is due for calibration, what spares are needed, what is deferred and who tracks it.
- **Year:** staffing, turnover, training, audits, budget, campaign schedule.
- **Program decision:** a test fails or a result is marginal: who decides to stop, change or carry on, on what evidence.
- **Bad day:** one abnormal event followed across every role it touches.
Each piece follows the same frame (arrive, to-do, tools, team talk, work, interfaces, hand-over) and the same no-invention rules R1 to R5.

### C2. Control list drawn by relevance, not keywords (replaces the drawing method in section 8)
~~A script draws open items at random from those that a person in that phase would meet~~ (version 1 matched keywords, which pulled in items no one at the twin meets: E-353).
1. A blind screener, given only the open-item list, the phase description and the roster's roles for that phase, marks each open item "would meet in their own work" or not, with a one-line reason. The screener does not see any walkthrough text.
2. Excluded from the pool: open items already drawn in an earlier sealed list for that phase (the writer has seen them and their verdicts), and open items created by the walkthrough itself.
3. A seeded random draw of 10 from the pool is sealed (hashed, not printed) before any new walkthrough text is written. Seed for the phase 3 rerun: 3540 [CL].
4. The writer does not read the pool or the sealed list until the matcher has scored it.

### C3. Gate wording (clarifies section 7)
Only a "not covered" verdict counts as a confirmed new gap. "Partly" is used only where the record answers some part; a need the record names but leaves unanswered is "not covered". Partly-covered needs stay in quarantine; they are not promoted.

### C4. Scoring a rerun
For a phase rerun, the decision rule (version 1, section 8, bars unchanged) is applied as follows:
- confirmed new gaps per piece: counted over the new horizon pieces only;
- known-gap recall: the new sealed list against all needs from that phase (old and new);
- invention leaks: over the new pieces.
**Disclosed bias:** the writer has seen the first sealed list and knows which of its items were missed (OI-288, OI-392). Those are excluded from the new pool, but knowing that upkeep and program decisions were missed shaped C1 itself.

## Decision rule (unchanged bars)
Continue to phase 4 if: at least 1 confirmed new gap per piece, recall at least 50%, and no invention leak survives review. Otherwise paused again for Christopher; a second failure on the same phase is a reason to consider stopping the method.
