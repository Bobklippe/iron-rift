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
| Heiler | Feldtechniker (repariert Einheiten & Gebäude) | Schrottsammler (Krabbe mit Greifarmen) | Brutpfleger (leuchtender Heilsack) |
| Spezialist | Scharfschütze (Durchschlag, 340 Reichweite, Kopfschüsse) | EMP-Läufer (lähmt Mechs, Cyborgs, Türme) | Sprengkäfer (läuft rein und explodiert) |
| Späher | Falke (Läufer-Mech, Zwillings-MG) | Sprinter (Spinnenläufer, erobert doppelt so schnell) | Kriecher (Nahkampf-Schwärmer) |
| Artillerie | Lanze (Raketen-Mech) | Mörserläufer (Mörser im Bogen) | Spucker (Säure im Bogen, Schaden über Zeit) |
| Tech 2 | Paladin (Railgun-Mech, durchschlagend gegen Panzer) | Moloch (Flammenwerfer-Kettenkoloss) | Behemoth (Nahkampf-Gigant mit Flächenschlag) |
| Held | Valkyr (Plasma) | Archon (Laser) | Schwarmfürstin (Säurespeer) |
| Gebäude | Kommandozitadelle, Raffinerie, Mech-Hangar, Versorgungsdepot (+15 % LP) | Kernzikkurat, Schmelze, Montagegrube, Schrottlager (25 % schneller, 15 % billiger gebaut) | Brutherz, Nährschlund, Brutstätte, Brutkammer (regenerieren sich, Türme nicht) |
| Leichter Turm | Wachturm (Zwillings-MG, große Reichweite) | Flammensäule (Flammen, Flächenschaden, kurz) | Dornenspire (schnelle Dornensalven) |
| Schwerer Turm | Railbunker (Railgun gegen Panzer) | Laserpylon (Laser) | Säurespeier (Säure im Bogen, Schaden über Zeit) |

**Schadensarten (8):**

| Art | Waffen | Wirkung |
|---|---|---|
| Kinetisch | Gewehr, MG, Dornen | stark gegen Infanterie |
| Explosiv | Raketen, Mörser, Sprengkäfer, Flächenschlag | Fläche, stark gegen Panzer und Gebäude, zerfetzt Körper |
| Feuer | Flammenwerfer, Flammensäule | setzt Ziele 3 s in Brand |
| Säure | Spucker, Säurespeier, Säureregen | ätzt über Zeit nach |
| Energie | Laser, Plasma | ausgewogen |
| Durchschlag | Railgun, Scharfschütze | hoher Einzelschaden |
| EMP | EMP-Läufer, EMP-Welle | lähmt Maschinen und Cyborgs; Aliens werden nicht gelähmt |
| Klinge | Kriecher | Nahkampf |

Dazu kommen die Panzerklassen Infanterie, leicht, schwer und Gebäude. Der Tooltip jeder Einheit in der Fabrik nennt Schadensart, Panzerung und Wirkung.

**Konter-System:** Jede Waffe hat Modifikatoren gegen die Panzerklassen Infanterie, leicht, schwer und Gebäude. Zum Beispiel ist MG gegen Infanterie stark und gegen Panzer schwach, Raketen und Railgun umgekehrt. Flammen gegen Infanterie sind sehr stark, und Nahkampf richtet gegen Gebäude wenig aus. Wer clever spielt, nutzt die richtigen Konter, das Gelände und die Fraktionseigenheiten.

### Brutalität & Effekte

- **Treffer je nach Material:** Fleisch spritzt Blut, Alien-Chitin grüne Säure, Metall Funken. Blutflecken bleiben am Boden liegen (bis zu 420); verwundete Infanterie hinterlässt eine Blutspur.
- **Tod:**
  - Explosive Treffer, Railgun, Kopfschüsse und große Überschuss-Schäden zerfetzen Einheiten in fliegende Fleisch-, Metall- oder Chitinteile. Die Teile prallen ab, ziehen Blutspuren und bleiben liegen.
  - Sonst bleiben verkohlte Leichen und Wracks fast eine Minute liegen.
