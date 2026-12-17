#!/usr/bin/env bash
# Baut die GitHub-Pages-Seite nach _site (wird vom Workflow .github/workflows/pages.yml aufgerufen)
set -e
cd "$(dirname "$0")/.."
rm -rf _site && mkdir -p _site/td _site/rts
cp web/index.html web/manifest.webmanifest web/icon-192.png web/icon-512.png _site/
cp tower-defense/index.html tower-defense/arena.html _site/td/
cp rts/index.html _site/rts/
for f in _site/td/index.html _site/td/arena.html _site/rts/index.html; do
  sed -i 's#<head>#<head><link rel="manifest" href="../manifest.webmanifest"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">#' "$f"
done
touch _site/.nojekyll
echo "Seite gebaut: _site"
