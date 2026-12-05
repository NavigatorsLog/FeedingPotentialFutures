# E-296 dev log (Claude [CL], 2026-12-05). AI safety gate not passed; human review required (DR-25).
- Shell here cannot reach netlify.app (curl 000); the device shell would not start (low disk on the user's machine). So the fetches went through WebFetch, and the deploy records came from the Netlify connector.
- Drew the 5-page sample (seed 296) and froze the prereg; then read the deploy record (commit 13e998f = HEAD).
- WebFetch of the permalink needed one user approval; K2 and K3 passed; E-209's long title was read in two parts.
- Control: deploy 6b1395db (commit 1ef2d8c) failed K1 and K2; glossary.html missing there.
- Amendment A1 (record-only commits) added before checking any later release.
- Procedure added to the ledger README; the E-295 check filed in evidence/deploy_checks.