- **Explosionen:** schleudern Metalltrümmer; Gebäude zerfallen in große Bruchstücke.
- **Status sichtbar:** Brennende Einheiten lodern, gelähmte zeigen „EMP“ und Funken.
- **Neue Sounds:** Aufklatschen, Scharfschützenknall, EMP-Summen.

### Bauen: Türme & Gebäude

Gebaut wird wie bei Command & Conquer ohne Bauarbeiter:

1. **Bau-Button** (Kran-Symbol, Taste C) öffnet das Baumenü.
2. Gebäude wählen. Der gelbe Kreis zeigt, wo gebaut werden darf: im Umkreis der eigenen Gebäude, Türme zusätzlich an eigenen Strategiepunkten.
3. Bauplatz antippen. Am PC zeigt eine grüne oder rote Vorschau unter dem Mauszeiger, ob der Platz passt.

Das Gebäude wächst dann sichtbar aus dem Boden. Während des Baus ist es schon angreifbar.

| Bauwerk | Kosten (Schrott · Energie) | Bauzeit | Max. | Wirkung |
|---|---|---|---|---|
| Leichter Turm | 110 · 0 | 18 s | 6 | Gegen Infanterie |
| Schwerer Turm | 170 · 70 | 26 s | 4 | Gegen Mechs und Panzer |
| Versorgungsdepot | 120 · 0 | 20 s | 3 | +8 Versorgung |
| Raffinerie | 200 · 0 | 30 s | 3 | +2 Schrott/s |
| Fabrik | 260 · 60 | 35 s | 2 | Zweite Produktion (Taste F wechselt zwischen Fabriken) |

Türme bekommen ebenfalls Höhenvorteil. Artillerie hat mehr Reichweite als Türme und ist deshalb der Konter gegen Turmstellungen; Mörser richten zusätzlichen Gebäudeschaden an. Die KI baut selbst Depots, Raffinerien und Türme, auch an ihren Strategiepunkten.

### Held mit Ausrüstung

Vor jeder Partie wählt man **Waffe**, **Panzerung** und **Modul** des Helden:

| Slot | Optionen (Namen je Fraktion) | Wirkung |
|---|---|---|
| Waffe | Weitschuss / Nahkampf-Salve / Ausgewogen (z. B. Railgewehr, Schrotkanone, Plasmagewehr) | Reichweite und Schaden gegen Feuerrate und Flächenschaden; das Modell trägt sichtbar eine andere Waffe |
| Panzerung | Schwer / Leicht / Regeneration | +40 % LP bei −15 % Tempo, +25 % Tempo und Sicht, oder starke Selbstheilung |
| Modul (je Fraktion 2) | Stahlbund: Orbitalschlag, Reparaturfeld · Kollektiv: EMP-Welle, Übertaktung · Vael-Brut: Brutnest, Säureregen | Aktive Fähigkeit (Taste E), Abklingzeit 40–50 s |

Der Held regeneriert sich außerhalb des Kampfes, erobert doppelt so schnell und kehrt nach dem Tod nach 30 s am Hauptquartier zurück.

### Balance – wie geprüft

Mit `tools/balance-sim.js` spielt die KI alle sechs Paarungen gegeneinander, jeweils von beiden Startpositionen, mit zufälligen Helden-Ausrüstungen. Die KI benutzt nur die normalen Befehle, so wie ein Spieler, und baut auch Türme und Gebäude. Partien ohne zerstörtes HQ werden nach 40 Minuten nach Punkten gewertet. Stand mit Türmen und Gebäudebau, 90 Partien (alte 2-Spieler-Karte):

