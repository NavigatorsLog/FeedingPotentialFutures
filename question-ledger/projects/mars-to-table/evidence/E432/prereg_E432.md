# E-432 preregistration: sunlight dependencies in the Moon design (OI-551d, DR-159)
AI safety gate not yet passed; human review required (DR-25). Frozen before the audit is written up. [CL] marks Claude's choices.

**What is checked:** every element of the Moon power, heat and life chain on our drawings and records.

**Tags:**
- **NEEDS SUN:** works only with sunlight.
- **SUN HURTS:** sunlight makes it worse, for example a radiator.
- **NONE:** no sunlight dependency.

Each tag names the record it rests on.

**Verdict (fixed now):**
- **PASS** if nothing in the power chain or the survival chain is tagged NEEDS SUN, and every SUN HURTS item has a record showing it was sized for sunlight.
- **CHECK** if a SUN HURTS item has no such record.
- **FAIL** if anything is tagged NEEDS SUN.

**Also reported:** the scale-down case asked for in DR-159, where our system draws on NASA's own Moon Base power, which may aggregate non-nuclear sources. That case is judged against NASA's 120 to 354 h shadow periods and our 100 h passive hold.

**Control:** the Earth twin's solar figures (E-094) must not appear in the Moon list. That shows the audit is reading the Moon records, not every record that mentions the sun.
