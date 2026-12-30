# Entwicklungsstand 1.2.0

**1.2.0:**
- Alle kurzen Geräusche neu (`tools/gen_sfx.py`): gemurmelte Stimmen je Figur statt Schrittgeräusch beim Text (abschaltbar), Schritte je Untergrund, mehrere Fassungen je Klang.
- Jedes Objekt hat eine eigene Standfläche, gemessen am unteren Rand seines Bildes (`Prop.box`). Breite Dinge sperren auch Nachbarfelder. `--objekte` prüft alle 189 Karten: kein Weg versperrt, keine neue Lücke, 935 Objekte ansprechbar.
- Ansprechen zählt ab der Standfläche. 37 Arten Möbel und Kleinkram lassen sich untersuchen; Fässer, Kisten und Töpfe gehen zu Bruch. Kael stemmt sich beim Schieben gegen den Block.
- Alle Figuren schlanker (Variante A: schmalerer Kopf und Rumpf, längere Beine), Schilde passend kleiner.

**1.1.1:** Figuren in Szenen bewegen wieder die Beine, drehen sich und gehen um Häuser, Bäume und Wasser herum. Kael landet nicht mehr im Teich, das Lagerfeuer im Schattenreich steht auf festem Boden. Beim Hochhalten eines Fundes warten auch Gegner und Geschosse. Vier neue Gegnerarten streifen umher, statt stillzustehen. `--reise` prüft jetzt in jeder Szene Laufanimation und Untergrund.

**1.1.0:** Die Reise zwischen den Tempeln ist jetzt ein eigener Teil des Spiels.
- Vorspiel und Vorgeschichte in allen acht Kapiteln: 42 gespielte Szenen, 23 Zwischenrufe, Ziel-Anzeige und Rückblick im Questlog.
- 17 neue Zwischengebiete, 4 kleine Höhlen, 37 begehbare Häuser mit Notizen, friedliche Tiere.
- Abwechslung unterwegs: Schafe treiben, Dorf verteidigen, Lawine und Lava entkommen, Floßfahrt, Schleichen, Irrweg im Nebel, Klangrätsel.
- 25 neue Gegnerarten mit eigenem Körper und Verhalten statt umgefärbter Schleime und Wölfe.
- Eigenes Musikstück je Hauptboss, eigene Umgebungsgeräusche je Region.
- Alle Figuren schlanker, Beine und Laufanimation neu.
- Alte Spielstände laufen weiter. Geschaffte Kapitel müssen nicht wiederholt werden.

„Getestet“ heißt: automatisch geprüft oder am Bild kontrolliert. „Abgenommen“ entscheidet Jan. Freigegeben hat er bisher die Animationen.

| Bereich | Zustand | Umfang |
|---|---|---|
| Kampf nach Vorgabe | Getestet | Hieb, Aufladeschlag mit Drehung, Wirbel, Schild, Rolle, Rückstoß |
| Animationen | Abgenommen | alle menschlichen Figuren, 23 Bilder je Richtung |
| Gegner | Getestet | 65 Arten und ein Zahnrad-Hindernis, Schwächen je Element |
| Bosse | Getestet | 7 Minibosse, 7 Hauptbosse, 5 optionale, Morvath und Vaelkor, je 3 Phasen |
| Regionen | Getestet | 9 von 9, dazu 17 Zwischengebiete, 4 Höhlen, 37 Häuser |
| Hauptdungeons | Getestet | 7 von 7 mit je 10 Räumen, dazu Morvaths Festung |
| Optionale Dungeons | Getestet | 5 von 5 |
| Hauptgeschichte | Getestet | 8 Kapitel mit Vorspiel und 42 Szenen, Ende A, Ende B und geheimes Ende C |
| Nebenquests | Getestet | 30 von 30, davon 7 mehrstufig, eine mit zwei Ausgängen |
| Schatzsuchen, versteckte Aufgaben | Getestet | 5 Schatzkarten, 10 Aufgaben |
| Minispiele | Getestet | 7 von 7: Angeln, Bogenschießen, Wettrennen, Sprungprüfung, Arena, Schatzsuche, Zeitprüfung (Spiegel der Erinnerung) |
| Items | Getestet | 167, jedes mit Bild, Text und erreichbarem Fundort |
| Zauber, Werkzeuge, Verbesserungen, Schmieden, Handel | Getestet | dazu Tauschhandel bei Mordain |
| Begleiter | Getestet | Liora wirft Messer, Elira heilt, Flocke holt Beute |
| Tagesabläufe | Getestet | 26 Figuren gehen tagsüber umher und nachts nach Hause |
| Tag/Nacht und Wetter | Getestet | Regen, Gewitter, Nebel, Schneesturm, Sandsturm, mit Einfluss auf Angeln, Gegnersicht und Dialoge |
| Inventar, Questlog, Karten, Abschluss-Übersicht, Neues Spiel + | Getestet | |
| Speichern | Getestet | 3 Plätze, Autosave, Backup, alte Stände werden übernommen |
| Breitbild, weiche Bewegung, Lichteffekte | Getestet | abschaltbar |
| Deutsch, Englisch | Getestet | alle Texte vorhanden |
| Barrierefreiheit | Implementiert | großer Text, Blitze, Wackeln, Tasten und Stick einstellbar |
| Musik, Klänge | Implementiert | 47 Stücke und 15 Umgebungen, von Claude **nicht probegehört**; Geräusche von Jan gehört und für gut befunden |
| Controller | Implementiert | Eingaben simuliert, **kein echtes Gerät getestet** |
| Windows-Build | Implementiert | gebaut, **von Claude nicht auf Windows gestartet** |

