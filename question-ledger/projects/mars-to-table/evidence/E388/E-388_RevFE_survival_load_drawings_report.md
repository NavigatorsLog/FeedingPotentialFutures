# E-388 report: Rev FE, itemized survival load on the drawings (OI-522)

AI safety gate not yet passed; human review required (DR-25).

Release: 2026-12-11-RevFE-E-388. Preregistration: prereg_E388.md (sha256 86607aa7e4b9162c6b9ef78c645b89d370ba1a6efaf8756d05331caced7bda16), frozen before the build.

## Plain-language summary
Three drawings still showed the old survival load, 32 to 43 kW. They now show the itemized figures from E-386. The Moon sheet shows 35 to 43 kW. The essential-bus sheet says the survival load is at most 48 kW on Mars, about 300 A. The Earth twin sheet says "not itemized", because nobody has worked out the Earth list yet. That is now open item OI-523. Nine ledger answers cited the changed sheets. None of them changed, but they were re-recorded and sent to a fresh blind review.

## What changed
| Sheet | Before (Rev FD) | After (Rev FE) |
|---|---|---|
| D-201 Moon power, table | Survival load, lights off: 32 to 43 kW (C-253) | 35 to 43 kW (E-386) |
| D-202 Earth twin power, table | 32 to 43 kW (C-253) | not itemized (OI-523) [CL] |
| D-210 essential buses, rating note | survival loads 32 to 43 kW (C-253), at most about 270 A | survival load at most 48 kW (Mars, E-386), about 300 A |
| D-001, D-006 | Rev FD | Rev FE entry: "Itemized survival load on D-201, D-202, D-210 (E-386, E-388)" |

Checker value registry: added 34.9, 35.2, 43.3 and 47.7 kW and 298.1 A, all with source E-386.

## Results against the preregistered rules
1. Control rebuild equals Rev FD: PASS (no differing sheets).
2. Only D-201, D-202, D-210 and the revision records change: PASS. D-001 changed because its index carries the revision letter and the revision table. That counts as a revision record, and it is disclosed here.
3. Checker D1 to D20 all 0: PASS on the second build. The first build FAILED D9, D14, D16, D18 and D20 on D-210, because the longer note pushed later notes into the title block. The note was shortened (see the deviation below) and rebuilt.
4. No "32 to 43" left on any sheet: PASS.
5. Re-record and blind review: PASS. All 9 re-recorded answers were agreed by both reviewers (P297; sonnet and opus). Both reviewers caught the decoy (Q-1208, a planted wrong fix). Two older answers drawn as second looks went to the reopen queue: Q-1233 (both reviewers say Yes overclaims, because rejected options are not recorded for DR-01 to DR-27 and OI-304 is still open) and Q-0767 (split: opus says E-218 had a measurable pass rule, so the No has no valid gap). Neither rests on Rev FE. The reopen queue is now Q-2435, Q-2462, Q-1313, Q-2689, Q-1233 and Q-0767.

## Deviation from the preregistration
The prereg wording for the D-210 note was "35 to 48 kW on Mars and the Moon (E-386; Earth twin not itemized, OI-523), at most about 300 A". It did not fit the frame. The published note reads "at most 48 kW (Mars, E-386), about 300 A". The Earth twin's "not itemized" status is carried on D-202 and in OI-523 rather than on D-210.

## Limits
- The 300 A figure assumes the 160 V bus: 47.7 kW / 160 V = 298 A.
- E-386's room-control (about 3.3 kW per room) and nutrient-pump (about 2 kW per room) figures are allowances, not designed values. The drawn ranges inherit that.
- C-253 stays in the catalog with a caveat. Whether to replace its 32 to 43 kW range waits for the Earth list (OI-523).

## Process slip, disclosed
The first evidence-index build was called without its project argument and failed. carry_forward then ran against the stale index and carried all 3,155 answers. The answer files were restored from git (HEAD, release E-387). The index was rebuilt correctly and carry_forward was rerun: 3,146 answers carried and 9 not carried. No wrong record was committed.
Lesson: run the index build under `set -e` with its argument, and check its output line before calling carry_forward.

## Records
- OI-522 closed.
- OI-523 opened: itemize the Earth twin survival load, size the standby generator against it (OI-200), then decide on C-253.
- Answers re-recorded (unchanged): Q-0023, Q-0056, Q-1855, Q-2103, Q-2468, Q-2469, Q-2571, Q-2581, Q-3187.
