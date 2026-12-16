# IRON RIFT – Tower-Defense-Prototyp

Spielbarer Mini-Prototyp: 5 Einsätze, 5 Turmtypen mit je 2 Spezialisierungen, 7 Gegnertypen inklusive Boss, Anhöhen-Bonus, Gefahrenzonen und eine dauerhafte Basis mit Meta-Upgrades.
Alles steckt in einer einzigen `index.html` (Canvas 2D, keine Abhängigkeiten). Die Datei läuft im Browser auf Handy, Tablet, PC und im Quest-Browser.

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

**Ressourcen:** Schrott (im Einsatz) und Energiekerne (dauerhaft).

**Türme** (je Stufe 1–3, danach Wahl einer von 2 Spezialisierungen):
| Turm | Rolle | Spezialisierung A | Spezialisierung B |
|---|---|---|---|
| Gatling | Einzelziel, schnell, trifft Luft, schwach gegen Panzerung | Vulkan (Feuerrate) | Panzerbrecher |
| Raketen | Flächenschaden am Boden | Napalm (brennender Boden) | Flak-Salven (trifft Luft) |
| Laser | Dauerstrahl, heizt sich auf, ignoriert Panzerung | Prisma (springt auf 3 Ziele) | Lanze (doppelte Hitze) |
| Kryo | Verlangsamt alles im Umkreis | EMP (betäubt, zerstört Schilde) | Permafrost |
| Railgun *(Forschung)* | Durchschlägt alles in einer Linie | Overcharge | Gauss-Kaskade |

**Gegner:** Schrotter, Jagdhund (schnell), Ghul-Cyborg (blutet), Brecher (Panzerung 6), Schildträger (regenerierender Schild), Raptor-Drohne (fliegt, für Raketen unerreichbar), Juggernaut (Boss, zerfällt in Schrotter).

**Gelände:** Prozedurale Höhenkarte mit Hillshading, Gesteinsschichten an Klippen, Plateaus und in die Landschaft gefrästen Schluchten. Bauplätze auf der Anhöhe (▲) bringen +20 % Reichweite und +15 % Schaden. Lava (28 Schaden/s) und Säure (Schaden + Panzerung −3) treffen Gegner, die hindurchlaufen.

**Einsätze:**
1. Rostschlucht – Tutorial, 8 Wellen
2. Säurefelder – Säurepfützen, Schildträger
3. Schmelzgrat – 2 Anmarschwege, die sich kreuzen, Lava
4. Ruinen von Ashgrad – Drohnen-Luftangriffe
5. Kryo-Abgrund – 2 getrennte Pässe, Juggernaut-Boss

**Balance-Test:** Ein Bot hat alle Einsätze automatisch durchgespielt. Ein gemischter Aufbau gewinnt alle 5, ab Einsatz 4 aber nicht mehr fehlerfrei. Wer nur Gatlings baut, verliert ab Einsatz 3.

**Steuerung:** Bauplatz antippen → Turm wählen → nochmal tippen zum Bauen. Turm antippen → aufrüsten, spezialisieren, verkaufen. Leertaste = nächste Welle (früh rufen gibt Bonus-Schrott), O = Orbitalschlag, 1×/2×/3× Tempo.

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

## 5. Nächste Schritte (Vorschlag)

1. Mit dir abstimmen: Look in 3D oder in 2D? Welche Fraktion bist du (Menschen/Cyborgs gegen Maschinenschwarm)?
2. Helden-Einheit (steuerbar, mit Ausrüstung). Das ist auch die Brücke zur RTS-Variante.
3. Forschungsbaum in der Bastion, dazu Gebäude, die man sichtbar ausbaut.
4. Godot-Projekt aufsetzen und den Prototyp übertragen.
5. Koop für 2 Spieler im lokalen Netz, danach online.
