# Feeding Potential Futures: archive guide

**AI safety gate not yet passed; human review required (DR-25).** This is a concept, not for construction. Nothing in this archive has been tested on hardware: every result is a desk result, analytically addressed and physically unverified.

This guide describes the archived copy of the Feeding Potential Futures repository deposited on Zenodo. It explains what the record holds, how it is organised, how to check that nothing has changed, and how far a reader can rerun the work from the archive alone. Written by Claude [CL] for Christopher Blake Head, 2026-12-06 (E-309); counts updated for the first deposit, release ~~2026-12-06-RevEG-E-311~~ 2026-12-06-RevEG-E-312.

## 1. What this is

Feeding Potential Futures is a preliminary design for a crop and food system that grows about half the calories for a crew of 15, for 500 sols (513.75 days) on Mars and the same length on the Moon, to be tested first in an Earth twin in Fresno, California. It began as the Mars to Table project of Navigator's Log R&D. Lead: Christopher Blake Head (ORCID 0009-0004-2308-6051).

The archive is the whole public repository at one release. It contains:

- the public website as static pages (`site/`);
- a 53-sheet drawing package (Rev EG) and every superseded package;
- ~~309 numbered experiment records (E-001 to E-309; E-309 is this archive's own record), each reported pass, fail or partial;~~ ~~311 numbered experiment records (E-001 to E-311)~~ 312 numbered experiment records (E-001 to E-312; E-309 is this archive's own record), each reported pass, fail, partial or census;
- ~~98 decision records (DR-01 to DR-98) and 343 open items (OI-1 to OI-343);~~ 99 decision records (DR-01 to DR-99) and ~~403~~ 409 catalogued open items (OI-1 to OI-409);
- a question ledger of 3,155 validation questions, each answered Yes, No or N/A with its evidence, a named fix for every No, and a blind AI review of every answer;
- the evidence folders, scripts, frozen inputs and hash files kept for the later experiments;
- external review registers (R-01 to R-08), test procedures, and the scope statement.

## 2. Status and limits

- **Not reviewed by people.** Every review so far was done by AI. People must review the designs and the process before any use (DR-25).
- **Not tested.** No hardware has been built or tested. The written test procedures (TP-01 to TP-28, P1 to P7) have not been run.
- **Concept, not for construction.** Drawings carry that note on every sheet.
- **Maturity.** Claims are rated 1 Asserted, 2 Sourced, 3 Recomputed, 4 Independently re-derived, 5 Stress-tested. No claim is called validated; that word is kept for a result checked against measured data (E-225, OI-272).
- **Counts are not evidence.** The number of records shows effort, not correctness.

## 3. How the record is organised

| Path | What it holds |
|---|---|
| `site/` | The website. `site/index.html` is the home page. `site/assets/data/` holds the catalog (`catalog.json`: every experiment and open item), decisions (`decisions.json`) and the question data. |
| `site/drawings/`, `site/files/` | Sheet PDFs and images; the current drawing package; `files/superseded/` keeps every earlier package. |
| `site/reports/` | Experiment reports, review registers, test procedures (TP-V7), the scope statement (SCOPE-1). |
| `evidence/` | Evidence folders for experiments from about E-232 on: preregistrations, scripts, frozen inputs, results, hash files; and `deploy_checks/`, one record per release showing the live site matched the commit. |
| `question-ledger/` | The ledger tool (`tools/`), the questions (`ledger/questions.jsonl`) and the project's answers (`projects/mars-to-table/answers/`, one file per question with its full history), review packets, and evidence folders for later experiments. |
| `superseded/` | Superseded pages and files, kept rather than deleted. |
| `tools/` | Site tools, including the release gate and glossary check. |
| `docs/archive/` | This guide, the reproducibility inventory, the SHA-256 manifest and the archive tool. |

## 4. Identifiers

| Prefix | Meaning |
|---|---|
| E-nnn | Experiment (desk study, check or change), reported pass, fail or partial |
| DR-nn | Decision record; says who decided and on what basis |
| OI-nnn | Open item: known work not yet done |
| Q-nnnn, CQ-nn, AQ-nnnn | Question-ledger questions |
| R-nn, Rnn-nn | External review register and its entries |
| TP-nn, Pn | Written test procedures (not yet run) |
| HOLD nnn, OH-nn | A hold on a drawing; an occupancy hold (no one may occupy the space until it clears) |
| D-nnn, Rev XX | Drawing sheet; drawing package revision |
| P-nnn (review) | Blind review packet |
| [CL] | A choice made by Claude, the AI working with Christopher, not by him |

The site's glossary page (`site/glossary.html`) defines every prefix and abbreviation used.

