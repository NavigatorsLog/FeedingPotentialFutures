# E-311 report: sweep of every No answer's open-item pointer

Date: 2026-12-06. Decision: Christopher, 2026-12-06, "A - continue" (OI-345 option A, recommended by Claude [CL] after E-310).
AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
Every ledger answer of "No" names an open item that is supposed to fix the gap. E-310 sampled 40 of these and suggested about one in six pointed at the wrong item. E-311 checked all 2,152. About 23% point at an item that does not address the gap. Each wrong pointer was corrected, the corrections went through the ledger's normal blind review, and 57 new open items (OI-347 to OI-403) were created where no existing item covered the gap. Along the way the review process caught three weaknesses in itself, all reported below.

What this is and is not: a census of what two AI reviewers agree on, not ground truth. It corrects the ledger's bookkeeping (which open item each No points at); it does not change any design value.

## Instrument, frozen before the run
- prereg_E311.md, sweep_prep.py, sweep_score.py and 27 batch keys, hashed in FROZEN_HASHES_E311.txt before any reviewer ran.
- Every No answer whose fix was a catalogued open item at release 2026-12-06-RevEG-E-310, shuffled with seed 311 into 27 batches of 80, each with 6 planted decoys (an answer paired with a clearly unrelated open item).
- Two blind reviewers per batch (Claude opus and Claude sonnet subagents), the same wording as E-310: does the named open item address the gap (fits, does not fit, unsure; name a better item or none).
- Decision rule: a reviewer counts if it catches at least 5 of 6 decoys. WRONG if both counted reviewers say does not fit; FITS if both say fits; otherwise DISPUTED.

## Result (reported as it landed)
| | Count | Share |
|---|---|---|
| Answers swept | 2,152 | |
| WRONG (both reviewers: does not fit) | 501 | 23.3% (Wilson 95%: 21.5 to 25.1%) |
| FITS | 1,149 | 53.4% |
| DISPUTED | 502 | 23.3% |

- Decoys: opus caught 162 of 162, sonnet 161 of 162 (one miss, batch B24). Every reviewer counted in every batch.
- Stage 1 alone (B01 to B09, 720 answers) gave 21.5%; the full sweep 23.3%. The two stages agree.
- Consistency with E-310 (preregistered, no pass mark): on the 32 answers both reviews saw with the same fix, where both reached a verdict they agree on 19 of 19. No answer E-310 judged FITS was later judged WRONG (consistency_E310.txt).
- B09 sonnet used generic reasons; its decoys were caught 6 of 6 so it counted. A recheck agreed on 74 of 86 and also caught 6 of 6.
- Most often wrongly cited: OI-268 test procedures v8 (37 of 65 citations), OI-288 feasibility gates (35 of 85), OI-273 code and qualification paths (33 of 91), OI-296 reserve rebuild (24 of 32). These broad items had become catch-alls.

## Corrections
- 501 corrections. 240 used the better item both reviewers named. 261 had no agreed better item and were assigned by a Claude adjudicator subagent [CL] (stage 1: 90, stage 2: 171), which created new open items only where nothing existing named the gap.
- New open items: OI-347 to OI-366 (stage 1), OI-367 to OI-394 (stage 2), OI-395 to OI-403 (amendment 1 re-route). All are in the catalog and the catalog Sheet.
- Every correction appends a bracketed note to the answer's basis naming the old fix, the new fix, and whether the choice was agreed by reviewers or made by Claude.

