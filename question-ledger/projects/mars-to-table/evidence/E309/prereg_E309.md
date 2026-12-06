# E-309 preregistration: Zenodo deposit package, documented in depth, with a tested reproducibility inventory

Date: 2026-12-06. Decision: Christopher, 2026-12-06: "We should do zenodo documentation in depth" (R-08 D3, recommended by Claude [CL]). AI safety gate not yet passed; human review required (DR-25).

## What is built
.zenodo.json and CITATION.cff at the repository root; docs/archive/ holding an archive guide (README_ARCHIVE.md), a reproducibility inventory, a SHA-256 manifest of every tracked file, and the audit tool. Minting the DOI is not part of this experiment: it needs Christopher to switch the repository on in Zenodo and publish a GitHub release, and a DOI cannot be withdrawn, so it waits for his explicit yes.

## Instrument (frozen before any audit output exists)
e309_audit.py: hashaudit, rerun, manifest and verify modes, as its header states.

## Decision rules
- Z1: .zenodo.json parses and has title, upload_type, description, creators (name and ORCID), license cc-by-4.0, at least 5 keywords, related identifiers for the repository and the site, and a version equal to the release name. No email address in it.
- Z2: CITATION.cff passes cffconvert validation.
- Z3: the manifest covers every tracked file except itself, and verify finds no mismatch. Decoy: verify against a copy of the manifest with one hash altered must report exactly one bad file.
- Z4 (hash-file audit): of the files listed in the evidence folders' FROZEN_HASHES files that are present in the archive, at least 95% re-hash to the recorded value. Every mismatch is listed. Listed files that are absent are counted and reported as "not archived", not as failures of Z4.
- Z5 (clean rerun): for evidence folders E290 to E308 that keep a results_*.json, every top-level script except eval, posthoc, check, build, draw and mk scripts is run with no arguments, with python3 -I, in an empty temporary copy of that folder's top-level files (results files withheld). A script reproduces if it exits 0 and every results file it writes is byte-identical or JSON-equal to the archived one. Pass mark: at least 50% of attempted scripts reproduce [CL]. Every failure is listed with its reason.
- Z6 (privacy and secrets): no email address in the archive guide, the inventory, .zenodo.json or CITATION.cff; no unreleased review-key file is tracked in git; no tracked file contains a private-key block.
- Z7: the archive guide has these sections: what this is; status and limits; how the record is organised; identifiers; integrity methods; how to verify; how to reproduce; what is not in the archive; licence and citation; versions; AI involvement; contact. It carries the gate line.

## Report either way
All results are published in E-309. A clean rerun by the same AI is an internal repetition, not an independent reproduction (Q-0263), so no reproducibility claim earns stronger words from Z5.
