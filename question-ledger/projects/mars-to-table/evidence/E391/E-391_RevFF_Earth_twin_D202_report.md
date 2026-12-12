# E-391 report: Rev FF, DR-126 drawn on the Earth power sheet (D-202)

AI safety gate not yet passed; human review required (DR-25).

Release: 2026-12-11-RevFF-E-391. Preregistration: prereg_E391.md (sha256 17ef09d5...), frozen before the build. Decision: DR-126.

## Plain-language summary
You chose to insulate the Earth twin rooms like the Mars rooms and put one chiller on the standby generator. That is now recorded as DR-126 and drawn on the Earth power sheet, which says:
- the survival load is 36 to 63 kW;
- the generator carries the survival loads plus one chiller, so heat can still leave the rooms on a hot day.

The drawing checker passed first time. Three answers that cite the revision table were re-recorded and passed blind review. Two older answers were questioned in the same review and joined the redo queue.

## What changed
| Where | Before | After |
|---|---|---|
| D-202 table: survival load, lights off (kW) | not itemized (OI-523) | 36 to 63 (E-389) |
| D-202 note on the standby generator | carries only the survival loads on the essential buses (C-253) | carries the survival loads (rooms insulated like Mars), plus one chiller so survival heat can leave on hot days (DR-126, E-389) |
| D-001, D-006 | Rev FE | Rev FF entry |
| OI-524 | Open | Decided (DR-126) |
| OI-523 | Open | Still open: generator rating (OI-200) and whether C-253 is replaced |

The checker value registry gained 35.7 and 63.1 kW, with source E-389.

## Results against the preregistered rules
1. Control rebuild equals Rev FE: PASS.
2. Only D-202, D-001 and D-006 changed: PASS.
3. Checker D1 to D20 all 0: PASS on the first build.
4. D-202 no longer reads "not itemized": PASS.
5. Review P300: PASS.
   - Q-0023, Q-0056 and Q-1855 were agreed by both reviewers, and both caught the decoy.
   - Two second looks went to the reopen queue:
     - Q-1956: both reviewers say its follow-up mislabels holds. HOLD 60 is rack anchoring, not shell material, and saddle and anchor is HOLD 116, not 115.
     - Q-1150: split. Opus says OI-351 fits better than OI-288.

## Limits
- 36 to 63 kW is E-389's insulated bracket, with the surroundings taken at the outdoor design temperature, so it is an upper bound.
- Not yet checked: the chiller's start current and minimum load, and the generator rating (OI-200).

## Queue now
Q-0038, Q-1956, Q-1150.
