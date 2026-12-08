# E-336 report: blind confirmation of hold texts

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary

- I cut both texts to the minimum and checked every record fact in code before review. Both reviewers caught the planted false sentence.
- HOLD 163 (first habitat connector) passed and is drawn in Rev EI. HOLD 164 failed a fourth time, on attribution, not numbers; per the preregistration it is not drawn and the choice goes to Christopher (OI-433).

## Result as scored

```json
{
 "experiment": "E-336",
 "date": "2026-12-08",
 "C1_sensitivity": "pass: both reviewers rejected the planted 'D-700 note names the 20 m as the connector'",
 "holds": {
  "163": {
   "C2": "pass",
   "notes": [
    "sonnet: add as written",
    "opus: add with changes, list items only (C3): D-700 fire-case table and note 3, D-610 escape-gas table, D-205 note 5 / E-HAB-01 (E-164), D-700 connector label, HOLD 73"
   ],
   "C3_added": "see hold_163_final.json (P3, P6, P7)"
  },
  "164": {
   "C2": "FAIL (fourth)",
   "verified": [
    "P2: D-202's 272.7 kW cites C-288 and 267.8 cites E-048; only the chiller and site rows cite E-138, so 'on E-138's loads' misattributes D-202's rows",
    "P5: 'part of DR-87's follow-on work (OI-262)': OI-262 does not list the Earth twin re-size (E-331: not checked)"
   ],
   "not_upheld": [
    "'D-402 cooling rows' untraceable: D-402 was not in the reviewer folder; Claude traced D-402 rows 'Air-cooled chillers with a dry cooler bank...' and 'Water an evaporative cooler would use (t/d)'",
    "'other loads unchanged' ambiguity: the low end is stated as a design power rise, so the site figure follows; wording, not false",
    "'OI-433 (new)': OI-432 is assigned to HOLD 162 in the same batch"
   ],
   "arithmetic": "every derived number recomputed correct by both reviewers (third round running)"
  }
 },
 "outcome": "HOLD 162 (E-334) and HOLD 163 (E-336) are drawn in Rev EI. HOLD 164 is left undrawn per prereg; tracked as OI-433; Christopher decides."
}
```

The full chain, findings and the HOLD 164 decision are in the E-333 report.