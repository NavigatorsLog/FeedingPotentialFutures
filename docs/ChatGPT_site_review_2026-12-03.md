# **Feeding Potential Futures — Website Evaluation**

**Review date:** December 3, 2026\
**Scope:** Public-facing website, engineering credibility, technical communication, evidence maturity, safety claims, configuration control, and readiness for independent review.

I’ll evaluate the site as an engineering project—not merely as a presentation or concept pitch. The central question is whether a technically informed, skeptical reader can distinguish what has been designed, calculated, modeled, tested, independently reviewed, and formally approved.

One important standard governs this review: **a well-documented proposal is not the same thing as a demonstrated system.** A polished website, a large experiment catalog, detailed drawings, and automated review tools can strengthen a project’s documentation, but they cannot substitute for physical evidence or qualified human approval.

## **1. Immediate findings from the live homepage**



Positive

**The site is unusually explicit about its current limitations.** The homepage says the proposal is not for construction, acknowledges that reviews have been AI-only, states that human review is required, and says no hardware testing has occurred. The footer repeats the preliminary status and describes all results as desk results. That candor is a major strength.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures





Critical inconsistency

**The homepage still makes a claim that contradicts its own safety disclosure.** The hero paragraph says the system is “proven first in a twin on Earth,” while the footer says nothing has been tested on hardware. The Earth section also says “Everything tested before it flies.” Those statements imply physical testing that the footer explicitly says has not happened. They should be corrected before the site is presented to potential adopters.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures



Other homepage issues:

