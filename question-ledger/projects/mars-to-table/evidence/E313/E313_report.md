# E-313 report: stale-information surveillance, version 1 ("white blood cells")

Date: 2026-12-06. Idea: Christopher ("stale information can become dangerous ... similar to biology we would need something like white blood cells to hunt these"). Design by Claude [CL].
AI safety gate not yet passed; human review required (DR-25).

Verdict: FAIL (by the rule written before the run). One of three bars met.

## Plain-language summary
The record holds the same value in many places: a page, a drawing, a ledger answer, a catalog line. When the design changes, the copies do not update themselves. E-313 built a first automatic hunter for stale copies. It carries a small "memory" of values known to be superseded (only the P9 to P10 crop change, recorded before outside review R-09) and scans pages, drawing sheets, ledger answers and the catalog, while leaving struck-through text and records kept as written alone.

It caught every planted stale statement (20 of 20) and, checked directly, raised no false alarms. But it missed all seven drawing sheets that R-09 found, because the drawing schedules print bare numbers in table columns with the unit only in the header, and the hunter's patterns required the unit. It also found stale copies nobody had reported: the D-200 explanation on the drawings page still gives the P9 design load, and five catalog data lines still carry P9 values.

So the idea works where values are written with units, and fails on tables. Version 2 needs patterns for bare numbers in tables, tested the same way before it is trusted.

## How the biology maps (the design behind the hunter)
| Biology | Here |
|---|---|
| Innate barrier: fast generic checks at the door | Release gate, glossary, drawing and hold checkers (exist) |
| Self markers: a changed marker flags the cell | Ledger check L7: an answer goes stale when its cited evidence changes (exists, direct citations only) |
| Memory cells: every past infection leaves a detector | Memory library of superseded values, scanned on every release (new in E-313) |
| Inflammation along vessels: an alarm reaches what depends on it | The follow-up branch's links (DR-100) carry a change to the answers that share it (next) |
| Cell lifespan | Each answer's recheck trigger (DR-100) gives it a scheduled second look (next) |
| Tolerance: do not attack your own history | Struck-through text, superseded files and as-kept reports are tolerated or classed historical (new in E-313) |
| Vaccine challenge | Planted stale statements and look-alikes measure catches and false alarms (new in E-313) |
| Autoimmunity risk | False alarms: the challenge counts them, so the hunter cannot win by flagging everything |

## Instrument, frozen before the scan
prereg_E313.md, memory_E313.json, hunt_E313.py, challenge_E313.py hashed in FROZEN_HASHES_E313.txt before any run. Memory seeded only from E-213 and DR-87 (P9 lit area 339.9 m2, light 118.2 kW, design load 267.8 kW, the pre-P10 1.4% margin); nothing R-09 found was added, so R-09's findings are a held-out test.

## Result (reported as it landed)
| Bar | Needed | Result |
|---|---|---|
| R-09 held-out targets flagged | at least 7 of 8 | 2 of 8 (TP-20 and E-307, the 1.4% margin; none of the seven drawing sheets) |
| Planted stale statements caught | at least 18 of 20 | 20 of 20 |
| False alarms on 20 near-misses | at most 2 | 5 as scored |

Real scan: 47 hits; 10 live, 5 disclosed (the sentence says it is on the earlier basis), 32 in historical records (experiment reports and records kept as written, which are tolerated).

Live hits: site/claims.html (two, each followed by the P10 figure in the next sentence: the disclosure pattern missed the wording), site/drawings.html (the D-200 explanation: "Design load 267.8 kW average", a real stale copy), ledger Q-0045 and Q-1150 (both already say P9 in context), catalog data lines C-245, C-253, C-268, C-288 and C-295 (P9 values with no basis label: real stale copies).

## Checks after the results (labelled post hoc; they do not change the verdict)
- The 5 counted false alarms: none matches a pattern on its own text. Each was counted because a planted stale statement sat inside the same 160-character window; the scorer, not the hunter, made them. Checked directly, false alarms were 0 of 20.
- The drawing misses: all seven sheets carry the P9 values as bare numbers (for example D-100: 339.9, 118.2, 267.8 in the schedule columns). Patterns that accept bare numbers in drawing tables would likely flag all seven; that is a hypothesis for version 2, not a result.

## What changes next
1. Version 2 (new preregistration): bare-number patterns for drawing schedules and catalog tables, a scorer that ties each hit to its own plant, and a memory grown with R-09's confirmed signatures (the sea-level atmosphere wording, the M-19 spares note). Held-out test: the next outside review's findings.
2. The stale copies found here go into the P10 resize release (OI-409): the D-200 explanation and catalog lines C-245, C-253, C-268, C-288, C-295. They are batched with the resize so the answers that cite them are re-reviewed once.
3. Once version 2 passes, the hunter runs inside every release beside the ledger check, and its memory grows with every confirmed stale finding.

## Maturity
One run, one memory of four values, one held-out set. It earns no claim beyond "works on values written with units; fails on tables" until version 2 is tested.

## Files
prereg_E313.md, memory_E313.json, hunt_E313.py, challenge_E313.py, FROZEN_HASHES_E313.txt, hits_E313.json, heldout_E313.txt, challenge_key_E313.json, challenge_hits_E313.json, challenge_result_E313.json, posthoc_E313.txt, RUN.md.
