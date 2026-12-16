# Rostfront – RTS-Prototyp in 3D

Spielbarer Inspirations-Prototyp für ein Echtzeitstrategie-Spiel mit eigenem Setting: ein postapokalyptischer Fremdplanet (Keth-9) mit Rostwüsten, Lavaseen, Giftsümpfen, Ruinen und den Skeletten riesiger Kriegsmaschinen.

- **`index.html`** – die 3D-Version (Three.js 0.160 über CDN, schräge Kamera, Bloom-Glow, Schatten). Einfach im Browser öffnen.
- **`prototyp-2d.html`** – die erste 2D-Version (Canvas, ohne Abhängigkeiten) als Vergleich.
- **`tools/balance-sim.js`** – automatische KI-gegen-KI-Simulation aller Fraktionspaarungen.

![Kollektiv gegen Stahlbund](bilder/screenshot-kollektiv-vs-stahlbund.jpg)

---

## Drei spielbare Fraktionen

Alle drei Fraktionen sind vollwertig spielbar, im Einzelspieler gegen die KI und in der Architektur auch für Multiplayer (siehe unten). Jede Fraktion hat dieselben vier Rollen (Infanterie, Späher, Artillerie, schwere Tech-2-Einheit), einen Helden und drei Gebäude. Unterschiedlich sind aber Werte, Waffen, Eigenheiten und Design.

| | **Stahlbund** (Menschen) | **Kollektiv** (Cyborgs) | **Vael-Brut** (Aliens) |
|---|---|---|---|
| Idee | Qualität statt Masse: Mechs und Exosuits | Masse aus Schrott | Biomasse, Säure, Regeneration |
| Design | Weißer Panzerstahl, Kobaltblau, bernsteinfarbene Visiere, kantige Gundam-artige Silhouetten mit V-Antenne (eigenes Design) | Rost, Stahlgrau, rote Optiken, freiliegende Kabel, Stacheln, Glutöfen | Violett-schwarzes Chitin, organische Rundungen, Knochenstacheln, türkis-grün leuchtende Adern |
| Stärken | Robust, große Reichweite; **Feldreparatur** außerhalb des Kampfes; **versiegelte Panzerung** (halber Schaden durch Lava & Gift) | Billig, schnell gebaut, **Versorgung 46**; **Ausschlachten** (15 % Schrott aus jedem Wrack in der Nähe); **immun gegen Gift** | **Ständige Regeneration**, sehr schnell, starker Nahkampf; **Giftsymbiose** (Giftsumpf heilt); Säure ätzt nach |
| Schwächen | Teuer, langsam, **Versorgung 30** | Wenig Lebenspunkte, keine Selbstheilung, anfällig für Flächenschaden | Kurze Reichweiten, **doppelter Lavaschaden**, wenig Panzerung |
| Infanterie | Exo-Trooper (Gewehr) | Schrottgardist (MG) | Stachler (Dornenwerfer) |
| Späher | Falke (Läufer-Mech, Zwillings-MG) | Sprinter (Spinnenläufer, erobert doppelt so schnell) | Kriecher (Nahkampf-Schwärmer) |
| Artillerie | Lanze (Raketen-Mech) | Mörserläufer (Mörser im Bogen) | Spucker (Säure im Bogen, Schaden über Zeit) |
| Tech 2 | Paladin (Railgun-Mech, durchschlagend gegen Panzer) | Moloch (Flammenwerfer-Kettenkoloss) | Behemoth (Nahkampf-Gigant mit Flächenschlag) |
| Held | Valkyr (Plasma) | Archon (Laser) | Schwarmfürstin (Säurespeer) |
| Gebäude | Kommandozitadelle, Raffinerie, Mech-Hangar | Kernzikkurat, Schmelze, Montagegrube | Brutherz, Nährschlund, Brutstätte (regenerieren sich) |

**Konter-System:** Jede Waffe hat Modifikatoren gegen die Panzerklassen Infanterie, leicht, schwer und Gebäude. Zum Beispiel ist MG gegen Infanterie stark und gegen Panzer schwach, Raketen und Railgun umgekehrt. Flammen gegen Infanterie sind sehr stark, und Nahkampf richtet gegen Gebäude wenig aus. Wer clever spielt, nutzt die richtigen Konter, das Gelände und die Fraktionseigenheiten.