| Paarung (30 Partien) | Ergebnis |
|---|---|
| Stahlbund – Kollektiv | 14 : 16 |
| Stahlbund – Vael-Brut | 14 : 16 |
| Kollektiv – Vael-Brut | 13 : 17 |
| **Siegquote gesamt** | Stahlbund 47 %, Kollektiv 48 %, Vael-Brut 55 % |

Bei 30 Partien pro Paarung liegt die zufällige Schwankung bei etwa ±9 Prozentpunkten. Alle Paarungen liegen innerhalb davon. Auf der neuen 4-Basen-Karte mit allen 6 Einheiten pro Fraktion (60 Partien, 1 gegen 1): **Stahlbund 50 %, Kollektiv 50 %, Vael-Brut 50 %** (Paarungen 9:11, 11:9, 9:11).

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
| Bauen (Türme & Gebäude) | Kran-Button, Gebäude wählen, Platz antippen | C |
| Fabrik / ganze Armee / Abbrechen | Buttons | F / Q / Esc |
| Produktion abbrechen | Einheiten-Button gedrückt halten | Rechtsklick auf Einheiten-Button |
| Menü & Pause | ☰-Button | Leertaste |

Im Modus **„KI gegen KI zuschauen“** gibt es einen Tempo-Button (1×/2×/4×).

---

## Multiplayer (online, bis 4 Spieler)

**So spielst du mit Freunden:**
1. Öffne das Artefakt in claude.ai und lade deine Mitspieler über das **Teilen-Menü per E-Mail** ein. Sie brauchen ein Claude-Konto; ein öffentlicher Link reicht nicht.
2. Im Menü **Partie → Online mit Freunden** wählen und einen Namen eintragen.
3. Einer tippt **Spiel eröffnen** und wird damit Gastgeber. Die anderen sehen das Spiel unter „Offene Spiele“ und tippen auf **Beitreten**.
4. Der Gastgeber stellt die 4 Plätze ein (Mitspieler / KI / geschlossen, Team A–D). Jeder wählt oben seine Fraktion und Ausrüstung. Dann tippt der Gastgeber auf **Spiel starten**.

**Modi:** Was möglich ist, ergibt sich aus der Team-Einteilung: 1 gegen 1, 2 gegen 2, 1 gegen 1 gegen 1 (gegen 1), Koop (alle Menschen in einem Team gegen KI-Teams) oder Menschen gemischt mit KI. Verbündete teilen Sicht, Punkte erobern sie gemeinsam.

**Technik:**
- Das Spiel nutzt den Echtzeit-Kanal der Artefakte (`room`), und darin nur `presence`. Die darf jeder Eingeladene setzen, auch ohne Bearbeitungsrechte.
- Der Gastgeber rechnet die Simulation und schickt den Spielstand 10× pro Sekunde binär kodiert (Base64) zurück, inklusive Effekt- und Meldungs-Ereignissen. Die Mitspieler schicken nur Befehle.
- Bei sehr großen Armeen wird der Spielstand auf mehrere Pakete verteilt, damit die 4-KB-Grenze des Kanals eingehalten wird. Getestet mit 185 Einheiten: 3,4 KB.
- Verlässt ein Mitspieler das Spiel, übernimmt die KI seine Armee.
- Die Simulation selbst ist deterministisch und befehlsbasiert. Für ein späteres echtes Spiel (Godot) ist ebenso Lockstep über einen eigenen Server möglich.

**Lokal testen ohne claude.ai:** `index.html?mockroom` über einen lokalen Webserver in zwei Tabs öffnen; die Tabs tauschen sich dann per BroadcastChannel aus.

**Karte:** Vier spiegelsymmetrische Basen in den Ecken, kreuzförmige Bergkämme mit Schluchten (zwei mit Giftsumpf, zwei mit Lava), eine Zentral-Mesa mit vier Rampen und 9 Strategiepunkten. Im 1-gegen-1 starten die Spieler in gegenüberliegenden Ecken; die freien Ecken sind Ausbaugebiet.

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
