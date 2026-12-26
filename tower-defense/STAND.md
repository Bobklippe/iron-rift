# Tower Defense – Stand

## Fertig
- **Solo-Kampagne** (`index.html`): 5 Einsätze, Kriegsnebel, Außenposten, Schadensarten, Anmarsch-Anzeigen, Archiv.
- **Arena** (`arena.html`): 4 Basen gegen ein NPC-Hauptlager in der Mitte; 5 Fraktionen; Lanes mit Prozent-Abzweigungen,
  Flanken-Schluchten, Angriffsziele, Juggernauts, Endphase (12 min) und Zeitlimit (20 min); Held mit Twin-Stick, Skilltree,
  Respawn-Ortswahl; Zoom; Gamepad. Modi: Jeder gegen jeden, 2 gegen 2, Koop.
- **Online-Mehrspieler** in der Arena (bis 4 Menschen, Rest KI), Gastgeber rechnet.

## Bekannt / offen
- Kh'tar-Schwarm in der KI-Simulation leicht schwächer.
- Gastgeber-Tab im Hintergrund pausiert das Spiel (Browser drosselt). Kein Wiedereinstieg nach Verbindungsabbruch.
- Ob die Room-Capability auch in `arena.html` (zweite Datei des Artefakts) greift, muss am echten Artefakt getestet werden.

## Nächste Ideen
- Vorschlag (aus dem RTS, mit dem Nutzer abzustimmen): Xenit-Adern als Bauplätze. Ein Bohrer-Turm fördert dort Xenit statt zu schießen und muss verteidigt werden. Xenit bezahlt Turm-Verbesserungen. Relikte als Meta-Währung nur für Kosmetik.
- Heldenwaffen mit Munitionsarten, sichtbare Schrott-Drops, mehr Gore.
- Galaxie-Karte für die Kampagne (Mario-artig, Abzweigungen, Bosse, Geheimnisse), Fraktions-Kampagnen.
- Quellen liegen in `src/`.

## Update: Twin-Stick, freies Bauen, Xenit & Relikte (Kampagne)
- Feste Bauplätze entfernt: Gedrückt halten (Touch) bzw. Rechtsklick öffnet ein Befehlsmenü (Turm hier bauen, ARES-7 hierhin, Orbitalschlag, Außenposten, Bohrturm, nächste Welle). Ungültige Orte zeigen den Grund.
- Schimmernder, animierter Energie-Ring um Basis und aktive Außenposten = Baubereich.
- Twin-Stick für ARES-7: Daumen unten links laufen / unten rechts zielen+feuern, WASD + linke Maustaste, Gamepad (Quest-Controller). Roter Ziellaser. Ohne Eingabe Auto-Angriff wie bisher.
- Vollbild-Knopf (⛶) in Kampagne und Arena.
- Xenit-Adern (bis 4 pro Einsatz, meist im Bereich der Außenposten). Bohrturm 80 Schrott, +1 ✦ alle 4 s während Wellen, wird von Gegnern in 150 Reichweite beschossen, ARES-7 repariert. Spezialisierungen (ab Stufe 3) kosten 6 ✦.
- Relikte ⟡: 1 pro Sieg + 1 pro überlebendem Bohrturm + 1 für 3 Sterne. Ausgabe nur für Lackierungen von ARES-7 (Relikt-Kammer in der Bastion).
- Offen: Xenit/Relikte noch nicht in der Arena; Twin-Stick in der Arena gab es schon.

## Update: Held aufrüsten im Einsatz (Kampagne)
- **Skilltree** (SKILLS-Knopf im Heldenkästchen, Taste K): 1 Punkt pro Heldenstufe, 3 Äste × 3 Stufen – Feuerkraft (Schaden, Feuerrate, Durchschlag), Panzerung (Leben, Regeneration, Schild), Taktik (Tempo, Salve-Ladezeit, Sprungdüsen). Gilt pro Einsatz.
- **Waffenständer** an der Basis (gedrückt halten/Rechtsklick nahe Basis): Waffe mitten im Einsatz wechseln (Strahlgewehr/Rotationskanone/Plasmaklinge).
- **Munitionsmodule** im Hangar (◆ 3 je Schadensart), im Einsatz per MUN.-Knopf / Taste R / Gamepad X umschalten. Kryo verlangsamt.
- Minimap links oben unter der Ressourcenleiste; Grafik: abgerundete Rüstung, Kapsel-Gliedmaßen, eigene Turm-Silhouetten.

## Update: HQ, Trupps, Abzweigungen, Fahrzeuge (Kampagne)
- **Hauptquartier**: gedrückt halten auf die Basis → „Hauptquartier“ (Taste H). Stufe 1 (100) Fußtrupps, Stufe 2 (220 + ✦4) Sturm-Exos & Gleiter-Drohnen, Stufe 3 (360 + ✦8) Läufer-Panzer, +4 Trupp-Limit. Ausbildung Stufe 2–4 (+25 % Leben/Schaden, ab 3: +1 Einheit). Truppentyp jederzeit umschaltbar.
- **Trupps** marschieren die Lanes entlang (Limit 16/20), bleiben bei Feindkontakt stehen und kämpfen bis zum Tod. „Durchbrechen“ (gedrückt halten auf Trupp): 100 m (200 Einheiten) weiter ohne zu feuern. Halten bei 85 % der Lane.
- **Abzweigungen ⑂**: automatisch aus den Pfaden berechnet (`buildJn`), Verteilung per gedrückt halten → „Truppen-Verteilung“ (gewichtete Round-Robin-Zuteilung).
- **Exo-Kaserne** neu: schickt Trupps auf die Lanes (Typ im Turmmenü: St.1 Fußtrupp, St.2 + Exos/Drohnen, St.3 + Läufer-Panzer). Spezialisierungen: Elite-Ausbildung / Schnellrekrutierung.
- **Fahrzeuge** (HQ, 5 Stufen, Schrott + ✦): Hoverbike, Hover-Quad (Schild, Handwaffe aktiv), Hover-Jeep (Gatling-Schütze), Schützenpanzer (Zwillingskanone, Durchschlag 3), Hoverpanzer (zusätzlich Granatwerfer AoE). FZG-Knopf / Taste F / Gamepad LB. Kein Bauen im Fahrzeug; zerstört → 25 s Reparatur.
- Balance-Sim (`sim5.js`, freie Platzierung): Trupps helfen spürbar, aber nicht entscheidend → Gegnerwerte vorerst unverändert.
- Offen: Fahrzeuge für die anderen 4 Fraktionen in der Arena (Liste in lore/UNIVERSUM.md).

## Update: Feedback-Runde (Held, Fenster, Arena-Fahrzeuge)
- Held war im Twin-Stick-Modus unverwundbar (Blockade wurde jeden Frame gelöst) → jetzt greifen Gegner ihn auch beim Steuern an. Leben 420→360, Regeneration nur nach 3 s ohne Treffer (5/s).
- Auto-Feuer auf das nächste Ziel in Reichweite, wenn nicht gesteuert (war vorhanden, getestet).
- Klick/Tipp außerhalb schließt Popup/Kontextmenü/Skillfenster (Kampagne + Arena).
- Munition im HQ für 70 Schrott pro Art (gilt für den Einsatz); Hinweis, wenn keine weitere Munition freigeschaltet ist.
- Arena: Heldenfahrzeuge für alle 5 Fraktionen (VEHF in a4_sim.js, Modelle vehModelF in a3_models.js), Bau/Upgrade per Kontextmenü an der eigenen Basis, FZG-Knopf / Taste V, Snapshot-Sync (4 Bytes pro Spieler), KI nutzt Fahrzeuge.
- Vollbild: im claude.ai-Artefakt-Rahmen nicht vollständig möglich (Einbettung) – echte Lösung: eigenes Hosting (z. B. GitHub Pages / itch.io).

