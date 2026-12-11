# Navigator's Log methods package v1: what we built, where it lives, and what it could become

Prepared 2026-12-11 by Claude [CL] for Christopher Blake Head, Navigator's Log R&D. As of release 2026-12-11-RevFD-E-386.
AI safety gate not yet passed; human review required (DR-25). Nothing in this package has been reviewed by a person outside the project or tested on hardware.

## How to use this document
- **What it is:** a handover. Carry it into a new conversation to plan skills, plugins, datasets or a write-up.
- **What it holds:**
  - every reusable method from the Mars to Table build, with where it lives (links and paths), how it evolved, what state it is in, and what it could become;
  - the lessons learned, the risks, and the open questions only you can answer.
- **Who decides what:** packaging and publishing decisions are yours. Listing on someone else's site, contacting anyone, or posting publicly needs your go-ahead (outreach is on hold, DR-108). This document does none of that.

## Plain-language summary
- **The starting point:** the early "research charter" idea was the Falsification Protocol Audit Workbench from March 2026. Every design claim is a hypothesis that is attacked, then kept or killed.
- **What it grew into:** a working research system on a real engineering design. Its main parts:
  - a bank of 3,155 questions that every answer is held to;
  - two independent AI reviewers who check each answer blind, with planted wrong answers to keep them honest;
  - a rule that every experiment is frozen and hashed before it runs;
  - drawings generated from code, with an automatic checker;
  - a release gate that refuses to publish if anything disagrees.
- **The scale (as of this release):**

  | Item | Count |
  |---|---|
  | Experiments | 386 |
  | Decisions | 125 |
  | Open items | 522 |
  | Blind review packets | 296 |
  | Drawing sheets | 53 |
  | Outside AI review registers | 14 |
  | Written test procedures | 29 |
  | Site pages | 26, plus 328 report pages |

- **What is portable:** the method is not specific to Mars or food. Several pieces could become skills or plugins:
  - the question ledger;
  - blind review with decoys;
  - freeze, commit, control, report;
  - drawing-as-code with its checker;
  - the release gate;
  - the intake of outside AI reviews.
- **The existing plugin is the seed:** the research-integrity plugin you already have (v0.1.0, two skills) is a natural place to start.
- **Where the value is greatest:** the question bank, the lessons, and the error record (every mistake caught, struck through and kept). Few public projects show that.
- **One durability risk is now fixed:** some working files lived only in this session's workspace. The key ones are now copied into the repository (E-387 methods snapshot). The 16 GB research workspace is still not backed up anywhere else.

---

## 1. Where everything lives (master locations)

