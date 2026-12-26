# RTS „Rostfront“ – aktueller Stand & offene Punkte

_Zuletzt aktualisiert: 2026-12-24_

## Stand
- 3D-Prototyp, spielbar unter https://claude.ai/artifact/V5HmWZCHqfr4g42Uvcpnxq
- 5 spielbare Fraktionen (hum/kt/sk/ar/lu) mit je 6 Einheiten, Held + Ausrüstung, 2 Turmtypen, Gebäuden.
- NPC-Zentrallager (cyb/ali, wählbar „Zentrallager“), sperrt den Mittelpunkt, Bonus beim Zerstören.
- 5 Schadensarten mit Farbcode, Schwächen-Ringe, Kryo verlangsamt, Toxin verwundbar, Feuer brennt, Lumen-Schilde.
- Ressourcen: Xenit-Adern + Schrotthügel, Extraktor-Gebäude, Waffen-/Panzerungs-Upgrades im HQ, Relikte am Ende.
- Online-Multiplayer bis 4 Spieler (room/presence), 4-Basen-Karte, Bündnisse.
- Gore: Gibs, Leichen, Blut/Säure/Licht je Fraktion.
- Helden-Skilltree (3 Äste × 3, Stufe 1–7), Erfahrung im Gefecht, wählbarer Rückkehrort, Teleport; KI lernt selbst.
- Eigene Architektur für alle 5 Fraktionen: Lumen (luBld, Kristalle/Lichtringe), Kh'tar (ktBld, Waben/Bienenstock), Arachnae (arBld, Spinnenbeine/Seide/Kokons), Skarr (skBld, Zelte/Knochen/Feuer).
- Juggernaut-Regel: ab Minute 3 je 1000 Schrott Einheitenwert ein Gratis-Juggernaut (max. 1 lebend), schwere Einheiten bevorzugen Gebäude, +25 % Gebäudeschaden.
- Vollbild: Button oben rechts + im Menü, mit webkit-Präfix und Hinweis, wenn blockiert.

## Nächste Schritte (vom Nutzer festgelegt, 2026-12-17, Runde 2)
- A) Grafik Runde 2: ERLEDIGT (npcDef: Kapselgelenke, Rippenkäfig Kollektiv, gedimmte Vael-Brut; KTX/SKX/ARX Gebäudedetails via withX).
- B) Sound & Musik: ERLEDIGT (MSTY je Fraktion, musTick-Scheduler mit Kampf-Intensität MUS.heat, sting() Jingles, Busse SFXB/MUSB + Hall REVS, Ton-Button 3 Stufen, rf-snd).

## Erledigte Schritte Runde 1 (2026-12-17)
1. **Grafik überarbeiten** (Wunsch für beide Spiele): Einheiten filigraner (Lathe/Capsule/abgeschrägte Platten, Gelenke, Leuchtstreifen),
   Türme/Gebäude detaillierter und unterschiedlicher. Fraktionsweise: Stahlbund → Kh'tar → Skarr → Arachnae → Lumen → NPC. Nach jeder Fraktion Link geben.
   - Erledigt: global abgerundete Kästen (RoundedBoxGeometry), glattere Zylinder/Kugeln; Stahlbund-Einheiten neu (humDef: PCP Kapseln, PTP Torso, PHM Helm), Stahlbund-Gebäude mit Details (HUMX) und schmalen Teamringen (thinT).
   - Erledigt: Kh'tar-Einheiten neu (ktDef, Gottesanbeterinnen), Arachnae dünnere Beine + Sanduhr-Leuchtmarken statt Leuchtkugeln, Skarr schlanker (Kapseln, kürzerer Schwanz), Lumen-Glow gedimmt (×0.32).
   - Grafik-Runde 1 abgeschlossen. Mögliche Runde 2: Kollektiv/Vael-Brut (NPC) neu, Gebäude Kh'tar/Skarr/Arachnae mit mehr Kleinteilen.
2. Kampagne: erledigt (5 Missionen, CAMP-Array, goalCheck(), Fortschritt rf-camp, Einkommens-Handicap hc je Spieler).
3. Tech 3 / Titanen: erledigt (FAC[f].units.titan aus heavy abgeleitet, titanBusy, Tech-Stufe p.tech=2, Modell = heavy ×2,45 mit Goldring).
2. **Kampagne** (Missionen).
3. **Tech 3 / Titanen**.

## Tutorial (2026-12-17): ERLEDIGT – TSTEPS (24 Schritte, d()-Bedingungen, info-Schritte, Highlight .tuthl, Zeitraffer in tutUpdate, +30 Relikte einmalig rf-tut).

## 2026-12-17 abends: ERLEDIGT
- Heldenfahrzeuge (VN/VW/VPOOL/VCOST, Befehle veh/vup, vehDef-Modelle, Puffer vhp, Tutorial-Schritt).
- Bug: Start-Einheiten steckten fest (standen auf gesperrten Feldern) → neue Startformation vor dem HQ + spawn() setzt auf nächstes freies Feld.
- Spiel-Link für den Nutzer jetzt GitHub Pages: https://bobklippe.github.io/iron-rift/rts/

## Karten: ERLEDIGT (setMap/mapDef/MAPS, regenMap beim Start, MAPG-Gruppe, Zufall mit Seed + Erreichbarkeitsprüfung MAPOK). Online-Rangliste: ERLEDIGT (Artefakt-db, Regel ranks read view/write admin, Gastgeber/Besitzer trägt alle Mitspieler ein, Schlüssel = Spielername; rankInit/rankUI/rankRecord).
## (alt) Karten-Plan
- Entscheidung Nutzer: BEIDES – 3–4 handgebaute Karten (Lavaschlucht, Giftdelta, Inselplateaus, Canyons) + Zufallsgenerator per Seed (teilbar).
- Karte muss beim Partiestart neu erzeugt werden (Gelände ~2 s); Kartenwahl im Menü; Karte+Seed in cfg (online mitsenden).
- Danach: Online-Rangliste.
- Erledigt heute: Doppeltipp = gleiche Einheiten im Haufen, Dreifachtipp = alle dieses Typs auf dem Bildschirm.

