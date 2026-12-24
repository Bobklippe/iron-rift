# RTS „Rostfront“ – Regeln & Technik

Gemeinsame Regeln: `../CLAUDE.md`. Stand und offene Punkte: `STAND.md` (bei Meilensteinen und vor knappem Kontext aktualisieren).

- Spiel-Link für den Nutzer (letzte Zeile jeder Antwort): https://bobklippe.github.io/iron-rift/rts/ (GitHub Pages, Vollbild).
- Das Claude-Artefakt https://claude.ai/artifact/V5HmWZCHqfr4g42Uvcpnxq trotzdem weiter aktualisieren – nur dort geht Online-Mehrspieler.
  Freunde lädt der Nutzer per E-Mail über das Teilen-Menü ein. Neu veröffentlichen mit gleicher URL, Capability `room` bleibt.
- Vollbild-Version (GitHub Pages, ohne Online-Mehrspieler): https://bobklippe.github.io/iron-rift/rts/ – baut `web/build.sh` bei jedem Push auf main; braucht das RTS weitere lokale Dateien, dort mitkopieren.
- Eigene PWA „Rostfront“: `rts/manifest.webmanifest` + `rts/icon-192/512.png`, eingebunden von `web/build.sh` (nur auf Pages).
- Diese Sitzung ändert nie `tower-defense/`.
- Das TD übernimmt Einheiten-Designs (`legionMake` … `luDef`), Fahrzeuge (`vehDef`, `VN`) und Gebäude (`bldDef`, `impDef`, gebacken als RTBLD/RBLD). Bei Änderungen daran die TD-Sitzung per Nachricht informieren.

## Technische Eckpunkte
- Three.js 0.160 per importmap von cdn.jsdelivr.net. Im Container ist das CDN gesperrt: Tests leiten per Playwright
  auf lokales npm-three um (Skripte im Scratchpad, z. B. `r.js`, `u1.js`, `bau5.js`, `net2.js`, `bal.js`).
- Deterministische Simulation (20 Hz, Befehle über `send()`, Seed-RNG `sr()`); Effekte nur über `fx()`/`ev()`.
- Online: Artefakt-`room`-Capability, nur `presence` (≤ 4 KB), Gastgeber rechnet und sendet Binär-Snapshots.
  Jede neue Zustandsgröße muss in `encSnap`/`netApply` mit; neue Effekte in `netRecFx`/`netPlay`.
- Testschnittstelle `window.__rts` (u. a. `simMatch(fa,fb,seed,maxT,la,lb,npc)`).
- Artefakt neu veröffentlichen mit gleicher URL und Capability `room`.
- Balance: `tools/balance-sim.js` (Playwright, `node balance-sim.js <N>`), Ziel je Fraktion ~50 %.
  Bei Statänderungen per Skript prüfen, dass die Änderung wirklich in der Datei gelandet ist.
- Neue Grafik: `hd/rf.js` (nur Darstellung, siehe STAND.md „Neue Grafik“). Die Module `world/forge/actor/audio/themes.js` und Modelldaten liegen in `tower-defense/hd` und werden von beiden Spielen genutzt.