| What | Where | Link or path |
|---|---|---|
| Public repository (documents CC BY 4.0, code Apache-2.0, DR-97; public since DR-99) | GitHub | https://github.com/NavigatorsLog/feedingpotentialfutures |
| Live site | Netlify | https://feeding-potential-futures.netlify.app |
| Release manifest (current release, drawing revision, document list with hashes) | site | https://feeding-potential-futures.netlify.app/release.json |
| Catalog (experiments, open items, claims, sources, requirements, data values) | Google Sheet | https://docs.google.com/spreadsheets/d/155tWjaHRKq4_cRw62hMeiU3cTnr8uCeuRG2qROqFDZ8 |
| Catalog and decision data (machine-readable) | site | site/assets/data/catalog.json, site/assets/data/decisions.json |
| Reports (one per experiment, review and register) | Project "Mars To Table" docs | claude/E-xxx_*.md, claude/R-xx_*.md (84 docs) |
| Review copies | your D: drive | D:\Mars to Table\01 Review (reports, packages, registers) |
| Older experiment folders | your D: drive | D:\Mars to Table\03 Experiments (E250 to E312) |
| Research-integrity plugin v0.1.0 | installed in Claude | skills commit-before-run and frozen-instrument-scaffold; homepage https://github.com/NavigatorsLog/nucleation-pilot |
| Research Integrity Playbook (the plugin's source write-up) | Nucleation Pilot project | Zenodo DOI 10.5281/zenodo.21843505 (per the plugin README) |
| Your public site | Netlify | https://navigatorslog.netlify.app |
| Working research workspace (all experiment sandboxes, 16 GB) | this Claude session only | /home/claude/m2t_research (NOT backed up; see section 9) |

**About "the research charter":** I found no document with that exact title in the repository, the Project docs or past chats. What I found:
- the March 2026 "Falsification Protocol Audit Workbench" description (Mars to Table competition planning chat);
- the Research Integrity Playbook behind the plugin;
- your saved methodology notes: pre-registration since January 2021, federated multi-model audits, formal kill decisions.

If the charter is a separate file, it is not in the places I can reach. It may be worth finding before packaging.

---

## 2. The building blocks

### 2.1 The question ledger (the strongest candidate for a product)
- **What it is:**
  - Every project is held to every question.
  - Each question gets one current answer per release, citing evidence that lives in the repository.
  - Every answer is reviewed by someone other than its author.
  - A check runs on every push and fails until all of that is true.
- **Scale:** 3,155 questions, all answered and reviewed at this release. The questions sit under general questions that apply to any project at any scale (your direction, 2026-12-03). A "No" never dead-ends: it names an open item that would fix it (2026-12-06).
- **Where:**
  - question-ledger/README.md and question-ledger/AUTOMATION.md;
  - tools in question-ledger/tools/: add_question, answer, build_evidence_index, build_questions, carry_forward, check_ledger, check_signoffs, check_no_decoys, check_drawing_rev, drawing_records, export_site, import_reviews, nightly (cut, combine, finish, review_tree), report, review_packets, review_format, todo, list;
  - answers in question-ledger/projects/mars-to-table/answers/ (one JSON per question, full history kept);
  - polarity rules in question-ledger/ledger/polarity.json, plus config.json, facts.json, human_reviews.json and hardware_built.json;
  - published as site/ledger.html, site/assets/data/questions.json, and site/files/question_ledger_questions_and_answers.csv.
- **Key rules built into it:**
  - every answer cites evidence by ID;
  - carry-forward is by evidence hash, so when a cited record changes the answer must be re-recorded and reviewed again;
  - answers name a fix (an open item) when they say No;
  - a maturity level is given for every claim;
  - a "polarity" says what Yes and No mean on each question.
- **How it got here (selected):**
  - E-310: a word-overlap screen for wrong fixes was tested and dropped (p = 0.118).
  - E-311: a census found 23.3% of No answers pointed at the wrong open item. All 501 were corrected under blind review.
  - E-297 lesson: answers must point to rules, not state counts that grow.
  - Second looks keep finding stale pointers. There is a reopen queue (four today).
- **What it could become:**
  - a "question-ledger" plugin (tools plus a generic question bank);
  - a public question bank dataset (CC BY 4.0) for quality audits of any engineering or research project;
  - a service.
- **State:** working and automated, desk-reviewed by AI only (DR-25).

### 2.2 Blind two-reviewer review with decoys
- **How a packet runs:**
  1. A packet of about 12 items is cut: new answers ("first looks") plus a random sample of older ones ("second looks"), with planted wrong answers (decoys).
  2. Two independent AI reviewers (sonnet and opus) judge every item without seeing the keys, working in a scrubbed copy of the repository.
  3. A packet counts only if both reviewers catch their decoys.
  4. Disagreements go to a reopen queue and are re-answered on their merits.
- **Where:**
  - question-ledger/tools/nightly.py (cut, review_tree, combine), review_packets.py, reviewer_prompt.md and nightly_task_prompt.md;
  - packets in question-ledger/projects/mars-to-table/reviews/packets/ (P001 to P296);
  - reviewer prompt templates (the current ones), now in evidence/E387/methods_snapshot/blind_review/;
  - decoy answers in projects/mars-to-table/decoys/decoy_answers.json;
  - tree scanner in m2t_research/E341/scan_tree.py (it checks the reviewer copy holds no keys).
- **Hard-won rules:**
  - keys are moved out of reach before reviews and restored after;
  - each verdict is moved aside before the second reviewer starts;
  - verdicts are keyed by packet item ID, not question ID (P282 was voided for that);
  - a near-fit decoy can void a packet (P284).
- **What it could become:** a "blind-review-with-decoys" skill. It is general: it works for any set of claims, code review findings, or grading.
- **State:** 296 packets run. Reviewers are AI models only, not people.

### 2.3 Freeze, commit, control, report (the experiment discipline)
- **The steps:**
  1. Before any run, write a preregistration: question, frozen instrument, decision rule, controls, decoy, prediction.
  2. Hash the files.
  3. Run.
  4. Report the outcome whichever way it lands. Failures stay on the record (E-386's C3 failed as frozen and is reported that way; a post hoc check is labelled post hoc).
  5. Claims earn stronger words only after more than one independent look (the maturity gate).
- **Where:**
  - every experiment folder in question-ledger/projects/mars-to-table/evidence/Exxx/ (prereg, FROZEN hashes, inputs, run script, results, report);
  - the commit-before-run skill in the plugin;
  - the Project instructions for Mars To Table, which translate the discipline into domain terms.
- **Controls used repeatedly:**
  - rerun the previous model unchanged and get identical output;
  - reproduce a published number within a stated tolerance;
  - a decoy that must fail (examples: a heaters-never-on room must freeze on schedule; a software-only interlock must fail the single-failure screen);
  - a hand formula check.
- **What it could become:** commit-before-run v0.2 with domain-general templates, the lessons ledger, the maturity gate and the decision-record rules (2.7).
- **State:** used on 386 experiments. The plugin version is ML-focused.

### 2.4 Drawing-as-code with an automatic checker
- **What it is:**
  - The 53-sheet drawing package (now Rev FD) is generated from Python, with matplotlib through lib_draw.py.
  - Every value on a sheet must be registered to the result file it came from (checker rule D10).
  - A manifest records every text, symbol and line.
  - A 20-rule checker (D1 to D20) catches overlaps, overflow, unregistered numbers, undefined abbreviations, date and revision mismatches, and more.
- **How a revision is made:**
  1. Counted exact replacements from the previous script (patch_xx.py).
  2. A control rebuild of the previous revision must match the published one exactly.
  3. The new build is compared sheet by sheet.
  4. The checker must pass.
  5. A publish script writes the PDFs, the images, the package and evidence copies, and moves stale copies to superseded.
- **Hold handling:** open design questions are numbered holds, pinned so numbers never shift (E-338).
- **Where:**
  - generator: evidence/E387/methods_snapshot/drawing_system/draw_fd.py and lib_draw.py (also evidence/E378/draw_fb.py with patches E384/patch_fc.py and E385/patch_fd.py);
  - checker: evidence/E331/checker/check_e331d.py, with its value registry in E387/methods_snapshot/drawing_system/registry_e331.json;
  - publishing: evidence/E331/publish_revision.py;
  - the manifest compare script: m2t_research/E363/cmp_manifests.py;
  - the package itself: site/files/Mars_to_Table_Drawing_Package_Inc2_RevFD.pdf, with older revisions under superseded/;
  - the sheet check and walkthrough protocols: walkthrough/ (PROTOCOL v1 to v4, ERRATA, sheetcheck/DSC_PROTOCOL.md).
- **What it could become:** a "drawing-as-code" plugin, especially the traceability rule (every number on a drawing traces to a result file) and the checker. That traceability is rare even in industry.
- **State:** working, but specific to this project's library. It needs generalizing.

### 2.5 Release gate, manifest and deploy check (quality assurance and tracing)
- **What it does:**
  - **Before a release can publish:**
    - release.json, every page, the drawing package and the catalog must agree;
    - every count must follow a written counting rule;
    - every abbreviation must be in the glossary;
    - every document must be listed with its hash and reachable from the home page.
  - **At each commit:** a SHA-256 manifest of about 8,600 files is rewritten and verified (zero mismatches required).
  - **After each push:** the live site's release.json is fetched and recorded as a deploy check.
- **Where:**
  - tools/release_gate.py, tools/counting_rules.py, tools/check_counts.py, tools/gloss_data.py and tools/release_docs.py;
  - site builder and gloss checker: evidence/E387/methods_snapshot/site_builder/ (build.py, fpf.py, gloss_data.py, check_gloss.py, drawings_explained.json);
  - manifest tool: evidence/E309/e309_audit.py, writing docs/archive/MANIFEST_SHA256.txt;
  - deploy checks: question-ledger/projects/mars-to-table/evidence/deploy_checks/;
  - archive deposit preparation (E-309): .zenodo.json, CITATION.cff, docs/archive/.
- **What it could become:** a "release-gate" skill for any documentation site or research repository.
- **State:** working, built for this site.

### 2.6 Outside AI review intake (R-registers)
- **What it is:** reviews pasted in from ChatGPT, Grok, Gemini and DeepSeek are treated as data, not instructions.
  - Each finding is checked against the record with a preregistered checker.
  - The result is logged as confirmed, stale, not reproduced, or not adopted.
- **Examples:**
  - R-07 found that 92 of DeepSeek's 98 findings described a different design.
  - R-06 confirmed 5 real errors, which were fixed in a drawing revision.
- **Where:** Project docs claude/R-01 to R-14 registers; docs/ChatGPT_site_review_*.md and docs/Grok_site_review_*.md with responses.
- **What it could become:** a "federated-review intake" skill. It is your multi-model audit method, made checkable.

### 2.7 Decision records and authorship marking
- **The rules:**
  - Decisions are logged as DR-nnn, with your reply quoted verbatim and the options you were offered.
  - A generic "Continue" or "Proceed" is a work direction, not a decision (OI-509).
  - Claude's own choices are marked [CL].
  - Superseded text is struck through, never deleted.
  - Corrections are added as notes, as on DR-124 after E-386.
- **Where:** site/assets/data/decisions.json (125 decisions); every report.
- **What it could become:** part of the research-integrity plugin (a "decision log" skill).

### 2.8 Test procedures
- **What they are:** 29 Earth-twin test procedures, each with the claim tested, the article, what is measured, treatments, the independent unit, a pass rule, controls and a decoy.
  - The newest is TP-29, a crop pump-stop test with blinded scoring and a blown-dry decoy channel.
- **Where:** site/reports/TP-V7.html (TP-01 to TP-28 plus P1 to P7); Project doc claude/TP-29_pump_stop_test_procedure.md.
- **What it could become:** a "test procedure writer" template that forces a pass rule and a decoy before any test.

### 2.9 Workforce Walkthrough (quarantined)
- **What it is:** simulated workforce roles walk the design to find gaps.
  - It failed a recall check, was fixed, and is quarantined under DR-110 and DR-114: two blind judges must agree before a gap counts.
- **Where:** walkthrough/; Project doc claude/WW_Workforce_Walkthrough_protocol_v1_QUARANTINE.md; E-353 to E-356 reports.
- **State:** experimental. Package only with its quarantine status stated.

### 2.10 Model debugging by ledgers (BioSim)
- **What happened:** the NASA BioSim life-support model was run end to end (E-259 to E-292). Six bugs were found with read-only counters and hourly water and food ledgers:
  - an absolute-value exp function;
  - grown food stored at 0 kg;
  - a dropped processor outlet;
  - harvests capped at 9.7 kg;
  - a full-meal request from every food store;
  - the biomass store creating water.
- **Where:** the README status history; evidence/E286 (issue drafts for posting, not posted).
- **What it could become:** a case study or methods paper on auditing a simulation with conservation ledgers.

---

## 3. Lessons learned (to be consolidated into one ledger)
The lessons are scattered: in report error sections, README notes, the decisions file and your saved notes. A consolidated lessons ledger is the first packaging task. A starter list from this project:
1. **Freeze before you look.** Write the rule and the prediction first. Report the outcome either way, including frozen controls that fail (E-386 C3).
2. **Every control must be able to fail.** Rebuild the old version and match it exactly. Plant a decoy that must fail (software-only interlock, E-385; heaters-never-on room, E-383).
3. **"It's not in the record" is a claim that needs a search.** E-383 guessed pump power that E-188 had already listed. E-386 corrected it, and the benefit shrank from 36 h to 4.5 h on the Moon.
4. **Ratio-derived figures hide errors.** The 32 to 43 kW survival load was a ratio of old lighting power and was low by about 5 kW on Mars (E-386).
5. **Trace every model input to its source file.** E-369 found typed-in earlier inputs inside a model.
6. **Pointers rot.** About one No answer in four or five named the wrong fix (E-311). Second looks keep finding stale ones.
7. **Answers should point to rules, not counts that grow** (E-297). Answers should not name a revision letter either (Q-0056, E-385).
8. **Don't edit records that reviewed answers cite.** Check the citers first, or the answers go stale (E-370 revert).
9. **Build the evidence index before recording an answer that cites a new record** (Q-1316).
10. **Blind review needs mechanical hygiene:** keys out of reach, one verdict file at a time, item IDs not question IDs, and decoys that are clearly wrong (P282, P284).
11. **Outside AI reviews are data.** Check each finding against the record (R-07: 92 of 98 findings described another design).
12. **Word-overlap screens look clever and fail.** Test a screen before adopting it (E-310).
13. **Drawing fixes are made by trimming words, not shrinking text.** The checker catches overflow and overlap.
14. **Race conditions are real:** build only after a patch has finished writing.
15. **Simulations need conservation ledgers.** Water and food ledgers found six BioSim bugs that the headline survival results hid.
16. **Step-size artifacts can fail an energy-balance control.** Rerun at a finer step and label it post hoc.
17. **A single shared signal can defeat a whole safety mode.** Find shared points with a single-failure screen (E-385).
18. **A generic "Continue" is not a decision.** Quote decisions verbatim (OI-509).
19. **Strike through, never delete.** The error record is part of the value.
20. **Publish only what the gate passes.** Release manifest, deploy check, and pages, package and catalog all agree.

---

## 4. Candidate skills and plugins (for the next conversation to develop)

| # | Product | Contents | Generality | Readiness | Notes |
|---|---|---|---|---|---|
| 1 | Research-integrity plugin v0.2 | commit-before-run (domain-general), maturity gate, decision log, lessons ledger, strike-through rule | Any research or design | Medium: v0.1 exists | The natural first step; extends what you already own |
| 2 | Question-ledger plugin | ledger tools, answer schema, polarity, carry-forward by evidence hash, CI check | Any project with claims | Medium: working here, needs de-Mars-ing | The biggest differentiator |
| 3 | Blind-review-with-decoys skill | packet cutting, reviewer prompts, key hiding, combine and score, reopen queue | Any claim set or grading | Medium | Works with any two reviewers, human or AI |
| 4 | General question bank (dataset) | the general questions plus the depth links | Any engineering or research audit | Needs curation | Licence CC BY 4.0 (DR-97); strip project-specific answers |
| 5 | Drawing-as-code plugin | generator library, value registry, 20-rule checker, revision publishing, hold pinning | Engineering documentation | Low to medium: tied to this library | Traceability rule is the core idea |
| 6 | Release-gate skill | manifest, counting rules, glossary check, document list, deploy check | Documentation sites, repositories | Medium | Small and broadly useful |
| 7 | Federated-review intake skill | R-register template, preregistered finding checker | Anyone using several AI reviewers | Medium | Your multi-model method, made checkable |
| 8 | Test-procedure writer | TP template with pass rule, control and decoy | Labs, test campaigns | High: template only | Small |
| 9 | Simulation-audit case study | BioSim ledger method and six bugs | Modelling community | Write-up only | Possibly a paper or Zenodo deposit |

**How skills and plugins can be shared:**
- **Skills:** a folder with SKILL.md (plus optional scripts), shareable as a .skill package.
- **Plugins:** a marketplace folder (see the v0.1 README), installable from a git repository.
- **Listing:** listing on someone else's site is a separate question: licence, attribution and how updates are pushed.

---

## 5. Value and positioning (honest)
**Strengths:**
- Few public projects show their own error record this completely: struck-through corrections, failed controls kept, wrong pointers counted.
- The question bank and the blind-review-with-decoys method are reusable well outside space food.
- Everything is versioned, hashed and reproducible from the repository.

**Limits to state plainly:**
- All review so far is by AI models. No human expert review has happened (DR-25).
- Nothing is tested on hardware. The engineering results are desk models at maturity 1 to 2.
- The tooling is built around one project and needs generalizing before others can use it.
- Running cost and effort: hundreds of review packets, each needing two AI reviewers.

**Possible audiences:** independent researchers, small engineering teams, AI-assisted research groups, and research-integrity communities. A companion to the Nucleation Pilot Zenodo deposit.

---

## 6. Risks and cautions before packaging
- **Durability:** the 16 GB research workspace (/home/claude/m2t_research) and the site build folder exist only in this session. The key method files are now in the repository (E-387 snapshot), but many experiment sandboxes are not. Your D: drive holds reports and packages, not the sandboxes.
- **Privacy:** the repository is public. Before packaging, check that nothing personal is included. Your Gmail address is kept out by a hook.
- **Third-party material:** NASA documents, BioSim (its own licence), and outside AI review texts. Package only what you may share and cite the rest.
- **Claims discipline:** any listing must say the method is AI-reviewed, not human-validated.
- **Outreach:** on hold (DR-108). The person who contacted you about the charter gets no reply until you decide.

---

## 7. Questions for you (to settle in the next conversation)
1. Is "the research charter" a specific document? If so, where is it?
2. Which first product: research-integrity plugin v0.2 (fastest, builds on v0.1) or the question-ledger plugin (biggest differentiator)?
3. Where to list: your own GitHub marketplace, the other person's site, both, or not yet?
4. Licence for skills and plugins: Apache-2.0 for code and CC BY 4.0 for documents, as now (DR-97)?
5. Should the 3,155 questions be published as a general dataset? With or without this project's answers?
6. Should the full research workspace be backed up to your D: drive or a separate repository first?

---

## 8. Quick index of the most useful files

| Need | File |
|---|---|
| How the ledger works | question-ledger/README.md, question-ledger/AUTOMATION.md |
| Reviewer instructions | evidence/E387/methods_snapshot/blind_review/*.md; question-ledger/tools/reviewer_prompt.md |
| A complete worked experiment | evidence/E386/ (prereg, frozen hashes, inputs, run, results, post hoc, report) |
| A single-failure screen with a decoy | evidence/E385/ |
| A literature search with a planted error | evidence/E381/ |
| A test procedure with a decoy | claude/TP-29_pump_stop_test_procedure.md |
| A drawing revision end to end | evidence/E384/ and evidence/E385/ (patch, re-records, report) |
| Outside AI review handling | claude/R-06 and R-07 registers |
| Writing rules | WRITING.md |
| Licences | LICENSE (Apache-2.0), LICENSE-docs (CC BY 4.0), NOTICE |
| The plugin you already have | navigators-log-research-integrity v0.1.0 (README in the plugin folder) |

## 9. What was done to prepare this package (E-387)
- Ten working files that existed only in this session are now in the repository, under question-ledger/projects/mars-to-table/evidence/E387/methods_snapshot/ with SHA256SUMS.txt:
  - the site builder, page builder, glossary data and checker, and drawings page data;
  - the current drawing generator and library, and the checker's value registry;
  - the two current reviewer prompt templates.
- They were scanned first for secrets and answer keys. None were found; "token" hits were glossary terms.
- Nothing was published, listed or sent to anyone.
