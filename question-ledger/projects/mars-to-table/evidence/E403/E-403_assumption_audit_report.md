# E-403 report: assumption audit (DR-135)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-15. Preregistration prereg_E403.md, frozen with audit_E403.py and the E-399 catalog snapshot in FROZEN_E403.txt before the run.

## In plain language
- I built a mechanical scan that lists every assumed number in the record, grades how weak its source is, follows its citations one step, and weights it by how much of the design leans on it.
- On the record as it stood before E-400, it ranked the bad 50 L/m2 tray water figure **3rd of 473**, and the well-known heat capacity of water 353rd. That passes the test set in advance.
- Of the other top 15, five are weak, load-bearing assumptions that no open item tracks yet (OI-537). The rest were noise, already tracked, or superseded.
- The biggest finding is a blind spot. Only 153 of 391 experiments keep their inputs in files the scan can read; the rest bury numbers in scripts and prose. E-064's own copy of the 50 L/m2 figure was one of those, and the scan never saw it. It caught the error only because E-068 happened to write the figure into a sources file (OI-538).

## Result against the rule
| Check | Rule | Outcome |
|---|---|---|
| Positive control: E-068 tray water 50 L/m2 | rank 10 or better | rank 3 of 473 (weakness 4, load 13): PASS |
| Negative control: E-068 water specific heat | below the median (236.5) | rank 353: PASS |
| Snapshot control | catalog ends at E-399; no folder E-400 or later read | PASS |

**Verdict:** PASS, one look, not blind (I knew the answer). Maturity 1 at most.

## The other top 15, judged by hand (not mechanical)
| Rank | Assumption | Judgement |
|---|---|---|
| 6 | E-023: 0.20 crew in the greenhouse on average [CL], cited by 25 rows | **Check**: highest load of any untracked one |
| 4 | E-177: commons lighting, 500 lx, LED 120 lm/W, utilisation 0.6 ASSUMED | **Check** |
| 5 | E-177: commons ventilation, 6 air changes per hour, fan efficiency 0.5 ASSUMED | **Check** |
| 11 | E-017: robot (AMR) active power ASSUMED | **Check** (low consequence) |
| 13 | E-141: tray train speed and lift times ASSUMED | **Check** (bears on harvest logistics) |
| 1, 2, 19 | E-156: switchgear and transformer masses (stand-ins) | Already tracked (HOLD 108, HOLD 135) |
| 14 | E-048: 98% condensate recovery (placeholder) | Already tracked (OI-84; ISS reaches 98% only with its brine processor) |
| 8, 9 | E-156 bond straps; E-389 Earth loads | Recent explicit choices, low consequence |
| 10 | E-197 slim vessel | Superseded by E-198 |
| 7, 12, 15, 16 | E-032, E-141 tier, E-037 literature rows | False positives: weak words came in from the records they cite |

So about 1 in 3 of the top hits is worth a human look. That is useful as a triage list, not as a verdict.

## What this says about how we work
- **Stop burying assumptions in code.** A rule for new work [CL]: every input number goes in a sources file with its source text, so the audit can see it. Older experiments stay as they are unless they turn out to matter.
- **Run the audit every release** and send the top new entries to the decision digest. It costs seconds and needs no agents.
- **Tune the noise later, preregistered.** Following citations brings in weak words from good records. A second version could grade only the cited record's own source field.

## Limits
Not blind. Word lists are crude. "Load" counts catalog mentions of the experiment, not of the number itself. Only 39% of experiments are visible to the scan.
