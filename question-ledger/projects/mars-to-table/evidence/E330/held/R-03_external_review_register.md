---
title: "R-03 external review register: ChatGPT iteration review and Grok Starship-native notes (2026-11-29)"
date: 2026-11-29
author: Christopher Blake Head, Navigator's Log R&D (triage drafted by Claude [CL])
status: AI safety gate not passed; human review required (DR-25)
---

# R-03 external review register

## Plain-language summary
Christopher shared two outside AI reviews.
- **ChatGPT** says the website's numbers disagree with each other. It also asks for clearer evidence labels, for the Earth demonstrator to come first, and for one master register.
- **Grok** asks for a phased, Starship-native design: small core modules, a standard connection face, and dust-storm power.

I treated both as input to check, not as instructions.

**What checking turned up:**
- **ChatGPT's main finding was a misreading,** but a useful one. The site does show Rev DN and 52 sheets. ChatGPT read the struck-through old values ("Rev BB", "29 sheets") as current. Struck text now says "(superseded)" in words. The one real stale value, the date, is fixed.
- ~~**Grok's packaging point led to a real problem:** the growth vessel is too long for Starship's standard bay (E-197).~~ **Grok's packaging point** turned out to be handled already by bolted halves (DR-39); the real finding was the flight count, about 12 vessel flights (E-198, DR-77).
- **Some of Grok's numbers do not match this design.** It puts a core module at 3 to 6 kW, where our rooms peak at 44 to 112 kW. It also assumes solar power, where Moon and Mars power here is fission.

## Triage

