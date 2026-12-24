# Iron Rift – gemeinsames Universum (für Tower Defense UND Echtzeitstrategie)

Diese Datei ist die gemeinsame Quelle für Lore, Fraktionen, Schadensarten und Designregeln.
Wenn sich hier etwas ändert, wird es in **beiden** Spielen nachgezogen (sofern sinnvoll).

## Setting
Jahr 2311. Die Erde ist verloren. Die letzten 40 000 Menschen (der **Stahlbund**) fliegen mit der
Arche *Exodus* in den **Kepler-Schleier**, eine Galaxie voller bewohnter Welten. Schiffs-KI: **KORA**.
Kommandantin: **Serra Vahn**. Waffenmeisterin: **Okonkwo**.
Jede Welt hat eine **einheimische Rasse** (NPC), deren Hauptlager erobert werden muss –
und andere Fraktionen, die denselben Planeten wollen.

## Spielbare Fraktionen (5)
| Kürzel | Fraktion | Rasse | Anführer | Truppe | Truppen-Schwäche | Eigene Schadensarten | Stärke | Schwäche |
|---|---|---|---|---|---|---|---|---|
| st | Stahlbund | Menschen in Exo-Rüstungen und Mechs | Serra Vahn (Mech ARES-7) | Exo-Soldat (Fernkampf) | Toxin | Kinetik, Feuer, Energie, Kryo | vielseitig, +Turmreichweite | kein Toxin |
| kt | Kh'tar-Schwarm | Insektoide (Gottesanbeter-artig) | Schwarmkönigin Ixa | Schwarmkrieger (schnell, Nahkampf) | Feuer | Toxin, Kinetik, Kryo | große Trupps (5), Aufrüstung 25 % billiger, Königin heilt sich mit jedem Hieb | schwache Einzelkämpfer, kein Feuer/Energie |
| sk | Skarr-Horde | hässliche Echsen-Humanoide | Kriegshäuptling Grath | Skarr-Schlächter (zäh, Nahkampf) | Kryo | Feuer, Toxin, Kinetik | sehr zähe Truppen und Held | kürzere Turmreichweite, keine Energie/Kryo |
| ar | Arachnae | Spinnenwesen | Matriarchin Sel'Vyra | Weberin (Fernkampf, verlangsamt) | Feuer | Toxin, Kinetik, Energie, Kryo | alles verlangsamt | weniger Schaden, kein Feuer |
| lu | Lumen-Chor | Energiewesen aus Blitzen und Licht | Aion, der erste Funke | Funkengeist (schwebend, Fernkampf) | Kryo | Energie, Kryo | höchster Turmschaden (+35 %) | sehr einseitig (Psi-Schilde blocken Energie) |

**Juggernauts** (Belagerungseinheit, schließt sich ab Minute 3 jedem 3. Trupp an, greift bevorzugt Gebäude an):
Stahlbund *Belagerungs-Mech* · Kh'tar *Brutkoloss* · Skarr *Kriegsechse* · Arachnae *Brutmutter* · Lumen *Sternenkern*.

**Helden** leveln im Gefecht (Erfahrung für Abschüsse, Turmbau, zerstörte Türme, eroberte Posten, ausgelöschte Basen) und haben einen
Skilltree mit drei Ästen: Angriff · Überleben · Taktik (u. a. Teleport, Kommandeur-Aura). Gefallene Helden respawnen nach 20–60 s
an einem frei wählbaren Ort: Basis, eigene Außenposten, Zentrum oder die Ruine einer ausgelöschten Basis.
Gilt sinngemäß für beide Spiele.

**Titanen** (Tech 3, einer pro Spieler, im RTS umgesetzt): Stahlbund *Titan AEGIS* · Kh'tar *Brutkaiserin* · Skarr *Urechse Gor'Moth* · Arachnae *Weltenweberin* · Lumen *Seraph des Chors*.

## Einheimische (NPC) Rassen
- **Das Kollektiv** – Cyborgs, gelenkt vom **Synod**. Drohnen (schwach: Feuer), Brecher (schwach: Energie, hart gegen Kinetik).
- **Die Vael-Brut** – Insektoide Jäger der **Brutmutter Ysh'Kara**. Jäger (schwach: Kryo), Psi-Wächter (schwach: Kinetik, Schild blockt Energie), Schwarmflieger (Luft).

## Ressourcen & Fortschritt (beide Spiele)
Drei Ebenen, damit Abbau sich lohnt, ohne PvP käuflich zu machen:

