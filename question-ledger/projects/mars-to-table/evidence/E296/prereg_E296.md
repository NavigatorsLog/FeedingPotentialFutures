# E-296 preregistration: compare each release with the public deploy (OI-274 part; ledger Q-1718)

AI safety gate not passed; human review required (DR-25). Claude [CL], 2026-12-05. Hashed before any comparison was run.

**Question.** Does the public site serve this release's manifest?

**Instrument (fixed now).** Three checks, run after each push. Each result is written to a deploy check file, evidence/deploy_checks/<release>.md.

- **K1 deploy record.** The Netlify production deploy reported as current for site c25b02a0 must have:
  - state ready and context production;
  - commit_ref equal to the repository commit that passed the ledger check and release gate;
  - no build command (netlify.toml publishes site/ as committed).
- **K2 public manifest.** release.json is fetched from the deploy's own permalink, which bypasses the cached main address. Its release, built_utc and catalog_sha256 must equal the repository's site/release.json.
- **K3 sample pages.** Five HTML documents drawn from the manifest (seed 296, sample_E296.json, drawn before this file was hashed) are fetched from the permalink. The page title of each must equal the repository's.

Fetches go through WebFetch, because this workspace's shell cannot reach the public site. The fetch results are copied into the deploy check file.

**Control.** The same three checks are run against the 2026-12-04 deploy (6b1395db91859633cc435067, commit 1ef2d8c), expecting today's release. K1 and K2 must fail: wrong commit, and release E-292 instead of E-295. The control also fetches glossary.html, which did not exist then: it must be missing or different.

**Decision rule.**
- **Yes:** if K1 to K3 pass for release 2026-12-05-RevEA-E-295, the control fails as required, and the release procedure (question-ledger README) lists the deploy check as a step whose file must exist for each release, then Q-1718 can be answered Yes for this release. The basis must say the check is run per release by a recorded procedure, not by an automatic script.
- **No:** otherwise.

**Known limits, stated in advance.**
- K3 compares titles, not bytes.
- K1 trusts Netlify's record that it published the committed folder.
- No script can fetch public bytes from this workspace.

## Amendment A1 (2026-12-05, after the E-295 checks and before any check of a later release)

- **The problem.** A deploy check file can be committed only after the release it records has been pushed. Committing that file makes a new commit and a new deploy.
- **K1 now also passes when** the deploy's commit is a later commit that changes no file under site/, shown by `git diff --stat <release commit> <deploy commit> -- site` returning nothing.
- **Unchanged.** K2 and K3 are unchanged, because the site files are identical.
