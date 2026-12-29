"""OI-612 (blind review P411). AI safety gate not yet passed; human review required (DR-25)."""
import json
p = "site/assets/data/catalog.json"; c = json.loads(open(p, encoding="utf-8").read()); R = c["OpenItems"]["rows"]; assert not any(r[0] == "OI-612" for r in R)
R.append(["OI-612", "WHO MAY CHANGE WHAT (question ledger, Q-1454): write down who can change the repository, the catalog Sheet, the Drive folder, the D: drive copies and the site, with what rights, how access is given, reviewed and taken away, and whether the repository's main branch should be protected against direct changes (on 2026-12-29 it is not)", "Claude", "Open (2026-12-29), from blind review P411 of Q-1454"])
open(p, "w", encoding="utf-8").write(json.dumps(c, indent=1, ensure_ascii=False)); print(len(R))