## Erledigt (2026-12-17 spät): Modi aggressiv/wachsam/passiv (u.st, Befehl stance, Taste G) + kompaktes, wegklappendes Baumenü. Untere Leiste immer einzeilig (fitBar: Knopfgröße 28–46 px aus freier Breite, schmale Minikarte <720px). Als Nächstes: neue Ideen sammeln.
## (alt) Plan
- Einheiten-Modi aggressiv/wachsam/passiv (wachsam = wehrt sich auch, wenn Nachbarn angegriffen werden, verfolgt nicht weit, kehrt zurück).
- Baumenü: kompakte Leiste + klappt beim Platzieren weg (schmale Leiste oben, Kamera zoomt leicht raus).
- Danach: neue Ideen sammeln (Nutzerwunsch).

## In Arbeit (2026-12-17, Nutzerwunsch, VOR Koop-Kampagne)
✅ A. Folgeaktionen (Sammelpunkt, Fähigkeit, Wegpunkt usw.): Menüs klappen weg wie beim Bauen.
✅ B. Baureichweite statt fetter gelber Kreise dezent darstellen.
✅ C. Bauen per Touch: 3D-Schatten setzen, verschieben, „✓ Bau starten“. Maus: Klick baut sofort (Nutzerentscheid).
✅ D. Abreißen eigener Gebäude: Rückerstattung 75 % × Lebensbalken (Nutzerentscheid); unfertige Bauten 100 %.
✅ (Runde 1) E. Gebäude detailreicher, je Fraktion verschieden, Licht, Fenster, Tore; Tor-Animation bei Einheitenausstoß.
Gebäude-Details: Ebene `DSTY`/`addDetail`/`animDet` (Raycast-Platzierung der Fenster/Tore, Cache `DETC`); Tor-fx 'gate' (Netz 'G').
Danach: 9) Koop-Kampagne, dann Balance.

## AKTUELLER AUFTRAG (2026-12-18, Reihenfolge verbindlich)

### 3. Detail-Durchgang (gestartet 2026-12-18) – Plan
- Phase A (klare Wünsche, ohne Auswahl): Schüsse kommen exakt aus den Läufen (automatische Mündungserkennung aus dem Modell),
  Rückstoß beim Schuss, Nahkampf-Schlaganimation, Springer springen, Flieger fliegen höher mit Schräglage, Gleiter schweben weich und neigen sich in Kurven.
- Phase A Teil 1 ✅ (2026-12-18): Mündungen geprüft (Markerbilder je Einheit): vorhandene muz-Werte stimmen meist, Auto-Erkennung war schlechter → verworfen.
  Fahrzeugwaffen ab Stufe 3 schießen aus eigenen Läufen (VMZ in vehNew, v.vehMuz), sonst Held-Mündung um Sitzhöhe angehoben.
  Rückstoß (topG zurück, schwere Waffen stärker), Nahkampf-Ausfall nach vorn, Schräglage in Kurven + Nase runter bei Schwebenden/Fliegern/Lumen,
  Arachnae-Springspinne (Fahrzeug 1) hüpft.
- Nutzer-Entscheidungen Phase B (2026-12-18): Gore „so extrem stark wie nur möglich“ (Gliedmaßen abtrennbar, Zerfetzen bei Explosionen, Blutlachen, Teile bleiben liegen);
  Effekte im Fraktionsstil (hum Leuchtspur+Hülsen+rote Laser, kt grüne Säurebatzen, sk Knochenspeere/violettes Voodoo-Feuer, ar cyan Pulslaser/Netze, lu weiße Lichtstrahlen/Kettenblitze; Schadensart-Farbe als Rand);
  Kamerawackeln bei großen Explosionen, in Optionen abschaltbar. Gore-Regler in Optionen (Standard Extrem) für Spiele mit Freunden.
- Phase B Teil 1 ✅ (2026-12-18): Extrem-Gore (PARTS: echte Modellteile als Klone fliegen weg, bluten, bleiben liegen; goreDie bei Tod,
  goreHit trennt im Kampf Gliedmaßen ab; mehr Blut/Lachen; Gibs ×1,6). Optionen: Gore wenig/mittel/extrem (CFG.gore, Standard extrem),
  Kamerawackeln an/aus (CFG.shk). Fraktionsstil-Schüsse (factFx): hum Hülsenauswurf + Rauch + rote Laserseele, kt tropfende Säure,
  sk violette Voodoo-Funken + Knochenspeer-Spur, ar cyan Pulssegmente, lu weiße Lichtseele + Kettenblitz-Optik (nur optisch, kein Zusatzschaden).
  Testhaken __rts.hurt(id,amt,w).
- Phase B Teil 2 ✅ (2026-12-18): factBoom (hum Feuer+Rauchsäule+Funken+Druckring+Brandfleck, kt Gaswolke+Säurespritzer, sk violette Flammen+Knochensplitter (GIBC.bone),
  ar Elektro-Blitzbögen+Splitter, lu Lichtsäule), Mündungsfeuer-Formen je Fraktion, Einschlagkrater + Erdbrocken bei Raketen/Mörsern.
