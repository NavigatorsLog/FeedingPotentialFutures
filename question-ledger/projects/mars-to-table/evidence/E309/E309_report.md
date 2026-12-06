# E-309 report: Zenodo deposit package, documented in depth, with a tested reproducibility inventory

AI safety gate not yet passed; human review required (DR-25). Claude [CL], 2026-12-06, on Christopher's decision "We should do zenodo documentation in depth" (R-08 D3). Preregistration hashed before any audit output existed (prereg_E309.md dd0dcc77).

**Verdict: PARTIAL.** The deposit package is complete and checks out. The clean rerun test failed its pass mark, and that failure is the most useful result here.

## Plain-language summary

- **Ready for Zenodo:**
  - .zenodo.json and CITATION.cff, which tell Zenodo and GitHub how to describe and cite the work.
  - An archive guide (docs/archive/README_ARCHIVE.md) explaining what the record holds, how to read it, how to check it, and what is missing.
  - A SHA-256 manifest of every file, plus a tool to verify it.
  - A reproducibility inventory listing every evidence folder.
- **Not done yet: minting the DOI.** Christopher has to switch the repository on in his Zenodo account and publish a GitHub release. A DOI cannot be withdrawn, so that waits for his yes.
- **Files are intact:** every one of the 296 archived files named in the experiments' hash files still matches its recorded hash. Another 97 listed files are not in the archive.
- **Rerunning is the weak spot:** only 2 of 10 recent scripts reran cleanly from the archive (E-306 and E-307's ranking).
  - Three need the BioSim simulation program, which is not archived.
  - Two need command-line arguments that nobody recorded.
  - Fix adopted: every evidence folder now gets a RUN.md with exact commands (done for E-306 to E-309).

## Rules

| Rule | Result |
|---|---|
| Z1 .zenodo.json complete (title, type, description, creator with ORCID, CC BY 4.0, 11 keywords, repository and site links, version = release name), no email | PASS |
| Z2 CITATION.cff valid (cffconvert, schema 1.2.0) | PASS |
| Z3 manifest covers every tracked file and verifies; decoy (one altered hash) caught | PASS: the final manifest, made after every other file of the release, verifies with no mismatch, and the decoy copy reports exactly one bad file (z3.txt) |
| Z4 at least 95% of present hash-listed files match | PASS: 296 of 296 match, 0 mismatched; 97 listed files absent (not archived) |
| Z5 at least 50% of clean reruns (E290 to E308) reproduce | **FAIL**: 2 of 10 |
| Z6 no email in the archive files, no unreleased review keys, no private-key blocks | PASS |
| Z7 archive guide has all 12 sections and the gate line | PASS |

## Z5 in detail

| Folder | Script | Outcome |
|---|---|---|
| E306 | e306_cooker.py | Reproduced byte for byte |
| E307 | e307_rank.py | Reproduced byte for byte |
| E307 | e307_features.py | Needs two arguments; not recorded until now |
| E294 | classify_e294.py | Needs three arguments; never recorded |
| E290, E291, E292 | run_e29x.py | Needs the BioSim simulation server (Java program and package), which is not archived |
| E290, E291, E292 | server.py | A support module, not a runnable script; my rule swept it in (an artefact, disclosed) |

Leaving out the three support modules, 2 of 7 real scripts reproduced. Post-hoc check A1 (written after seeing the results, disclosed) reran E-290 to E-292 with whole folders, subfolders included. Nothing changed: the missing piece is the BioSim server, not a file in the folder.

## What this changes

- **RUN.md is now standard.** Every new evidence folder records the exact commands that produced its results. This is the cheapest fix for the "arguments not recorded" failure.
- **OI-282 (reproducibility in the repository) narrows** but stays open:
  - most scripts from before about E-232 are not in the repository;
  - the BioSim program is not archived;
  - nothing has been rerun by another person.

## Ledger

- Q-1695 (reproduce a result from the archived materials): still No. Two recent results do rerun cleanly from the archive, but most do not, and nobody else has tried.
- Q-0629 (source code in version control): still No. Scripts for the later experiments (141 in the evidence folders) are in the repository; most earlier scripts are not.

## Files

prereg_E309.md, e309_audit.py, FROZEN_HASHES_E309.txt, hashaudit.json, rerun.json, posthoc_E309.py, posthoc_E309.json, check_z1267.py, check_z1267.txt, gen_inventory.py, RUN.md. In the repository: .zenodo.json, CITATION.cff, docs/archive/ (README_ARCHIVE.md, REPRODUCIBILITY_INVENTORY.md, reproducibility_inventory.json, MANIFEST_SHA256.txt, archive_tool.py).
