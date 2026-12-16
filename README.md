# IRON RIFT

Sci-Fi-Strategiespiel im Aufbau: Der Stahlbund (Menschen in Mechs und Exo-Rüstungen) gegen das Kollektiv (Cyborgs) und die Vael-Brut (Aliens).
Ziel: Android (Handy und Tablet), Windows-PC und Meta Quest, später mit Koop und PvP.

| Ordner | Inhalt |
|---|---|
| [`tower-defense/`](tower-defense/) | 3D-Tower-Defense (Three.js). `index.html`: Solo-Kampagne mit 5 Einsätzen. `arena.html`: **Arena** für 4 Fraktionen (Spieler/KI) um ein NPC-Hauptlager in der Mitte. [Direkt spielen (Artefakt)](https://claude.ai/artifact/CdmAG1NwW9LqaPj98xaiAC) |
| [`lore/`](lore/) | Gemeinsames Universum: Fraktionen, Rassen, Schadensarten, Plattform-Leitlinie (gilt für beide Spiele) |
| [`rts/`](rts/) | 3D-Echtzeitstrategie-Prototyp (Three.js): 5 spielbare Fraktionen + NPC-Zentrallager, Xenit-Abbau mit Verbesserungen, Held mit Ausrüstung, Türme und Gebäudebau, KI-Gegner, **Online-Multiplayer bis 4 Spieler** (Koop und gegeneinander), Balance-Simulation. [Direkt spielen (Artefakt)](https://claude.ai/artifact/V5HmWZCHqfr4g42Uvcpnxq) |

Jeden Prototyp startest du, indem du seine `index.html` im Browser öffnest.

## Arena (Tower Defense)
- 4 Basen in den Ecken, in der Mitte das Hauptlager der Einheimischen. Lanes: Basis → Gabelung → Zentrum, dazu Flanken- und Querwege durch Schluchten.
- Jede Basis schickt alle 16 s einen Trupp los. An jedem Knotenpunkt (gedrückt halten / Rechtsklick) stellst du ein, wie viel Prozent in welche Richtung laufen.
- Feindliche Gebäude per Kontextmenü als **Angriffsziel** markieren. Außenposten erobern = Versorgungsnetz zum Bauen.
- Wer die Mitte erobert, beendet die NPC-Wellen und bekommt Bonus-Schrott – und kann wieder vertrieben werden. Ab Minute 12 Endphase, nach 20 Minuten gewinnt die stärkste Basis.
- Modi: Jeder gegen jeden, 2 gegen 2, Koop gegen die Einheimischen. Freie Plätze spielt die KI.
- Steuerung: Twin-Stick am Handy (linke/rechte Bildschirmhälfte unten), WASD + Maus am PC, Gamepad, Pinch-Zoom (zwei Finger antippen = Standard-Zoom, Taste Z, Knopf ⊙).
- Balance (Simulation, 20 Partien je Karte, nur KI): durchschnittliche Platzierung je Fraktion zwischen 2,1 und 2,8.

### Online-Mehrspieler (Arena)
- Im Arena-Menü „Online-Spiel eröffnen“. Jeder Platz ist entweder **KI** oder **Mitspieler**; gestartet wird erst, wenn alle Mitspieler-Plätze belegt sind (oder du sie auf KI stellst).
- Dein Kumpel öffnet dasselbe Artefakt und sieht dein Spiel unter „Gerade online“ → **Beitreten**, dann wählt er seine Fraktion.
- Er braucht ein Claude-Konto und muss über **Teilen → per E-Mail** eingeladen sein; ein öffentlicher Link reicht nicht.
- Technik wie im RTS: Der Gastgeber rechnet das Gefecht, Mitspieler schicken nur Twin-Stick-Eingaben und Befehle und bekommen ~12× pro Sekunde den Spielstand. Der Gastgeber sollte das Spiel im Vordergrund lassen.
- Lokal testen: `arena.html?mockroom` in zwei Tabs desselben Browsers öffnen.