- Auswahl-Betrachter kann jetzt Videos (option.video = /_blob/…). 5 Gefechtsvideos (fx_<f>, Aufnahme tools/concepts/recfx.js, MP4) liegen als Fragen fx_hum … fx_lu
  (A passt / B nachbessern + Notiz). ✅ Nutzer: alle 5 „passt so“. DETAIL-DURCHGANG ABGESCHLOSSEN. Nächstes Thema: Karten zu klein → Nutzer wählt: Kartengröße wählbar Klein (2400×1800) / Mittel (1,5×) / Groß (2×), mehr Spieler → größer vorgeschlagen. IN ARBEIT.
  Plan: `let W,H`; allocGrids() legt hg/hzg (HS), blk-Gitter (C=20, GW/GHh/N), Nebel (FC=30, FW/FH, VIS/EXP) neu an; setMap(id,seed,msz) skaliert alle mapDef-Koordinaten
  mit k (s 1 / m 1,5 / l 2), Pools/Plattformen leicht größer, bei k>1 zusätzliche Punkte/Lagerstätten; CEN neu; MAPKEY mit Größe; CFG.msz 'auto'|'s'|'m'|'l'
  (auto: ≤2 Spieler s, 3 m, 4 l); netCfg/Replay/Spielstand speichern msz; Menü-Chips. Terrain wird bei regenMap ohnehin neu gebaut.
  ✅ EINGEBAUT (2026-12-18): allocGrids, scaleMapDef (+ Zusatzpunkte/-lager), Basis-Layout/Startkamera/Sammelpunkt relativ zu BASE0, Nebel-Shader mit Uniform uFWS.
  + Größer (3×, 'xl') und Noch größer (4×, 'xxl') auf Nutzerwunsch (5×/6× nach Rückfrage verworfen: am Handy kaum spielbar). Technik wächst mit:
    Höhenraster HS=2·MK ab 3×, Geländenetz bis 2× Segmente, Bodentextur 2048 ab 3×, Deko-Mengen ×MK, weitere Punkte/Lager ab 3× und 4×.
    Messung (Testrechner ohne GPU): Start Klein 10 s, Groß 13 s, 4× 18 s; KI-Sim 4× ≈ 9× langsamer als Klein (≈5 ms/Tick).
  Kampagne/Tutorial immer Klein. Getestet: alle Größen laden, KI-Simulation auf Groß läuft, Replays identisch, Online ok.
- TD-Sitzung gebeten (Nutzerwunsch), Effekte/Gore/Animationen aus dem Detail-Durchgang ins TD zu übernehmen.
- Phase B (Auswahl im Betrachter, mit Videos/Bildern): Geschoss-/Laser-/Blitz-Stil je Fraktion, Explosionen, Gore-Stärke (Blut, abgetrennte Teile).
- Danach: Nutzer an „Karten zu klein“ erinnern.

### Fahrzeuge neu (2026-12-18) – Stand
- `vehNew(f,L)` in rts/index.html (vor `modelDef`) ersetzt im Spiel `vehDef` (alt bleibt für Vergleich). Liefert {d,s,L,hover}: Fahrzeuge haben jetzt bewegliche Teile
  (Beine 'y'/'z', Flügel/Ruder 'flap', Düsenrotoren 'spin'; Animation in syncScene über v.vlegs) und Schweben (v.vehHov).
- Stahlbund: Hover-Bike, Hover-Quad, Hover-Jeep, Flak-Hoverpanzer, schwerer Hover-Kampfpanzer (alle ohne Räder).
  Kh'tar: Aasfliege, Sprungkäfer, Säureraupe, Stachelpanzer-Käfer, Schwarmmutter. Skarr: Sumpfraptor, Panzerkroko, Kriegswaran+Sänfte,
  Dornenrücken+Voodoo-Turm, Gor'Moth+Kampfturm. Arachnae: Springspinne, Rennspinne, Giftläufer, Netzfestung, Brutwagen-Koloss.
  Lumen: Knochengleiter-Sarg, Rippenschlitten, Gebeinläufer, Grabkoloss, Totenschiff.
- 25 Auswahlen (A bisher / B neu) liegen im Auswahl-Betrachter (fragen veh_<f>_<L>, Modelle m_vehA/B_<f>.json, Export tools/concepts/exportveh.js).
- ✅ EINGEBAUT nach Nutzerwahl (2026-12-18): alle B außer Lumen Stufe 3 = A (altes Modell via vehDef('lu',3)). Wünsche umgesetzt:
  Stahlbund 3–5 Seitenspoiler, Heckflosse (5 groß), Frontflügel/Schürze wie Lok-Schienenräumer; Stufe 3 MG-Geschützturm.
  Kh'tar 2 hüpft (gait 'hop'), 3 gleitet schlängelnd ohne Beine (ax 'wave') und schießt kleine Säuregeschosse mit großer Reichweite
  (VW kt[0]: dmg 10, rof .55, rng 320), 4 Hakenspritzen-MG (VW kt[1]: mg Toxin 10/.24s), 5 fliegt (hover 1.6) und spuckt Säurebälle mit
  Giftspur, die 3 s große Säurepfützen hinterlassen (VW kt[2]: dmg 58, pool:[70,3] → fields k 'acid'). Lumen 4 Engelsflügel aus Federn, 5 Wikingerschiff.
- Säurepfützen auf Nutzerwunsch wieder entfernt (2026-12-18): kt Stufe 5 = Säureball dmg 84, splash 64, nur Giftspur-Optik (trail:1). Pool-Mechanik (pool:[r,t]) bleibt im Code, ungenutzt.
  kt Stufe 3 dmg 13 (rof .55, rng 320, splash 16, dot [3,2]).
- Balance: KI-Simulation 160 Spiele: hum 45, kt 56, sk 48, ar 47, lu 53 % (unverändert, KI kauft nur Fahrzeugstufe 1 → Stufen 3–5 in der Sim wirkungslos).
  Einzelziel-DPS Fahrzeugwaffen (Stufe 3/4/5): hum 77/41/36 · kt 24/42/37 · sk 30/47/97 (Flammen, Reichweite 175) · ar 34/22(+Netz)/30 · lu 26/40/44.
  Ausreißer angeglichen (Nutzer ok): Stahlbund-MG Stufe 3 rof .13→.28 (≈36 DPS), Skarr-Flammen Stufe 5 dmg 34→20 (≈55 DPS). Idee: KI soll später höhere Fahrzeugstufen kaufen.
