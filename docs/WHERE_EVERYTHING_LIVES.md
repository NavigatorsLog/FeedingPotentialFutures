# Where everything lives, and how to rebuild it
AI safety gate not yet passed; human review required (DR-25). Written 2026-12-28 by Claude [CL] (DR-192, E-471, E-472).

| What | Main copy | Second copy |
|---|---|---|
| Website, catalog, decisions, question ledger, evidence from E-220 on | this repository | dated backup archive on the project's own drive |
| Drawings and images | this repository | Zenodo archive (to E-312) and the project's own drive |
| Experiments E-001 to E-219: scripts, inputs, results, reports | the project's own drive (not published yet) | dated backup archive, **on the same drive** |
| Catalog spreadsheet and reports | Google Drive | this repository |

## Rebuild steps
1. Clone this repository.
2. USDA nutrient tables: clone github.com/alyssaq/usda-sqlite. Fingerprints are frozen in E-043 and were confirmed again in E-471.
3. BioSim: run question-ledger/projects/mars-to-table/evidence/E472/build_biosim.sh. E-472 showed the rebuilt simulator gives the recorded results.
4. Check: python3 tools/release_kit.py --check

## Checkpoints
- docs/CHECKPOINTS.md lists every release and its commit. To see one exactly as it was: git checkout <commit>.

## Known gaps
- E-001 to E-219 have two copies, but both are on one drive. A copy somewhere else is still needed.
- Four input files are lost: E-198, E-199, E-200, E-204. Six early scripts can't rerun without them. Their results and reports survive.
- E-116 to E-206 survive mostly as reports and preregistrations, without scripts.
