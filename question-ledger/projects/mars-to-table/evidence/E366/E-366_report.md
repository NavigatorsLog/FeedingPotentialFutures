# E-366: module coolant loops re-sized on the bigger crop plan; HOLD 153 resolved; drawing revision Rev ET

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
- **The growth rooms' cooling loops are now sized for the bigger crop plan, and the design holds.** Plain water still passes every rule in all four rooms. No pipe size changes. The biggest room's pump uses 9% more power and its heat exchanger grows from 3.7 to 4.0 m². The habitat's cooling loop must now take about 329 kW at peak (was 312). HOLD 153 is closed, and the coolant sheets (D-320, D-321) no longer carry the earlier-plan label.
- **Two of my four predictions were wrong**, and are reported as such. I expected the heat to rise 2.6 to 6.4% per room; it rose 2.5 to 7.2%. I expected pump power to rise 8 to 20%; it rose 3 to 9%.
- **The blind reviewers caught something about how I work** (Q-1216). The record claimed AI suggestions become decisions only when you choose them. But I recorded DR-114 and DR-115 myself from a plain "Continue", and nothing enforces your choice. That answer is now a No, with a new open item (OI-509): a rule that a decision needs your own words, and a list of my decisions for you to confirm or reopen.
- **Other finds:**
  - the emergency loop sheet (D-330) is still on the earlier plan with no label (OI-508);
  - the sheet check found the expansion and catch tanks unsized (OI-510);
  - the reviewers sent back four older answers, now corrected.

## What was frozen
- prereg_E366.md, frozen as a4ab7d2b before the re-run.
- E-195's script, unchanged; its hash matches E-195's record.
- The bigger-plan inputs: E-195's inputs with only the heat replaced by E-340's peaks (hash in FROZEN_E366.txt).
- **Control:** the unchanged script on E-195's own inputs reproduced E-195's results exactly.

## Results

| Room | Heat per half loop (kW) | Pipe bore (mm) | Speed (m/s) | Pump input (kW) | Pump share of duty | Exchanger (m²) |
|---|---|---|---|---|---|---|
| G1 | 23.6 to 24.2 | 35.1, unchanged | 0.97 to 0.99 | 0.311 to 0.322 | 1.3% | 1.6 |
| G2 | 21.8 to 22.4 | 35.1, unchanged | 0.90 to 0.92 | 0.282 to 0.291 | 1.3% | 1.5 |
| G3 | 54.4 to 57.9 | 52.5, unchanged | 1.00 to 1.06 | 0.678 to 0.730 | 1.3% | 3.6 to 3.9 |
| G4 | 56.1 to 60.2 | 52.5, unchanged | 1.03 to 1.11 | 0.704 to 0.766 | 1.3% | 3.7 to 4.0 |

- Rules on the bigger plan, all PASS: K48 (water: normal use), K49 (pump at most 2%, speed at most 1.5 m/s) and K50 (coil gap, exchanger balance). HOLD 153 resolved.
- Habitat loop at peak with every light on: about 312 to 329 kW, 12.4 to 13.1 kg/s.
- Loop volumes are unchanged, so the E-196 drain-down design stands.
- The cold soak still fails for every liquid, as in E-195. That is handled by the drain-down, not re-decided here.
- Predictions: "no bore changes" and "water stays chosen" held; the duty range and pump rise were wrong (see the summary).

## Rev ET
- **D-320:** the module table is on the bigger plan. The note ranges are now computed, not typed: after shedding 5.6 to 15.8 kW, each half loop 22.4 to 60.2 kW, non-lighting heat 20.6 to 58.1 kW. The earlier-plan line is removed. HOLD 153 is shown resolved.
- **D-321:** every value comes from the new results.
- **D-005:** the package note says the coolant is re-sized.
- **D-001 and D-006:** index and history.
- **Process checks:**
  - a Rev ES rebuild reproduced every published sheet;
  - Rev ET differs only on those five sheets;
  - D1 to D20 pass, after the new values were registered from the result files (245 entries, append-only, including the pump shares in percent).
- **Site:**
  - the release gate caught the drawings page still saying 94 open holds; it now says 93, with the old count struck;
  - three site figures were corrected with the old values struck: heat at peak 311.8 to 329.4 kW, habitat loop 312 to 329 kW, pumps 0.3 to 0.8 kW each, 4.2 kW for all eight.

## Answers
- **Coolant change:** five answers cite a changed record. Four were re-recorded unchanged. Q-0438 was re-answered, with the coolant struck from its earlier-basis list. P278: both reviewers agreed with all five.
- **Second looks sent back older answers, all corrected:**

  | Answer | Problem | Change | Packet |
  |---|---|---|---|
  | Q-0473 | overstated basis; wrong fix | fix now OI-360 | P278 |
  | Q-1216 | Yes overclaimed prevention | now No, fix OI-509 | P278 |
  | Q-0960 | "outputs kept and hashed per experiment" not shown; E-309 found 97 hash-listed files absent from the archive | now No, fix OI-282 | P279 |
  | Q-0391 | basis out of date | fix now OI-494 | P279 |

- P279 confirmed the Q-0473 and Q-1216 corrections; P280 confirmed the Q-0960 and Q-0391 corrections. Every packet (P278 to P280) was accepted, with both reviewers catching every decoy.
- **A pattern, not a one-off:** P280's second looks sent back Q-2105, whose fix names OI-273 instead of OI-388. That is the third answer today wrongly pointing at OI-273 (with Q-1864 and Q-1215), and 62 answers name it. Rather than fix them one at a time, I opened OI-511 for a sweep of all 62. Q-2105 stays in the reopen queue until then.

## Deep sheet check (runbook v4, method arm): D-320, D-321
- 9 needs. The judges agreed on 8 of 9.
- Promoted (both judges): OI-510, expansion and catch tank sizing.
- Split, kept in quarantine: how the crew knows each drain-down nitrogen bottle is still charged.
- Nothing was flagged as invented.

## Open items opened
- **OI-508:** the emergency loop (D-330) is on the earlier plan, unmarked.
- **OI-509:** decisions recorded without an explicit choice.
- **OI-510:** expansion and catch tanks.
- **OI-511:** sweep the 62 answers that name OI-273 as their fix.