## Einheiten-Designs aus Rostfront übernommen
- Gemeinsamer Baukasten `RTSD` (Eiserne Legion, Knochenwespen, Sumpfschlächter, Stahlspinnen, Knochenengel) im geteilten Teil von `index.html`, Adapter `rtsUnit(fk,role,teamfarbe,höhe)` + `animRL` (Glieder-Animation wie im RTS).
- Kampagne: Fußtrupp = Legion-Infanterie, Schwerer Trupp = Legion-Elite (Teamfarbe Cyan).
- Arena: Truppen (inf), Juggernauts (heavy) und Helden (hero) aller Fraktionen außer dem Stahlbund-Helden ARES-7 (Mech bleibt, Rückfrage an Nutzer offen).
- ARES-7 im Legion-Look (schwarze Panzerung, Schädel-Gesichtsplatte, rote Augen/Leuchtstreifen, Hörner, Schulterstacheln, Kettenringe, rote Banner) – Form und Waffen unverändert.
- Heldenfahrzeuge aller Fraktionen nutzen jetzt die Rostfront-Fahrzeugmodelle (`vehDef` in `RTSD`, `rtsVeh`), Namen an Rostfront angeglichen (Schädelbike „Sense“ … Hoverpanzer „Totenkönig“ usw.). Werte/Waffen der TD-Fahrzeuge unverändert.
- Gebäude & Turmkörper aus Rostfront: `RBLD` (aus bldDef/impDef gebacken, ~90 KB) + `rtsBld(fk,typ,teamfarbe,radius)`. HQ = hq, Exo-Kaserne/Brutstock = fac, Bohrer = ext, Außenposten = depot, Türme: Gatling/Laser/Kryo auf tl-Körper, Raketen/Rail auf th-Körper – die TD-Waffenköpfe bleiben (Lesbarkeit). Arena: Basis und Außenposten im Stil der Besitzer-Fraktion (`styleBase`, `styleOp`).
- Neu backen: RTS-Seite mit Injektion laden (Scratch-Skript `bake.js`), wenn sich Gebäude im RTS ändern.

## Effekte aus Rostfront übernommen
- Fraktions-Mündungsfeuer (factFx), Fraktions-Explosionen (factBoom), Krater mit Erdbrocken, Rückstoß/Nahkampf-Ausfallschritt/Neigung (animPose), Turm-Rückstoß (towerKick).
- Extrem-Gore: echte Modellteile fliegen ab (detachPart/goreDie/goreHit), Blutspuren, Teile bleiben liegen. Schalter im Zahnrad-Menü: 🩸³/²/¹ = extrem/mittel/wenig (localStorage 'ir-gore'), 〰 = Kamera-Wackeln an/aus ('ir-shake').
- Kh'tar-Säureball zieht eine grüne Säurespur im Bogen (acidTrail), auch beim Mitspieler.
- Arena: Fraktionsindex im 't'-Netzereignis, Gore auch beim Client.
- Kh'tar-Fahrzeugwaffen exakt wie Rostfront: St.3 Säurespucke, St.4 Gift-Stachel-MG, St.5 Gift-Stachel-MG + Säureball. **Keine Säurepfützen mehr** (Nutzerwunsch).

## Arena-Skilltree mit Abzweigungen (18.12.)
- 4 Äste: Angriff, Überleben, Taktik (je 4 Stufen) + Fraktions-Ast (3 Stufen, verstärkt die Spezialfähigkeit, je Fraktion eigene Texte in `SKF`).
- Stufe 3 der drei Hauptäste ist eine Abzweigung (exklusiv, `p.fk[b]` 0/1): Durchschlag | Gebäudebrecher, Schnelle Rückkehr | Notschild, Teleport | Kommandeur.
- Stufe 4: Exekution (+50 % gegen Ziele < 30 % Leben), Schildgenerator, Beutejäger (+20 % Schrott).
- Max. Heldenstufe 12 = 11 Punkte für 15 Knoten → echte Entscheidungen. KI lernt reihum inkl. Fraktions-Ast.
- Netz: Byte 2 = m | f<<3 | Abzweigungen<<5.
- Kampagne ebenfalls umgestellt (`HSK`, `G.skf`): Feuerkraft (Durchschlag | Panzerbrecher, dann Exekution), Panzerung (Ablativschild | Notschild, dann Rückkehr-Protokoll), Taktik (Sprungdüsen | Kommandeur, dann Beutejäger), Raketensalve 3 Stufen (12 Raketen, +40 %, Splitterwolke).
- Idee für später: mehr Knoten bei höherem Stufenlimit; dauerhafte Freischaltungen im Hangar.

## Level 1 überarbeitet + Skill-Forschung (18.12.)
- Vorher (Sim): 4 Türme am Zusammenfluss reichten für 20/20 Leben in ~7,8 min. Nutzer wählte Versorgungslimit + Risse schließen.
- Level 1 (`cap:{b:4,o:3},rifts:1`): Basis versorgt 4 Türme, jeder gehaltene Außenposten +3 (`twCap`, `capErr`, HUD ⌂n/m).
- Nach der letzten Welle: Riss-Phase (`startRifts`): je Pfadstart ein Riss (Gegnertyp `rf`, 850 HP × Levelfaktor), schickt alle 12 s (unter 50 % alle 8 s) kleine Trupps. Sieg, wenn alle Risse zu sind. Sim: Held allein braucht ~2 min, Partie gesamt ~10 min.
- Skill-Forschung in der Bastion (`SKLOCK`, `save.skU`): Abzweigung B (2 ◆), Stufe 4 (3 ◆) und Salven-Ast (2/2/3 ◆) müssen einmal erforscht werden, gelernt wird weiter mit Punkten im Einsatz.
- Ideen: Riss-Phase auch für andere Level; Versorgungslimit ggf. für alle Level.
- Testphase: `TESTALL=true` in index.html schaltet alle Einsätze frei (Nutzerwunsch). Vor Veröffentlichung auf false setzen.

