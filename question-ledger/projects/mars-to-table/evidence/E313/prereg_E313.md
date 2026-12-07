# E-313 preregistration: stale-information surveillance, version 1 ("white blood cells")

Date: 2026-12-06. Idea: Christopher, 2026-12-06 ("stale information can become dangerous ... similar to biology we would need something like white blood cells to hunt these"). Design by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## Question
When a design value changes, copies of the old value stay in pages, drawings, answers and records. Can a frozen automatic hunter, given only the recorded baseline changes, find those stale copies and leave the record's own history alone?

## The hunter (frozen before any scan)
- Memory library (memory_E313.json): signatures of values known to be superseded, each with its current replacement and source. Seeded ONLY from records made before outside review R-09 read the package: the P9 to P10 crop baseline change (E-213, DR-87: lit area 339.9 to about 355 m2; light 118.2 to 127.1 kW; design load 267.8 to 283.4 kW; the pre-P10 1.4% food margin), and nothing found by R-09 itself. R-09's own findings are the held-out test.
- Scanner (hunt_E313.py): reads the current site pages, the current drawing sheets (text of each D-*.pdf), the current ledger answers, and the catalog. It skips tolerated zones: struck-through text (<s>, ~~), superseded/ folders and files, and records kept as written (site/reports) are scanned but classed "historical" rather than "live".
- Each hit is classed: DISCLOSED if the same sentence says it is on the earlier basis or superseded (for example "still on the earlier P9 basis until re-sized"), otherwise LIVE.

## Fair comparison (held-out test)
Outside review R-09 confirmed stale copies of the P9 basis on seven drawing sheets (D-100, D-200, D-202, D-300, D-310, D-320, D-402) and the 1.4% margin in TP-20 and E-307 (eight targets in all). The hunter has not seen R-09. Count how many of the eight it flags.

## Challenge test (immune challenge)
On a scratch copy of the site: plant 20 stale statements (library values in varied wording and number formats, in random pages and positions, seed 313) and 20 tolerated or correct near-misses (current values, stale values inside <s>, stale values in a superseded/ file, numbers that only look alike such as 339.9 kg). Measure catches and false alarms.

## Decision rule
WIN if the hunter flags at least 7 of the 8 R-09 targets, catches at least 18 of 20 planted stale statements, and raises at most 2 false alarms on the 20 near-misses. PARTIAL if it meets two of the three. FAIL otherwise.

## Reported either way
Every live and disclosed hit in the real scan, by place; held-out catches; challenge catches and false alarms; the hits R-09 did not report (new finds). Known weakness: the challenge plants values from the same library, so it tests wording and tolerance handling, not the library's coverage; the held-out test is the coverage check.

## What happens next
A working hunter runs inside every release (beside the ledger check), its library grows with every confirmed stale finding (memory), and the follow-up branch's recheck triggers (DR-100, E-314) become its schedule.
