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
mkdir -p _site/rts/hd && (cd tower-defense/hd && cp world.js forge.js actor.js audio.js themes.js f_*.json p_* props* g_* r_* ground_* rock_* metal_n.webp noise_n.webp d_org.webp ../../_site/rts/hd/) && cp rts/hd/rf.js _site/rts/hd/
# RTS bekommt ein eigenes Manifest (installierbar als eigene App „Rostfront“)
sed -i 's#<head>#<head><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Rostfront"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">#' _site/rts/index.html
for f in _site/td/index.html _site/td/arena.html; do
  sed -i 's#<head>#<head><link rel="manifest" href="../manifest.webmanifest"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">#' "$f"
done
touch _site/.nojekyll
echo "Seite gebaut: _site"