- **Mission duration is ambiguous:** the page says “five hundred days.” The project baseline has been described as 500 *sols*, which is approximately 513.75 Earth days. Those are different mission durations.
- **Growing-area figure needs reconciliation:** the homepage lists 340 m². The later P10 baseline in the project archive was 355 m². If Rev DY is meant to reflect P10, the public figure appears stale; if it reflects an earlier configuration, it needs to be labeled as such.
- **“Complete, open proposal” needs a defined meaning:** the page lists 52 drawing sheets, 217 experiments, and a 14-sol menu. Those are useful inventory counts, but they do not establish that the system is complete, buildable, integrated, or qualified.
- **“Each reported pass or fail” is not enough to judge experimental validity:** the site needs to make clear whether each result is a calculation, simulation, desk analysis, or physical experiment. A pass/fail label alone can overstate the maturity of evidence.
- **The spaceflight timeline is time-sensitive:** it is dated November 2026 and includes projected agency and company milestones. Each item should have a dated source, a status such as *announced*, *target*, *delayed*, or *completed*, and a clear distinction between external schedules and the project's own illustrative dates.&#x20;

  [image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

  Feeding Potential Futures



My initial judgment: the homepage has a strong transparency foundation, but its most prominent adoption-facing language currently overstates the evidence. That is a higher-priority problem than visual polish.

## **2. Safety and evidence: strong disclosure, serious unresolved risks**

The Safety page is one of the strongest parts of the site from a research-integrity perspective. It does not hide the failed AI safety gate. It explains why the gate failed, lists the human-review priority hazards, identifies six occupancy holds, and distinguishes drawing controls, calculations, human review, and physical testing.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures



However, the safety information also shows why the project cannot yet be treated as a build-ready habitat:

| Finding on the live site                                       | Engineering significance                                                     |
| -------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| No human safety engineer has reviewed the design               | No qualified human safety acceptance                                         |
| None of the 26 listed test procedures has been run             | Written procedures are not test results                                      |
| Six occupancy holds remain                                     | Occupancy is explicitly blocked                                              |
| G058 was rejected by both AI checkers                          | Redundancy and independence claims need further engineering work             |
| OH-01 and OH-02 involve fire in an oxygen-enriched environment | Material, wiring, battery, wheat and straw behavior require physical testing |
| OH-05 involves flour-dust ignition and explosion               | Requires a dedicated dust-hazard assessment and physical evidence            |
| OH-04 depends on a second connector                            | Escape-route assumptions depend on another habitat interface                 |
| OH-03 depends on the habitat removing surplus oxygen           | A critical external interface remains unresolved                             |

The page also documents failure cases where the modeled system fails its stated design basis. For example, loss of CO₂ return for 30 days leaves food production at 47% and requires oxygen addition beyond the stated 10 kg/day supply. A condensate-pump failure previously emptied the shared reserve within 14–45 hours; a design change is described, but it has not been tested. These are not minor documentation defects. They are system-level design and verification issues.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures



**My assessment:** The site is right to disclose these issues. The next step is not to make the safety page sound more reassuring; it is to connect each hazard to a controlled requirement, a verified design control, an approved test, raw evidence, an independent reviewer, and a formal closure authority.

## **3. Claims and evidence: a good traceability concept that needs stricter enforcement**

The Claims and Evidence page is an important feature. It identifies 20 headline claims and links them to experiments or decisions, drawings, maturity, unresolved holds, failure cases, physical tests, and intended reviewers. It also says explicitly that traceability does not prove correctness.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures



That is the right philosophy. But the page reveals several areas that deserve priority:

- **Carbon loop:** the approximately 89% crop-waste oxidation figure is based on earlier calculations, and the page says no test measures that 89% split. The proposed tests cover parts of the process, not the complete claimed rate.
- **Electrical power:** the site describes load-shedding calculations and corrected estimates, but those remain calculations until tested against representative hardware and integrated loads.
- **Water recovery:** the 98% condensate recovery figure is correctly labeled a planning value pending testing. It should never be presented elsewhere as an achieved recovery rate.
- **Atmosphere:** the 56.5 kPa / 34% oxygen configuration is a selected design basis, not a demonstrated safe atmosphere. Its fire implications remain a central hazard.
- **Structural design:** the pressure-vessel proof test is written but not run. A written proof-test procedure is not pressure-vessel qualification.
- **Emergency egress:** the second route depends on construction of a second connector. The public-facing description must retain that condition wherever escape-route redundancy is discussed.

The maturity system is useful, but it needs a more explicit distinction between *independently re-derived calculations* and *physically validated performance*. The site's five levels partly address this, but a reader could still mistake a level-4 calculation for validation of a real operating system.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures+1



**Recommended improvement:** introduce two independent maturity labels for every major claim:

1. **Analytical maturity:** sourced, recomputed, independently re-derived, stress-tested.
2. **Physical maturity:** not tested, component tested, subsystem tested, integrated tested, endurance demonstrated, independently qualified.

A claim should never inherit a stronger physical status from a strong analytical status.

## **4. Configuration control: the most important newly identified website defect**

Critical priority

The live website currently presents conflicting revision information across its pages.

| Location                 | What the live page reports                    |
| ------------------------ | --------------------------------------------- |
| Homepage                 | Drawings Rev DY, dated November 29            |
| Safety page              | Rev DY, dated November 29                     |
| Claims and Evidence page | Some drawing references still identify Rev DZ |
| Drawings page            | Rev EA                                        |
| Earth page footer        | Rev EA, dated December 3                      |
| Library footer           | Rev EA, dated December 3                      |

The drawings page identifies its 52-sheet set as Rev EA. The Earth page and Library also identify Rev EA as the current release. Yet the homepage and Safety page still identify Rev DY, and the Claims page's individual claim records continue to refer to Rev DZ drawings.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures+5



This is not merely a cosmetic problem.

A reader cannot reliably determine which configuration a claim, hazard assessment, drawing, or test procedure applies to. A test conducted against an older revision cannot automatically qualify a newer configuration.

**Recommended solution: make the release manifest authoritative.**

Every public technical page should obtain its revision, release date, configuration identifier, and status from one controlled release record.

For example:

- Project configuration: `FPF-EA`
- Drawing baseline: `Rev EA`
- Release date: December 3, 2026
- Maturity: Preliminary desk design
- Hardware testing: None completed
- Human safety review: Not completed
- Construction authorization: Not granted
- Occupancy authorization: Not granted

The specific identifier is illustrative; the project should use its actual controlled configuration ID.

Every page should display the same release status automatically. Superseded technical records can remain accessible, but their superseded status should be unmistakable.

## **5. Engineering content: impressive breadth, incomplete demonstration**

The site has moved beyond a simple greenhouse proposal. It describes a fairly extensive integrated system, including:

- Four growth rooms and a commons.
- Crop racks and robotic harvesting.
- Electrical distribution and load management.
- Water, condensate, and nutrient circulation.
- CO₂, O₂, atmosphere, and thermal interfaces.
- Crop-residue processing and nutrient recovery.
- Pressure vessels, fire protection, and emergency egress.
- Food preparation, nutrition, and crew operations.

The Earth page provides substantial engineering detail, including electrical one-lines, piping and instrumentation diagrams, safety requirements, pressure-vessel arrangements, and process drawings.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures+2



That is a meaningful documentation achievement.

But the system still has major engineering gaps.

### **A. Agriculture and food production**

The 340 m² growing-area figure is traceable to the P9 crop model, according to the Claims page. The site should avoid allowing a reader to interpret the modeled food share as demonstrated agricultural performance.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures



The updated claims page reports a 157-day food reserve against a 171.2-day crew-flight gap under a particular power-loss condition. It also identifies an additional food flight as the planned mitigation.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures



That is a useful example of honest engineering disclosure.

However, the mission food model should include:

- Crop establishment and startup time.
- Harvest-cycle variability.
- Failed germination and crop disease.
- Nutrient deficiencies and contamination.
- Edible yield versus total biomass.
- Food preparation and storage losses.
- Nutritional adequacy over the entire mission.
- Harvest delays after a room is restored.
- Crew labor required to maintain production.
- Food reserve requirements during mission extension.

A calorie balance is not sufficient to establish nutritional adequacy or reliable food availability.

### **B. Water and nutrient recovery**

The site correctly identifies the 98% condensate recovery figure as a planning value rather than a measured result. It also describes an unresolved requirement for testing the water-recovery system.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures



The nutrient-return process has another important limitation: the drawings page identifies a planned organic-carbon concentration of approximately 150 mg/L against a 100 mg/L target. Nutrient return remains on hold pending testing.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures



This is exactly the kind of distinction the website should preserve.

I would expand the water and nutrient evidence into a complete balance showing:

1. Water entering each subsystem.
2. Water recovered from each subsystem.
3. Water rejected or lost.
4. Contaminant concentration before and after treatment.
5. Nutrient concentration and chemical speciation.
6. Biological compatibility of recovered nutrients.
7. Energy required for recovery.
8. Failure and bypass behavior.
9. Accumulation of contaminants across repeated cycles.

A recovery percentage without a water-quality result is not proof of reusable water.

### **C. Carbon and waste processing**

The claims page has now downgraded the approximately 89% crop-waste oxidation figure to maturity level 1, explaining that it came from an older model and was not rerun against later carbon and oxygen balances.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures



That is an important correction.

The residue-processing drawings now describe a more developed process: digestion, pressing, drying, combustion, gas cleaning, and nutrient recovery. Yet the nutrient-return quality remains unresolved.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures



The next technical milestone should be an integrated carbon and waste balance, not another isolated calculation.

It should measure:

- Carbon entering through crops and feedstocks.
- Carbon retained in edible biomass.
- Carbon retained in residual biomass.
- Carbon converted into gas.
- Carbon lost through exhaust or leakage.
- Carbon accumulated in liquid and solid waste.
- Energy required for drying and processing.
- Off-gas composition, including hazardous constituents.
- Nutrient recovery and contamination.

A successful burner test alone would not establish that the complete carbon loop works.

### **D. Robotic harvesting and crew operations**

The Robot Harvest page is a good example of explaining a design decision rather than simply presenting a finished-looking machine.

It describes the tray-based harvesting approach, the reduced robot duty cycle, manual alternatives, and crew time estimates.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures



However, the Earth page explicitly states that the harvest system has not been physically demonstrated and that reliability remains unproven.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures



I would add an operational demonstration plan addressing:

- Tray transfer and positioning.
- Misaligned and damaged trays.
- Jammed mechanisms.
- Sensor and actuator failure.
- Power loss during motion.
- Emergency stops and safe recovery.
- Manual harvest fallback.
- Maintenance access.
- Cleaning and biological contamination.
- Repeated-cycle reliability.

The human-workload model also needs to include the cumulative burden of agriculture, food preparation, cleaning, maintenance, repairs, and emergency response.

## **6. Public communication and adoption readiness**

The website is visually coherent and its navigation is organized around understandable subjects: Moon, Mars, Earth, menus, harvesting, drawings, adoption, safety, claims, and the library.

The distinction between concept art and photographs is useful. The Earth page also explicitly says its imagined operating scene is not a built facility.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://feeding-potential-futures.netlify.app\&sz=32)

Feeding Potential Futures



The adoption proposition nevertheless needs a more careful boundary.

A potential partner should be able to tell exactly what is being offered:

| Offering                             | Current assessment      |
| ------------------------------------ | ----------------------- |
| Concept architecture                 | Documented              |
| Engineering drawings                 | Documented, preliminary |
| Research and calculation catalog     | Documented              |
| Preliminary operating procedures     | Documented              |
| Physical prototype                   | Not demonstrated        |
| Integrated Earth twin                | Not built               |
| Independent engineering verification | Not established         |
| Safety certification                 | Not obtained            |
| Construction authorization           | Not obtained            |
| Flight qualification                 | Not obtained            |

The website should explicitly describe the adoption opportunity as an invitation to collaborate on further engineering, independent review, testing, and development—not as an offer of a proven deployable habitat.

This is not a weakness in the underlying concept. It is a necessary distinction between a research proposal and an operational product.

## **7. Prioritized corrective-action register**

These are my recommendations based on the pages reviewed, not changes already made to the website.

| Priority | Required action                                                  | Reason                                                           |
| -------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- |
| P0       | Reconcile all public revision identifiers                        | Readers cannot establish the applicable design baseline          |
| P0       | Replace all remaining “proven” language                          | Contradicts the explicit no-hardware-testing disclosure          |
| P0       | Preserve the AI safety-gate failure and human-review requirement | Critical safety boundary                                         |
| P0       | Keep all six occupancy holds visibly open until formally closed  | Prevents implied occupancy readiness                             |
| P1       | Reconcile claim records with Rev EA drawings                     | Existing traceability may point to superseded configurations     |
| P1       | Separate analytical and physical evidence maturity               | Prevents calculations being mistaken for tests                   |
| P1       | Build a mission-wide resource balance                            | Establishes whether the system closes over the actual mission    |
| P1       | Complete carbon, water, and nutrient test architecture           | Critical life-support dependencies                               |
| P1       | Reconstruct the food reserve and rotation timeline               | Existing modeled reserve shortfall                               |
| P1       | Establish independent human engineering review                   | AI review cannot provide qualified safety acceptance             |
| P2       | Add subsystem interface verification plans                       | Prevents individually plausible subsystems from failing together |
| P2       | Add crew workload and maintainability evidence                   | Human labor is part of system capacity                           |
| P2       | Build a regulatory applicability and certification roadmap       | Different Earth, lunar, and Mars pathways                        |
| P2       | Add an independent evidence-reconstruction package               | Allows external reviewers to reproduce the design basis          |
| P3       | Improve adoption and partner information                         | Makes the development opportunity clearer                        |

## **8. Overall evaluation**

# **My assessment**

# **Strong research documentation**

Qualitative assessment, not a formal engineering audit or certification.

Project explanation

Strong

Technical documentation breadth

Strong

Evidence transparency

Strong

Claims traceability

Promising, needs reconciliation

Configuration consistency

Needs immediate correction

Independent verification

Not established

Physical demonstration

Not established

Safety readiness

Not established

Construction readiness

Not established

Flight qualification

Not established

The most valuable thing about this project is not simply that it contains many drawings or calculations. It is that the documentation increasingly exposes its own errors, assumptions, unresolved decisions, and evidence limitations.

The Claims page's corrections, the downgrade of the old carbon estimate, the disclosure of food-reserve limitations, and the explicit acknowledgement that the Earth twin does not yet exist are all examples of useful research integrity.

But there is a new problem: **the engineering record is evolving faster than the website's configuration-control process.**

The Rev DY / Rev DZ / Rev EA divergence is evidence of that. The next development phase should prioritize ensuring that every public claim, drawing, decision, hazard, test procedure, and release status points to the same controlled baseline.

My recommendation is to treat the website as a preliminary engineering research package that is becoming ready for structured external review—not as a finished or validated habitat design.

## **9. What I would do next**

I would make the next iteration a focused **Iteration 90A — Live Website Configuration Reconciliation and Evidence Integrity Audit** before expanding the technical architecture further.

Its work packages should be:

1. Reconcile every page's revision and release date.
2. Identify every stale drawing reference.
3. Reconcile the 20 public claims against their source records.
4. Check every numerical figure against its current configuration.
5. Identify contradictory statements across pages.
6. Check all superseded claims and strike-through text.
7. Reconcile safety holds and open-item counts.
8. Verify that every test procedure has an accurate execution status.
9. Separate desk calculations, simulations, synthetic data, and physical tests.
10. Produce a machine-readable release reconciliation report.
11. Generate a public-facing change summary.
12. Require an independent reviewer to confirm the reconciled baseline.

**Acceptance criterion:** a new reader should be able to select any major public technical claim and identify its exact configuration, source, revision, evidence maturity, outstanding limitations, and responsible review authority without encountering a conflicting version elsewhere on the site.

That is the foundation I would establish before moving into another major engineering iteration.