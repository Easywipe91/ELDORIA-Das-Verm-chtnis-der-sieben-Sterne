# Entwicklungsstand 0.9.0

„Getestet“ heißt: automatisch geprüft oder am Bild kontrolliert. „Abgenommen“ ist noch nichts, das entscheidet Jan.

| Bereich | Zustand | Umfang |
|---|---|---|
| Kampf nach Vorgabe | Getestet | Hieb, Aufladen, Wirbel, Schild, Rolle, Rückstoß |
| Gegner | Getestet | 40 Arten und ein Zahnrad-Hindernis, Schwächen je Element |
| Minibosse | Getestet | 7 |
| Hauptbosse | Getestet | Dorngar, Aion, Neryx, Ignar, Kharum, Zephar, Veyra (**7 von 7**), dazu Morvath und Vaelkor, je 3 Phasen und eigene Mechanik |
| Regionen | Getestet | **9 von 9**. Lumeria besteht bisher nur aus Silberhafen |
| Hauptdungeons | Getestet | je 10 Räume, **7 von 7**, dazu Morvaths Festung mit 10 Räumen |
| Optionale Dungeons | Geplant | 0 von 5 |
| Hauptgeschichte | Getestet | Kapitel 1 bis 8, Ende A und B. **Geheimes Ende fehlt** |
| Nebenquests | In Arbeit | 21 von 30 |
| Zauber | In Arbeit | Feuerstoß, Eisgeschoss, Windstoß, Zeitverlangsamung, Schattenkugel, Sternenexplosion, 6 von 8 |
| Werkzeuge | In Arbeit | Lichtbogen, Bomben, Greifhaken, Erdhammer, Windmantel, Schattenmantel |
| Ausrüstung | In Arbeit | 6 Schwerter, 3 Schilde, 4 Rüstungen, 6 Ringe, 2 Stiefel, 2 Mäntel |
| Ausrüstung an der Figur sichtbar | Getestet | Rüstung, Klinge, Schild, Gezeitenstiefel, Windmantel |
| Nahrung mit Laufzeit | Getestet | 5 Gerichte, stapelt nicht |
| Schmieden, Händler, Grill | Getestet | 15 Läden |
| Schnellreise über Schreine | Getestet | |
| Minispiele | In Arbeit | Angeln, Arena, Wettrennen, Sprungprüfung, Bogenschießen, 5 von 7 |
| Breitbild | Getestet | bis 32:9, abschaltbar; Dungeons behalten Ränder |
| Inventar, Questlog, Karten, Menüs | Getestet | Ablegen und Sortieren fehlen |
| Speichern | Getestet | 3 Plätze, Autosave, Backup, alte Stände werden übernommen |
| Lichteffekte | Getestet | abschaltbar |
| Tag/Nacht, Regen, Schnee, Asche, Sand | Implementiert | nur Stimmung, keine Tagesabläufe |
| Musik, Klänge | Implementiert | 28 Stücke, **nicht probegehört** |
| Controller | Implementiert | Eingaben simuliert, **kein echtes Gerät getestet** |
| Deutsch, Englisch | Getestet | alle Texte vorhanden |
| Barrierefreiheit | In Arbeit | Textgröße fehlt |
| Begleiter, New Game Plus | Geplant | |
| Windows-Build | Implementiert | gebaut, **von Claude nicht auf Windows gestartet** |
| Linux-Build | Getestet | startet bis ins Hauptmenü |

## Letzter Testlauf
- `--test`: 208 Prüfungen, 0 Fehler.
- `--bot`: Kapitel 1 bis 8 mit beiden Enden am Stück durchgespielt, 125 Prüfungen, 0 Fehler. 1:28 h Spielzeit des Bots.
- Der Bot wurde 35-mal bei wenig Leben geheilt. Über die Schwierigkeit sagt der Lauf deshalb wenig.

## Entscheidungen
- Der Chronostempel steht in den Frostgipfeln, weil die Vorlage dort keinen Hauptdungeon nennt.
- Greifhaken, Erdhammer und Windmantel findet man mitten im Dungeon, weil der Boss sie braucht. Die Vorlage nennt sie als Bossbelohnung.
- Namen für Glutheim und Aerion sind neu erfunden, die Vorlage nennt dort niemanden.
- Schlüssel, Karte und Kompass zählen je Dungeon getrennt.
- In der Arena wird nie gespeichert, damit man dort nicht festsitzt.

- Kaels Mutter heißt Elenya. Der Name ist erfunden, die Vorlage nennt keinen.
- Nach einem Ende geht das Spiel in Hainfurt weiter, mit allen Fähigkeiten, auch nach „Das Opfer“. Am Herz der Schöpfung kann man danach auch das andere Ende wählen.
- Morvath parieren: Wer den schweren Hieb mit dem Schild abfängt, macht ihn verwundbar. Vaelkor: alle gefallenen Sterne einsammeln.

## Offen
- Balancing braucht echte Spieler.
- Leistung mit Lichteffekten ist auf echter Grafikkarte nicht gemessen.

## Nächster Schritt
1.0: fünf optionale Dungeons, geheimes Ende, restliche Nebenquests und Minispiele, Feinschliff nach Jans Rückmeldung.