1. ✅ (2026-12-18: legionRole/ktNew/skRole/arRole/luRole, Titan via modelDef(f,'titan')) Einheiten je Rolle mit eigener Grundform/Silhouette (Nutzer hat Tabelle bestätigt): Späher, Sanitäter, Elite, Artillerie, Schwere, Titan je Fraktion
   verschieden; Infanterie + Helden bleiben. Stahlbund: Jetpack-Jäger, Feldscher (Rückentank+Greifarme), Scharfrichter-Schütze (Kapuze/Mantel),
   Raketen-Läufer (zweibeinig), Belagerungs-Mech mit Kanzel, Titan eigener Kriegsmech. Kh'tar: Flugwespe, Brutamme, Mantis-Elite, Säuremörser-Käfer,
   Panzerkäfer-Koloss, Schwarmkönigin. Skarr: Raptor-Reiter, Schädelmasken-Schamane, Doppelbeil-Berserker, Katapult-Echse, Kroko-Gigant, Gor'Moth.
   Arachnae: Springspinne, Injektor-Spinne, Spinnenkriegerin (Taur), Mörser-Spinne, Spinnen-Mech, Matriarchin-Festung. Lumen: Schädel-Irrlicht,
   Laternen-Engel, Racheengel (Klingenflügel+Speer), Knochenrad (bleibt), Seraph 6 Flügel, Lichtkoloss. Nach jeder Fraktion Gruppenbild schicken.
