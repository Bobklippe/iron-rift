# Tower Defense – Regeln für Claude (nur `tower-defense/`)

- Spiel-Link (letzte Zeile jeder Antwort): https://bobklippe.github.io/iron-rift/td/ (GitHub Pages, Vollbild; vorher pushen).
- Artefakt https://claude.ai/artifact/CdmAG1NwW9LqaPj98xaiAC trotzdem weiter aktualisieren (öffentlich, nur dort Online-Mehrspieler).
  – enthält `index.html` (Solo-Kampagne) und `arena.html` (Arena, Online-Mehrspieler).
- **Jede Antwort an den Nutzer endet mit dem Link zur aktuellen Version als letzte Zeile.**
- `arena.html` wird aus Modulen zusammengebaut (Kopf/Shared-Teil aus `index.html` + Arena-Module a1–a7).
  Nie nur `arena.html` von Hand ändern, ohne die Quelle mitzuziehen (Quellen: `tower-defense/src/`, bauen mit `python3 tower-defense/src/asm.py`).
- Mehrspieler: Room-Capability (Presence, max. 4 KiB). Gastgeber rechnet, Mitspieler schicken Eingaben `i` und Befehle `c`.
  Testen lokal mit `arena.html?mockroom` in zwei Tabs.
- Balance per KI-Simulation prüfen (`window.__sim=1`, `window.__simAll=1`, `__game.update(0.05)`).
