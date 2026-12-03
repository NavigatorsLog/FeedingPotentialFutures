# E-246 night 0: dry run of the nightly automated review

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Interim report. The 14-night result comes on day 15.

**Plain-language summary.** The nightly review was run once by hand, the way the scheduled run will do it. Four reviewers worked at the same time: two packets of answers, each read by Opus and by Sonnet. The trial run found six faults in the new setup before any of it ran unattended. The biggest finding is about the old rounds. In every review round so far, each planted wrong answer sat next to the real answer to the same question, so spotting it was easier than it looked. The 454 of 455 record is real, but it probably flatters the reviewers. Under the harder test, Opus caught 18 of 18 planted answers and Sonnet caught 16 of 18. Sonnet's misses voided one packet, as the rules require. The reviewers also sent back 8 older answers, which were re-answered, and one changed from Yes to No. The ledger check passes, and the results are on the Quality control page.

## Results

| Packet | Reads | Planted answers caught | Outcome |
|---|---|---|---|
| P111 | 2 first looks, 62 second looks | Opus 6/6, Sonnet 6/6 | accepted; Q-2276 and Q-1709 reviewed; 8 sent back (2 by both models, 6 by one) |
| P112 | 64 second looks | Opus 6/6, Sonnet 4/6 | void; nothing recorded |
| P113 | 8 first looks, 56 second looks | Opus 6/6, Sonnet 6/6 | accepted; all 8 re-answers agreed by both; 5 sent back |

The 8 sent back from P111, after checking each reviewer's point against the record:
- **Partial work not named:** Q-0489 (shell alloy and cable comparisons exist), Q-2207 (2-of-3 voting exists), Q-0414 (scripts for E-220, E-228, E-229 and E-232 onward are in the repository), Q-2515, Q-1361.
- **Wrong fix:** Q-2356 (now OI-292), Q-2393 (now OI-310), Q-2515 (now OI-293).
- **Yes changed to No:** CQ-09. Not every after-the-fact checker change is labelled post hoc: E-218's release-gate change is not.

No answer was made stronger.

The two models gave the same verdict on 117 of the 128 real items in the two accepted packets (91%; computed from reviews/log/P111.json and P113.json). <s>Earlier draft: 170 of 184 (92%), a figure written before it was computed.</s>

## Controls

C1 (one model misses a decoy: nothing written), C2 (the models split: the item is not written and goes back), C3 (the same model twice: refused), C4 (a planted bad answer: nothing published) and the positive end-to-end run all PASS. They pass after fixes 1 and 3, which the controls themselves forced.

## Fixes and known limits

Six fixes are listed in addendum A of the preregistration. Four limits remain open under OI-320:
- planted answers can read off-topic;
- reviewers share a session with the coordinator;
- the key was on disk on night 0;
- two models from one maker are not an independent look.

## Not yet done

The 14-night window starts with the first scheduled night. That needs the private key repository (m2t-ledger-keys), which Christopher is creating.
