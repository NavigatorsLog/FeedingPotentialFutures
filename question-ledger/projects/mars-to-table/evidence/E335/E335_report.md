# E-335 report: blind confirmation of hold texts

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary

- The corrected texts of HOLD 163 and 164 went to two new blind reviewers with a planted wrong number. Both caught it, and both recomputed every real number correctly.
- Both holds still failed on statements that did not trace (for example, D-202's target rows come from the 147.4 kW target load, not 267.8).

## Result as scored

```json
{
 "experiment": "E-335",
 "date": "2026-12-08",
 "C1_sensitivity": "pass: both reviewers flagged the planted 387.4 kW condenser heat",
 "holds": {
  "163": {
   "C2": "FAIL",
   "verified": [
    "P2/P6 'D-610 interface rows' untraceable: D-610 rows name only the second connector",
    "P3 'Only bound: 330 m' false: REQ-026's 16/30 min limits also bound the connector",
    "'second connector about 48 m' citation: only D-700 cites DR-15, and DR-15 gives no length",
    "'Routes through HT-SP-04 use the same flat 20 m' untraceable from the fire-case rows"
   ]
  },
  "164": {
   "C2": "FAIL",
   "verified": [
    "P6 'target ... rows derive from the 267.8 kW row' false: target energy 1,291 MWh = 147.4 x 8.76",
    "P6 'survival loads do not grow' contradicts E-216, which scaled the survival residual with area [CL]"
   ],
   "arithmetic": "every derived number recomputed correct by both reviewers"
  }
 },
 "lesson": "Each revision added clauses, and each clause was a new claim that could fail. E-336 uses minimal texts, every record fact checked in code before review (E336/self_check_E336.json).",
 "verdict": "HOLD 163 and HOLD 164 fail C2 again; minimal texts go to E-336 under the same rule. HOLD 162 passed in E-334."
}
```

The full chain, findings and the HOLD 164 decision are in the E-333 report.