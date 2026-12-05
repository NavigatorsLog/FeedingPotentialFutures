# E-295 report: every included document is now listed in the release and reachable from the home page (OI-274 part)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-05.

- **Frozen before running:** the preregistration and the document checks (FROZEN_HASHES_E295.txt: prereg 6a030c5e, release_docs.py 2fa4b0f7).
- **Amendment A1:** made after the prediction run and before any fix or decision run (prereg 02aa9120, release_docs_A1.py 66c73ee5).

**Verdict: PASS.** The release gate now lists all 442 included documents in release.json with size and sha256. A crawl from the home page reaches every one, and both controls failed as required.

## In plain words

- **Before.** The release record named only two files: the drawing package and the catalog.
  - 14 report pages had no link anywhere on the site: 2 decision records, 3 review registers, 5 test-procedure versions, the hazard addendum, 2 validation registers and the human safety packet.
  - 73 superseded files sat behind a folder link. The live site cannot show a folder, so the link failed when fetched.
- **Now.** The release record lists every page, report, file and data file with its fingerprint.
  - The site map gained an "Other reports and registers" section.
  - The superseded folder has its own index page.
  - The release gate fails if any document is ever unlisted or unreachable again.
- **One more fix.** The site map said its report list held decision records, registers and test procedures, but it listed only experiment reports. That sentence is struck through and corrected.

## Instrument

tools/release_docs.py, called by tools/release_gate.py on every build, runs two checks:
- **D1:** every included document is listed in release.json with path, size and sha256, matched exactly both ways. verify_manifest re-checks the fingerprints later.
- **D2:** a crawl from index.html along every internal link reaches every included document.

"Included" means every file served from site/ except the machine files (robots.txt, sitemap.xml, _headers, _redirects, release.json) and page assets (CSS, scripts, fonts, images).

## Amendment A1

- **The flaw.** The frozen crawler counted a link to a folder as reaching every file in it. Netlify serves no folder listings: the live files/superseded/ URL failed when fetched.
- **The change.** A1 counts a folder link as reaching only the folder's index.html. That makes the check stricter.
- **Prediction run.** It used the original rule and found the 14 unlinked report pages. The prediction named 10 of them; it missed DR-84, DR-85, R-01, R-03, R-04 and TP-V7, and wrongly expected R-05-loop and TP-V5 to be unlinked.
- **After A1.** 73 superseded files were added to the unreached list.

## Decision rule (preregistered)

**Yes for Q-1225** if, after the fixes, the gate passes D1 and D2 on the built site and both controls fail as required.

## Controls

| Control | Required | Result |
|---|---|---|
| C1: orphan page added, linked nowhere | D2 fails and names it | "orphan_e295.html is not reachable". Pass |
| C2: a listed file changed after the manifest was written | D1 fails | "Master_validation_register_v1.csv changed since the manifest was written". Pass |

## Results

| Stage | Unreached | Notes |
|---|---|---|
| Before fixes, original rule | 14 report pages | |
| Before fixes, A1 rule | 87 | 14 report pages and 73 superseded files |
| After fixes (decision run) | 0 | 442 documents listed |

The 442 documents are:
- 266 report pages;
- 87 files, the superseded ones included;
- 52 drawing sheet PDFs;
- 26 top-level pages;
- 11 data files.

## Limits (reported, not deciding)

- **Repository only.** D1 and D2 run on the built site in the repository. Whether the public deploy matches it is still checked only by hand (Q-1718, OI-274).
- **Images not listed.** Images are treated as parts of the pages that show them, so they are not listed one by one.
- **OI-274 is not closed.** This addresses its document-list part only. Still open:
  - a written counting rule for every public count;
  - a generated diff between releases;
  - an impact list when an assumption changes;
  - manifest fields for crop model, area and mission basis.
- **Maturity 1.** One desk build.

## Effect on records

- **Q-1225** ("Are all included documents identified?") can be re-answered Yes.
- **OI-274:** the document-list part is done; the rest stays open.

## Note (same day)

- **Glossary.** Linking the 14 pages exposed a new prefix, MVR- (master validation register pages). The glossary check (E-293) flagged it, it was defined, and the check passes.
- **Not yet in the gate.** The glossary check is not part of the release gate, so a new abbreviation is caught only when I run it. Adding it to the gate is a candidate for the rest of OI-274.

## Addendum A2 (same day, after blind review P134): the repository copy held six files the build did not

- **What the reviewers found.** Both blind reviewers found six superseded drawing packages (Rev BL to Rev BQ) in the repository's site folder that were missing from the build folder. So they were not in release.json and not linked. The gate had checked only the build folder. My Yes on Q-1225 was therefore wrong for the repository, and it was sent back.
- **Fix: the files.** Nothing was deleted. The six files were copied back into the build, so the superseded index now lists all 79 superseded files. release.json now lists 449 documents: the six restored files and this report page itself were added.
- **Fix: the publish step.** The site sync now lists any file in the repository that the build lacks, and runs the manifest check (verify_manifest) on the repository copy itself. It reads PASS.
- **Still unknown.** Why the build folder lost these six files.
