# Entwicklungsstand 0.10.0

„Getestet“ heißt: automatisch geprüft oder am Bild kontrolliert. „Abgenommen“ ist noch nichts, das entscheidet Jan.

| Bereich | Zustand | Umfang |
|---|---|---|
| Kampf nach Vorgabe | Getestet | Hieb, Aufladeschlag mit voller Drehung, Wirbel, Schild, Rolle, Rückstoß |
| Neue Animationen | In Arbeit | nur Kael (23 Bilder je Richtung), übrige Figuren warten auf Jans OK |
| Gegner | Getestet | 40 Arten und ein Zahnrad-Hindernis, Schwächen je Element |
| Minibosse | Getestet | 7 |
| Hauptbosse | Getestet | Dorngar, Aion, Neryx, Ignar, Kharum, Zephar, Veyra (**7 von 7**), dazu Morvath und Vaelkor, je 3 Phasen und eigene Mechanik |
| Regionen | Getestet | **9 von 9**. Lumeria besteht bisher nur aus Silberhafen |
| Hauptdungeons | Getestet | je 10 Räume, **7 von 7**, dazu Morvaths Festung mit 10 Räumen |
| Optionale Dungeons | Geplant | 0 von 5 |
| Hauptgeschichte | Getestet | Kapitel 1 bis 8, Ende A und B. **Geheimes Ende fehlt** |
| Nebenquests | In Arbeit | 21 von 30 |
| Zauber | Getestet | dazu Lichtstrahl und Erdspalte; ihre Fundorte in optionalen Dungeons folgen mit 0.11.0 |
| Werkzeuge und Fernwaffen | Getestet | dazu Bögen, Armbrust, Wurfmesser, Pfeilarten, Pulver, Laterne, weitere Bomben |
| Ausrüstung | Getestet | 160 Items insgesamt, jedes mit Bild, Text und Fundort |
| Ausrüstung an der Figur sichtbar | Getestet | Rüstung, Klinge, Schild, Gezeitenstiefel, Windmantel |
| Nahrung mit Laufzeit | Getestet | 5 Gerichte, stapelt nicht |
| Schmieden, Händler, Grill | Getestet | 15 Läden |
| Schnellreise über Schreine | Getestet | |
| Minispiele | In Arbeit | Angeln, Arena, Wettrennen, Sprungprüfung, Bogenschießen, 5 von 7 |
| Breitbild | Getestet | bis 32:9, abschaltbar; Dungeons behalten Ränder |
| Inventar, Questlog, Karten, Menüs | Getestet | mit Sortieren, Ablegen, Schnellwahl, Abschluss-Übersicht |
| Speichern | Getestet | 3 Plätze, Autosave, Backup, alte Stände werden übernommen |
| Lichteffekte | Getestet | abschaltbar |
| Tag/Nacht, Regen, Schnee, Asche, Sand | Implementiert | nur Stimmung, keine Tagesabläufe |
| Musik, Klänge | Implementiert | 28 Stücke, **nicht probegehört** |
| Controller | Implementiert | Eingaben simuliert, **kein echtes Gerät getestet** |
| Deutsch, Englisch | Getestet | alle Texte vorhanden |
| Barrierefreiheit | Implementiert | Großer Text, Blitze, Wackeln, Tasten einstellbar |
| Weiche Bewegung | Getestet | bei 144 Bildern/s gemessen: gleichmäßig 2 bis 3 Pixel je Bild (vorher 0 bis 8), abschaltbar. Nicht auf echter Grafikkarte |
| Neues Spiel + | Getestet | |
| Begleiter | Geplant | |
| Windows-Build | Implementiert | gebaut, **von Claude nicht auf Windows gestartet** |
| Linux-Build | Getestet | startet bis ins Hauptmenü |

## Letzter Testlauf
- `--test`: 253 Prüfungen, 0 Fehler.
- `--k2` bis `--k8`: jedes Kapitel einzeln durchgespielt, 0 Fehler. Der Lauf am Stück (`--bot`) ist für diese Version noch nicht abgeschlossen.
- `--glatt` mit `--fixed-fps 144` speichert jedes gezeichnete Bild, um die Laufruhe zu messen.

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
0.11.0: fünf optionale Dungeons. Danach 1.0.0: geheimes Ende, restliche Nebenquests und Minispiele, Feinschliff nach Jans Rückmeldung.