### Held mit Ausrüstung

Vor jeder Partie wählt man **Waffe**, **Panzerung** und **Modul** des Helden:

| Slot | Optionen (Namen je Fraktion) | Wirkung |
|---|---|---|
| Waffe | Weitschuss / Nahkampf-Salve / Ausgewogen (z. B. Railgewehr, Schrotkanone, Plasmagewehr) | Reichweite und Schaden gegen Feuerrate und Flächenschaden; das Modell trägt sichtbar eine andere Waffe |
| Panzerung | Schwer / Leicht / Regeneration | +40 % LP bei −15 % Tempo, +25 % Tempo und Sicht, oder starke Selbstheilung |
| Modul (je Fraktion 2) | Stahlbund: Orbitalschlag, Reparaturfeld · Kollektiv: EMP-Welle, Übertaktung · Vael-Brut: Brutnest, Säureregen | Aktive Fähigkeit (Taste E), Abklingzeit 40–50 s |

Der Held regeneriert sich außerhalb des Kampfes, erobert doppelt so schnell und kehrt nach dem Tod nach 30 s am Hauptquartier zurück.

### Balance – wie geprüft

Mit `tools/balance-sim.js` spielt die KI alle sechs Paarungen gegeneinander, jeweils von beiden Startpositionen, mit zufälligen Helden-Ausrüstungen. Die KI benutzt nur die normalen Befehle, so wie ein Spieler. Nach mehreren Runden Feinabstimmung ergaben sich bei 90 Partien:

| Paarung (30 Partien) | Ergebnis |
|---|---|
| Stahlbund – Kollektiv | 15 : 15 |
| Stahlbund – Vael-Brut | 14 : 16 |
| Kollektiv – Vael-Brut | 16 : 14 |
| **Siegquote gesamt** | Stahlbund 48 %, Kollektiv 52 %, Vael-Brut 50 % |

Einschränkungen: Das ist KI gegen KI. Menschliche Spieler nutzen Stärken anders, zum Beispiel Mikro-Management oder Höhenvorteil. Echtes Balancing braucht später Spieltests und Statistiken aus Online-Partien.

---

## Steuerung

| Aktion | Touch (Android / Quest) | Maus & Tastatur (Windows) |
|---|---|---|
| Einheit auswählen | Antippen (2× tippen: alle dieses Typs) | Linksklick, Shift = hinzufügen |
| Auswahlrahmen | Gedrückt halten (Ring füllt sich) + ziehen | Linke Maustaste ziehen |
| Bewegen (Formation) | Auf Boden tippen | Links- oder Rechtsklick auf Boden |
| Angreifen | Auf Gegner tippen | Klick auf Gegner |
| Kamera | 1 Finger ziehen, 2 Finger schieben / Pinch-Zoom | WASD / Pfeiltasten, Bildrand, Mausrad (zoomt zum Mauszeiger) |
| Minikarte | Tippen/ziehen = Kamera | Linksklick = Kamera, Rechtsklick = Bewegen |
| Kontrollgruppen 1–4 | Kurz = auswählen (2× = Kamera hin), lang = speichern | 1–4 / Strg+1–4 oder Shift+1–4 |
| Angriffsbewegung · Patrouille · Stopp · Zur Basis | Buttons | X · R · H · B |
| Heldenfähigkeit | Stern-Button, dann Ziel | E |
| Fabrik / ganze Armee / Abbrechen | Buttons | F / Q / Esc |
| Produktion abbrechen | Einheiten-Button gedrückt halten | Rechtsklick auf Einheiten-Button |
| Menü & Pause | ☰-Button | Leertaste |

Im Modus **„KI gegen KI zuschauen“** gibt es einen Tempo-Button (1×/2×/4×).

---

## Multiplayer – so ist es vorbereitet

Die Simulation ist von Anfang an so gebaut, wie Online-RTS (Age of Empires, StarCraft) es brauchen: **deterministischer Lockstep**.

