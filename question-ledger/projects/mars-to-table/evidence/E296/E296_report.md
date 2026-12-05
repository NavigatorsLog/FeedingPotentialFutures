# E-296 report: each release is now checked against the public site, and release E-295 matches (OI-274 part)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-05.

- **Frozen before any comparison:** the preregistration and the page sample (FROZEN_HASHES_E296.txt: prereg 998769b6, sample_E296.json 6ef6dda0).
- **Amendment A1:** a commit that only records a deploy check also counts. It was added after the E-295 checks and before any later release was checked.

**Verdict: PASS.** For release 2026-12-05-RevEA-E-295:
- the public deploy was built from the release commit;
- its manifest equals the repository's;
- five sampled pages have the same titles.

The control (yesterday's deploy) failed every check, as required. The check is now a written step in the release procedure, with one record file per release.

## In plain words

- **The question.** Is the public website the same as the release in the repository? Before today this had been checked once, by hand, and the result was not part of any release.
- **The three checks.**
  - **K1.** Netlify's own record says the live site was built from exactly the commit that passed our checks.
  - **K2.** The live site's release record, fetched from an address that cannot be cached, has the same release name, build time and catalog fingerprint as the repository's.
  - **K3.** Five pages picked at random beforehand have the same titles.
- **The control.** Run against yesterday's deploy, all three checks fail, as they should.
- **Not automatic.** This workspace cannot fetch the website from a program, so the check is a recorded step done after each push, not a script. A release with no record file has not been checked.

## Instrument

| Check | Source | Rule |
|---|---|---|
| K1 | Netlify API, site c25b02a0, current production deploy | ready; production; commit equals the pushed commit (A1: or a later commit changing nothing under site/); site/ published with no build command |
| K2 | release.json from the deploy permalink (WebFetch) | release, built_utc, catalog_sha256 equal the repository |
| K3 | 5 HTML pages, seed 296, drawn before freezing | page titles equal the repository |

## Decision rule (preregistered)

**Yes for Q-1718** if all of these hold:
- K1 to K3 pass for release E-295;
- the control fails as required;
- the release procedure lists the deploy check as a required step, with a record file per release.

The basis must say the check is per release and recorded, not automatic.

## Results

| Check | Release E-295 (deploy 6b146222, commit 13e998f) | Control: deploy 6b1395db, commit 1ef2d8c |
|---|---|---|
| K1 | Pass: commit equals the release commit; ready, production | Fails as required: commit differs |
| K2 | Pass: release, built_utc, catalog_sha256 and latest_experiment all equal | Fails as required: release E-292 |
| K3 | Pass: 4 titles equal; 1 long title (149 characters) matched at both ends, read in two parts | glossary.html missing (client error), as required |

The full record is in evidence/deploy_checks/2026-12-05-RevEA-E-295.md.

## Limits (reported, not deciding)

- **K3 is not byte-level.** It compares titles, not bytes.
- **Fetch tool limits.** The fetch tool is a model reading the page. It would not quote the long E-209 title whole, and it miscounted its length (151 against 149).
- **K1 trusts Netlify.** It relies on Netlify's record that it published the committed folder unchanged.
- **One release behind.** Each release is checked after it is pushed, so the release that records an answer is checked one step later. This release's own check (E-296) is filed after its push.
- **Maturity 1.** One release checked under the new procedure.

## Effect on records

- **Q-1718** ("Does the manifest match the public site?") can be re-answered Yes, under the stated basis.
- **OI-274:** the public deploy comparison is done as a recorded procedure. Still open: the counting rule, the release diff, the impact list and the manifest bases.
