# IRON RIFT – Tower-Defense-Prototyp

Spielbarer 3D-Prototyp. **Menschen** in Exo-Rüstungen und im Kampf-Mech **ARES-7** verteidigen die Schluchten gegen **Cyborgs und Aliens** (die Vael-Brut).
Der Prototyp hat 5 Einsätze, 6 Turmtypen mit je 2 Spezialisierungen, einen steuerbaren Helden-Mech, 7 Gegnertypen inklusive Boss, Anhöhen-Bonus, Gefahrenzonen und eine dauerhafte Basis mit Hangar.

**Technik:** eine einzige `index.html` mit **Three.js** (WebGL) über CDN. Schräge 3D-Kamera, echte Höhenkarte, Schatten, Bloom-Leuchteffekte und Partikel. Läuft im Browser auf Handy, Tablet, PC und im Quest-Browser.

**Starten:** `index.html` im Browser öffnen. Gerät quer halten.

---

## 1. Recherche: Wie die erfolgreichen Spiele aufgebaut sind

| Spiel | Kernschleife | Was wir übernehmen |
|---|---|---|
| **Kingdom Rush** (Ironhide) | Feste Bauplätze an der Strecke, 4 Turmtypen, ab Stufe 4 Wahl einer Spezialisierung, Sterne → Upgrade-Baum zwischen Levels, Helden, Fähigkeiten mit Abklingzeit | Feste Bauplätze, Verzweigung auf Stufe 4, Sterne → Meta-Währung, Orbitalschlag als Fähigkeit |
| **Kingshot / Whiteout Survival / Last War** (Century Games, FunFly) | Hybrid: kurze TD- bzw. Lane-Kämpfe *plus* eine dauerhafte Stadt, die man über Tage ausbaut (Gebäude, Forschung, Helden-Gacha, Allianzen) | Dauerhafte **Bastion**, die über alle Einsätze wächst. Später Forschung und Allianzen/Koop |
| **Bloons TD 6** | Pfad-Upgrades (3 Pfade, max. 2 kombinierbar), Koop für 4 Spieler, Tausende Kombinationen | Upgrade-Entscheidungen statt linearer Stufen; Koop-Modell für später |
| **Defense Grid / Sanctum** | Gelände und Höhe zählen, Mazing | Anhöhe als Bonus, Engpässe |
| **Mindustry** | TD + Ressourcenabbau, Multiplayer, Open Source | Brücke zur RTS-Variante |

**Antwort auf deine Frage „neue Basis pro Level oder immer dieselbe?“**
Die erfolgreichen Titel nutzen beides: **eine dauerhafte Heimatbasis** (Meta-Fortschritt) **plus frisches Turmbauen in jedem Level** (taktische Herausforderung). So ist es auch hier umgesetzt:
- **Im Einsatz:** Schrott von abgeschossenen Gegnern → Türme bauen und aufrüsten. Bei jedem Einsatz fängst du neu an.
- **Bastion (dauerhaft):** Sterne bringen **Energiekerne** → Schrottpresse, Panzerplatten, Waffenlabor, Bergungsdrohnen, Orbital-Uplink, Railgun-Forschung. Absichtlich kann man nicht alles kaufen, damit jeder Spieler eigene Entscheidungen trifft.

## 2. Inhalt des Prototyps

**Fraktionen:**
- *Stahlbund (Menschen, Spieler):* Geschütztürme, Exo-Soldaten aus der Kaserne und der Kampfrahmen ARES-7 (eigenes Mech-Design).
- *Gegner:* Kollektiv (Cyborgs: Cyborg-Drohne, Ghul-Cyborg, Brecher-Cyborg; sie bluten rot) und Vael-Brut (Aliens: Vael-Jäger, Psi-Wächter, Schwarmflieger, Behemoth; sie bluten grün).

**Held ARES-7:**
- Boden antippen: Der Mech läuft dorthin und hält bis zu 3 Gegner auf (Kingdom-Rush-Prinzip).
- Er sammelt Erfahrung und steigt bis Stufe 12 auf.
- Fähigkeit **Salve:** 8 Lenkraketen, 18 s Abklingzeit.
- Fällt er, startet er nach 15 s an der Basis neu.
- Im **Hangar** wählst du die Bewaffnung:
  - Strahlgewehr: Fernkampf, trifft Flieger.
  - Rotationskanone: Dauerfeuer.
  - Plasmaklinge: Nahkampf mit Flächenschaden; der Mech hält mehr aus und blockiert 5 Gegner.

**Ressourcen:** Schrott (im Einsatz) und Energiekerne (dauerhaft).

