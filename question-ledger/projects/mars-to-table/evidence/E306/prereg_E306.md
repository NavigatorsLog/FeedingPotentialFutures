# E-306 preregistration: draw OI-336 option A (stock pressure cookers at cabin pressure), Rev EG

Date: 2026-12-05. Decision: Christopher approved option A on 2026-12-05 ("i approve A"). Recorded as DR-96.
AI safety gate not yet passed; human review required (DR-25).

## Claim being acted on
D-510 note 2 says PC-C1-1 and PC-C1-2 are "held at 170 kPa absolute". The reference unit on D-512 is a stock electric cooker (KRD EPC15A). Stock cookers regulate pressure relative to the room, so in the 56.5 kPa cabin they run at 56.5 kPa plus their rating. DR-96 accepts that: stock cookers, food near 106 degC, longer cook times measured in the HOLD 123 trial, and a bean rule of at least 100 degC for 10 minutes (FDA Bad Bug Book, phytohaemagglutinin).

## Instrument (frozen before any result was read)
e306_cooker.py: water boiling temperature against absolute pressure by two independent methods, IAPWS-IF97 and the Antoine equation (Dortmund constants). Disclosure: the script was executed once before this file was written; its output file was not opened until after these hashes were recorded.

## Decision rules (written in advance)
- C0 calibration: both methods give 100.0 +-0.2 degC at 101.325 kPa and 84.5 +-0.3 degC at 56.5 kPa (the project's stated cabin boiling point). If C0 fails, the instrument is not used and no temperature goes on a drawing.
- C1: a stock cooker at 70 kPa gauge (126.5 kPa absolute) reaches 105.5 to 107.0 degC by both methods, which agree within 0.3 degC. If C1 fails, the drawing carries the computed value instead of "about 106 degC".
- C2: the minimum gauge rating that reaches 100 degC in the cabin is 44.8 +-0.5 kPa by both methods. This becomes the purchase rule on D-512 ("rating at least 45 kPa gauge"). The 70 kPa gauge figure is a reference value [CL]; the KRD EPC15A rating is not confirmed.
- R1: D-510 states stock cookers near 106 degC and the 100 degC for 10 min bean rule; "170 kPa" appears on neither D-510 nor D-512.
- R2: D-512 states the 45 kPa gauge minimum rating and DR-96.
- R3 (control): only D-001, D-006, D-510 and D-512 change text between Rev EF and Rev EG.
- R4: the drawing checker passes. R5: 53 sheets.
- Decoy: eval_e306.py run with --decoy plants "170 kPa absolute" on D-510; R1 must then FAIL. If the decoy run passes R1, the check is broken and R1 is void.

## Report either way
Every rule's result is published in E-306, pass or fail. Maturity: this is a decision drawn, not a finding; cook times and actual cooker ratings stay physically unverified (HOLD 123, OI-249).
