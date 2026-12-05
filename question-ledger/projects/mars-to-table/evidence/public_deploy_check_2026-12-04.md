# Public deploy check, 2026-12-04

AI safety gate not passed; human review required (DR-25). Recorded by Claude [CL].

A one-time manual comparison of the public site with the repository. It is not part of the release gate.

- **First fetch.** https://feeding-potential-futures.netlify.app/release.json returned release E-264 (264 records). That was a stale cached copy, not the live deploy.
- **What Netlify showed.** The project feeding-potential-futures had its current deploy 6b1395db91859633cc435067, state ready, built from commit 1ef2d8c (published 2026-12-05 04:41 UTC).
- **Second fetch.** The deploy's own address, https://6b1395db91859633cc435067--feeding-potential-futures.netlify.app/release.json, returned release 2026-12-04-RevEA-E-292, latest_experiment E-292, experiment_records 292, catalog_sha256 f6323a0cf0a5404cdc3c7a8ba08f52aa1dd0555c2c92368baa9fb04eec286617, built_utc 2026-12-05T04:35:07Z.
- **Repository at commit 1ef2d8c.** site/release.json had the same release, count and catalog hash, and site/assets/data/catalog.json hashed to the same value.
- **Conclusion.** At that commit, the public deploy matched the repository manifest.
- **Limits.**
  - Later commits change the catalog and manifest; each release would need its own check.
  - A cached public URL can show an older release.
  - The release gate (tools/release_gate.py) checks only the built site before it is copied to the repository.
