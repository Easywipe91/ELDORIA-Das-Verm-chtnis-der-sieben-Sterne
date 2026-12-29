# Entwicklungsstand 0.4.0

„Getestet“ heißt: automatisch geprüft oder am Bild kontrolliert. „Abgenommen“ ist noch nichts, das entscheidet Jan.

| Bereich | Zustand | Umfang |
|---|---|---|
| Kampf nach Vorgabe | Getestet | Hieb, Aufladen, Wirbel, Schild, Rolle, Rückstoß |
| Gegner | Getestet | 16 Arten und ein Zahnrad-Hindernis, Schwächen gegen Feuer und Eis |
| Minibosse | Getestet | Moosritter, Uhrwächter, Panzerkrabbe |
| Hauptbosse | Getestet | Dorngar, Aion, Neryx, je 3 Phasen und eigene Mechanik, **3 von 7** |
| Regionen | In Arbeit | Grünland, Frostgipfel, Aqualis, **3 von 9** |
| Hauptdungeons | In Arbeit | Waldtempel, Chronostempel, Versunkener Tempel, je 10 Räume, **3 von 7** |
| Optionale Dungeons | Geplant | 0 von 5 |
| Hauptgeschichte | In Arbeit | Kapitel 1 bis 3, keine Enden |
| Nebenquests | In Arbeit | 9 von 30 |
| Zauber | In Arbeit | Feuerstoß, Eisgeschoss, Zeitverlangsamung, 3 von 8 |
| Ausrüstung | In Arbeit | 3 Schwerter, 2 Schilde, 2 Rüstungen, 3 Ringe, Gezeitenstiefel |
| Nahrung mit Laufzeit | Getestet | 3 Gerichte, stapelt nicht |
| Schmieden, Händler, Fischgrill | Getestet | 6 Läden |
| Schnellreise über Schreine | Getestet | |
| Minispiele | In Arbeit | Angeln, 1 von 7 |
| Inventar, Questlog, Karten, Menüs | Getestet | Ablegen und Sortieren fehlen |
| Speichern | Getestet | 3 Plätze, Autosave, Backup, alte Stände werden übernommen |
| Lichteffekte | Getestet | Schatten, Fackeln, Wolken, abschaltbar |
| Tag/Nacht, Regen, Schnee | Implementiert | nur Stimmung, keine Tagesabläufe |
| Musik, Klänge | Implementiert | 11 Stücke, **nicht probegehört** |
| Controller | Implementiert | Eingaben simuliert, **kein echtes Gerät getestet** |
| Deutsch, Englisch | Getestet | alle Texte vorhanden |
| Barrierefreiheit | In Arbeit | Textgröße fehlt |
| Begleiter, New Game Plus | Geplant | |
| Windows-Build | Implementiert | gebaut, **von Claude nicht auf Windows gestartet** |
| Linux-Build | Getestet | startet bis ins Hauptmenü |

## Letzter Testlauf
- `--test`: 111 Prüfungen, 0 Fehler.
- `--bot`: Kapitel 1 bis 3 und alle 9 Nebenquests durchgespielt, 56 Prüfungen, 0 Fehler. Der Bot wurde 16-mal notgeheilt, über die Schwierigkeit sagt das wenig.

## Entscheidungen
- Der Chronostempel steht in den Frostgipfeln, weil die Vorlage dort keinen Hauptdungeon nennt.
- Schlüssel, Karte und Kompass zählen je Dungeon getrennt.
- Schiebeblöcke setzen sich beim Verlassen des Raums zurück.

## Offen
- Balancing braucht echte Spieler.
- Leistung mit Lichteffekten ist auf echter Grafikkarte nicht gemessen.

## Nächster Schritt
Kapitel 4: Aschenlande mit der Schmiede des Feuers (Ignar, Greifhaken).
