# E-334 report: blind confirmation of hold texts

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary

- Fresh blind reviewers checked the revised texts of HOLD 162 to 164, with a planted false copy. Both caught the plant.
- HOLD 162 (hatch openings) passed and is drawn in Rev EI. HOLD 163 failed on a citation (DR-15 gives no length for the second connector). HOLD 164 failed on my own arithmetic (a site-load high end mixing two bases).

## Result as scored

```json
{
 "experiment": "E-334",
 "date": "2026-12-08",
 "C1_sensitivity": "pass: both reviewers rejected K-2 (planted 'REQ-026 caps the connector at 30 m')",
 "holds": {
  "162": {
   "C2": "pass",
   "checks": [
    "walkthrough 'modelling choices' untraceable to reviewers: traced by Claude, E333/provenance_ei.py tags S02, S03, S07 hatches HATCH162",
    "P4 'after the trial (HOLD 125)': not false (decider is Christopher); reworded as disclosed C3 edit",
    "'HOLD 162 assumed before assigned': not false (register numbering withheld from the blind copy)"
   ],
   "C3_added": [
    "D-400 note 10 seal-break assist and equalization valve (E-084 R5)",
    "E-149 D-415 hatch times and escape columns",
    "E-068 and E-049 egress records",
    "HOLD 113 and HOLD 75 named as different hatches or layout questions",
    "covers Moon and Mars alike (one set of tags)",
    "hatch count per route is also a planning value (D-700 three passages, REQ-026 at most 4)"
   ]
  },
  "163": {
   "C2": "FAIL",
   "checks": [
    "'second connector about 48 m (DR-15, HOLD 64)': DR-15 text gives no length (verified in decisions.json); the 48 m appears only on D-400 and D-700 labels citing DR-15. Verified untraceable citation.",
    "'Routes through HT-SP-04 use the same flat 20 m': supported by D-700 note 1 (every path); kept"
   ]
  },
  "164": {
   "C2": "FAIL",
   "checks": [
    "site load high end 412 kW mixes bases: duty rises 20.7 kW at the high end but only 15.6 kW of load was added; consistent value 416.9 kW. Verified arithmetic error (Claude's).",
    "'0.1 kW margin': on printed values 2 x 137.8 - 275.5 = 0.1; reworded to say the printed margin is 0.1 kW, about zero",
    "+7.5% high end is a [CL] pessimistic guess, not a ceiling: text already said how it was built; reworded"
   ]
  }
 },
 "side_findings": [
  "D-400 and D-700 print the second connector as 'about 48 m (DR-15)'; DR-15 gives no length: same defect as the 20 m (new OI)"
 ],
 "verdict": "HOLD 162 passes and may be drawn. HOLD 163 and HOLD 164 fail C2; corrected texts go to E-335 under the same rule. Rev EI is not published until E-335 is scored."
}
```

The full chain, findings and the HOLD 164 decision are in the E-333 report.