**Türme** (je Stufe 1–3, danach Wahl einer von 2 Spezialisierungen):
| Turm | Rolle | Spezialisierung A | Spezialisierung B |
|---|---|---|---|
| Gatling | Einzelziel, schnell, trifft Luft, schwach gegen Panzerung | Vulkan (Feuerrate) | Panzerbrecher |
| Raketen | Flächenschaden am Boden | Napalm (brennender Boden) | Flak-Salven (trifft Luft) |
| Laser | Dauerstrahl, heizt sich auf, ignoriert Panzerung | Prisma (springt auf 3 Ziele) | Lanze (doppelte Hitze) |
| Kryo | Verlangsamt alles im Umkreis | EMP (betäubt, zerstört Schilde) | Permafrost |
| Exo-Kaserne | 3 Soldaten stürmen Gegnern im Einsatzradius entgegen und blockieren sie; Gefallene werden nach 8 s nachproduziert | Schwere Exos | Jetpack-Trupp (Fernkampf, trifft Flieger) |
| Railgun *(Forschung)* | Durchschlägt alles in einer Linie | Overcharge | Gauss-Kaskade |

**Schadensarten & Schwächen** (jeder Gegner trägt einen Farbring = seine Schwäche; passend ×1,8, Widerstand ×0,45):
| Schadensart | Farbe | Türme / Waffen |
|---|---|---|
| Kinetik | gelb | Gatling, Railgun, Exo-Soldaten, Rotationskanone |
| Feuer | rot | Raketen, Napalm, Gatling „Brandmunition“, Plasmaklinge |
| Energie | magenta | Laser, Strahlgewehr |
| Kryo | eisblau | Kryo-Turm (EMP: Gegner nehmen +30 % Schaden) |

| Gegner | Fraktion | schwach gegen | widersteht |
|---|---|---|---|
| Cyborg-Drohne (Masse) | Kollektiv | Feuer | – |
| Brecher-Cyborg (Panzer) | Kollektiv | Energie | Kinetik |
| Vael-Jäger (schnell) | Vael-Brut | Kryo | Feuer |
| Psi-Wächter (Psi-Schild) | Vael-Brut | Kinetik | Energie |
| Schwarmflieger (Luft) | Vael-Brut | Kinetik | Feuer |
| Behemoth (Boss) | Vael-Brut | Energie | Kinetik |

**Große Karten (3200 × 1800):** Die Karte passt nicht auf einen Bildschirm, die Kamera folgt ARES-7.
- Mehrere Risse und Anmarschwege, die sich gabeln und wieder vereinen. Flieger nehmen eigene, direkte Luftrouten.
- **Kriegsnebel:** Am Anfang ist nur das Gebiet um die Basis sichtbar. Jeder gebaute Turm deckt sein Umfeld dauerhaft auf; ARES-7 sieht ein Stück in den Nebel.
- **Versorgungsnetz:** Gebaut wird nur im Umkreis von Basis und Außenposten (je Zone maximal 7–8 Bauplätze) und nur in der Nähe von ARES-7. Tippst du einen fernen Platz an, läuft er hin und das Baumenü öffnet sich bei Ankunft.
- **Außenposten** (Lichtsäulen, 4 pro Karte): ARES-7 hinschicken und für 120 Schrott errichten. Ein Außenposten lichtet den Nebel weiträumig, erweitert das Versorgungsnetz, bringt +25 Schrott pro Welle und hat ein eigenes kleines Geschütz.
  - Vorbeiziehende Gegner beschießen ihn. Fällt er, gehen alle Türme offline, die nur er versorgt (rotes ⚡); der Wiederaufbau kostet 70.
  - Steht ARES-7 daneben, repariert er den Außenposten.
- **Anmarsch-Anzeigen:** Am Bildschirmrand zeigt je Riss ein Symbol Gegnertyp, Anzahl und im Farbring die Schwäche. Zwischen den Wellen erscheint dort die *nächste* Welle. Antippen öffnet Details.
- **Minikarte** oben rechts mit Nebel, Versorgungsradien, Türmen, Gegnern und Sichtfeld. Antippen schickt ARES-7 hin.

