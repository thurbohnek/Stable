#!/bin/sh
# Copies the game apps' pages into site/<game>/ like the "Games live" workflow (see .github/games-live.json).
# Run from a chat or computer with push access, then commit and push site/.
set -e
cd "$(dirname "$0")"
python3 - <<'PY'
import json, os, re, urllib.request
cfg = json.load(open('.github/games-live.json'))
def get(repo, branch, path):
    try:
        with urllib.request.urlopen(f'https://raw.githubusercontent.com/{repo}/{branch}/{path}', timeout=60) as r: return r.read()
    except Exception as e: print(f'{repo}@{branch}:{path} not fetched ({e})'); return None
for g in cfg['games']:
    for branch, sub in (('live', ''), ('main', 'beta/')):
        page = get(g['repo'], branch, g['page'])
        if not page or not re.search(rb'<meta name="studio-version"', page): continue
        d = f"site/{g['id']}/{sub}"; os.makedirs(d, exist_ok=True); open(d + 'index.html', 'wb').write(page)
        print(f"{g['id']}@{branch} -> {d}index.html ({len(page)} bytes)")
        if branch == 'live':
            for x in g.get('extra', []):
                b = get(g['repo'], 'live', x)
                if b: open(d + os.path.basename(x), 'wb').write(b)
PY
# Pack the beta pages like the workflow does (skipped when esbuild cannot be installed)
P="${TMPDIR:-/tmp}/studio-pack"; mkdir -p "$P"
if [ -d "$P/node_modules/esbuild" ] || npm install --silent --no-audit --no-fund --prefix "$P" esbuild@0.23.1; then
  ESBUILD_DIR="$P" node .github/pack-page.mjs site/*/beta/index.html
else echo "esbuild not installed: beta pages are not packed"; fi