## Amendment 1 (written after stage 1 ledger review; disclosed)
The open item list shown to sweep reviewers and adjudicators listed all 346 catalogued items without status; 132 were closed or partly done. The census was unaffected (no swept answer's current fix was a closed item). Correction targets were affected: 29 corrections pointed at closed or partly done items and were re-routed to open items (amendment_1_E311.md, hashed). The keyword rule that classes items as closed missed some partly done items (for example OI-306, whose Moon cases are done); ledger reviewers caught several of those, and they were re-answered.

## Ledger blind review of the corrections
- 22 packets (P167 to P188), two blind reviewers each (opus, sonnet), 4 planted decoys per full packet. 16 accepted, 6 rejected; 510 answers written.
- Every rejection was a sonnet decoy miss (P167, P174, P177, P179, P182, P185; P177 caught 2 of 4). Opus caught every decoy in every packet. Rejected packets were cut again with fresh decoys, as the rule requires.
- 31 answers were re-answered after the ledger reviewers disagreed or split (re-answer batches RV1 to RV4), each with a bracketed note. Several of these corrected the basis text as well as the fix: for example Q-2400 changed from Yes to No (a backup source with held capacity is not an independent source), and CQ-26 went from No to Yes and back to No when a reviewer found unlabelled vehicle-fit statements in DR-77 and the E-197 page. Q-1100's pointer returned to OI-303, the item the sweep had moved it away from, because OI-303's added scope (E-244) covers the gap.
- The ledger check passes at release with every answer independently reviewed. Ledger: 860 Yes, 2,166 No, 129 N/A (was 861, 2,165, 129).

## Deviations from the preregistration
1. Second returns. The preregistration says a correction the ledger reviewers reject goes back once more, then is left as it was and listed. Two answers were sent back twice (Q-2654, CQ-26) and were re-answered a second time instead of being left [CL]; both final versions passed blind review. Listed here as the rule asks.
2. Staging. The preregistration planned publication in several releases. The corrections were held until all of them had passed ledger review and published in one release, because amendment 1 changed stage 1 targets after its review.
3. Amendment 1 (above) and the P176 sonnet rerun (a reviewer self-reported a shallow review) were not foreseen by the preregistration; both are disclosed with their reasons.

## What the review process found about itself
1. Stock agree reasons. Sonnet ledger reviewers on 45-item packets wrote one stock sentence for every agree (5 to 9 distinct reasons per 45 items) while opus wrote 45 distinct reasons. This is long-standing (older packets P112 to P118 used a single agree sentence). A direct test on P176 (stock run set aside, item-specific rerun) gave the same verdicts on 45 of 45. From P181 both reviewers were told to write item-specific reasons; every sonnet file since has 45 distinct reasons. The acceptance rule was not changed.
2. Sonnet decoy misses. Across the 22 E-311 ledger packets opus caught every decoy; sonnet missed at least one in 6. Two of the 6 (P182, P185) came after the item-specific reason instruction, so that instruction fixed the stock reasons but not the decoy misses. Each rejected packet was cut again with fresh decoys, as the rule requires.
3. Shared verdict folder. Reviewers could list the shared output folder and see the other reviewer's file name. None reported opening one. From P177 on, each packet's first verdict file was moved out before the second reviewer started.
4. Smaller notes: question-ledger/README.md is kept out of the reviewer copy by design (it describes the decoy method), so items citing it are marked unsure; several reviewers briefly wrote scratch files outside their allowed folder and deleted them; E-250 evidence files in the reviewer copy have no overlap with current packet questions (checked). Full log: review_process_notes.md.

## Maturity
E-311 is one sweep by two AI reviewers from the same model family. The 23% rate is a census of their agreement. It earns stronger words only after an independent look (a human reviewer, or a reviewer from another model family) reproduces it on a sample.

## Files
prereg_E311.md, FROZEN_HASHES_E311.txt, sweep_prep.py, sweep_score.py, sweep_results.json, verdicts/, keys/, adjudication_S1*.json, adjudication_S2*.json, adjudication_R1*.json, new_items_*_map.json, choices.json, overrides.json, sweep_corrections.py, sweep_reroute.py, reopen_fix_S2.py, reopen_fix_S3.py, amendment_1_E311.md, oi_state.json, closed_target_check.txt, consistency_E310.txt, review_process_notes.md, RUN.md.