**Tutorial & Lore:** Beim ersten Auftauchen jedes Gegners, jeder Mechanik und jedes Turms pausiert das Spiel. Dann erklären KORA (die Schiffs-KI) oder Kommandantin Serra Vahn kurz, worum es geht. Alles bleibt im **Archiv** (Hauptmenü oder „?“ im Spiel) nachlesbar, mit Suche.
- *Lore:* Der Stahlbund (die letzten 40 000 Menschen) erreicht mit der Arche Exodus die Galaxie „Kepler-Schleier“. Die Welten dort gehören dem Kollektiv (Cyborgs, gelenkt vom „Synod“) und der Vael-Brut (Insektoide unter Brutmutter Ysh'Kara).

**Balance-Test:** Ein Bot spielt jeden Einsatz zweimal durch. Der gute Bot baut je nach kommenden Schwächen die passenden Türme, errichtet Außenposten und rüstet auf. Er gewinnt die Einsätze 1–4, Einsatz 3 nur knapp; Einsatz 5 ist bewusst ein Grind-Einsatz. Ein Bot, der nur Gatlings baut, rettet Einsatz 1 mit 5 von 20 Leben und verliert ab Einsatz 2.

**Steuerung:**
- Bauplatz antippen → Turm wählen → nochmal tippen zum Bauen. Turm antippen → aufrüsten, spezialisieren, verkaufen.
- Boden antippen: ARES-7 bewegen.
- Kamera folgt ARES-7. Ziehen = kurz umschauen (springt zurück), zwei Finger / Mausrad = zoomen.
- Tastatur: Leertaste = nächste Welle (früh rufen gibt Bonus-Schrott), Q = Salve, O = Orbitalschlag. 1×/2×/3× Tempo.

## 3. Empfehlung für das echte Spiel

**Engine: Godot 4** (oder Unity, falls du schon Unity kannst)
- Exportiert nach Android, Windows und **Meta Quest** (Quest = Android; als 2D-Panel-App ohne Spezialanpassung oder später mit OpenXR).
- Kostenlos, keine Umsatzbeteiligung, leicht für 2.5D/3D mit Licht, Partikeln und Glow.
- Multiplayer eingebaut (High-Level-Multiplayer-API, ENet/WebSocket). Für Online-Matchmaking z. B. Nakama, W4 Cloud oder ein eigener Server.

**Grafik:** 3D mit fester, schräger Kamera (wie *Kingdom Rush Vengeance* oder *Dawn of War*). So bekommst du echte Höhenstufen, dynamisches Licht und Schatten, und es läuft trotzdem auf Handys. Der Prototyp zeigt Stil und Farbstimmung in 2D.

## 4. Multiplayer-Ideen

- **Koop 2–4 Spieler (zuerst):** gemeinsame Karte, jeder bekommt einen Sektor mit eigenen Bauplätzen und eigenem Schrott. Geteilte Basis-Leben. Schrott kann man einem Mitspieler schicken. Pro Spieler eine Fähigkeit (Orbitalschlag, Reparatur, EMP-Welle …).
- **Koop-Kampagne:** Story-Einsätze skalieren mit der Spielerzahl. Die Bastion bleibt pro Spieler, dazu kommt eine gemeinsame „Allianz-Festung“ (Kingshot-Prinzip).
- **PvP – „Rift War“** (bewährt bei *Bloons Battles* und *Clash-TD-Hybriden*): Zwei Spieler verteidigen nebeneinander. Mit Schrott **schickt** man Gegner in die Lane des anderen; das erhöht das eigene Einkommen. Wer zuerst fällt, verliert. Das funktioniert asynchron und auf Touch sehr gut.
- **Technik:** deterministische Simulation mit festem Zeitschritt (der Prototyp trennt `update` und `render` schon), Lockstep oder Server-autoritativ.

## 5. Fahrplan (Wünsche gesammelt)

1. ✓ Große Karten, Nebel, Außenposten, Schadensarten, Anmarsch-Anzeigen, Tutorial/Archiv
2. **Held:**
   - Twin-Stick-Steuerung mit Ziellaser; ohne Steuerung greift er automatisch an.
   - Waffen: Mörser (ballistisch, hoher Bogen, Flächenschaden), Sniper, Flammenwerfer, Minigun. Jede Waffe in mehreren Schadensarten freischaltbar, Munition im Kampf wechselbar.
   - Fähigkeiten mit Abklingzeit: Rundumschlag, Teleport, Phasenmodus (unverwundbar, durch Gegner laufen).
3. **Freieres Gelände & freies Bauen:**
   - Offene Welten mit Hügeln, Tälern und einzelnen Schluchten; die Gegner bleiben auf festen Routen.
   - Lange drücken bzw. Rechtsklick öffnet ein Kontextmenü: hier bauen (Turmauswahl), Truppen hierher, Fähigkeit hier.
4. **Gore & Effekte:** Blut, das liegen bleibt, fliegende Fleisch- und Metallteile, Schrott-Drops, bessere Schuss- und Einschlageffekte, Sound.
5. **Galaxie-Kampagne:**
   - Sonnensysteme mit Planeten (= Welten), jede Welt mit eigener Rasse, eigener Story, eigenen Eigenheiten und einem Endboss mit Spezialfähigkeit.
   - Übersichtskarte wie bei Mario mit Abzweigungen: gleich schwere Alternativen, danach wieder eine Steigerung.
   - Level sind wiederholbar zum Grinden. Wiederholungen decken Geheimnisse auf (z. B. ab dem 5. Durchlauf eine besondere Belohnung).
6. **Multiplayer** über den Artefakt-Link (Echtzeit-„Room“ der Claude-Artefakte):
   - *Koop:* Host-Simulation, zweiter Spieler mit eigenem Mech.
   - *Versus:* Jeder verteidigt seine eigene Karte und schickt dem anderen mit Schrott Gegner.
7. Später: Godot-Projekt für Android, Windows und Quest; echte 3D-Modelle.
