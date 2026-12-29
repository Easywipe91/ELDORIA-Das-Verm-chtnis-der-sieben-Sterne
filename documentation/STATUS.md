# Entwicklungsstand 0.7.0

„Getestet“ heißt: automatisch geprüft oder am Bild kontrolliert. „Abgenommen“ ist noch nichts, das entscheidet Jan.

| Bereich | Zustand | Umfang |
|---|---|---|
| Kampf nach Vorgabe | Getestet | Hieb, Aufladen, Wirbel, Schild, Rolle, Rückstoß |
| Gegner | Getestet | 31 Arten und ein Zahnrad-Hindernis, Schwächen je Element |
| Minibosse | Getestet | 6 |
| Hauptbosse | Getestet | Dorngar, Aion, Neryx, Ignar, Kharum, Zephar, je 3 Phasen und eigene Mechanik, **6 von 7** |
| Regionen | In Arbeit | Grünland, Frostgipfel, Aqualis, Aschenlande, Sahran, Himmelsinseln, **6 von 9** |
| Hauptdungeons | In Arbeit | je 10 Räume, **6 von 7** |
| Optionale Dungeons | Geplant | 0 von 5 |
| Hauptgeschichte | In Arbeit | Kapitel 1 bis 6, keine Enden |
| Nebenquests | In Arbeit | 15 von 30 |
| Zauber | In Arbeit | Feuerstoß, Eisgeschoss, Windstoß, Zeitverlangsamung, 4 von 8 |
| Werkzeuge | In Arbeit | Lichtbogen, Bomben, Greifhaken, Erdhammer, Windmantel |
| Ausrüstung | In Arbeit | 4 Schwerter, 2 Schilde, 4 Rüstungen, 6 Ringe, 2 Stiefel, 1 Mantel |
| Ausrüstung an der Figur sichtbar | Getestet | Rüstung, Klinge, Schild, Gezeitenstiefel, Windmantel |
| Nahrung mit Laufzeit | Getestet | 5 Gerichte, stapelt nicht |
| Schmieden, Händler, Grill | Getestet | 12 Läden |
| Schnellreise über Schreine | Getestet | |
| Minispiele | In Arbeit | Angeln, Arena, Wettrennen, Sprungprüfung, 4 von 7 |
| Breitbild | Getestet | bis 32:9, abschaltbar; Dungeons behalten Ränder |
| Inventar, Questlog, Karten, Menüs | Getestet | Ablegen und Sortieren fehlen |
| Speichern | Getestet | 3 Plätze, Autosave, Backup, alte Stände werden übernommen |
| Lichteffekte | Getestet | abschaltbar |
| Tag/Nacht, Regen, Schnee, Asche, Sand | Implementiert | nur Stimmung, keine Tagesabläufe |
| Musik, Klänge | Implementiert | 20 Stücke, **nicht probegehört** |
| Controller | Implementiert | Eingaben simuliert, **kein echtes Gerät getestet** |
| Deutsch, Englisch | Getestet | alle Texte vorhanden |
| Barrierefreiheit | In Arbeit | Textgröße fehlt |
| Begleiter, New Game Plus | Geplant | |
| Windows-Build | Implementiert | gebaut, **von Claude nicht auf Windows gestartet** |
| Linux-Build | Getestet | startet bis ins Hauptmenü |

## Letzter Testlauf
- `--test`: 177 Prüfungen, 0 Fehler.
- `--bot`: Kapitel 1 bis 6 am Stück durchgespielt, 92 Prüfungen, 1 Fehler: Nach dem letzten Questgespräch war noch nicht gespeichert. Behoben und mit eigener Prüfung abgesichert, der lange Lauf wurde danach nicht wiederholt.
- Der Bot wird bei wenig Leben geheilt. Über die Schwierigkeit sagt der Lauf deshalb wenig.

## Entscheidungen
- Der Chronostempel steht in den Frostgipfeln, weil die Vorlage dort keinen Hauptdungeon nennt.
- Greifhaken, Erdhammer und Windmantel findet man mitten im Dungeon, weil der Boss sie braucht. Die Vorlage nennt sie als Bossbelohnung.
- Namen für Glutheim und Aerion sind neu erfunden, die Vorlage nennt dort niemanden.
- Schlüssel, Karte und Kompass zählen je Dungeon getrennt.
- In der Arena wird nie gespeichert, damit man dort nicht festsitzt.

## Offen
- Balancing braucht echte Spieler.
- Leistung mit Lichteffekten ist auf echter Grafikkarte nicht gemessen.

## Nächster Schritt
Kapitel 7: Flüsterwald mit Mondhain und dem Tempel verlorener Seelen (Veyra), danach Silberhafen, Schattenreich und die Enden.
