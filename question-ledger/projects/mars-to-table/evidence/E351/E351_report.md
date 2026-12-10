---
title: "E-351: the public ledger export had stopped since E-346; DR-107 label finished; Q-1322 re-answered"
date: 2026-12-09
author: Christopher Blake Head, Navigator's Log R&D (drafted by Claude [CL])
status: AI safety gate not yet passed; human review required (DR-25)
---

# E-351: public ledger export fixed; label fix finished; Q-1322

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- **The public question ledger had stopped updating after E-345.** Each release ran the ledger's own check (PASS) and then a step that copies the answers to the website. Since E-346 that copy step crashed on answers I had recorded with an empty "fix", and the release script only printed `"publish": false`, which I did not read. So releases E-346 to E-350 went out with the ledger page, the question CSV and the audit page still showing E-345's answers, while the repository's own record was current. My deploy checks looked at the release number and the report pages, not at the ledger page, so they missed it too. **Fixed:** the export now accepts an empty fix, and it ran.
- **The DR-93 label fix is finished.** E-350's sweep checked decision files and ledger answers, but five catalog rows still used DR-93 for the pre-planting decision: E-274, E-290, OI-327, OI-328 and REQ-034. All now read ~~DR-93~~ DR-107. The three answers citing REQ-034 were re-recorded.
- **Q-1322 (are initial conditions justified?) is now No**, after a blind reviewer pointed out that the cited records state the starting conditions but do not justify them. The condition the stay rests on most, crops already harvesting when the crew arrives, depends on a precursor greenhouse not yet shown (OI-328).

## How the export failure was found
While scanning for DR-93, the published questions file still showed CQ-20 and Q-2521 as No and Q-2280 with its old reason, which E-349 and E-350 had changed. Its release field read 2026-12-09-RevEO-E-345. The review run log held the error: `export_site.py: 'NoneType' object has no attribute 'startswith'` at the line counting fixes. Answers recorded as Yes in E-346 and E-349 carried `"fix": null`.

## Rules added to every release [CL]
1. The review cycle's `finish` must print `"publish": true`; anything else stops the release.
2. The deploy check fetches the published questions file and confirms its release field matches the release.

## Label scan (prereg_E351.md, scan_E351.py)
| Check | Result |
|---|---|
| Before the fix: the five known catalog rows found | PASS (E-274, E-290, OI-327, OI-328, REQ-034) |
| Oxygen-floor uses of DR-93 (Q-0507, Q-1484, Q-1792, Q-2466) not flagged | PASS |
| After the fix: hits | not 0. The remaining hits are of three kinds: (1) explanatory text about the relabel: E-350's and E-351's own rows and reports, DR-107's note, readiness item T6b, and the re-record notes in the four corrected ledger answers (CQ-20, Q-0873, Q-1994, Q-2527), which now show in the refreshed public ledger; (2) ~~the published ledger files, which were stale and refresh with this release~~ none left in the public ledger after it refreshed, other than those notes; (3) the dated reports E-270, E-271, E-273, E-286 and E-290, which say DR-93 for pre-planting |

**Decision on the dated reports [CL], made after the scan, not before:** they are left as written. Read DR-93 in E-270, E-271, E-273, E-286 and E-290 as DR-107. They are reports of what was done on those dates, no answers cite their text, and DR-107's entry in the decision log says where the old label was used. The preregistered rule said every hit would be corrected, so this is a departure from it, reported here.

## Re-answers
- Q-1322: ~~Yes (E2)~~ No, fix OI-328.
- Q-0873, Q-1994, Q-2527: re-recorded (REQ-034 relabelled), unchanged.
- Q-2276: re-recorded (export_site.py changed), unchanged.

## Blind review
P269 (5 first looks, 5 second looks, both reviewers caught their decoys): all five agreed by both reviewers. One reviewer could not search the whole repository (its search was refused by the session's safety check), so it judged from the packet's evidence alone; the other searched normally. Both reviewers disagreed with one older answer drawn as a second look: Q-2169 (is synthetic data kept from being mistaken for real?) says Yes at E2, but the decoy drawing D-450 once reached the public folder (E-223) and the controls are untested (OI-271, OI-319). It stays open in the reopen queue for the next cycle.

## Where things stand
- The public ledger now shows release 2026-12-09-RevEQ-E-351 (checked in the published file).
- Reopen queue: 1 open (Q-2169).
- Holds: 164 numbered, 70 resolved, 94 open.