1. **Im Gefecht – Schrott & Energie** (wie bisher): Grundwährung für Einheiten, Türme und Gebäude.
2. **Im Gefecht – Xenit** (neu): leuchtend türkise Kristalladern (#3fffc8) und Schrotthügel liegen auf jeder Karte.
   Ein **Bohrer/Extraktor** (fraktionsspezifischer Name, z. B. Stahlbund *Extraktor*, Kh'tar *Nektarbohrer*,
   Skarr *Knochenbohrer*, Arachnae *Seidenbohrer*, Lumen *Lichtbohrer*) wird direkt auf das Vorkommen gesetzt und
   fördert, bis es erschöpft ist (Xenit-Ader 1500, Schrotthügel 4000). **Xenit bezahlt Verbesserungen**
   (Waffen/Panzerung je +12 % pro Stufe). Bohrer sind verwundbar → Kampf um die Adern.
   Das NPC-Hauptlager in der Kartenmitte zu zerstören bringt einmalig Xenit und Schrott.
3. **Zwischen den Partien – Relikte** (Meta): Aus gefördertem Xenit und Siegen entstehen Relikte.
   Damit werden nur Kosmetik (Skins, Farben, Banner), Kampagnenfortschritt und Seitwärts-Optionen
   (andere Helden-Ausrüstung, kein reiner Stärkegewinn) freigeschaltet. Im PvP gelten immer die gleichen Werte.

**Im RTS umgesetzt:** Xenit-Adern + Schrotthügel je Basis, Extraktor-Gebäude, Waffen-/Panzerungs-Verbesserung im HQ
(2 Stufen, 25 s, Kh'tar 25 % billiger), Relikte nach jeder Partie (lokal gespeichert).
**Vorschlag Tower Defense:** Xenit-Adern als Bauplätze auf der Karte – ein Bohrer-Turm darauf fördert Xenit statt zu schießen
(Risiko/Ertrag: muss verteidigt werden). Xenit schaltet Turm-Verbesserungen im Skilltree frei; Relikte wie oben als Meta-Währung.

## Heldenfahrzeuge (5 Stufen je Fraktion)
Jeder Held kann ein Fahrzeug materialisieren (Knopf „FZG“, nochmal drücken = aussteigen). Im Tower Defense stehen alle Fahrzeuge in der Garage der Basis und werden dort freigeschaltet und gewechselt; das zweite trägt einen leichten, das schwerste einen starken Energieschild (Blase in der Farbe des Volks). Im Fahrzeug: schneller, das Fahrzeug fängt Schaden ab (eigener Lebensbalken), aber **kein Bauen**. Reparieren im Umkreis geht weiter. Stufe 1–2: Held schießt mit der Handwaffe weiter (plus Schild). Ab Stufe 3: Fahrzeugwaffe ersetzt die Handwaffe. Ausbau im HQ/der Hauptbasis.

| Stufe | Stahlbund (Menschen) | Kh'tar (Insekten) | Skarr (Echsen) | Arachnae (Spinnen) | Lumen-Chor (Energie) |
|---|---|---|---|---|---|
| 1 | Hover-Bike „Sense“ – leichter Schild | Aasfliege – Chitinschild | Sumpfraptor – Sprint | Springspinne – Netzsprung | Knochengleiter – Phasenschild |
| 2 | Hover-Quad „Keiler“ – stärkerer Schild | Sprungkäfer – dickerer Panzer | Panzerkroko – Schwanzkeule (Nahkampf-AoE) | Rennspinne – verlangsamende Netze | Rippenschlitten – reflektiert Projektile |
| 3 | Hover-Jeep „Henker“ – Bordschütze mit Gatling | Säureraupe – Säurespucke (Gift, kleine Fläche) | Kriegswaran mit Hakenwerfer (Kinetik) | Giftläufer – Giftbolzen | Gebeinläufer – Blitzbogen (Energie) |
| 4 | Mechpanzer „Grabstein“ – Zwillingskanone, Durchschlag | Stachelpanzer-Käfer – Gift-Stachel-MG | Dornenrücken mit Voodoo-Turm – Stachelsalven, Durchschlag | Netzfestung – Netzkanone (Kryo-Verlangsamung) | Grabkoloss – Kettenblitz |
| 5 | Schwerer Mechpanzer „Totenkönig“ – Zwillingskanone + Granatwerfer (AoE) | Schwarmmutter – Gift-Stachel-MG + Säureball (AoE) | Gor'Moth mit Kampfturm – Feueratem (AoE) | Brutwagen-Koloss – Giftwolken-Mörser | Totenschiff – Orbitalstrahl (AoE) |

## Trupps aus Basis & Kasernen (beide Spiele)
Basis/HQ und Kasernen schicken regelmäßig Trupps die Lanes entlang. Bei Feindkontakt bleiben sie stehen und kämpfen bis zum Tod. Befehl „Durchbrechen“ (gedrückt halten auf den Trupp): 100 m weiterrennen ohne zu feuern, dann wieder kämpfen. An Abzweigungen (⑂) stellt man ein, wie viel Prozent welche Lane nehmen. Stahlbund-Linie: Fußtrupp → Sturm-Exos + Gleiter-Drohnen → Läufer-Panzer.

## Schadensarten (Farbcode überall gleich)
Kinetik **#ffcf4a** (gelb) · Feuer **#ff5a2a** (rot) · Energie **#ff3bd0** (magenta) · Kryo **#5ae0ff** (eisblau) · Toxin **#7aff3a** (grün).
Schwäche ×1,8 · Resistenz ×0,45. Toxin macht das Ziel kurz verwundbar (+30 % Schaden).
Jede Einheit trägt einen Ring in der Farbe ihrer Schwäche.

## Plattform & Vertrieb (Leitlinie)
- Browser-first (HTML5/WebGL): läuft auf PC, Mac, Android, iOS und Quest 3 im Browser. Später als App
  verpackt (Capacitor/Android, Steam via Electron/Tauri, Quest als PWA/Android-Build).
- Monetarisierung nur fair: kosmetische Skins, Fraktions-/Kampagnen-Pakete, optionale Werbung gegen
  Belohnung. **Kein Pay-to-win im PvP.**
