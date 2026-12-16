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