| ID | Source | Item | Checked against the record | Action | Status |
|---|---|---|---|---|---|
| C1 | ChatGPT | Homepage Rev BG, 23 sheets, 129 experiments; drawings Rev BB, 37 sheets | Live pages say Rev DN, 52 sheets; the old values appear only struck through (R-01 fixes). Footer date said 2026-11-28 for a Nov 29 revision | Struck text now carries the word "(superseded)"; site date taken from the latest experiment | **done** |
| C2 | ChatGPT | Evidence status per safety function: specified, calculated, reviewed, tested, qualified | Maturity 1 to 5 exists for claims; safety functions carry no evidence status | Add an evidence-status column to the SF table and the catalog | ~~queued (P1)~~ DONE 2026-11-29 (Rev DU): D-600 Evidence column, rule frozen first (R03_C2_C7_evidence_labels.md): 5 functions calculated (SF-01, SF-02, SF-03, SF-45, SF-46), 32 specified; none reviewed by a person, tested or qualified |
| C3 | ChatGPT | Owner, required evidence, reviewer and decision authority for each open hazard | Open items have an owner; no closure criteria or reviewer | Fold into the master register (C11) | ~~queued~~ DONE 2026-11-29: master validation register v2.1 gives each row who can close it, what closes it and a priority; the P0 packet has blank reviewer columns |
| C4 | ChatGPT | Earth pressure chamber as its own engineering project with a design authority | D-407 and D-408 hold code design (HOLDs 115, 116, 117) | Agree; it needs a human pressure-vessel engineer and a physician. Recorded as a recommendation | open, human |
| C5 | ChatGPT | Publish both O2 balances side by side; hourly model | D-100 shows the light-period surplus (IR-01) and the daily shortfall (IR-10) | An hourly O2 model is a good desk experiment | ~~queued~~ DONE 2026-11-29 (E-204, DR-82): hourly balance; rooms lit in two pairs 12 h apart; IR-01 at least 0.1 kg/h, IR-10 hourly supply peak 0.49 kg/h (Rev DV). Run 1 used the wrong photoperiod and was corrected |
| C6 | ChatGPT | Nutrient recovery as an early physical experiment | HOLD 146 already demands a test | Put it on the Earth test list | agree |
| C7 | ChatGPT | Label E-196 "analytically addressed, physically unverified" | E-196 is maturity 1; HOLD 147 open | Use the label on the site for maturity-1 resolutions | ~~queued (P1)~~ DONE 2026-11-29: every experiment row and report page on the site says "analytically addressed, physically unverified" (all are maturity 3 or below); the site's reading guide says nothing has been tested on hardware |
| C8 | ChatGPT | Add the nitrogen bottles to the hazard register | Not yet added (my own note from E-196) | Add a hazard row | ~~queued (next)~~ DONE 2026-11-29: G210 in hazard register addendum A1 |
| C9 | ChatGPT | Shift to an Earth demonstrator first, five experiments with criteria | Strategic | **Christopher's decision** | ~~asked~~ ~~partly decided~~ DECIDED 2026-11-29 (DR-83): Earth-first test plans; batch 1 written (Earth-twin test procedures v1: TP-01, TP-12 to TP-15); 15 more in OI-256 |
| C10 | ChatGPT | Claim-level evidence display on the site | Catalog has the fields | Site feature | ~~queued (P2)~~ **done (E-212, 2026-11-29): Claims and evidence page, 20 headline claims** |
| C11 | ChatGPT | One master discrepancy and validation register | R-01, R-02 and the catalog cover parts | Build it | ~~queued~~ DONE 2026-11-29: master validation register v1 (829 rows), spot-checked to v2, v2.1 with G186 to G209; P0 human safety review packet v1 (57 rows) |
| C12 | ChatGPT | Scores (safety validation 2/10, hardware 1/10) | Opinion | Data only; no action | noted |
| G1 | Grok | Phased modular architecture; core module for 4 to 6 crew, 80 to 120 m2 | Four growth vessels plus the commons are already separate vessels; no minimum viable phase is defined | A phase-1 (fewer vessels, fewer crew) desk study | ~~**Christopher's decision**~~ DECIDED 2026-11-29 (DR-83): study approved, queued as OI-257 after the test plans |
| G2 | Grok | Power under dust storms; load-shed tiers | Moon and Mars power here is fission (D-201, D-203), not solar; load-shed plans exist (D-201, D-203, HOLDs 78, 104) | Grok's solar premise does not apply; a storm case matters only for a solar variant | noted, partly not applicable |
| G3 | Grok | Starship-native packaging, offload, activation timeline | E-131 checked width only | ~~E-197: the 17.4 m vessel does not fit the standard bay; about 7.0 m of cylinder does. HOLD 148~~ Already handled by DR-39 (bolted halves, from E-104), which E-197 missed; the halves fit (E-198). Real finding: E-131's 6-flight count ignored the halves; about 12 vessel flights (DR-77) | done (corrected) |
| G4 | Grok | ISRU water and O2 interfaces; resupply mass of nutrients | IR-10 covers O2 makeup; water and nutrient resupply not stated as an interface | Add water quality and quantity and nutrient resupply to the interface list | ~~queued~~ DONE 2026-11-29 (E-206, Rev DX): IR-13 water (169 kg/d from the habitat, up to 356; habitat declares its biocide); IR-14 nutrient cargo 361 to 723 kg per crew rotation. Found that the habitat's silver biocide would stunt the crops: F-W-Gn removal on each room's make-up, HOLD 150, hazard G215 |
| G5 | Grok | Failure design cases: blackout, dust, crop failure, loss of one module, crew-time spikes | Matches the queued failure-injection campaign (R-02 1b) | Merge into it | ~~queued~~ DONE 2026-11-29: E-199 single failures and E-201 doubles (DR-78, DR-79) |
| G6 | Grok | Verification path before crew: robot-tended module, Earth twin injecting the same failures | Matches C9 and R-02 | With C9 | ~~asked~~ ~~partly decided (DR-76 decision 2)~~ DECIDED with C9 (DR-83) |
| G7 | Grok | Utility face ICD: 120 V dc, PWR-A and PWR-B, keep-alive, interlocks | 120 V dc already (DR-14); dual feeds exist (ESB-01, ESB-02) | A standard utility-face sheet is useful if G1 goes ahead | depends on G1 |
| G8 | Grok | Core module peak 3 to 6 kW | Our rooms peak 44 to 112 kW (lights alone 23 to 57 kW) | **Wrong for this design by about tenfold**; not adopted | rejected |
| G9 | Grok | Optimus-class robots for offload and tending | Speculative; our harvest cell is drawn (D-410) | No action | noted |

AI safety gate not passed; human review required (DR-25).
