# E-295 preregistration: every included document identified in the release (OI-274 part; ledger Q-1225)

AI safety gate not passed; human review required (DR-25). Claude [CL], 2026-12-05. Hashed before the gate change was run on the site.

**Question.** Does the release identify every document it includes, and can a reader reach each one?

**What "included document" means.** Every file served from site/, except:
- the machine files robots.txt, sitemap.xml, _headers and _redirects, and the release.json manifest itself;
- assets used to draw pages: assets/*.css, *.js, fonts and images (an image is part of the page that shows it).

That leaves HTML pages, report pages, everything under files/ (superseded files included), and data files under assets/data/.

**Instrument.** tools/release_gate.py gains two checks, written now and hashed here:
- **D1 manifest.** release.json lists every included document with its path, size and sha256. Listed and present files must match exactly in both directions.
- **D2 reachable.** A crawl from index.html that follows every internal href (pages, files and data links) reaches every included document. A document that is not reached fails the gate and is named.

**Decision rule.**
- **Yes:** if, after the fixes, the gate passes with D1 and D2 on the built site, and both controls fail as required, Q-1225 can be answered Yes.
- **No:** otherwise, and the unreached documents are listed.

**Controls (each in a copy of the built site).**
- **C1:** an orphan page, orphan_e295.html, is added and linked nowhere. D2 must fail and name it.
- **C2:** one listed file's bytes are changed after the manifest is written. D1 must fail when the manifest is re-checked by verify_manifest.

**Expected before fixes (prediction).** D2 fails on the report pages the library does not index (MVR-1, MVR-2, HZ-A1, P0-REVIEW-1, TP-V1 to V5, R-05-loop) and possibly others.

## Amendment A1 (2026-12-05, after the prediction run and before any fix or decision run)

- **The flaw.** The frozen crawler counted a link to a folder (files/superseded/) as reaching every file in that folder. Netlify serves no folder listings: the live URL returned an error when fetched. So that rule would have passed 73 superseded files a reader cannot reach.
- **The change.** A folder link now reaches only the folder's index.html.
- **Why it is honest.** The change makes the check stricter. It was made before any fix and before the decision run. The prediction run used the original rule and found 14 unreached report pages.
