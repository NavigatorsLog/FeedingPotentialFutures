#!/bin/bash
# build.sh REPO OUTDIR : bundle the walkthrough page. AI safety gate not yet passed; human review required (DR-25).
set -e; cd "$(dirname "$0")"; python3 build_base.py "$1" src/base.json; npx esbuild src/app.js --bundle --minify --format=esm --target=es2022 --outfile="$2/base.js" --log-level=warning
python3 - "$2" <<'PY'
import sys; h=open('src/base.html').read().replace('/*STYLE*/',open('src/base.css').read()); open(sys.argv[1]+'/base.html','w').write(h)
PY
ls -la "$2"/base.*
