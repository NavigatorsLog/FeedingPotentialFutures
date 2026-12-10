"""WW-K v3: draw a sealed test list from the blind screener's pool, excluding items already drawn. Prints only counts and hash."""
import json, random, hashlib, sys
phase, seed, n, poolfile, *excl = sys.argv[1:]
seed, n = int(seed), int(n)
drawn = set()
for f in excl: drawn |= {x["oi"] for x in json.load(open(f))["items"]}
scr = json.load(open(poolfile))
pool = sorted({x["oi"] for x in scr if x.get("meets") is True} - drawn)
random.seed(seed); pick = sorted(random.sample(pool, min(n, len(pool))), key=lambda s: int(s[3:]))
c = json.load(open("/home/claude/m2t_site2/site/assets/data/catalog.json")); txt = {r[0]: r[1] for r in c["OpenItems"]["rows"]}
out = {"phase": phase, "version": 3, "seed": seed, "pool_size": len(pool), "excluded": len(drawn), "items": [{"id": f"WW-K-{i+1:03d}", "oi": o, "text": txt[o]} for i, o in enumerate(pick)]}
s = json.dumps(out, indent=1); open(f"{phase}/known_gaps_SEALED_v3.json", "w").write(s)
print("pool", len(pool), "excluded", len(drawn), "drawn", len(pick), "sha256", hashlib.sha256(s.encode()).hexdigest())
