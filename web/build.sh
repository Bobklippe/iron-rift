#!/usr/bin/env bash
# Baut die GitHub-Pages-Seite nach _site (wird vom Workflow .github/workflows/pages.yml aufgerufen)
set -e
cd "$(dirname "$0")/.."
rm -rf _site && mkdir -p _site/td _site/rts
cp web/index.html web/manifest.webmanifest web/icon-192.png web/icon-512.png _site/
cp tower-defense/index.html tower-defense/arena.html _site/td/
cp -r tower-defense/hd _site/td/hd
cp rts/index.html rts/manifest.webmanifest rts/icon-192.png rts/icon-512.png _site/rts/
# neue Grafik: gemeinsame Module/Modelle aus tower-defense/hd + Verbindungsstück rts/hd/rf.js
# Beide Spiele teilen sich einen Ordner (td/hd): halbe Seitengröße, und der Browser lädt gemeinsame Modelle nur einmal
rm -f _site/td/hd/f_{ar,kt,lu,sk}{,_r}.json && cp rts/hd/* _site/td/hd/
sed -i "s#import('./hd/rf.js')#import('../td/hd/rf.js')#" _site/rts/index.html && grep -q "../td/hd/rf.js" _site/rts/index.html
# RTS bekommt ein eigenes Manifest (installierbar als eigene App „Rostfront“)
sed -i 's#<head>#<head><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Rostfront"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">#' _site/rts/index.html
for f in _site/td/index.html _site/td/arena.html; do
  sed -i 's#<head>#<head><link rel="manifest" href="../manifest.webmanifest"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">#' "$f"
done
touch _site/.nojekyll
echo "Seite gebaut: _site"