## Letzter Testlauf (1.2.0)
- `--test`: 291 Prüfungen, 0 Fehler.
- `--objekte`: alle 189 Karten, 982 Objekte ansprechbar (auch die, die erst durch die Geschichte erscheinen), kein Weg versperrt, keine neue Lücke.
- `--reise`: ganze Geschichte in zwei Teilen (Kapitel 1 bis 4, 5 bis 8), jeweils ohne Fehler nach Korrektur der Wegsuche des Testspielers.
- `--bot`: alles am Stück mit drei Enden, 225 Prüfungen, 1 Fehler, 2:15 h Spielzeit. Der Fehler lag am Testspieler (Geist drängt ihn auf der Schleierbrücke zurück, nächster Versuch gelang). 41 Notheilungen, über die Schwierigkeit sagt der Lauf deshalb wenig.
- `--q`: 48 Prüfungen, 0 Fehler.

## Nach Jans Rückmeldung geändert
- Intro mit richtigen Szenen, ruhige Überblendung ins Spiel, kein schwarzer Rand im Vollbild.
- Säulen verdecken Figuren dahinter, Druckplatten tragen das Zeichen des Blocks und pulsieren.
- Bosse geben nach mehreren Abprallern einen Tipp, neue Werkzeuge liegen sofort auf der Item-Taste, Dorngars Auge bleibt länger offen.
- 1.0.x: alle 125 Karten einzeln am Bild durchgesehen und automatisch auf Verdeckung geprüft (`--atlas`).
- Bäume und Anzeige werden durchsichtig, wenn sie Gegner, Truhen oder Beute verdecken. Seitentüren haben ein eigenes Bild.

## Abweichungen von der Vorlage
- Der Chronostempel steht in den Frostgipfeln, weil die Vorlage dort keinen Hauptdungeon nennt.
- Greifhaken, Erdhammer und Windmantel findet man mitten im Dungeon, weil der Boss sie braucht.
- Liora lebt in Aqualis statt in Silberhafen, dort beginnt ihre Schatzsuche.
- Namen für Glutheim und Aerion sowie Elenya, Alma, Pip, Lumi, Finn, Altair, Lyra und die fünf optionalen Endgegner sind erfunden.
- In der Arena und im Spiegel der Erinnerung wird nie gespeichert, damit man dort nicht festsitzt.

## Checkliste vor einer Veröffentlichung
- [x] Hauptgeschichte und alle Enden erreichbar
- [x] Lizenzliste vollständig, Schrift mit OFL-Text im Paket
- [x] Bilder, Titelbild und Trailer in `store/`
- [x] Hinweis „mit Claude erstellt“ in den Credits
- [ ] Exe auf Windows gestartet und beendet
- [ ] Controller: Xbox, DualSense, DualShock 4, Switch Pro
- [ ] Steam Deck
- [ ] Musik und Klänge probegehört
- [ ] Schwierigkeit von echten Spielern beurteilt
- [ ] Bildrate auf echter Grafikkarte