- **Feste Taktung:** 20 Simulationsschritte pro Sekunde, unabhängig von der Bildrate. Die Grafik interpoliert dazwischen.
- **Eigener Zufallsgenerator mit Startwert** für alles, was das Spiel beeinflusst. Effekte nutzen getrennten Zufall.
- **Alles läuft über Befehle:** Spieler und KI können die Welt nur über `send({p, t:'move'|'amove'|'attack'|'prod'|'research'|'ability'|…, ids, x, y})` verändern. Jeder Befehl trägt die Nummer des Takts, in dem er ausgeführt wird.
- Für Online-Spiel müssen nur noch diese Befehle über einen Relay-Server an alle Teilnehmer verteilt werden. Jeder Rechner simuliert dann dasselbe. Das kostet wenig Bandbreite und liefert Replays gratis.
- Die Fraktionswahl ist pro Spieler frei, auch Spiegelpartien wie Stahlbund gegen Stahlbund. Teamfarben (Cyan/Rot) sind von den Fraktionsfarben getrennt.

Im Browser-Artefakt gibt es noch keinen echten Online-Modus, weil dafür ein eigener Server nötig ist (WebRTC und fremde Server sind dort gesperrt). Für das echte Spiel geplant:

- **Koop:** 2 Spieler gegen KI, geteilte Sicht
- **PvP:** 1v1 und 2v2 mit Ranglisten
- **Technik:** Fixpunkt-Mathematik statt Gleitkomma, damit Android, Windows und Quest garantiert gleich rechnen. Matchmaking z. B. über Epic Online Services (kostenlos) oder einen eigenen Relay-Server.

---

## Ideen für Tech-Stufen

1. **Tech 1:** die drei Grundeinheiten, Verteidigungstürme, Reparatur-, Schrott- bzw. Bruteinheiten.
2. **Tech 2** (im Prototyp per HQ freischaltbar): schwere Einheit, Upgrades (Panzerplatten, Feuerrate, Säurestärke).
3. **Tech 3 – Titanen:** eine einzige Titan-Einheit pro Spieler, z. B. ein 30 m hoher Kommandomech, eine wandelnde Schrottfestung oder eine Alien-Königin. Dazu Superwaffen mit Vorwarnung.
- Fraktionsspezifische Querschnitt-Upgrades: Stahlbund Sprungdüsen, Kollektiv Selbstreplikation, Vael-Brut Eingraben.

## Engine-Empfehlung für das echte Spiel

**Godot 4** (kostenlos, MIT-Lizenz). Gründe:
- Sehr gute Exporte für Android und Windows.
- Quest 3 über OpenXR, Export als Android-APK.
- Eingebauter Glow, GPU-Partikel und Terrain-Plugins (Terrain3D).
- Für 500+ Einheiten C# oder GDExtension (C++).

**Unity 6**, wenn Quest-3-Hand-Tracking oder sehr viele Einheiten mit DOTS im Vordergrund stehen.

Für Quest 3 bietet sich ein Mixed-Reality-„Tischplatten-Modus“ an: Die Karte liegt auf dem echten Tisch, gesteuert wird per Hand-Pinch.

## Technische Notizen

- **Gelände:**
  - Höhenkarte aus Perlin-fBm, Plateaus mit Rampen, Bergkamm mit drei Engpässen und Kratern.
  - Als 3D-Mesh mit 97 000 Eckpunkten, Albedo-Textur mit Gesteinsschichten an Klippen.
  - Lava und Gift als eigene Shader mit animiertem Rauschen und Glow.
- **Modelle:** Aus Grundformen erzeugt, je Typ zu wenigen Meshes zusammengeführt, mit animierten Beinen, Türmen und Pulsieren.
- **Effekte:**
  - Partikel als ein additiver und ein normaler Punkt-Puffer.
  - Laser, Tracer und Strahlen als kamerazugewandte Bänder.
  - Bis zu 4 dynamische Punktlichter für die stärksten Blitze, Bodendecals (Brandspuren, Öl, Blut, Säure) instanziert.
- **Nebel des Krieges:** Als Textur direkt in die Shader eingespeist; unerforschte Bereiche bleiben schemenhaft sichtbar.
- **Grafikstufen:** Hoch (Schatten + Bloom), Mittel (Bloom), Niedrig. Die Stufe wird automatisch gesenkt, wenn das Gerät ruckelt.
- **Testschnittstelle:** `window.__rts` (u. a. `simMatch` für Balance-Läufe).

![Handy-Ansicht](bilder/screenshot-handy.jpg)
