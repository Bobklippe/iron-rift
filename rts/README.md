# Rostfront – RTS-Prototyp in 3D

Spielbarer Inspirations-Prototyp (direkt spielen: https://claude.ai/artifact/V5HmWZCHqfr4g42Uvcpnxq) für ein Echtzeitstrategie-Spiel mit eigenem Setting: ein postapokalyptischer Fremdplanet (Keth-9) mit Rostwüsten, Lavaseen, Giftsümpfen, Ruinen und den Skeletten riesiger Kriegsmaschinen.

- **`index.html`** – die 3D-Version (Three.js 0.160 über CDN, schräge Kamera, Bloom-Glow, Schatten). Einfach im Browser öffnen.
- **`prototyp-2d.html`** – die erste 2D-Version (Canvas, ohne Abhängigkeiten) als Vergleich.
- **`tools/balance-sim.js`** – automatische KI-gegen-KI-Simulation aller Fraktionspaarungen.

![Kollektiv gegen Stahlbund](bilder/screenshot-kollektiv-vs-stahlbund.jpg)

---

## Fünf spielbare Fraktionen + zwei NPC-Völker

Die Fraktionen folgen der gemeinsamen Lore in [`../lore/UNIVERSUM.md`](../lore/UNIVERSUM.md). Alle fünf sind im Einzelspieler und online spielbar. Jede hat 6 Einheiten (Infanterie, Späher, Heiler, Spezialist, Artillerie, schwere Tech-2-Einheit), einen Helden mit Ausrüstung, eigene Türme und Gebäude.

| | **Stahlbund** (Menschen) | **Kh'tar-Schwarm** (Insektoide) | **Skarr-Horde** (Echsen) | **Arachnae** (Spinnen) | **Lumen-Chor** (Energiewesen) |
|---|---|---|---|---|---|
| Held | Serra Vahn (Mech ARES-7) | Schwarmkönigin Ixa | Kriegshäuptling Grath | Matriarchin Sel'Vyra | Aion, der erste Funke |
| Stärken | vielseitig (Kinetik, Feuer, Energie, Kryo), Feldreparatur, Türme +15 % Reichweite, halber Lava-/Giftschaden | billig, schnell, Versorgung 48, Verbesserungen 25 % billiger, immun gegen Giftsumpf, Königin heilt sich mit jedem Hieb | sehr zäh, Blutrausch (+25 % Schaden unter halber Lebenskraft), halber Lavaschaden | jeder Treffer verlangsamt, Netzfalle, immun gegen Giftsumpf | selbstladende Licht-Schilde, Türme +35 % Schaden, Kettenblitze, immun gegen Lava und Gift |
| Schwächen | teuer, langsam, Versorgung 30, Truppen schwach gegen Toxin | schwache Einzelkämpfer, alle schwach gegen Feuer | langsam, Türme kürzer, schwach gegen Kryo | weniger Schaden, alle schwach gegen Feuer | sehr einseitig, wenig Lebenskraft unter dem Schild, schwach gegen Kryo |
| Infanterie | Exo-Soldat | Schwarmkrieger | Skarr-Schlächter | Weberin | Funkengeist |
| Späher | Falke | Säurespäher | Raptorreiter | Springspinne | Irrlicht |
| Heiler | Feldtechniker | Brutamme | Knochenschamane | Seidenpflegerin | Lichtweber |
| Spezialist | Kryo-Scharfschütze | Frostklinge | Brandwerfer | Netzwerferin | Frostfunke |
| Artillerie | Lanze | Giftmörser | Giftschleuder | Giftbrüterin | Blitzwandler (Kettenblitz) |
| Tech 2 | Belagerungs-Mech | Brutkoloss | Kriegsechse | Brutmutter | Sternenkern |
| Türme | Wachturm · Kryo-Bunker | Stachelturm · Giftkessel | Speerwerfer · Feuerschlund | Netzposten · Giftbrüter | Funkensäule · Prismenturm |
| Heldenmodule | Orbitalschlag · Reparaturfeld | Schwarmruf · Giftwolke | Kriegsschrei · Feuersturm | Netzfalle · Giftwolke | Lichtimpuls · Schildchor |
| Design | weißer Panzerstahl, Kobalt, Bernstein-Visiere | Chitin in Ocker und Giftgelb, Sichelarme; Gebäude als Bienenstock und Waben | Schuppen in Oliv und Knochen, Glut; Gebäude aus Fellzelten, Knochenbögen und Feuerstellen | violett-schwarzes Chitin, acht Beine, Seide; Gebäude mit Spinnenbeinen, Netzen und Kokons | schwebende Lichtkörper mit kreisenden Ringen; Gebäude aus weißen Kristallspitzen mit schwebenden Lichtkernen |

**NPC-Lager in der Kartenmitte:** Auf der Zentral-Mesa sitzt das Hauptlager eines einheimischen Volkes, wahlweise **Das Kollektiv** (Cyborgs, Der Synod) oder **Die Vael-Brut** (Brutmutter Ysh'Kara). Im Menü unter „Zentrallager“: Zufall, Kollektiv, Vael-Brut oder keines.
- Das Lager hat 2 Türme, einen Helden und eine Garnison, die nachrückt.
- Es greift ab Minute 5 regelmäßig an.
- Der zentrale Punkt lässt sich erst erobern, wenn das Lager zerstört ist. Wer es zerstört, bekommt +300 Schrott und +120 Xenit (das ganze Team).

### Tech 3: Titanen

Nach Tech-Stufe 2 lässt sich im HQ **Tech-Stufe 3** erforschen (400 Schrott, 250 Energie, 120 Xenit, 45 s). Danach baut die Fabrik **einen Titan** (700 · 350, 45 s, 8 Versorgung). Es kann immer nur einer gleichzeitig existieren.

| Fraktion | Titan |
|---|---|
| Stahlbund | Titan AEGIS |
| Kh'tar | Brutkaiserin |
| Skarr | Urechse Gor'Moth |
| Arachnae | Weltenweberin |
| Lumen | Seraph des Chors |

Titanen haben etwa 3,2-mal so viel Lebenskraft und 2,3-mal so viel Schaden wie die schwere Einheit, dazu mehr Reichweite und Flächenschaden. Sie bevorzugen Gebäude, tragen einen goldenen Ring und vergehen in einer Kette von Explosionen. Die KI erforscht Tech 3 ab etwa Minute 9 und baut ihren Titan, wenn sie es sich leisten kann.

### Wetter & Tageszeit

- Alle 8 Minuten wird es Nacht: Sichtweite der Einheiten −25 %, die Karte wird dunkel.
- Etwa alle 6 Minuten zieht ein Sandsturm auf (60–95 s): Sichtweite −40 %, orangener Dunst. Gebäude sehen unverändert.

## Bauen & Abreißen

- Gebäude wählen → am Handy erscheint ein durchsichtiger 3D-Schatten des Gebäudes (grün = passt, rot = nicht möglich).
  Woanders tippen verschiebt ihn, **✓ Bau starten** baut. Mit Maus folgt der Schatten dem Zeiger, Klick baut sofort (Shift: mehrere).
- Die erlaubte Bauzone zeigt eine dünne, gestrichelte Leuchtlinie am Rand.
- Eigene Gebäude (außer HQ) lassen sich **abreißen**: 75 % der Kosten × verbleibende Lebenspunkte zurück; unfertige Bauten
  bringen die vollen Kosten zurück. Zur Sicherheit zweimal tippen.
- Bei allen Zielaktionen (Bauplatz, Sammelpunkt, Fähigkeit, Wegpunkte, Angriffsbewegung) klappt das Menü weg.

## Einheiten-Designs (vom Spieler gewählt)

- Stahlbund: **Eiserne Legion** – schwarze Panzerrüstung, Totenschädelhelme, rote Augenschlitze, Stacheln, Ketten.
- Kh'tar: **Knochenwespen** in Parasiten-Farben – Schädelköpfe, giftgrün leuchtende Eitersäcke, Flügel, Stachel.
- Skarr: **Sumpfschlächter** – Krokodilköpfe, Fleischerhaken, Schwanzkeule, violette Voodoo-Runen.
- Arachnae: **Stahlspinnen** – gepanzerte Cyborg-Spinnen mit eisblauen Sensoren.
- Lumen: **Knochenengel** – skelettierte Engel mit Knochenflügeln, eisblauem Heiligenschein und Sensen.
Konzept-Skripte: `tools/concepts/`.

## Gebäude-Details

Runde 2: Alle Gebäude tragen die Farben ihrer Fraktion (passend zu den Einheiten) und imposante Aufbauten: Wachtürme, ein hoher Zentralturm und ein Mauerring mit Zinnen um das HQ, Türme an Fabrik, Raffinerie und Spezialgebäude – je Fraktion im eigenen Stil (Stachel-Türme mit Schädeln, Brut-Spitzen mit Eitersäcken, Pfahlhütten mit Haken-Totems, Stahl-Sensormasten, Knochen-Säulenringe mit Heiligenschein).

Alle Gebäude haben beleuchtete Fenster (nachts heller), ein blinkendes Leuchtfeuer in Teamfarbe und – bei Produktionsgebäuden –
ein Tor mit Lichtkegel davor, das sich öffnet, wenn eine Einheit herauskommt: Stahlbund Schiebetor mit Warnstreifen, Kh'tar
Waben-Iris, Skarr Fallgitter mit Feuerkörben und Fahnen, Arachnae Seidennetz, Lumen Lichtportal. Dazu je Fraktion
Rauch aus Schloten, pulsierende Brutsäcke/Eier oder kreisende Lichtsplitter.

## Spielstände & Beenden

- Im Spiel über den Optionen-Knopf (≡) → **Spielstände → 💾 Jetzt speichern** (bis zu 12, im Browser gespeichert).
  Laden dort oder im Hauptmenü. Beim Laden wird die Partie im Schnelldurchlauf exakt nachgerechnet (etwa 2 s für 5 min Spiel).
  Online-Partien, Tutorial und Zuschauer-Partien lassen sich nicht speichern.
- **⏻ Spiel beenden** in den Optionen fragt zweimal nach, bevor die Partie verlassen wird.

## Koop-Kampagne (online)

Im Online-Spiel wählt der Gastgeber in der Lobby unter **Modus** statt „Gefecht“ eine Kampagnen-Mission („Koop 1 …“, freigeschaltet
bis zur eigenen Kampagnen-Stufe). Alle menschlichen Mitspieler kämpfen gemeinsam in Team A, jeder mit seiner gewählten Fraktion;
die Gegner der Mission werden je zusätzlichem Mitspieler 40 % stärker. KI-Plätze werden im Koop ignoriert, verbündete KI der
Mission bleibt, solange Platz ist (max. 4 Parteien). Sieg schaltet die nächste Mission für alle Mitspieler frei.

## Replays

Jede Partie (Gefecht, Kampagne, Online als Gastgeber) wird aufgezeichnet: nur Startwerte und eure Befehle, die Simulation
rechnet alles exakt nach. Am Ende **📼 Replay teilen** → kurzer Code (meist wenige KB) zum Kopieren oder Teilen;
auf der GitHub-Seite auch als Link. Ansehen im Menü unter **Replays**: „▶ Letzte Partie“ oder „Code einfügen“.
Wiedergabe als Zuschauer mit voller Sicht und bis zu 4× Tempo. Nach Spiel-Updates kann ein altes Replay abweichen (Hinweis erscheint).

## Sprachansagen

Wichtige Ereignisse werden angesagt: Basis angegriffen, Punkt erobert/verloren, Held gefallen, Gebäude fertig, Tech-Stufe,
Titan bereit, Sandsturm, Kartenereignisse, Sieg/Niederlage. Im Claude-Artefakt spricht eine Claude-Stimme, auf der
GitHub-Seite die Sprachausgabe des Browsers (deutsche Stimme, falls vorhanden). Ein- und ausschalten im Menü unter
Grafik (🔊 Ansagen / 🔇 aus). Häufige Meldungen werden gedrosselt, damit es nicht dauernd redet.

## Spezialgebäude (ab Tech-Stufe 2, eines pro Spieler)

| Fraktion | Gebäude | Wirkung |
|---|---|---|
| Stahlbund | Radarstation | Riesige Sicht (950): deckt einen großen Kartenbereich auf |
| Kh'tar | Tunnelnetz | Neue Einheiten schlüpfen am Tunnel statt an der Brutwabe (Nachschub an der Front) |
| Skarr | Kriegstrommel | Eigene Einheiten im Umkreis: +20 % Tempo, +10 % Schaden |
| Arachnae | Netzfeld | Feinde im Umkreis werden um 40 % verlangsamt |
| Lumen | Teleporter | Neue Einheiten erscheinen am Teleporter; Schilde im Umkreis laden doppelt so schnell |

Kosten 300 Schrott und 150 Energie, Bauzeit 35 s. Die KI baut ihr Spezialgebäude ab etwa Minute 7.

### Juggernauts

Juggernauts sind die schwere Belagerungseinheit jeder Fraktion: Belagerungs-Mech, Brutkoloss, Kriegsechse, Brutmutter und Sternenkern. Die Regel folgt der gemeinsamen Lore.
- **Ab Minute 3** zählt jede produzierte Einheit (außer Held und schwerer Einheit) ihren Schrottwert. Bei **1000 Schrott**, also etwa 3 Trupps, schließt sich **gratis ein Juggernaut** an. Er braucht keine Tech-Stufe.
- Es kann immer nur **ein** Gratis-Juggernaut gleichzeitig leben. Erst wenn er fällt, zählt der Fortschritt wieder.
- Juggernauts (auch selbst gebaute schwere Einheiten) **greifen bevorzugt Gebäude an** und machen **+25 % Gebäudeschaden**.
- Erkennbar am **goldenen Ring**. Ein Hinweis erscheint, wenn ein eigener oder feindlicher Juggernaut dazukommt. Der Fortschritt steht im HQ-Fenster.

### Schadensarten (gemeinsamer Farbcode)

| Art | Farbe | Wirkung |
|---|---|---|
| Kinetik | gelb #ffcf4a | stark gegen Infanterie |
| Feuer | rot #ff5a2a | setzt in Brand (Schaden über Zeit) |
| Energie | magenta #ff3bd0 | durchschlägt Panzer, EMP lähmt Maschinen |
| Kryo | eisblau #5ae0ff | verlangsamt das Ziel |
| Toxin | grün #7aff3a | macht verwundbar (+30 % Schaden) |

Jede Einheit hat eine **Schwäche** (×1,8 Schaden), manche auch eine **Resistenz** (×0,45). **Der farbige Ring unter jeder Einheit zeigt ihre Schwäche.** Schüsse, Strahlen und Einschläge leuchten in der Farbe ihrer Schadensart. Dazu kommen die Panzerklassen Infanterie, leicht, schwer und Gebäude mit Waffen-Modifikatoren. Der Tooltip jeder Einheit in der Fabrik nennt Schadensart, Schwäche, Resistenz und Schild.

### Ressourcen & Fortschritt

- **Schrott und Energie:** wie bisher, aus HQ, Raffinerien und eroberten Strategiepunkten.
- **Xenit (neu):** Jede Basis hat eine türkis leuchtende **Xenit-Ader** und einen **Schrotthügel** in der Nähe. Ein **Extraktor** (je Fraktion eigener Name, z. B. Nektarbohrer, Lichtbohrer) wird direkt daraufgesetzt.
  - Er fördert 1,2 Xenit/s bzw. 3 Schrott/s, bis das Vorkommen leer ist (1500 bzw. 4000). Das Vorkommen schrumpft sichtbar.
  - Freie Ecken der Karte haben ebenfalls Vorkommen, um die es sich zu kämpfen lohnt.
- **Verbesserungen im HQ (mit Xenit):** Waffen und Panzerung je 2 Stufen, +12 % pro Stufe, 25 s Forschung. Kh'tar zahlen 25 % weniger.
- **Relikte (Meta):** Nach jeder Partie gibt es Relikte, 1 pro 20 gefördertes Xenit plus 25 für einen Sieg (5 bei Niederlage). Sie werden im Browser gespeichert.
- **Relikte-Shop** (Menü → Partie): Dort gibt es **Lackierungen**, die rein optisch sind und keinen Spielvorteil bringen. Gekauft wird einmal, danach kann man sie pro Fraktion anlegen. Mitspieler sehen die Lackierung online ebenfalls.

  | Lackierung | Preis |
  |---|---|
  | Standard | frei |
  | Aschegrau | 60 |
  | Nachtschatten | 100 |
  | Blutrot | 100 |
  | Frostweiß | 120 |
  | Goldglanz | 180 |
  | Neon-Glut | 240 |

### Brutalität & Effekte

- **Treffer je nach Material:** Fleisch spritzt Blut, Chitin grüne Säure, Metall Funken, Lumen-Wesen zerstieben in Licht. Blutflecken bleiben am Boden liegen (bis zu 420); verwundete Infanterie hinterlässt eine Blutspur.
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
| Extraktor | 150 · 0 | 20 s | 4 | Nur auf Xenit-Ader oder Schrotthügel; fördert Xenit bzw. Schrott |

Türme bekommen ebenfalls Höhenvorteil. Artillerie hat mehr Reichweite als Türme und ist deshalb der Konter gegen Turmstellungen; Mörser richten zusätzlichen Gebäudeschaden an. Die KI baut selbst Depots, Raffinerien und Türme, auch an ihren Strategiepunkten.

### Held mit Ausrüstung

Vor jeder Partie wählt man **Waffe**, **Panzerung** und **Modul** des Helden:

| Slot | Optionen (Namen je Fraktion) | Wirkung |
|---|---|---|
| Waffe | Weitschuss / Nahkampf-Salve / Ausgewogen (z. B. Railgewehr, Schrotkanone, Plasmagewehr) | Reichweite und Schaden gegen Feuerrate und Flächenschaden; das Modell trägt sichtbar eine andere Waffe |
| Panzerung | Schwer / Leicht / Regeneration | +40 % LP bei −15 % Tempo, +25 % Tempo und Sicht, oder starke Selbstheilung |
| Modul (je Fraktion 2) | siehe Fraktionstabelle (z. B. Orbitalschlag, Schwarmruf, Feuersturm, Netzfalle, Lichtimpuls) | Aktive Fähigkeit (Taste E), Abklingzeit 40–50 s |

Der Held regeneriert sich außerhalb des Kampfes und erobert doppelt so schnell.

### Heldenfahrzeuge

Der Fahrzeug-Button (Taste **V**) lässt den Helden ein Fahrzeug materialisieren. Ein zweiter Druck lässt ihn aussteigen.
- Im Fahrzeug ist der Held schneller, und das Fahrzeug fängt Schaden mit einem eigenen Puffer ab. Ist der Puffer aufgebraucht, wird das Fahrzeug zerstört, und ein neues gibt es erst nach 30 s.
- **Stufe 1** ist ab Spielbeginn verfügbar. Die **Stufen 2–5** werden im HQ ausgebaut und kosten Schrott, Energie und Xenit.
- **Ab Stufe 3** ersetzt die Fahrzeugwaffe die Handwaffe.

| Stufe | Stahlbund | Kh'tar | Skarr | Arachnae | Lumen |
|---|---|---|---|---|---|
| 1 | Hoverbike „Sperling“ | Flügelkäfer | Raptor-Reittier | Springspinne | Lichtgleiter |
| 2 | Hover-Quad „Keiler“ | Panzerkäfer | Kampf-Ankylo | Weberläufer | Prismaschlitten |
| 3 | Hover-Jeep „Mastiff“ (Gatling) | Säurespeier-Käfer | Kriegsechse mit Schützenturm | Giftläufer | Bogenläufer (Blitzbogen) |
| 4 | Schützenpanzer „Bastion“ (Zwillingskanone) | Brutpanzer | Dornenrücken | Netzfestung (Kryo) | Resonanzkoloss (Kettenblitz) |
| 5 | Hoverpanzer „Goliath“ (Granatwerfer) | Schwarmmutter-Koloss (Säure-Mörser) | Gor'Moth-Jungtier (Feueratem) | Brutwagen der Weberin | Sonnenschiff (Orbitalstrahl) |

### Helden-Skilltree & Rückkehrort

Der **Stern-Button mit Plus** (Taste **T**) öffnet den Skilltree. Eine goldene Zahl am Button zeigt freie Skillpunkte.

- **Erfahrung:** für Abschüsse durch die eigene Armee (×1,5, wenn der Held selbst trifft), zerstörte Gebäude und Türme, eroberte Punkte, fertige Bauwerke und das zerstörte Zentrallager.
- **Stufen:** 1 bis 7. Jede neue Stufe gibt 1 Punkt. Damit reichen die Punkte für 6 der 9 Fähigkeiten, man muss sich also entscheiden.
- In jedem Ast muss erst Stufe 1 gelernt sein, bevor Stufe 2 geht, und so weiter.

| Ast | Stufe 1 | Stufe 2 | Stufe 3 |
|---|---|---|---|
| **Angriff** | Waffenmeister: +15 % Schaden | Scharfes Auge: +15 % Reichweite und Sicht | Vernichter: doppelter Schaden gegen Ziele unter 30 % |
| **Überleben** | Zähigkeit: +25 % Lebenskraft | Lebensraub: heilt 12 % des Schadens | Unbeugsam: Rückkehr nach 15 s, Schild mit 25 % der Lebenskraft |
| **Taktik** | Kommandeur-Aura: eigene Einheiten im Umkreis +10 % Schaden | Schnelle Module: Fähigkeit lädt 30 % schneller | Teleport: Held springt zum gewählten Ort, alle 60 s |

**Rückkehrort:** Im selben Fenster wählt man, wo der Held nach dem Tod zurückkehrt (nach 30 s): am HQ oder an einem eigenen Strategiepunkt, auch im Zentrum, sobald man es hält. Geht der Punkt verloren, kehrt der Held am HQ zurück. Die KI lernt ihre Skills selbst, jede mit einer anderen Reihenfolge.

**Vollbild:** Button oben rechts oder im Menü. Wo der Browser Vollbild nicht erlaubt (z. B. iPhone-Safari), erscheint ein Hinweis.

### Balance – wie geprüft

Mit `tools/balance-sim.js` spielt die KI alle 20 geordneten Paarungen der fünf Fraktionen gegeneinander (beide Startpositionen), mit zufälliger Helden-Ausrüstung und einem NPC-Zentrallager. Die KI nutzt nur normale Befehle wie ein Spieler, baut also auch Türme und Extraktoren und forscht Verbesserungen. Partien ohne zerstörtes HQ werden nach 40 Minuten nach Punkten gewertet.

Stand mit Helden-Skilltree und Juggernauts (160 Partien, je Fraktion 32):

| Stahlbund | Kh'tar | Skarr | Arachnae | Lumen |
|---|---|---|---|---|
| 41 % | 50 % | 59 % | 44 % | 56 % |

Bei 32 Partien liegt die zufällige Schwankung bei etwa ±9 Prozentpunkten. Vor der Abstimmung lagen die Arachnae bei 25 % und Stahlbund und Lumen bei rund 65 %.

Einschränkung: Das ist KI gegen KI. Menschen spielen Stärken anders aus (Mikro, Höhenvorteil, Netzfallen). Echtes Balancing braucht später Spieltests.

---|---|
| Stahlbund – Kollektiv | 14 : 16 |
| Stahlbund – Vael-Brut | 14 : 16 |
| Kollektiv – Vael-Brut | 13 : 17 |
| **Siegquote gesamt** | Stahlbund 47 %, Kollektiv 48 %, Vael-Brut 55 % |

Bei 30 Partien pro Paarung liegt die zufällige Schwankung bei etwa ±9 Prozentpunkten. Alle Paarungen liegen innerhalb davon. Auf der neuen 4-Basen-Karte mit allen 6 Einheiten pro Fraktion (60 Partien, 1 gegen 1): **Stahlbund 50 %, Kollektiv 50 %, Vael-Brut 50 %** (Paarungen 9:11, 11:9, 9:11).

Einschränkungen: Das ist KI gegen KI. Menschliche Spieler nutzen Stärken anders, zum Beispiel Mikro-Management oder Höhenvorteil. Echtes Balancing braucht später Spieltests und Statistiken aus Online-Partien.

---

## Tutorial

Im Menü unter **Modus → Tutorial**. Es führt interaktiv durch alle Systeme, mit 24 Schritten:
- **Grundlagen:** Kamera, Zoom, Auswahl, Rahmen, Bewegen, Strategiepunkte, Ressourcen.
- **Aufbau:** Einheiten bauen, Türme, Depot und Raffinerie, Extraktor auf Xenit.
- **Kampf:** Gefecht gegen aufgetauchte Kh'tar und die Schadensarten mit ihren Schwächen-Ringen.
- **Steuerung und Held:** Kontrollgruppen, Heldenfähigkeit, Skilltree und Rückkehrort.
- **Fortschritt:** Waffen- und Panzerungs-Verbesserungen, Tech 2, Juggernauts und Zentrallager, Tech 3 mit Titan.
- **Oberfläche:** Minikarte und Einstellungen.

Jeder Schritt erklärt die Aufgabe, und der passende Button pulsiert golden. Ist die Aufgabe erfüllt, geht es automatisch weiter. Benötigte Ressourcen stellt das Tutorial bereit, Forschung und Produktion laufen im Zeitraffer. Jeder Schritt lässt sich überspringen. Der Abschluss bringt einmalig +30 Relikte.

## Kampagne „Landung auf Keth-9“

Im Menü unter **Modus → Kampagne**. Du spielst den Stahlbund mit Serra Vahn; Ausrüstung und Lackierung aus dem Menü gelten. Missionen werden nacheinander freigeschaltet (im Browser gespeichert), der erste Abschluss bringt **+40 Relikte**. Das aktuelle Ziel steht oben in der Leiste.

| # | Mission | Ziel | Gegner | Besonderheit |
|---|---|---|---|---|
| 1 | Landung auf Keth-9 | 4 Strategiepunkte 45 s halten | Kh'tar (schwächere KI) | Einstieg |
| 2 | Xenitfieber | 300 Xenit fördern | Skarr | Zentrallager: Kollektiv |
| 3 | Das Brutnest | Zentrallager der Vael-Brut zerstören | Arachnae | Lumen-Chor als KI-Verbündeter |
| 4 | Die lange Nacht | 10 Minuten überleben | Kh'tar + Skarr | 1 gegen 2 |
| 5 | Entscheidung am Riss | alle feindlichen HQs zerstören | Lumen + Arachnae | Zentrallager: Kollektiv |

Gegner-KIs haben je nach Mission ein gedrosseltes Einkommen (55–85 %), damit die Schwierigkeit ansteigt.

## Sound & Musik

Die Musik wird live im Browser erzeugt (WebAudio, ohne Audiodateien) und passt sich an:
- **Jede Fraktion hat ihren eigenen Stil:**
  - Stahlbund: heroisches d-Moll mit Sägezahn-Flächen
  - Kh'tar: schnelles, surrendes Phrygisch
  - Skarr: Stammestrommeln in a-Moll
  - Arachnae: unheimliche Ganztonleiter
  - Lumen: helles Lydisch mit Glockentönen
  - Im Menü läuft eine ruhige Fläche.
- **Dynamisch:** Je mehr sichtbar gekämpft wird, desto mehr Schichten kommen dazu: Bass, Trommeln, Snare, Hi-Hats und schließlich ein Arpeggio. In ruhigen Phasen klingt die Musik wieder ab.
- **Jingles** für Sieg, Niederlage, Heldenstufe, Tech-Stufe, Juggernaut-Ankunft (Horn) und Titan (tiefes Dröhnen).
- **Hall** auf Explosionen, Railgun, Scharfschuss, EMP und Raketen; ein Kompressor hält die Lautstärke im Rahmen.
- **Ton-Button** oben rechts: Musik & Effekte → nur Effekte → aus (wird gespeichert).

## Karten

Die Karte wählst du im Menü unter **Karte**. Alle Karten sind für die vier Startplätze spiegelsymmetrisch, also fair. Beim Partiestart wird die gewählte Karte erzeugt, das dauert ein bis zwei Sekunden.

| Karte | Charakter |
|---|---|
| Der Riss | Kreuzförmige Bergkämme mit Schluchten, Zentral-Mesa (Original) |
| Lavaschlucht | Lavaseen trennen die Flanken, kurze Kämme um die Mitte, zusätzlicher Energiepunkt je Basis |
| Giftdelta | Viele Giftsümpfe, offene Flächen, drei Punkte je Basis |
| Inselplateaus | Erhöhte Plateaus mit Rampen (Höhenvorteil!), Lavaseen dazwischen |
| Canyons | Enge Korridore durch zusätzliche Kämme, verbreiterte Schluchten |
| Zufallskarte | Aus einer Zahl (Seed) erzeugt: Kämme, Seen, Punkte, Vorkommen, Plateaus. 🎲 würfelt neu, „Seed eingeben“ übernimmt den Seed von Freunden. Der Generator prüft, dass alle Basen und Punkte erreichbar sind. |

Die Kampagne nutzt die Karten ebenfalls: Xenitfieber spielt im Giftdelta, Das Brutnest auf den Inselplateaus, Die lange Nacht in den Canyons und Entscheidung am Riss in der Lavaschlucht. Online gilt die Karte des Gastgebers.

## Online-Rangliste

Im Menü unter **Rangliste** (nur im Claude-Artefakt, nicht auf der GitHub-Vollbildseite). Gespeichert wird in der Datenbank des Artefakts.
- **Wer einträgt:** Nur wer die Datenbank beschreiben darf, das ist der Besitzer des Artefakts. Er trägt seine eigenen Partien ein. **Hostet er ein Online-Spiel, trägt er am Ende die Ergebnisse aller Mitspieler ein** (Schlüssel ist der Spielername). Eingeladene Freunde sind Viewer und lesen nur, ihre Solo-Partien zählen deshalb nicht.
- **Punkte:**
  - Sieg gegen Menschen +30, Niederlage −10
  - Sieg gegen KI +10, Niederlage −3
  - Kampagnen-Mission geschafft +15
  - Minimum 0
- Angezeigt werden die Top 25 mit Siegen und Niederlagen sowie der meistgespielten Fraktion.
- Da es keinen eigenen Server gibt, ist die Rangliste ein Freundschaftsvergleich und nicht fälschungssicher.

## Kartenereignisse

Ab etwa Minute 4 passiert alle 3–5 Minuten zufällig ein Ereignis. Es wird mit einem Hinweis und einem pulsierenden Kreis auf der Minikarte angekündigt:
- **☄ Meteoriteneinschlag:** 6 s Vorwarnung, dann ein Einschlag mit 120 Schaden im Umkreis. Zurück bleiben **Xenit-Brocken**, je +50 Xenit für den, der sie zuerst einsammelt (eine Einheit darüber laufen lassen).
- **📦 Nachschubkapsel:** landet nach 6 s. Wer zuerst eine Einheit hinschickt, bekommt +220 Schrott und +90 Energie.
- **🦎 Wildtier-Herde** (nur mit Zentrallager): Vier Wesen des einheimischen Volks ziehen quer über die Karte und greifen an, was ihnen in den Weg kommt.

## Endstatistik

Am Ende jeder Partie gibt es eine **Verlaufsgrafik des Armeewerts** aller Spieler. Gelbe Linien markieren Schlüsselmomente. Darunter stehen eine Tabelle mit zerstörten und verlorenen Einheiten, gefördertem Xenit und Heldenstufe sowie eine Liste der Schlüsselmomente mit Uhrzeit: Held gefallen, Tech-Stufen, Juggernaut, Titan, Zentrallager zerstört, ausgeschieden.

## Schwierigkeit & Spieltempo

- **Schwierigkeit** (Menü): Leicht 60 %, Normal 100 %, Schwer 135 %, Brutal 175 % Einkommen der KI-Gegner. Ein KI-Verbündeter im 2-gegen-2 bleibt normal.
- **Spieltempo:** Der Tempo-Button oben rechts schaltet im Einzelspiel zwischen 0,5×, 1×, 1,5× und 2× um, im Zuschauermodus bis 4×. Online ist er ausgeblendet.

## Verhalten der Einheiten

Mit dem **Schild-Button (G)** wechselt die Auswahl ihr Verhalten. Der Buchstabe am Button zeigt den Modus (A/D/P):
- **Aggressiv:** greift jeden Gegner in Sicht an.
- **Defensiv** (Standard für eigene Einheiten): greift nicht von sich aus an, wehrt sich aber, sobald sie selbst oder eine eigene Einheit in der Nähe angegriffen wird. Sie verfolgt höchstens etwa 230 Einheiten weit und kehrt dann an ihren Platz zurück.
- **Passiv:** schießt nie von sich aus, nur auf ausdrücklichen Angriffsbefehl. Praktisch zum Durchlaufen oder Ausweichen.
- **Angriffsbewegung (X) und Patrouille** greifen in jedem Modus alles auf dem Weg an. KI-Einheiten sind immer aggressiv.

Beim **Bauen** ist das Baumenü eine kompakte Leiste. Nach der Wahl eines Gebäudes klappt sie weg, oben bleibt nur eine schmale Leiste, und die Kamera zoomt etwas heraus, damit die gelben Baubereiche sichtbar sind.

## Steuerung

| Aktion | Touch (Android / Quest) | Maus & Tastatur (Windows) |
|---|---|---|
| Einheit auswählen | Antippen · 2× tippen: gleiche Einheiten im selben Haufen · 3× tippen: alle dieses Typs auf dem Bildschirm | Linksklick (Doppel-/Dreifachklick ebenso), Shift = hinzufügen |
| Auswahlrahmen | Gedrückt halten (Ring füllt sich) + ziehen | Linke Maustaste ziehen |
| Bewegen (Formation) | Auf Boden tippen | Links- oder Rechtsklick auf Boden |
| Angreifen | Auf Gegner tippen | Klick auf Gegner |
| Kamera | 1 Finger ziehen, 2 Finger schieben / Pinch-Zoom | WASD / Pfeiltasten, Bildrand, Mausrad (zoomt zum Mauszeiger) |
| Minikarte | Tippen/ziehen = Kamera | Linksklick = Kamera, Rechtsklick = Bewegen |
| Kontrollgruppen 1–4 | Kurz = auswählen (2× = Kamera hin), lang = speichern | 1–4 / Strg+1–4 oder Shift+1–4 |
| Angriffsbewegung · Patrouille · Stopp · Zur Basis | Buttons | X · R · H · B |
| Heldenfähigkeit | Stern-Button, dann Ziel | E |
| Bauen (Türme & Gebäude) | Kran-Button, Gebäude wählen, Platz antippen | C |
| Held: Skilltree & Rückkehrort | Stern-mit-Plus-Button | T |
| Fabrik / ganze Armee / Abbrechen | Buttons | F / Q / Esc |
| Produktion abbrechen | Einheiten-Button gedrückt halten | Rechtsklick auf Einheiten-Button |
| Verhalten der Auswahl (aggressiv → defensiv → passiv) | Schild-Button | G |
| Wegpunkt-Kette | Wegpunkt-Button, dann Ziele nacheinander antippen; nochmal Button = fertig | Shift + Klick auf Boden (auch Shift + Rechtsklick auf Minikarte) |
| Sammelpunkt der Fabrik | Fabrik wählen → „Sammelpunkt“ → Boden oder Minikarte antippen | Rechtsklick auf Boden oder Minikarte, während die Fabrik ausgewählt ist |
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
