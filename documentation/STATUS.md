# Entwicklungsstand 0.2.0

„Getestet“ heißt: automatisch geprüft oder am Bild kontrolliert. „Abgenommen“ ist noch nichts, das entscheidet Jan.

| Bereich | Zustand | Umfang |
|---|---|---|
| Bewegung, Kamera, Kollision | Getestet | 8 Richtungen, Eckenhilfe |
| Kampf nach Vorgabe | Getestet | Hieb, Aufladen, Wirbel, Schild, Rolle, Rückstoß, Trefferpause |
| Gegner | Getestet | 7 Arten, je eigenes Verhalten |
| Bosse | Getestet | Moosritter, Dorngar (3 Phasen) |
| Regionen | In Arbeit | Grünland mit Hainfurt und Flüsterpfad, **1 von 9** |
| Hauptdungeons | In Arbeit | Waldtempel, 10 Räume, **1 von 7** |
| Optionale Dungeons | Geplant | 0 von 5 |
| Hauptgeschichte | In Arbeit | Kapitel 1, keine Enden |
| Nebenquests | In Arbeit | 3 von 30 |
| Items | In Arbeit | 20, siehe `items.json` |
| Waffen | In Arbeit | 2 Schwerter, Lichtbogen, Bomben, 2 Schilde |
| Rüstungen, Stiefel, Mäntel, Ringe, Amulett-Effekte | Geplant | |
| Zauber, Elemente | Geplant | Magieanzeige vorhanden |
| Schmiede, Brauen, Händler | Getestet | klein, erweiterbar |
| Inventar, Questlog, Karten, Menüs | Getestet | ohne Maus bedienbar; Ablegen und Sortieren fehlen |
| Speichern | Getestet | 3 Plätze, Autosave, Backup |
| Tag/Nacht, Regen | Implementiert | nur Stimmung, keine NPC-Tagesabläufe |
| Musik, Klänge | Implementiert | **nicht probegehört** |
| Controller | Implementiert | Eingaben simuliert, **kein echtes Gerät getestet** |
| Deutsch, Englisch | Getestet | alle Texte vorhanden |
| Barrierefreiheit | In Arbeit | Belegung, Totzone, Vibration, Wackeln, Blitze; Textgröße fehlt |
| Minispiele, Schnellreise, Begleiter, New Game Plus | Geplant | |
| Windows-Build | Implementiert | gebaut, **nicht auf Windows gestartet** |
| Linux-Build | Getestet | startet bis ins Hauptmenü |
| Steam Deck, Store-Material | Geplant | |

## Letzter Testlauf
- `--test`: 62 Prüfungen, 0 Fehler.
- `--bot`: Kapitel 1 komplett durchgespielt, 53 Prüfungen, 0 Fehler. Der Bot wurde dabei 2-mal geheilt, das sagt also nichts über die Schwierigkeit.

## Offen
- Balancing braucht echte Spieler.
- Beim Beenden der Testläufe meldet Godot nicht freigegebene Ressourcen, ohne Folgen im Spiel.

## Nächster Schritt
Kapitel 2: Frostgipfel mit Winterfels, danach Aqualis mit dem Wassertempel.