## Offene Punkte (Stand 18.12.)
- Einheiten: vom Nutzer gewählte Rostfront-Varianten (RTS 40ac3c2) sind als `RUNI` gebacken übernommen (Skript `tower-defense/src/bakeu.js`, Gebäude `src/bake.js` – beide erwarten three unter scratchpad/three, Pfade anpassen). Arena-Juggernauts nutzen jetzt die Titan-Modelle.
- Fahrzeuge: neue, vom Nutzer gewählte Rostfront-Fahrzeuge (vehNew, RTS 88f3a8a) als `RVEH` gebacken (`src/bakev.js`), inkl. Glieder-Animation (Achsen y/z/flap/spin/wave) und Gangart hop/fly; Namen an neue VN angeglichen. TD-Fahrzeugwerte/-waffen unverändert (RTS hat Kh'tar-Waffen geändert, Säurepfützen auf Stufe 5 – im TD noch nicht).
- Kampagnen-HQ-Panel zeigt beim Fahrzeug-Aufrüsten evtl. noch alte Namen (VEH-Texte prüfen).
- Optional: Rostfront-Fenster/Tor-Details (addDetail) für Gebäude.
- Bei Auswahlfragen an den Nutzer den Auswahl-Betrachter nutzen (siehe Root-CLAUDE.md).
- Balance: Bot verliert Level 3–4 auch mit Truppen (Bot baut keine Außenposten) – echte Spielerrückmeldung abwarten.

## Probestück „Neue Grafik“ in Einsatz 1 (24.12.)
- Entscheidung des Nutzers: im Browser bleiben (Link für Handy, PC, Quest), keine Unreal Engine. Erst Einsatz 1 als Probe, dann nach Zustimmung alle Einsätze und Rostfront (RTS-Chat erst dann informieren).
- Umschalter im Zahnrad-Menü „Grafik alt / neu / neu +“ (localStorage `ir-gfx`: alt, mittel = Handy-Standard, hoch = PC-Standard). „alt“ = alter Look und alter Ton zum Vergleich. ♫/♪ = Musik+Effekte / nur Effekte / aus (`ir-snd`).
- **Blender-Teil** `tower-defense/art/`: `kit.py` (Baukasten, backt alb/nrm/orm/emi + JSON-Netz mit Knochen, `groups` = Einzelteile, `lod` = vereinfachte Stufe), `ares7.py`, `drone.py`, `props.py` (Felsen, Wracks, Ruinen …), `ground.py` (nahtlose Boden-/Fels-/Metalltexturen). Läuft ohne Blender-Programm: `python3 -m venv bl && bl/bin/pip install bpy==5.2.6`, dann `bl/bin/python art/ares7.py`. Ergebnis landet in `hd/`.
- **Spiel-Teil** `tower-defense/hd/`: `hd.js` (Verbindung zum Spiel, `window.HDX`), `actor.js` (Skelett, Animationen per Code, Arm-IK, Körperteile), `world.js` (Licht, Bodenmaterial, Dunst, Feuerbälle, Nachbearbeitung), `audio.js` (16 Effekte, Musik nach Kampfintensität). Nachgeladen per `import()`; scheitert das (z. B. file://), bleibt der alte Look.
- `H.active` in hd.js bestimmt, welche Einsätze den neuen Look haben (derzeit nur 0). Arena ist nicht umgestellt.
- Zeichenlast Handy-Einstellung mit 20 Drohnen: 139 Aufrufe / 484k Dreiecke (alt: 264 / 368k). Bildrate auf echtem Handy und Klang konnten hier nicht geprüft werden – Rückmeldung des Nutzers abwarten.
- Noch alt in Einsatz 1: Fahrzeuge, Trupps und Risse (bekommen aber neues Licht und Metallstruktur).
- Beim Artefakt müssen alle Dateien aus `hd/` mit aktualisiert werden.
- Rückmeldung Nutzer (24.12.): läuft flüssig. Fehler „Teil des Bildes schwarz/flackert nach Raketenturm“: Glanzpunkte vom Explosionslicht wurden auf Metall tausendfach zu hell; OutputPass rechnet auf dem Handy mit halber Genauigkeit und kippt dann ins Schwarze, Bloom verschmiert es. Gegenmittel: Helligkeit auf 48 begrenzt (`wf`) + Farbsperre `SAFE` in Bloom und OutputPass (auch Arena).
- ARES-7 Reichweiten (Nutzerwunsch, nur Kampagne): Strahlgewehr 170 → 400, Rotationskanone 140 → 270; Sichtweite des Helden wächst mit der Waffe (`hSee`). Arena unverändert (Fraktionsbalance).

## Neue Bauwerke/Gegner in Einsatz 1 + Bordwaffen (24.12.)
- Ziellaser auf Wunsch dünn und fast durchsichtig (Kampagne + Arena).
- Neue Blender-Modelle: alle 6 Türme (Stufen 1–3, beide Spezialisierungen), Zitadelle (Ausbau 2/3 sichtbar), Außenposten (Baustelle/aktiv/Ruine), Vael-Jäger, Brecher, Psi-Wächter (`art/towers1|towers2|base|hunter|brecher|psi.py`, Materialien `art/tmat.py`). Einbau in `hd/build.js` (Bauwerke, verschmolzene Netze) und `KD` in `hd/hd.js` (Gegner). Texturen jetzt WebP statt JPG.
- Zeichenlast Einsatz 1: 112 Aufrufe / 484k Dreiecke (alt 262 / 368k).
- **Bordwaffen** (Nutzerwunsch: selbst zielen + eigene Schussarten): Geschoss-Schicht `shotFx/stepShots/drawShots` in index.html (gilt für Arena mit). Arten: tr Leuchtspur, pu segmentierter Laser, nd Stachel, ar Pfeil, bl Säure, wb Netz, zz Blitz, sh Granate.
  - Kampagne (`vehFire`): Jeep = Leuchtspur, Flakpanzer = Laserpulse (Durchschlag 3), Kampfpanzer = Pulse + Granate in den Zielring (Maus: genau zum Zeiger; Stick: erster Gegner in der Bahn, sonst nach Ausschlag). Schaden beim Einschlag. Turm dreht getrennt vom Fahrwerk, auch in der Arena.
  - Arena (`VEHF`: `st` Art, `fc` Farbe, `tw` Zwillingsrohr, `sz` Größe); Netzereignis `v`. Schadenswerte unverändert.
- Fahrzeugstufen 1–2 haben absichtlich keine Bordwaffe (Handwaffe bleibt aktiv).
- **Läufe: echte Mündung, Glut, Rauch** (Nutzerwunsch): Abschnitt „Läufe“ in index.html (gilt für Arena mit). `brlTips` misst die Mündung am Modell, `towerAim`/`aimUnit`/`vehTip` drehen Waffe bzw. Oberkörper zum Ziel; Türme schießen erst, wenn sie ausgerichtet sind. `hot()` = Hitze je Schuss (`gh`), `brlStep` zeichnet Glut (dunkelrot → orange → gelbweiß, Fraktionsfarben) und Rauch.
  - `VTUR`/`vehSplit`: Geschütz (bei Kreaturen der Kopf) je Fahrzeugstufe 3–5 vom Rumpf getrennt, mit festen Mündungen. `lim` = größter Kopfschwenk, danach dreht der Körper mit (`vehBody`).
  - Mitspieler sehen Glut und Schüsse aus dem Rohr ebenfalls (Netzereignisse `t`/`v` mit Schütze).

## Neue ARES-Fahrzeuge (24.12.)
- Blender: `art/shapes.py` (geformte Rümpfe `Hull`, Klingen `fin`, Schädel, Turbinen, Vorschau `preview`), `art/veha.py` (Bike, Quad, Jeep), `art/vehb.py` (zwei Mechpanzer). Vorschau: `python veha.py 1 bild.png a|t|f`, Backen: `python veha.py back`.
- Spiel: `hd/vehicles.js` (`SPEC` = Maße, Drehpunkte, Mündungen, Beine). Bike/Quad/Jeep schweben mit Kurvenlage, Stufe 4/5 laufen auf vier Beinen mit echter Fußsetzung (2-Knochen-IK). Läufe federn einzeln zurück. Werden nach dem Start nachgeladen (`vehSwap`), gelten in allen Einsätzen außer bei Grafik „alt“. Arena nutzt noch die alten Fahrzeuge.
- `kit.GLP=('gl',)`: Leuchtflächen bekommen ein gemeinsames Texturfeld (kein Ausbluten).

## Nachtauftrag des Nutzers (24.12., schläft): Rest des TD komplett in diesem Stil umbauen, danach auch Rostfront
- Reihenfolge: Einsätze 2–5 (eigene Böden/Felsen/Kulissen), fehlende Gegner (Schwarmflieger, Behemoth, Riss), Trupps, Arena mit 4 Fraktionen, dann RTS. Nach jedem Schritt online stellen.
- Neue Texturen `art/biomes.py` (g_/r_ + acid|lava|ruin|ice), Kulissen `art/props2.py` (p_…).

## Welten 2–5 und alle Einheiten im neuen Stil (Nachtauftrag, Teil 1–2)
- **Welten:** `hd/themes.js` beschreibt je Einsatz Licht, Nebel, Farbstimmung, Wetter, Kulisse (`p`) und Lichter (`L`). Boden/Fels `hd/g_*`/`r_*` aus `art/biomes.py`, Kulisse `hd/p_*` aus `art/props2.py`. `HDX.prep(i)` lädt eine Welt erst, wenn sie gebraucht wird.
- **Seen:** `LV[i].lk=[art,anzahl]` (acid, lava, water, cryo) – ins Gelände gegraben, ein Held ohne Schwebefahrzeug nimmt in Lava/Säure/Kryo Schaden (Codex-Eintrag `lake`).
- **Einheiten:** `art/fly.py`, `art/jugg.py`, `art/troops.py inf|hvy|air|tnk` → `hd/fly`, `hd/jugg`, `hd/t_*`. Laden nach dem Start im Hintergrund (`HDX.crew`), `unitSwap()` tauscht laufende Einheiten. Truppen: Klasse `Trooper` in `hd/actor.js`, Oberkörper folgt `userData.top`, Mündungen werden je Bild berechnet.
- **Risse/Portale:** `HDX.portal()` (Shader) für Gegnertore und Risse; `riftHD()` hängt sie an.
- Offen: Arena (`arena.html`) nutzt `hd/` noch nicht; danach Rostfront.

## Arena im neuen Stil + Rostfront (Nachtauftrag, Teil 3–4)
- Arena: alle Fraktionen, Basen, Türme und Karten im neuen Stil (Glue `src/a8_hd.js`, danach `python3 src/asm.py`). Feldname `gry` statt `gh` bei Türmen (Namenskonflikt).
- Schmiede: `art/parts.json` → `art/forge.py <fk> [Filter]` → `hd/f_<fk>.json`. ACHTUNG: ein gefilterter Lauf überschreibt das ganze Paket, danach ohne Filter neu laufen lassen. `forge.py <fk> -r` baut aus `parts_r.json` die Zusatzpakete `f_<fk>_r.json` nur für Rostfront.
- Balance: Einsatz 4 Gegner-HP 2.7, Einsatz 5 HP 2.0.
- Rostfront nutzt `world.js, forge.js, actor.js, audio.js, themes.js` und die Daten aus `hd/` mit. Änderungen dort immer in beiden Spielen testen. `web/build.sh` kopiert sie nach `rts/hd`.
- Offen (nur am Gerät prüfbar): flüssig auf dem Handy, Ton. Später `TESTALL` auf false.

## Fahrzeuge: Reiter, Turbinen, Trägheit (24.12.)
- **Drehfehler behoben:** ARES-7 drehte sich auf dem Fahrzeug im Kreis, sobald das Ziel hinter ihm lag (Winkelsprung ±180°). Jetzt in `hd/actor.js`: `rideTwist` (Drehung bis knapp hinter den Rücken, dann Seitenwechsel mit Schwung über vorne) und `Ares.ride` (Becken fest im Sattel, Wirbelsäule/Brust/Schultern drehen, links führt die rechte Hand, rechts die linke, freie Hand am Lenker, im Jeep Hände am Steuer ohne Waffe). Einfache Modelle und andere Völker: `rideUnit` in `index.html`.
- Die Figur übernimmt die Neigung des Fahrzeugs (`T.sync`); Mündungsglut des Reiters wird erst nach dem Platzieren gezeichnet.
- Automatisches Zielen bleibt beim letzten Gegner, solange kein anderer deutlich näher ist.
- **Turbinen:** `split` in `hd/vehicles.js` trennt beim Laden die Schaufelblätter aus dem Netz (kein neues Modell nötig); Jeep bekommt vier kleine Hubturbinen. Drehzahl folgt Fahrt und Beschleunigung.
- **Staub:** Schwall beim Anfahren, Bremsen, Wenden; sonst gelegentliche Stöße.
- **Trägheit:** `inert` + `VTA` in `index.html` (Kampagne und Arena, auch Mitspieler über `heroInert`): 0,26 / 0,36 / 0,48 / 0,64 / 0,82 s bis Höchsttempo für Stufe 1–5, Bremsen 1,5× so schnell. Höchsttempo unverändert.

## Garage und Energieschild (24.12.)
- **Garage** (Basis gedrückt halten → „Garage“, Taste G, Knopf im HQ-Menü; Kampagne und Arena): Fahrzeuge der Reihe nach freischalten, frei wechseln. Gemeinsamer Code in `index.html` („Garage und Energieschild“): `garInit/garSel/garTick/garHit/garHTML`. `v.own` = höchste freie Stufe, `v.g[l]` = Zustand geparkter Fahrzeuge (werden repariert; zerstört = 25 s, dann 60 %). Arena: `vehPick`, Befehl `vg`, `own` steckt im Fahrzeug-Byte des Netzabgleichs.
- **Testphase:** `TESTALL=true` gibt Menschen alle 5 Fahrzeuge (KI in der Arena kauft weiter). Vor dem Start auf false.
- **Rollen:** Bike am schnellsten, empfindlich, kein Schild · Quad leichter Schild (lädt 5 s nach letztem Treffer, nach Bruch ebenfalls nach 5 s) · Jeep · Mechpanzer · schwerer Mechpanzer am trägsten, zäher Schild (nach Bruch 12 s). Kampagne Tempo 1,95/1,7/1,5/1,3/1,12, Hülle 160/270/450/720/1050, Schild 0/110/0/0/480. `VTA` 0,24–0,9 s. Andere Völker gleiches Muster (`VEHF`).
- **Schildblase:** `vehShield` (eigener Shader `VSV/VSF`): schillert, Blitze, Wellen, Treffer stauchen/dehnen, unter 35 % rot, zerplatzt beim Bruch. Farbe je Volk `SHC`. Treffer werden aus dem Sinken von `v.sh` erkannt, funktioniert daher auch beim Mitspieler. Töne `shh/shb/shu` in `hd/audio.js`.

## Gedrückt halten (24.12.)
- Kontextmenü ging oft nicht auf: Zonen der Steuerknüppel (untere 58 %, links/rechts je 38 %) kannten kein Halten, jeder losgelassene Finger brach das Halten ab, 9 px Zittern genügten zum Abbruch, verlorene Berührungen blockierten. Jetzt `holdOn/holdOff/ptrReset` (Kampagne `index.html`, Arena `src/a6_ui.js`): überall 0,42 s halten, Toleranz 14 px, gelber Ring zeigt den Fortschritt, Ziel ist der Punkt beim Aufsetzen. Ist der andere Steuerknüppel ausgelenkt, kommt in den Knüppelzonen kein Menü. Am PC auch mit linker Maustaste, solange nicht mit Tastatur gesteuert wird.
- Schildblase 20 % durchsichtiger.
- Vorschlag „mehr Druck auf Außenposten“ angenommen, siehe nächster Abschnitt.

## Außenposten: Turmlimit, Brutnester, Boni (24.12.)
- **Turmlimit in allen Einsätzen** (`cap:{b,o}`): Basis 4/5/5/6/6, je Posten +3.
- **Brutnester** (nur Kampagne, `updNests/nestUp/nestDown`, Gegnertyp `ns`, `o.st==='nest'`): Ab Welle 1 zählt immer ein freier Posten herunter (gefallene zuerst, dann die fernsten), 55 s, danach 45 s; ARES-7 daneben hält an. Höchstens 3 Nester. Nest schickt alle 18–22 s Brut (`e.nb`), die mit jedem Trupp stärker wird; jedes stehende Nest macht alle neuen Gegner 20 % zäher. Nach dem Zerstören kostet der Posten 70 statt 120 (`opCost`). Sieg erst, wenn alle Nester weg sind.
- **Boni** (`OPB`, `LV[i].bo`): scr Schrottwerk, rep Werkstatt, trp Feldkaserne, rad Zielradar. Arena: Gabelposten scr, Vorposten trp (max. +2 je Trupp), Schluchten abwechselnd rep/rad.
- **Wellen steiler:** Gegner-HP +13 % je Welle statt 9 % (`hpW`, `LV[i].gr`).
- **Sim** (Bot läuft wirklich zu den Posten): gutes Spiel gewinnt 5/5 mit 16–20 Leben; nur Gatlings: Einsatz 1 knapp, ab 3 verloren; Einigeln: Einsatz 1 mit 8 Leben, 2–5 verloren.
- **Arena-KI** spart jetzt auf Posten und steigt zum Bauen aus dem Fahrzeug (vorher kaum Übernahmen).
- **Bastion in der Testphase kostenlos** (`cores()/rels()/payB`, `TESTALL`): echter Vorrat bleibt, `save.pre` = Stand vor den Testkäufen, Knopf „Testkäufe zurücksetzen“. HQ-Preise im Einsatz unverändert.
- **Offen:** Fahrzeuge der vier anderen Völker sind noch die klotzigen Rostfront-Formen (nur Oberflächen verfeinert), neu modelliert sind nur die von ARES.

## Großer Grafikumbau: Einheiten, Fahrzeuge, Gebäude, Terrain (24.12., läuft)
- **Wunsch des Nutzers:** alle Einheiten viel besser (auch Animationen, Effekte, Licht), dann Fahrzeuge der anderen Völker neu, Kh'tar zuerst, jeweils mit eigenem Schild-Gegenstück (Wolke, Kuppel, Nebel …) und ähnlicher Staffelung wie ARES. Danach auch Gebäude, Türme und Terrain. Vorher ausgiebig im Web recherchieren. Den Nutzer auswählen lassen, wo es sinnvoll ist (auch künftig).
- **Fertig:** Fahrzeugschild schützt Fußtruppen in der Blase und heilt sie langsam (`covIn/garCover/garHeal`, `br` = Radius 74/112, `hl` = 2,5 / 3,5 % je s; Treffer zehren am selben Schild; Arena auch für Verbündete, nicht für Titanen, Drohnen, Läufer-Panzer).
- **Fertig:** Kh'tar-Fahrzeuge 1–5 (`art/kt.py` Formen/Material, `art/ktveh.py` Modelle, Vorschau `python art/ktveh.py 1..5 bild.png a|t|f`, backen `back a|b`, danach **immer** `python3 art/lodsplit.py ktva ktvb`: Handys laden nur `*_lod.json`). Laufzeit `hd/beasts.js` (`BEAST[fk].S[stufe]`, für weitere Völker einfach ergänzen; `H.beasts.make/load/sync`), wird erst geladen, wenn das Volk mitspielt. Sechs Beine mit echter Fußsetzung, Flügel, Raupenwelle im Vertex-Shader, nachschwingender Brutsack, schillerndes Chitin.
- **Schild-Aussehen je Volk:** `VSX[schildfarbe]` in `index.html` (Kh'tar = Sporenwolke), sonst `VSF`. Für Skarr, Arachnae, Lumen noch offen.
- **Test-Hinweis:** `kvs2.js`-Tests müssen über `vehToggle` einsteigen, sonst fehlt die Bordwaffe; im langsamen Testbrowser Spielzeit mit `update()` vorspulen.
- **Danach:** Helden und Truppen von Kh'tar, Skarr, Arachnae, Lumen (wirken im Vergleich zu ARES dünn und zerfallen optisch in Einzelteile).


## Nahkampf, Handwaffen, Salven (24.12.2026)
- **Regel:** Nur Nahkämpfer schlagen zu, Fernkämpfer schießen auch aus nächster Nähe. Doppelkämpfer (Brecher in der Kampagne, alle Volkstruppen in der Arena) können beides. Schlaganimationen nur für neue Modelle; bei neuen Helden/Truppen/Fahrzeugen der anderen Völker nachziehen (ganzer Körper, wuchtig, je Waffe eigene Art).
- `hd/melee.js`: Schläge, Schweife, Krater, Risse (`scar`), Druckwellen. `hd/actor.js`: Klinge zweihändig, fünf Schläge (`CUT`), leicht-leicht-schwer; `whirl()` = Tornado-Haltung, auch im Sattel.
- `art/aresw.py` baut die drei großen Handwaffen auf eigenem Texturbogen (`hd/aresw*`). `art/fixlod.py` nach jedem Backen geskinnter Modelle mit LOD ausführen.
- **Salven je Handwaffe** (`SVD`, `svNew`, `svTick`, gemeinsamer Teil von index.html; Darstellung `hd/salvo.js`): Klinge = Zerstörungstornado (4x Tempo, lenkbar, auch auf Bike/Quad), Rotationskanone = Kugelhagel, Strahlgewehr = Sonnenlanze, Fahrzeug mit Bordkanone = Raketensturm. Bastion: `sal` (5 Stufen, Dauer/Schaden/Fläche), `orb` (5 Stufen, je ein Folgeeinschlag). Skill-Ast `v` = Dauer/Schaden/Fläche.
- **Arena:** Stahlbund wechselt die Handwaffe an der Basis (`HWS`, `p.hw`, Befehl `hw`). Salve: Skill-Ast `f` und Heldenstufe (alle 3 Stufen), Orbital: Folgeeinschläge ab Stufe 4/7/10. Netz: Ereignis `S`, Waffe und Salvenstatus im `place`-Byte.
- **Balance Arena:** `fm`/`nm` = Schaden fern/nah, `ch` = stürmt, `sb` = Gebäudeschaden, `td` = Turmschaden. Stahlbund und Lumen fern, Kh'tar und Skarr nah, Arachnae Allrounder. Behobener Altfehler: Kh'tar/Skarr griffen Soldaten von Stahlbund/Arachnae nicht an (`flies()`).
- **Offen:** Andere Völker bekommen wechselbare Handwaffen und eigene Salven zusammen mit ihren neuen Modellen. Danach Nah-/Fernkampf-Optik für ihre Truppen. Kampagnen-Bot nutzt keine Salven, Schwierigkeit mit Salven also nur gefühlt prüfbar.
- **Gewählt (25.12.2026):** Kh'tar-Krieger = C Fleischparasit, Königin Ixa = D Bleiches Gesicht. Einheiten eines Volks teilen nur Material, Farbe und Stimmung, müssen sich aber in Umriss, Gangart und Angriff klar unterscheiden.
- **Bestätigt (25.12.2026):** Krieger auf Basis Ameisen-Soldat in drei Varianten, Wächter des Brutstocks = Gottesanbeterin, Brutkoloss = Riesenskorpion; neue Truppenarten je Volk (Flieger, Heiler; Kh'tar: Libelle, Leuchtkäfer nach früherer Wahl).
- **Fertig: Schwarmkrieger** (`art/ktinf.py`, `hd/kt.js`): Beißer `v`, Peitscher `p`, Brutträger `b` – gemeinsames Skelett, eine Textur, gleiche Werte; Mischung im Trupp 3:2:2. Einbindung über `HDX.unit(volk)`/`HDX.units(volk)`, lädt nur, wenn das Volk mitspielt; Handys laden `ktinf_lod.json`. Backen: `BPY=<python mit bpy> art/bake.sh ktinf` (kit.finish kennt jetzt `variants`, `scale`, `full`). `kt.js: spider()` = Beine mit räumlicher IK, für alle weiteren Vierbeiner/Käfer verwendbar.
- **Offen:** Ixa (Handwaffen, Salven), Wächter, Brutkoloss, Flieger und Heiler für alle Völker, danach sk/ar/lu.

## Königin Ixa (neu, „Bleiches Gesicht“)
- Modell `art/ixa.py` → `hd/ixa*.json/webp` (Handy lädt `ixa_lod.json`), Animation `hd/ixa.js`, Sensenspuren/Einschläge `queen()` in `hd/melee.js`, Salven in `hd/salvo.js`.
- Handwaffen (Wechsel nur an der Basis, nicht während einer Salve): `klaue` Sensenklauen (Nahkampf, 3 Schläge), `dorn` Dornenwerfer (durchschlägt), `schlund` Säureschlund (Kegel, bremst).
- Brutsalve je Waffe: Sensentanz (lenkbar, heilt), Fressschwarm (jagt Gegner), Todesschrei (Kegel); im Fahrzeug mit Kanone Säurebälle. Dazu schlüpfen 3 Krieger (5 mit Skill).
- Vom Nutzer freigegeben, noch offen: Wächter (Gottesanbeterin), Brutkoloss (Riesenskorpion), danach neue Truppenarten Flieger (Libelle) und Heiler (Leuchtkäfer) mit Gegenstücken für alle Völker, dann Helden/Truppen von sk, ar, lu.

## Kh'tar: Wächter und Brutkoloss (Arena)
- Modelle `art/ktman.py` (Wächter des Brutstocks, Geister-Mantis mit aufgeplatztem Rücken) und `art/ktsko.py` (Brutkoloss, Riesenskorpion mit Eiertraube); Bewegungen und Schlagprofile in `hd/kt2.js` (`manClips`, `skoClips`, `BLK2`). Werte unverändert.
- `HDX.unit(f,'guard'|'jug')`: fehlt das Modell eines Volkes, kommt beim Wächter ein normaler Krieger, beim Koloss das alte Modell. Wächter tragen `t.gd=1` (auch nach dem Ausbau und beim Mitspieler, Netz-Art 3).
- Kolosse haben einen schmalen Bodenring (`ringBig`, `ownBig`).
- Als Nächstes: Helden und Truppen von Skarr, Arachnae, Lumen nach den Auswahlen im Betrachter (mit Handwaffen, Salven, Nahkampf). Der Kampagnen-Boss „Behemoth“ ist seit 25.12. ganz neu modelliert (`art/jugg.py`, gleiches Skelett, Gang und Schläge unverändert; rund 80.000 Dreiecke nah, Fernmodell automatisch).

## Flieger und Heiler (Arena, alle Völker)
- `SPC` und `cStats(fk,tl,'fl'|'md')` in `src/a4_sim.js`: gleiche Grundwerte, je Volk eine kleine Eigenart. Ab 45 s bringt jeder zweite Trupp 2 Flieger, die anderen 1 Heiler.
- Flieger (`t.fl`): Raketentürme, Mörser und Lava treffen sie nicht, alle anderen Türme, Truppen und Helden schon. `flies(u)` ist die einzige Prüfung dafür, nie `t.air` (heißt nur „trifft Flieger“).
- Heiler (`t.md`): greifen nicht an, `patient(u)` sucht den am schwersten Verletzten im Umkreis 125. Heilstrahl `healFx` in `a5_render.js`; der Mitspieler berechnet den Patienten selbst. Netz-Arten 4 (Flieger) und 5 (Heiler).
- Kh'tar neu modelliert: `art/ktlib.py` (Libelle), `art/ktglo.py` (Leuchtkäfer), Bewegungen `hd/kt3.js`. Stahlbund-Flieger nutzt das Kampagnenmodell. Übrige Modelle sind noch Rostfront-Designs (`scout`, neu `sup` in `RUNI`).
- Behoben: Truppen von Stahlbund und Arachnae schwebten 7 Einheiten über dem Boden und bekamen keinen Lavaschaden.
- Balance: Stahlbund-Soldat 154 Leben/14,6 Schaden (Koloss k 1), Skarr 119, Lumen 104. Letzte sechs KI-Partien (überlebt): st 3/4, kt 4/4, sk 3/6, ar 2/4, lu 4/6 – kleine Stichprobe.

## Standardtruppen in drei Varianten je Volk (nur Optik, gleiche Werte)
- Skarr `art/skinf.py`, `hd/sk.js` + `hd/bip.js`: Reißer (r), Speerjäger (s), Laichträger (k, Laich platzt).
- Stahlbund `art/troops.py inf` -> `hd/stinf*`: Sturmsoldat (a), Schildträger (b), Veteran mit Umhang (c); ersetzt `t_inf`, auch in der Kampagne.
- Arachnae `art/arinf.py`, `hd/ar.js`: Springerin (j), Weberin (w), Zecke (z, Blutsack platzt); Bein-IK `spider` aus kt.js.
- Lumen `art/luinf.py`, `hd/lu.js`: Klingengeist (f), Geißelgeist (p), Sonnenträger (u); Energiewolke `wispMat`, Tod mit Blitzentladung (`D.en`).
- `userData.rim` geht als Text in den Shader; seit `float(...)` in world.js darf er ganzzahlig sein.
- Noch offen: Skarr Grath (3 Handwaffen, Salven), Berserker, Sumpfhydra (3 Köpfe), Flugechse mit Reiter, Schamane; danach Helden/Sondertruppen Arachnae und Lumen, 15 Fahrzeuge, Gebäude/Türme/Terrain.

## Skarr fertig umgebaut (Grath + Sondertruppen)
- **Grath** (`art/grath.py`, `hd/grath.js`): Drachenschlund (`flamm`, Kegel), Knochenspalter (`spalter`, Nahkampf breit), Schädelmörser (`schaedel`, Bogen + Fläche). Salven in `hd/salvo.js`: Feuersturm, Erdspalter, Totenregen. Helden je Volk laufen über `H.lord(fk,waffe)` und `LN[fk]`; Name des Volks in `a.lord`.
- **Sondertruppen**: Dornen-Berserker (Schlächter-Garde, `sksp` Variante b), Knochenschamane (`sksp` m), Sumpfhydra mit 3 Köpfen (`skhyd`, ersetzt die Kriegsechse), Flugechse mit Reiter (`skfl`). Bewegungen: `hd/sk.js` (b, m) und `hd/sk2.js`.
- `hd/skull.js`: brennender Schädel für Mörser und Totenregen.
- `shot()` in `hd/melee.js` hat jetzt einen Standardwert für die 4. Haltung. Vorher ergab ein fehlender Wert ungültige Zahlen: Wächter und Brutkoloss zerfielen beim Schießen kurz. Neue Clips immer auf ungültige Zahlen prüfen.
- Alle fünf Völker haben drei Krieger-Varianten (nur Optik). Grath nach KI-Messung leicht abgeschwächt (Knochenspalter 70 Schaden, Mörser 38, Erdspalter 84/58).
- Offen: Arachnae- und Lumen-Helden mit Sondertruppen, Stahlbund-Koloss/Heiler prüfen, 15 Fahrzeuge (sk/ar/lu), Gebäude/Türme/Terrain.

## Arena: Bauen, Ausbau, Markierung (25.12.)
- **Ursache "man kann nichts bauen":** Haltemenü bot Bauen nur an exakt gültigen Punkten an. Jetzt Bau-Modus (`src/a6b_bau.js`, Knopf 🔨 / Taste B): Leiste, freie Plätze als Punkte, Hologramm am besten Platz, ✓ baut. Regeln und Abstände in `siteErr` (a2_world).
- **Neue Bauten** (`src/a4b_build.js`, `BD2`): art Fernartillerie, wal Bollwerk, gen Schildgenerator, rep Reparaturwerk, cmp Truppenlager, rec Recycler. Aussehen in `a3_models.js` (`makeArt`, `makeSup`) ist VORLÄUFIG aus vorhandenen Gebäuden zusammengesetzt; echte Blender-Modelle kommen in der Gebäude-Etappe.
- **Ausbau:** Basis Stufe 1–5 (`act('bl')`), Posten 1–3 (`act('ol',[i])`), Türme nach Spezialisierung +1…+5 (`mk`), Forschung `RSD` (`act('rh',[k])`). Netz: siehe a7_net (mk Bits 12–14, op-Byte Bits 6–7 = Stufe, 2 Byte je Spieler rs/bl).
- **Posten:** 30 s Aufbauschild (−80 %). In der Endphase fallen alle Schilde aus (sonst endlose Partien; KI-Partien dauern jetzt 18–20 min bis zum Zeitlimit).
- **Freund/Feind:** `markUnit` in index.html (gemeinsam), Ring `fr`/`hero`/`foe`, am Hang ausgerichtet (`mkGround`), Randlicht `uTeam` in `hd/actor.js` + `H.team` in hd.js. Farben aus eigener Sicht (`setOWN`): ich türkis, Verbündete grün, Gegner rot/gelb/pink, Einheimische violett. Einstellung ⚙ → ◎ (`ir-mark`: dezent/klar/aus).
- Tests: `bau1.js`, `pop1.js`, `rp2.js`, `tn5.js` (zu zweit), `ffa2.js`, `mark1.js`, `mark2.js`.
- **Als Nächstes:** Modellumbau: Arachnae (Sel'Vyra + Sondertruppen) → Lumen → 15 Fahrzeuge → Gebäude/Türme/Terrain.

## Leistung / Strom (Handy wurde heiss)
- Nutzerwunsch: darf nicht schlechter aussehen; Neu+ so schoen wie moeglich, gespart wird an Unsichtbarem. Neu und Alt duerfen staerker optimiert werden, auch ohne sichtbaren Verlust.
- `pace()` in index.html (auch Arena): Bildrate. auto = Handy 60 (90 Hz: 90, 144 Hz: 72), `ir-fps` auto/spar(30)/frei, Knopf `bFps` unter dem Zahnrad. Menue, Pause, Erklaerfenster ca. 24 Bilder.
- `HDX.render` (hd/world.js `render`): Szene, Leuchten, dann alles in EINEM Durchgang. Gegen den Composer geprueft (mittlere Abweichung 0,7 von 255). Wer `grade` oder `bloom` aendert: `same.js` vergleichen. Rostfront nutzt weiter den Composer, koennte `render` uebernehmen.
- Neu/Alt auf dem Handy: Schatten jedes zweite Bild, Bedienebene hoechstens doppelte Aufloesung. Neu+ behaelt 4x Kantenglaettung und volle Schatten.
- Figuren weit ausserhalb des Bildes: Animation 10x je Sekunde. `rectOf()` statt `getBoundingClientRect` je Bild; `tip()` speichert nur bei neuen Tipps. HUD-Texte ca. 11x je Sekunde.

## Nachtauftrag 25.12. (alles ohne Nachfragen fertig bauen, beide Spiele, am Ende balancen)
- Arachnae-Sondertruppen fertig: `art/arsp.py` (arsko Skorpion-Mech = guard, arkra Reparatur-Krabbler = md, artit Brutmutter = jug, arfl Flug-Spinnendrohne = fl), Bewegungen `hd/ar2.js` (+ Haltung `m` in `hd/ar.js`), eingehängt in `loadU.ar`.
- Aion modelliert und gebacken (`art/aion.py`, Teile b Körper, z Funkenzepter, s Sonnensense, l Singularitätslinse), Einbau (`hd/aion.js`, `hd/salvo3.js`) folgt.
- Rostfront: Strom sparen erledigt (siehe rts/STAND.md).
- **Sel'Vyra fertig** (`art/selvyra.py`, `hd/selv.js`, Salven `hd/salvo2.js`): Nadelharfe (`harfe`, Faeden auf bis zu 8 Ziele), Schicksalsspindel (`spindel`, Nahkampf, Seidenwirbel), Netzwerfer (`netz`, Bogen + Verlangsamung, Weltennetz). Neue Voelker: Salven-Register wie `silk(X)` in eigener Datei, in `hd/salvo.js` in `MK` aufnehmen; Narbenfarbe g=3 (Gold) ist fuer Lumen vorbereitet.
- Film-Test `svs.js waffe bild zoom volk [m]` sucht selbst offenes, flaches Gelaende (m = Nahkampf ohne Salve).
- **Reihenfolge danach:** Arachnae-Sondertruppen (Waechterin = Skorpion-Mech mit Laserstachel, Flieger = Flug-Spinnendrohne, Heilerin = Reparatur-Krabbler, Brutmutter = Titan A mit Stelzenbeinen von C) -> Lumen (Aion + Sondertruppen) -> 15 Fahrzeuge -> Gebaeude/Tuerme/Terrain -> neue Modelle in Rostfront -> Balance (Skarr 0 von 8 Siegen, anheben und nachmessen).

## Lumen-Chor neu (25.12.)
- Aion (`art/aion.py`, `hd/aion.js`, `hd/salvo3.js`): Funkenzepter/Himmelszorn, Sonnensense/Lichtsprung, Singularitätslinse/Schwarze Sonne. Sondertruppen `art/lusp.py` + `hd/lu2.js`: lurit (Elite), luwe (Heiler), lutit (Sternenkern), lufl (Flieger).
- **Fehler behoben:** `H.team` klonte Materialien mit `wf:1`, dadurch fehlte in der Arena der ganze Actor-Shader (Glut rot, kein Lift/Randlicht/Kriegsnebel). Klone brauchen `userData.wf=0`. Arachnae-Lift danach wieder gesenkt.
- `ske.js`-artige Fotos immer auch auf Leuchtfarbe prüfen.

## Fahrzeuge der Skarr, Arachnae und Lumen neu (25.12., nachts)
- Modelle: `art/skveh.py`, `art/arveh.py`, `art/luveh.py` (Vorschau `python skveh.py 1..5 bild.png [a|t|f]`, backen `BPY=... sh art/bake.sh skva skveh "back a"`, Argument in Anführungszeichen!). Dateien `hd/{skv,arv,luv}{a,b}*` (a = Stufe 1–3, b = 4–5).
- Animation: `hd/beasts.js` `BEAST.sk/ar/lu`. Neu: `sg` (Beine in Laufrichtung, Zweibeiner), `tail.par` (Gliederschwanz), `hd` (Kopf schaut zum Ziel), `jaw` (Maul öffnet beim Schuss), `fl` (Engelsflügel, Ruder), `hard` (Turm ruckt zurück).
- Schilde: `VSX` in index.html, Schlüssel = `SHC`-Farbe. Skarr Glutbann mit Runen, Arachnae Seidenkokon, Lumen Federkranz.
- Explosionen: `blmC` (blasse Farben kräftiger) und `blmK` (Dauerfeuer leuchtet schwächer) gegen überstrahlte Bilder.
- Test: `vhx.js volk out zoom stufen` (Scratchpad) filmt Stehen/Fahren/Schießen je Stufe.
- Noch offen in dieser Nacht: Gebäude/Türme/Terrain, neue Modelle in Rostfront, Endbalance beider Spiele.
- **Modelldateien gepackt** (`art/pack.py`, letzter Schritt in `art/bake.sh`): Netze als Differenzen + gzip im Feld `z`, verlustfrei. Grund: Artefakt darf höchstens 256 MiB groß sein (jetzt ~208 MB). Zum Nachbearbeiten mit fixlod/lodsplit erst `python art/pack.py -u name`. `hd/actor.js` liest beide Formate. Keine .bin/.gz-Dateien ins Artefakt (könnte die Freigabe nach außen sperren).

## Bauwerke der Völker (Arena) und Gelände – 25.12.
- Modelle: `art/<kt|sk|ar|lu>bau.py` (Pakete `<volk>ta` Türme, `<volk>tb` Stützbauten/Posten/Festung), `art/stbau.py` (`stta`), Rahmen `art/bau.py`. Backen: `BPY=… sh art/bake.sh ktta ktbau "back a"`.
- Einheimische: `art/ncbau.py` (`ncta`, Kollektiv: Totenkopf-Kathedrale), `art/nabau.py` (`nata`, Vael-Brut: Brutmutter). Laden über `HDX.nestL`, Aufbau `BD.nest`, Einbau `hiveHD()` in `src/a2_world.js`.
- Einbau: `hd/build.js` `B.fb/fop/fhq` (Tabellen FT/FL/FP), Lader `HDX.blds`, `src/a3_models.js makeFB`. `tw.rt` = Aufbauzeit (nicht `tw.bt`, das ist das Strahlziel).
- Die Arena lädt `hd/f_kt/f_sk/f_ar/f_lu*` nicht mehr (nur noch Rostfront braucht sie) → im TD-Artefakt entfernt (Grenze 256 MiB).
- Gelände (`hd/world.js`, gilt für beide Spiele): Gesteinsschichten, abgewetzte Kanten (AO-Textur Kanal g = Wölbung), große Farbflächen. `hd/scatter.js`: Bewuchs/Splitter je Welt als Instanzen, Halme wiegen im Wind.
- Materialkopien (`clone`) brauchen `userData.wf:0`, sonst fehlt der Shader.

- 25.12.: `hd/crew.js` lädt alle Figuren (hd.js ruft `makeCrew`), wird auch von Rostfront genutzt (`rts/hd/neu.js`). Änderungen an crew/melee/beasts/vehicles immer in beiden Spielen testen. `makeForge` kennt `o.pre` (Rostfront: gekürzte Pakete `rf_*`).
- **Behobener Fehler 25.12.:** Beim Auslagern von `crew.js` fehlte in `hd.js` die Hilfsfunktion `view`; dadurch luden seit Commit 56ec570 bis fedaa07 die neuen Stahlbund-Soldaten nicht (nur Konsolenwarnung). Tests müssen `console.warn` mit „nicht geladen“ als Fehler werten.
- Kampfpriester (`HDX.troop('md')`) und Cyborg-Assassine (`'guard'`, Kasernenwache) in der Arena aus Paket `stsp`, geladen in `hd.js` nur bei `c.arena`.
- Arena-Balance 25.12. (letzte 20 KI-Partien, Endwerte): Siege Stahlbund 6/16, Skarr 5/16, Lumen 4/16, Arachnae 3/16, Kh'tar 2/16, mittlerer Platz 2,19–2,94 (ausgeglichen wäre 4/16 und 2,5). Kh'tar ggf. weiter beobachten. Werte in `src/a1_data.js`, Skript-Idee: 20 Partien `ffa`, jede Vierer-Kombination viermal, nur Karten 0 und 1.
- `hd/beasts.js`: Beine werden gesammelt gezeichnet (`u.im`), `S.arm` = Wurfarm, `v.ram/rp/hp` = Rammstoß, `c.pk` = gemeinsamer Paketspeicher für mehrere Maßstäbe.

## Rotoren und Abwind (26.12.)
- Wunsch: bei allem mit Turbinen in beiden Spielen nachsehen; was sich nicht dreht oder keinen Staub aufwirbelt, nachanimieren.
- `tower-defense/hd/rotor.js` (beide Spiele): `rotorBones` hängt die Schaufelblätter fertiger Modelle beim Laden an eigene Knochen (`fanR/fanL`, Tabelle `ROT`), `rotorKit`/`rotorSpin` = Schlieren, Schubflammen, Drehzahl nach Fahrt; `downwash` = Bodenstaub. `jetKit` teilt sich vehicles.js damit.
- Stahlbund-Gleiter (`t_air`): Rotoren, Flamme, Staub. Arachnae-Drohne: Rotoren drehten schon, Staub neu. Flag `wash` in crew.js/hd.js = Stärke des Abwinds.
- Einfache Modelle (niedrige Stufe): drehende Rotorblätter für Schädel- und Spinnendrohne (`ax:'rotor'`), in Rostfront und in den gebackenen TD-Daten `RUNI`.
- Schon vorher in Ordnung: ARES-Fahrzeuge Stufe 1–3 (Turbinen), alle schwebenden Fahrzeuge/Geschütze (`fly` in beasts.js, Staub).
- Flügeltiere (Nutzerwunsch, 26.12.): Flugechse und Lichtengel stoßen je Flügelschlag eine Staubwolke los (`flap` = Schläge je Ablauf in crew.js, `beat` in rotor.js, Stoß im Abschlag); Libelle, Schwarmflieger und Einheimischen-Flieger haben gleichmäßigen leichten Abwind (`wash` < 1).