1b. ✅ Nutzer: Kh'tar und Lumen sehen noch zu gleich aus → mehr Varianz für ALLE Fraktionen: je Rolle 2 neue kreative Vorschläge
   NEBEN dem aktuellen zeigen, Nutzer wählt je Rolle. Kh'tar: auch Skorpione, Hundertfüßer, Gottesanbeter, Falter usw.; Lumen: nicht alle Kegel/aufrecht
   – Schneidersitz schwebend, Flügel statt Beine, Energiewolke, vier Beine, dürre Beine + Schwebegeneratoren, waagerecht fliegend, Phaseshift.
   Konzept-Skripte: tools/concepts/<f>2.js (window.__concept 1=A, 2=B). Kh'tar- und Lumen-Varianten sind gebaut (kt2.js, lu2.js),
   ✅ EINGEBAUT (chosenDef/CHOICE in index.html, Konzeptcode aus tools/concepts/*2.js). AUSWAHL GETROFFEN (2026-12-18, Betrachter-Antworten; A=aktuell, B=Konzept-Variante A, C=Konzept-Variante B):
   Kh'tar: Inf C Ameise, Späher C Libelle, Heiler C Leuchtkäfer, Elite C Gottesanbeterin, Art A, Schwer A, Titan B Riesenskorpion.
   Lumen: Inf C Energiewolke, Späher B Superman-Flieger, Heiler B Flügel statt Beine, Elite A, Art A, Schwer B Todesengel-Gleiter, Titan C vierarmiger Knochenengel.
   Stahlbund: Inf B Schildträger, Späher B Schädel-Drohne, Sani C Kampfpriester, Elite C Cyborg-Assassine, Art A, Schwer C Juggernaut (Hammer in LINKE Hand), Titan C Riesenmech.
   Skarr: Inf B Speerwerfer, Späher C Flugechse, Sani A, Elite C Dornen-Berserker, Art B Schildkröten-Mörser, Schwer C Dreihorn, Titan B Sumpfhydra MIT 3 echten Köpfen.
   Arachnae: Inf C Zecken-Drohne, Späher B Flug-Spinnendrohne, Sani C Reparatur-Krabbler, Elite C Skorpion-Mech, Art B Netzkatapult (Beine vorne/hinten am Körper, nicht schwebend),
   Schwer C Stahl-Tausendfüßer, Titan A (Matriarchin-Festung) mit den Beinen von C (Weberknecht-Stelzen). Betrachter: 35 Fragen (3D, m_<tag>.json). Danach Stahlbund, Skarr, Arachnae genauso.
   Auswahlverfahren (Nutzerwunsch 2026-12-18): Chat-Bilder sind zu klein → eigenes Werkzeug „Auswahl-Betrachter“ als Claude-Artefakt:
   je Seite alle Versionen einer Einheit als eigene, eng zugeschnittene Einzelbilder (Einheit füllt das Bild), Pinch-Zoom,
   Antippen = vormerken, nochmal Antippen = bestätigen (Sicherheitsabfrage), dann automatisch nächste Seite; Antworten in der
   Artefakt-Datenbank, Claude liest sie aus. Soll künftig für ALLE Auswahlen genutzt werden. Porträts: tools/concepts/portrait.js
   (Einheit allein vor einfarbigem Hintergrund) + crop.py (Zuschnitt).
2. Fahrzeuge neu: je Stufe grundverschiedener Typ (Tabelle im Chat bestätigt). AUSNAHME Stahlbund: alle 5 futuristisch, stromlinienförmig,
   aggressiv, SCHWEBEND ohne Räder (Hover-Bike, -Quad, -Jeep, Flak-Hoverpanzer, schwerer Hover-Kampfpanzer).
3. Danach tiefer Detail-Durchgang für Einheiten UND Fahrzeuge (Nutzerwunsch): Fortbewegungsstile, Animationen, Lackierungen, Gliedmaßen, Effekte
   viel unterschiedlicher, aber im Fraktionsdesign: Gliedmaßen bewegen sich, Schüsse kommen wirklich aus den Läufen, Springer springen,
   Flieger fliegen, Gleiter hovern weich; Schuss-/Schlaganimationen, Kugeln, Laser, Blitze, Explosionen, Gore. Selbst weitere Details überlegen,
   an entscheidenden Stellen Vorschläge MIT Screenshots machen.
4. ERINNERN: Nutzer findet die Karten viel zu klein → nach Punkt 3 ansprechen.
- Nach Änderungen an Einheiten/Fahrzeugen/Gebäuden die TD-Sitzung informieren.

## NEU – hat Vorrang (Nutzerwunsch 2026-12-17): brutalere Einheiten-Designs
- Je Fraktion 5 grundverschiedene, brutale/furchteinflößende/böse Konzepte, je als Gruppenbild: Held + Infanterie + schwere Einheit + Artillerie.
  Nutzer wählt je Fraktion eins → dann ALLE Einheiten dieses Konzepts ausbauen und Gruppenbild aller Einheiten mit Held zeigen.
- Nacheinander: Stahlbund → Kh'tar → Skarr → Arachnae → Lumen (Feedback fließt in nächste Runde).
- Lumen: engelartig bleibt Pflicht, aber dunkle/bedrohliche Engel (gefallene Engel, Seraphim mit Augen/Feuerflügeln, Racheengel …).
- Technik: Konzepte über `window.__defHook(f,role,lo)` aus Scratchpad-Skripten einspeisen (kein Ballast in index.html), je Konzept frische Seite (Geometrie-Cache).
- Konzept-Dateien: `tools/concepts/<fraktion>.js` (+ `shot.js` für Gruppenbilder). Stahlbund: 5 Konzepte gezeigt (1 Eiserne Legion, 2 Schlachthaus-Cyborgs, 3 Gasmasken-Sturmtrupp, 4 Henkersorden, 5 Todesmaschinen) → Nutzer wählte 1 „Eiserne Legion“: als `legionDef`/`legionMake` in index.html eingebaut (alle Rollen außer Fahrzeuge; Titan = schwere Einheit skaliert). Kh'tar: 5 Konzepte gezeigt (1 Klingenbrut, 2 Parasitenschwarm, 3 Panzerkäfer-Horde, 4 Knochenwespen, 5 Tiefenbrut) → Nutzer wählte 4 mit Farben/Leuchten von 2: `ktNew`/`ktWaspMake` eingebaut. Skarr: 5 Konzepte gezeigt (1 Schlachthäuter, 2 Drachenblut-Krieger, 3 Sumpfschlächter, 4 Schädeltotem-Schamanen, 5 Eisenschuppen-Legion) → Nutzer wählte 3 mit Leuchten von 4: `skNew`/`skCrocMake` (violette Runen) eingebaut. Arachnae: 5 Konzepte gezeigt (1 Witwenkult, 2 Schädelweberinnen, 3 Brutmütter, 4 Stahlspinnen, 5 Knochenjäger) → Nutzer wählte 4: `arNew`/`arSteelMake` eingebaut. Lumen: 5 Konzepte gezeigt (1 Gefallene, 2 Seraphim des Zorns, 3 Racheengel, 4 Leere-Engel, 5 Knochenengel) → Nutzer wählte 5: `luBoneMake`/`LUBONE` ersetzt `luDef`. ALLE FRAKTIONEN FERTIG. Fahrzeuge (`vehDef`, Namen `VN`) im neuen Stil angepasst (2026-12-18). Gebäude Runde 2 erledigt. Koop-Kampagne erledigt (`NET.coop`, `coopCfg`, Lobby-Modus). Balance-Durchgang erledigt (2026-12-18).
- Danach weiter mit I (Gebäude Runde 2), Koop-Kampagne, Balance.

## In Arbeit (2026-12-17, Nutzerwunsch): Reihenfolge
✅ F. Im Spiel: Knopf „Menü“ → „Beenden“, zweimal nachfragen.
✅ G. Speicherstände: in den Optionen anlegen, dort und im Hauptmenü laden (lokal; Technik: Startwerte+Befehle, Laden = schnelles Nachrechnen).
H. (Zwischenstand gepusht: helle Engel) Lumen komplett neu: engelartige Licht-/Energiewesen (Flügel, Heiligenschein, Gewänder), keine Kristallklötze.
✅ (2026-12-18) I. Gebäude Runde 2 (`impDef` Türme/Mauerring, `BPAL`/`palDef` Fraktionspaletten, DSTY-Fensterfarben): imposanter (höher, Türme, Anbauten) für alle Fraktionen; Lumen als Lichttempel.
Danach Koop-Kampagne, dann Balance.

## Großes Paket (Nutzerauftrag 2026-12-17): ALLE Vorschläge, Reihenfolge von Claude
0. ✅ „Wachsam“ → „Defensiv“ umbenennen und Standard für Spieler-Einheiten (KI bleibt aggressiv; Angriffsbewegung/Patrouille greifen immer an).
1. ✅ Schwierigkeitsgrade (leicht/normal/schwer/brutal) + Spielgeschwindigkeit im Einzelspiel.
2. ✅ Wegpunkt-Ketten (Shift/Doppel-Befehl) + Sammelpunkt per Minikarte.
3. ✅ Endstatistik mit Verlaufsgrafik (Armee, Ressourcen) + Schlüsselmomente.
4. ✅ Spezialgebäude je Fraktion (Radar, Tunnelnetz, Kriegstrommel, Netzfeld, Teleporter).
5. ✅ Kartenereignisse (Meteoritenregen mit Xenit, Wildtier-Herden, Nachschubkapsel).
6. ✅ Wetter & Tageszeiten (Sandsturm = weniger Sicht, Nacht mit Lichtkegeln).
7. ✅ Sprachansagen (Claude-Stimme im Artefakt, sonst Web Speech; Schalter im Menü) (tts-Capability im Artefakt).
8. ✅ Replays teilen per Code (RF1.+deflate; menschliche Befehle mit Tick+Index in der Befehlsliste; RPL in index.html).
9. ✅ Koop-Kampagne online.
Status je Punkt hier abhaken.
- Nach allem: Balance-Durchgang (Kurztest nach Spezialgebäuden: Lumen zu stark, Arachnae/Stahlbund schwach – nur 8 Partien je Fraktion).

## Balance (2026-12-18, KI gegen KI, 160 Partien, tools/balance-sim.js 8)
- Vorher (48 je Fraktion): Stahlbund 31 %, Kh'tar 54, Skarr 52, Arachnae 56, Lumen 56.
- Änderungen Stahlbund: Exo-Soldat 145→168 LP, 11→12 Schaden, Kosten 69→64; Lanze 300→330 LP; Belagerungs-Mech 1485→1600 LP;
  Held Serra Vahn 720→760 LP, 26→28 Schaden; Schwächen gestreut (Feldtechniker Feuer, Scharfschütze Energie statt alle Toxin).
- Nachher (64 je Fraktion): Stahlbund 45 %, Kh'tar 56, Skarr 48, Arachnae 47, Lumen 53 – im Rauschbereich (±6). Kh'tar beobachten.

## Offene Punkte / Ideen
- Balance mit Skilltree + Juggernauts (KI-Sim, 160 Partien): Stahlbund 41 %, Kh'tar 50 %, Skarr 59 %, Arachnae 44 %, Lumen 56 % – alles im Rauschen (±9). Nach Spieltests nachjustieren.
- Relikte-Shop ist da (7 Lackierungen, localStorage `rf-relikte`/`rf-shop`, CFG.paint je Fraktion, Paint reist in `load.p` mit). Ideen: Banner, Helden-Skins, Siegesanimationen.

## Bekannte Bugs
- keine bekannten offenen Fehler (Tests: Laden, Bau/Extraktor aller 5 Fraktionen, Online-Mock mit 2 Tabs).

## Neue Grafik (2026-12-24, Nachtauftrag des Nutzers, umgesetzt vom TD-Chat)
- `rts/hd/rf.js` verbindet das Spiel mit den gemeinsamen Modulen aus `tower-defense/hd` (Welten, Schmiede-Modelle, Kulissen, Explosionen, Klänge). Lädt im Hintergrund; schlägt es fehl, bleibt die alte Optik.
- Grafikstufen im Menü: „Neu +“ (high, PC-Standard), „Neu“ (mid, Handy-Standard), „Alt (sparsam)“ (low). Bei zu wenig Bildern sinkt erst die Auflösung, dann die Stufe.
- Welt je Karte: Riss=Rost, Lava=Lava, Delta=Säuresumpf, Inseln=Eis, Canyon=Ruinenstadt, Zufall=Seed % 5.
- Simulation unberührt: gleiche Partie alt/neu nach 60/120/180 s bitgleich.
- Geprüft: Wiederholung bitgleich, Kartengröße 4×, Online zu zweit (Scheinraum), Umschalten alt/neu im Spiel. Beim Umschalten Materialien `dispose()`n, sonst nimmt three alte Uniforms (Bild überstrahlt).
- Lokal testen: Server mit `rts/` und Rückgriff auf `tower-defense/`, oder `bash web/build.sh` und `_site/rts`.
- Neue/geänderte Einheiten- oder Gebäudeformen: Teile ohne Schmiede-Modell erscheinen in alter Form, bis `parts_r.json` ergänzt und `forge.py <fk> -r` gelaufen ist.
- Artefakt ist jetzt mehrteilig (`index.html` + `hd/*`): beim Aktualisieren nur geänderte Dateien schicken (patch), sonst fehlt die neue Grafik.
- Offen: flüssig auf dem Handy und Ton am Gerät prüfen; glühende Mündungen und Mechpanzer-Modelle (Stufe 4/5) aus dem TD übernehmen.

## Hinweise aus dem TD-Chat (2026-12-24)
- Gemeinsam genutzte hd/-Dateien wurden im TD erweitert: hd/actor.js (ARES-Reiter, loadModel 5. Parameter), hd/audio.js (Töne shh/shb/shu), hd/hd.js importiert jetzt hd/beasts.js.
  → Beim nächsten Aktualisieren des RTS-Artefakts hd/hd.js NUR zusammen mit hd/beasts.js (+ Daten hd/ktva*, hd/ktvb*) per publish_files schicken.
- Im TD neu, im RTS (noch) nicht: Fahrer zielt mit Oberkörper, drehende Turbinen, Staub, Fahrzeug-Trägheit, Garage, Fahrzeugrollen mit Energieschild,
  neu modellierte Kh'tar-Fahrzeuge (beasts.js), Ganzkörper-Nahkampf (hd/melee.js), Salven je Handwaffe (hd/salvo.js), neue ARES-Handwaffen (hd/aresw.*).
  Neue Kh'tar-Designs im TD (25.12.): Schwarmkrieger „Fleischparasit“ (3 Varianten, hd/ktinf*, hd/kt.js), Königin Ixa „Bleiches Gesicht“ (hd/ixa*, hd/ixa.js);
  Dazu (7784aa5) Geister-Mantis hd/ktman* (passt zu RTS kt elite) und Riesenskorpion hd/ktsko* (passt zu RTS kt titan), Bewegungen in tower-defense/hd/kt2.js;
  TD 25.12.: alle 5 Völker je 3 Standardkrieger-Varianten; Skarr komplett (Grath hd/grath.js, Berserker/Schamane sksp, Sumpfhydra skhyd, Flugechse skfl, Bewegungen hd/sk.js, hd/sk2.js).
  fertig (de0d697): Libelle hd/ktlib* (kt scout), Leuchtkäfer hd/ktglo* (kt sup), Bewegungen tower-defense/hd/kt3.js, in hd/hd.js loadU.kt (fl, md). web/build.sh kopiert sie noch nicht nach rts/hd. Geteilte hd/actor.js, hd/audio.js und Modell-JSONs (LOD) am 24./25.12. erneut geändert → beim RTS-Artefakt-Update mitschicken. Nutzer gefragt, ob Optik-Teile ins RTS sollen (Trägheit/Rollen würden Simulation ändern) – Antwort offen.
- TD 25.12.: Freund-Feind-Markierung (Bodenring ruhig/zackig, Randlicht, dezent/deutlich/aus) nur im TD – Nutzer fragen, ob fürs RTS.
  hd/actor.js hat Shaderwert uTeam (Standard schwarz = keine Änderung fürs RTS).
- Lore: Skarr-Juggernaut heißt jetzt „Sumpfhydra“. Im RTS ist der Juggernaut die Rolle heavy (Name „Kriegsechse“, Modell Kroko-Gigant), die Sumpfhydra ist dort der Titan → Abweichung, Nutzer fragen.
- TD 25.12. Strom sparen (Handy wurde heiß): hd/world.js render() (ein Durchgang statt Composer, ~60 % schneller), Bildrate begrenzen (pace: 60 Hz, Menü/Pause ~24),
  Figuren außerhalb des Bildes nur 10×/s animieren, getBoundingClientRect/localStorage.setItem nicht je Bild. Fürs RTS angeboten (reine Darstellung) – Antwort offen.

## Strom sparen (2026-12-25, umgesetzt vom TD-Chat auf Wunsch des Nutzers)
- `pace()` in index.html: Bildrate. Handy 60 (90 Hz: 90, 144 Hz: 72), Menü/Pause/Spielende ca. 24, `CFG.fps` auto/spar (30)/frei, Auswahl im Menü unter Grafik. Simulation unverändert (20 Takte/s), Wiederholung bitgleich geprüft.
- `drawScene()`: mit neuer Grafik `HDR.render` (ein Durchgang, hd/world.js) statt Composer; Abweichung im Mittel 1 von 255. Unter Neu+ am Handy Schatten jedes zweite Bild. Nebeltextur 25x je Sekunde.
- Test: `rspw.js` im Scratchpad (alter gegen neuen Bildaufbau).

## Neue Modelle aus dem Tower Defense (2026-12-25, Nachtauftrag, umgesetzt vom TD-Chat)
- `rts/hd/neu.js` (`HDR.neu`) hängt Skelett-Figuren, Heldenfahrzeuge 1–5 und Gebäude ein. NUR Grafik: kein `sr()`, kein Eingriff in die Simulation (rdet/rrep/rnet geprüft).
  Rollen-Zuordnung in `RM`, Heldenwaffen `HW` (nach `load.w`), Gebäude `BM`. Fahrzeuge mit VK=.76 verkleinert. Fehlt etwas, bleibt das alte Modell (`v.act` = neue Figur, `v.neu` = neues Gebäude).
- Laden: `HDR.neu.load(f)` Figuren (alle Völker zuerst), dann `HDR.neu.more(f)` Gebäude + Fahrzeuge. Gemeinsames Lademodul `tower-defense/hd/crew.js` (Schalter `c.rts`).
- Alle Rollen der fünf spielbaren Völker sind neu. `RB`/`RS` in `neu.js` = Geschütze und Kolosse ohne Skelett (Pakete `rtkt/rtsk/rtar/rtlu/rthu`, Skripte `tower-defense/art/rt*.py`), Technik aus `hd/beasts.js` (Fußsetzung, Turm, Schweif, Flügel) in einer um 1/k vergrößerten Welt (`crawl`). Alle Beine eines Tiers = ein Zeichenaufruf je Teil (`T.legs`, `T.tear` reißt eins ab). Kampfpriester/Assassine: Paket `stsp`.
- Einheimische ebenfalls neu: Pakete `rtcy` (Sprinter, Schrottsammler, EMP-Läufer, Mörserläufer, Synod) und `rtal` (Brutpfleger, Sprengkäfer, Spucker, Brutmutter Ysh'Kara), Skripte `tower-defense/art/rtcy.py`, `rtal.py`.
- Füße: `ak` in `beasts.js` = Sohlenhöhe aus der Fußgeometrie (Sohle statt Knöchel auf dem Boden), gilt auch für die TD-Fahrzeuge.
- Alte Pakete `rf_{hum,kt,sk,ar,lu}` sind leer (nichts greift mehr zu, Test `miss.js`), `rf_cyb/rf_ali` enthalten nur noch Lagergebäude und Kleinteile. Erzeugt mit `rts/tools/prune-packs.js` (neu laufen lassen, wenn sich `RM`/`RB` ändert).
- Eigene Basis wird direkt nach den eigenen Figuren geladen (`hdModels`).
- Balance 25.12. (160 KI-Partien): Stahlbund 48, Kh'tar 56, Skarr 46, Arachnae 46, Lumen 51 %. Kampagne mit KI-Spieler je 8: M1 6, M2 6, M3 5/5, M4 5, M5 3 Siege. Neue Zielwerte in `CAMP`: `q` = Schonzeit in s, `tw` = Starttürme, `hp` = Lager-Lebenspunkte.
- Bodenbewuchs `scatter.js` in `rf.js` `H.level`.
- Seite: beide Spiele teilen sich `td/hd` (web/build.sh legt `rts/hd/*` dorthin und biegt den Import um). Im ARTEFAKT liegt weiter alles unter `hd/`.
- Tests: `window.__noauto=1` verhindert das automatische Senken der Grafik.

## Freund-Feind-Markierung (25.12., Nutzer hat zugestimmt)
- `updWR()` in `index.html`: Marken als InstancedMesh (`MKI.fr/foe/hero`), Bodenneigung je Figur gemerkt (`v.mk`). Freund = geschlossener Ring, Feind = zackig, Held mit Richtungspfeil; auch unter Gebäuden. Schmaler Innenring = Schwäche, nur bei Gegnern und ausgewählten eigenen Einheiten. Goldener Außenring = Juggernaut/Titan.
- `setPC()` setzt `PCOL/PUI/PCK` nach jedem `newGame` aus Sicht von `ME`: ich türkis, Verbündete grün, Feinde rot/gelb/pink, Einheimische violett. Zuschauer behalten feste Spielerfarben (`PC0`), die Lobby ebenso. Reine Anzeige, Replays bleiben identisch.
- Ab Kameraabstand 95: ● Freund, ▼ Feind (`drawOverlay`). Einstellung `CFG.mark` dezent/klar/aus im Menü, regelt auch das Randlicht (`HDR.neu.rim`).

## Lager der Einheimischen (25.12.)
- Neue Pakete `nctb` (Kollektiv, `art/ncwt.py`) und `natb` (Vael-Brut, `art/nawt.py`): Wachturm `tl_b/tl_t`, Beiwerk `ka_b/kb_b/kc_b`. Backen: `BPY=… sh art/bake.sh nctb ncwt "back b"` (1024er Texturen, 1 Minute).
- `N.bld` in `hd/neu.js`: Turm mit drehbarem Kopf; Beiwerk (`NDK`: Winkel, Abstand, Teil, Größe) hängt am Hauptlager, steht auf Geländehöhe, ist reine Optik (keine Kollision) und verschwindet mit dem Lager.
- Behemoth (`jugg`) ganz neu, gilt auch für die Vael-Brut hier.
- Achtung Platz: Das Rostfront-Artefakt hat jetzt rund 255,7 von 256 MiB. Vor neuen Modellen erst Platz schaffen (z. B. `rf_ali`/`rf_cyb` erneut kürzen).

## Fahrzeugschild (25.12.)
- Dieselbe Schildblase wie im Tower Defense, je Volk eigener Look. Shader liegen in `tower-defense/hd/vshield.js`, das erzeugt `python3 tower-defense/src/mkshield.py` aus `tower-defense/index.html` (nicht von Hand ändern).
- `shield()` in `rts/hd/neu.js`: Stärke = `u.vhp/u.mvhp`, reine Optik, Simulation unberührt. Treffer kommen aus Richtung des Schützen (`hitBy`, gefüllt in `N.fire`). Sperre > 20 s nach dem Verlassen = zerstört (Blase platzt), sonst blendet sie aus. Unter 35 % färbt sie sich rot.
- Töne `shu/shh/shb` über `sfx`. Nur Neu und Neu+, die alte Grafik (niedrig) hat keinen Schild.

## Artefakt-Speicher (2026-12-26, ✅ ERLEDIGT, RTS-Chat)
- Nutzerwunsch „mach Platz im Rostfront-Artefakt“ (255,7/256 MiB). Analyse: fast alle 450 json/webp unter hd/ werden gebraucht.
- Nutzer wählte: Modelle/Texturen in den Upload-Speicher (assets, 1 GiB) umziehen. Capability assets am Artefakt V5Hm… deklariert (db/room/tts erhalten).
- Ablauf: 450 Dateien als Assets hochladen (Batches b0..b18 im Scratchpad), danach hdmap.js (Dateiname → /_blob/id, per sha256 aus list_assets zuordnen)
  + kleiner Umleiter in index.html (fetch + Image.src: …/hd/<name> → /_blob/…), dann json/webp aus der Artefakt-Version entfernen (publish_files remove).
  JS-Module bleiben normale Artefakt-Dateien. GitHub Pages unverändert (hdmap.js fehlt dort → keine Umleitung).
- Neue Modelle künftig: als Asset hochladen und in hdmap.js eintragen (nicht mehr als Version-Datei).

## Rotoren und Abwind (26.12.)
- Wunsch: bei allem mit Turbinen in beiden Spielen nachsehen; was sich nicht dreht oder keinen Staub aufwirbelt, nachanimieren.
- `tower-defense/hd/rotor.js` (beide Spiele): `rotorBones` hängt die Schaufelblätter fertiger Modelle beim Laden an eigene Knochen (`fanR/fanL`, Tabelle `ROT`), `rotorKit`/`rotorSpin` = Schlieren, Schubflammen, Drehzahl nach Fahrt; `downwash` = Bodenstaub. `jetKit` teilt sich vehicles.js damit.
- Stahlbund-Gleiter (`t_air`): Rotoren, Flamme, Staub. Arachnae-Drohne: Rotoren drehten schon, Staub neu. Flag `wash` in crew.js/hd.js = Stärke des Abwinds.
- Einfache Modelle (niedrige Stufe): drehende Rotorblätter für Schädel- und Spinnendrohne (`ax:'rotor'`), in Rostfront und in den gebackenen TD-Daten `RUNI`.
- Schon vorher in Ordnung: ARES-Fahrzeuge Stufe 1–3 (Turbinen), alle schwebenden Fahrzeuge/Geschütze (`fly` in beasts.js, Staub).
- Flügeltiere (Nutzerwunsch, 26.12.): Flugechse und Lichtengel stoßen je Flügelschlag eine Staubwolke los (`flap` = Schläge je Ablauf in crew.js, `beat` in rotor.js, Stoß im Abschlag); Libelle, Schwarmflieger und Einheimischen-Flieger haben gleichmäßigen leichten Abwind (`wash` < 1).
- Rauch/Staub-Shader: Rand weicher (`smoothstep(1.,.45,d)`), Wolken waren eckig abgeschnitten.
- ✅ Artefakt-Speicher-Umzug fertig (Commit 0fb45c8): 450 json/webp im Upload-Speicher, Zuordnung rts/hdmap.js, Umleiter oben in rts/index.html.
  Neue Modelle fürs Artefakt: upload_asset + Eintrag in rts/hdmap.js, keine json/webp mehr als Version-Dateien.
- 26.12.: Zufallskarten-Generator schiebt Seen aus Bergkämmen (sonst verkleinern/entfernen) – Nutzer sah Wand mitten durch Säuresee. Feste Karten unverändert.