## 5. Integrity methods

The project works falsification-first. The methods below apply to the later experiments (the evidence folders in this archive start at about E-232) and to every ledger answer.

- **Freeze, then run.** Each experiment's preregistration, instrument (script or rubric) and decision rules are written and hashed (SHA-256) before any result is read. The hash file is kept with the evidence.
- **Rules written in advance.** "I'll count this a pass if ___" is fixed before the run. A failed rule is reported as failed; a later check written after seeing results is labelled post-hoc and shown beside the frozen result, never instead of it.
- **Controls and decoys.** Each experiment carries a fair comparison, and a planted decoy (a wrong value, a fake procedure, a broken link) that the check must catch. A check that misses its decoy is void.
- **Report either way.** Every result is published: pass, fail or partial.
- **Strike-through, not deletion.** Superseded text stays visible with a line through it.
- **Blind review of the ledger.** Every changed answer goes to two independent AI reviewers who see the evidence but not the expected verdict. Each packet hides a planted wrong answer; a reviewer who misses it is not counted. Each packet also re-checks a random sample of older answers, and disagreements send answers back to be redone.
- **Release gate.** Each release must pass automatic checks (counts match, every card has a title, every term is in the glossary, gate wording present) before publishing, and a deploy check after.

## 6. How to verify this archive

`docs/archive/MANIFEST_SHA256.txt` lists the SHA-256 hash of every tracked file in this release. To check a downloaded copy:

```
python3 docs/archive/archive_tool.py verify . docs/archive/MANIFEST_SHA256.txt
```

It prints the number of files checked and any that differ. Each experiment's own `FROZEN_HASHES*.txt` file can be checked the same way with `sha256sum -c` from inside its folder.

## 7. How to reproduce results

See `docs/archive/REPRODUCIBILITY_INVENTORY.md`. In short, as tested in E-309:

- All 296 archived files named in the experiments' hash files still match their recorded hashes. Another 97 listed files are not in the archive: mostly inputs kept in other experiment folders or off the repository, and the BioSim simulation program.
- Of 10 scripts tried in clean copies (experiments E-290 to E-308), 2 regenerated their results byte for byte (E-306, E-307's ranking). Three need the BioSim simulation server, which is not archived; two need command-line arguments the archive did not record; three were support modules, not runnable scripts.
- From E-306 on, each evidence folder gets a `RUN.md` with the exact commands.

A rerun by the same AI is an internal repetition, not an independent reproduction. The project counts as reproduced only what another person reruns (Q-0263).

## 8. What is not in the archive

- Scripts, frozen inputs and hash files for most experiments before about E-232 live on Christopher's drives, not in the repository (OI-282).
- The BioSim simulation program (Java) and the project's BioSim package used by E-259 to E-292.
- Report pages for E-056 and E-087 to E-130 were recorded missing (E-227); the Rev DZ drawing build inputs were lost (OI-314).
- Review answer keys for open packets are kept outside the repository by design; keys are released only after scoring.
- No measured data exists yet: there is nothing physical to archive.

## 9. Licence and citation

- Documents, drawings, drawing packages, reports, menus, data and site text: CC BY 4.0 (`LICENSE-docs`).
- Scripts, generators, checkers and tools: Apache License 2.0 (`LICENSE`, `NOTICE`).
- No patents are claimed (DR-08, DR-13, DR-97).

Cite the Zenodo record ~~(its DOI is shown on the record page)~~: concept DOI https://doi.org/10.5281/zenodo.24902672 (always the newest version); this version, release 2026-12-06-RevEG-E-312, is https://doi.org/10.5281/zenodo.24902673. Or use `CITATION.cff` at the repository root. Suggested credit: "Feeding Potential Futures, Christopher Blake Head, Navigator's Log R&D (CC BY 4.0)".

## 10. Versions

Each published release can become a new version of the same Zenodo record. The concept DOI always points to the newest version; each version DOI points to one fixed copy. Release names follow the pattern `date-RevXX-E-nnn` (for example 2026-12-06-RevEG-E-309), and the README in `question-ledger/` lists every release, with superseded names struck through.

## 11. AI involvement

Most analysis, drawings, writing and checking in this record were produced by Claude (Anthropic), working under Christopher Blake Head's direction and decisions. Choices that came from Claude, not from Christopher, are marked [CL]. Every review in the record is an AI review unless a human reviewer is named; none is named yet.

## 12. Contact

Open an issue on the public repository, github.com/NavigatorsLog/FeedingPotentialFutures, or see Christopher's site, chnavigator.netlify.app (DR-98). Website: feeding-potential-futures.netlify.app.
