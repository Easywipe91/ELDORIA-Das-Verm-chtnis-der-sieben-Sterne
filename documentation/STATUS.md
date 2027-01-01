# Entwicklungsstand 2.8.3

**2.9.0 (noch nicht veröffentlicht):** Andenken stehen im Regal in Kaels Zuhause statt im Dorf (`andenken.gd`, Flaggen `an_*`, Mira räumt ein, beim siebten ein Herz). Lagerkiste in neun Orten mit gemeinsamem Inhalt (`Game.s.lager`); `count` zählt Ausrüstung und Material in der Kiste mit, `trage` nur die Tasche. Erledigtes hat im Inventar eine eigene Seite (`Game.erledigt`), Balken zeigt weitere Reihen. Neue Dinge brauchen `assets/sprites` (halb so groß) und `assets/hd/sprites` mit `importer="image"`.

**2.8.3:** Nachtlicht begrenzt: Kaels Schein und Laterne nehmen sich neben anderen Lichtern zurück (`licht_da`), Laternen und Glühen nachts schwächer. Nebel wird nicht mehr angestrahlt und kommt als weiche Schwaden aus `light_fx.gd`. Zauberlichter sitzen am Geschoss.

**2.8.2:** Enten schwimmen und gehen an Land (`critter.gd`), steckten im Wasser fest. Übriges Eisfeld im aufgetauten See von Winterfels entfernt. Prüfung „Tiere bewegen sich“ für alle Karten in `--neu`.

**2.8.1:** Wasser und Lava fließen durchgehend (Shader `FLUSS` in `world.gd`: beide gemalten Bilder verbogen und örtlich überblendet; ohne Effekte weiter der alte Zweitakt). Zäune mit passenden Stücken für Seiten und Ecken (`zaun.png`, Bitmaske nach Nachbarn). Kobold mit Wurfbewegung, Ball startet an der Hand. Alle Karten und Räume auf falsch platzierte Bilder geprüft (`tools/pruefe_sprites.py`, Korrekturen in `tools/inhalt_wandel.py`: `korr`, `rueck`, `sicht`). Die Esse in Glutheim zeigte alle vier Einzelbilder nebeneinander. Ein Treffer wirft Kael nicht mehr durch eine Tür aus dem Raum.

**2.8.0:** Sieben Orte verändern sich nach ihrem Tempel (`tools/inhalt_wandel.py`, Bilder `<karte>__1` mit `aufleben` in `tools/stil2/karten.py`, Objekte `wenn`), in Hainfurt sammeln sich sieben Andenken. Ottokar und Hedda in Mühlbach, Abschluss nach allen acht Zetteln (`ot_ende`). Vier Nebentempel neu (`tools/inhalt_neben.py`): Kristallhöhle mit Spiegelbild (`zwilling.gd`), Königsgrab mit Wächterstatuen (`waechter.gd`), Mine mit Grubenbahn (`lore.gd`), Mondbrunnen senkrecht. Turm der Prüfung unverändert. Spielstandfassung 3: Wer in einem dieser vier Tempel gespeichert hat, beginnt am Eingang. Berichtigt: Wasserglitzern lag unter dem Wasserbild, Schild in der Schräge war gespiegelt. Update-Funktion mit eigener Zertifikatsliste.

**2.7.1 (Testfassung):** „Nach Updates suchen“ im Titelmenü (`scripts/core/update.gd`). Quelle: Zweig `updates` im öffentlichen Repository mit `neu.json` und der Exe in gepackten 8-MB-Stücken, gebaut mit `tools/update_bauen.py`. Nur geänderte Stücke werden geladen, alles per SHA-256 geprüft, der Austausch läuft über ein kleines Skript nach dem Beenden. Geprüft mit `--oup` gegen einen örtlichen Server, der Austausch unter Windows ist hier nicht prüfbar.

**2.7.0 (Testfassung):** Alle acht Haupttempel mit eigener Mechanik (`tools/inhalt_tempel.py`, Zustände in `scripts/world/lage.gd`, `data/lagen.json`): Wald = Blüten und Wurzelbrücken, Chrono = Uhr mit vier Stunden, Wasser = Wasserstand, Schmiede = Schlüssel selbst gießen, Pyramide = nach unten fallen, Sturm = Wind drehen, Seelen = zwei Welten, Festung = Freunde statt Schlüssel. Keine kleinen Schlüssel mehr in Haupttempeln. 36 Truhen mit Überraschung (`tools/inhalt_funde.py`, Ottokars Zettel). Szenen und Dorfgespräche ausgebaut (`tools/inhalt_liebe.py`). Leitern: Kael klettert sichtbar. Speicherstand-Fassung 2: Wer mitten im Tempel gespeichert hat, beginnt am Eingang, Gefundenes bleibt. Lokales Spielprotokoll, Rückblick nach längerer Pause, neues Exe-Symbol.

**2.6.0:** Perfekter Block (späte Parade betäubt, wirft Geschosse zurück, nächster Hieb doppelt). Eigene Wirkung für vier Schwerter. Alle 14 Bosse: Betäubung lässt nur begrenzt Schaden zu, bei 16 % Leben ein letztes Aufbäumen; Dorngar, Zephar, Veyra, Morvath und Lunara gegen Tricks gesichert. Fünf Arten Elitegegner ab dem Waldtempel. Feuer verbrennt Gras, Eis hält auf Nassen länger, Funken springen weiter. Fünf Begegnungen unterwegs (`begegnung.gd`), nicht während Geschichte. Sternenturm nach dem Ende (`turm.gd`, Lauf in `s.turm`, Bestwert in `s.turm_best`).
Neues Logo (E mit Stern) für Fenster und Exe (`tools/logo/`). Spielprotokoll (`protokoll.gd`): schreibt nur lokal nach `user://protokoll/`, Einstellungen → Spielprotokoll zeigen. Rückblick beim Laden nach acht Stunden Pause.
Geprüft: `--test`, `--neu` (Turm bis Stockwerk 32, Speichern im Lauf), Kapitel 2 bis 8, Nebenquests, Nebentempel. Bekannt: Der Prüfspieler bleibt in Kapitel 7 manchmal an der Schleierbrücke hängen (auch vor 2.6.0). Nicht prüfbar: echter Controller, Klang, Windows-Start.

**2.5.1:** Rückmeldungen zu 2.5.0.
- Neryx: Wasserschleier und Ringwelle beim Auftauchen, Eis haftet nur im Angriff und danach (`Neryx.offen`), ab Phase 2 auf normal und schwer zwei Treffer, Schaden je Starre begrenzt (34 / 24 / 20 % auf leicht / normal / schwer), ab Phase 2 Blasen an einem falschen Becken.
- Gezeitenstiefel kosten 2 Magie je Sekunde auf dem Wasser, ohne Magie geht es zurück ans Ufer (`Player._stiefel`, `traegt`).
- Beute über Wasser, Lava und Abgründen treibt zur nächsten erreichbaren Stelle (`World.erreichbar`).
- Tempeltore und Mauern liegen über dem Wasser (Wasserbild in `karten.py` ausgespart). Nym neu gezeichnet.

**2.5.0:** Kael in acht Richtungen, Läden von innen, Leitern, Nachtruhe.
- Schräge Ansichten (`tools/stil2/schraeg.py`, Blätter `kael*_schraeg.png`): Stehen, Gehen, Rennen, Rolle, Schlag, Aufladen, Block, Bogen, Haken, Hammer. `Actor.acht()` wählt die Richtung mit etwas Beharrung, `Player._dreh()` hält die Schräge kurz fest, wenn eine von zwei Tasten früher losgelassen wird. Blöcke schieben geht weiter nur gerade.
- Alle Händler außer dem fahrenden Mordain stehen hinter der Theke im eigenen Laden (`tools/inhalt_laeden.py`), angesprochen wird über die Theke. Ziele der Geschichte führen dorthin.
- 13 Leitern führen auf Dachböden (`Player.klettern`, Prop `leiter`).
- Nachtruhe: `heim` in `npcs.json`. Wer ein Zuhause hat, geht nach 20 Uhr durch die Tür und ist nachts drinnen. Rurik hält Wache, Keno bleibt draußen.
- Behoben: falsche Mengen in drei Bitten (Muscheln, Mondblumen, Federn), Begleiter antworten nur noch beim Ansehen, Schal liegt nicht mehr auf dem Schild.
- Bekannt: Der Prüfspieler bleibt in `--k7` manchmal an der Schleierbrücke hängen, schon in 2.4.0.

**2.4.0:** Schlag und aufgeladener Schlag neu gezeichnet (`Fig.hieb` in `tools/stil2/rig.py`, Blätter `kael*_hieb.png`, Schweif `tools/stil2/schweif.py`): Ausholen, Ausfallschritt, Durchziehen, Nachschwung; der aufgeladene Schlag ist eine Drehung im Sprung mit Einschlag bei der Landung. Reichweite und Schaden bleiben gleich.
- Hand und Klinge bewegen sich getrennt (`HAND` und Klingenwinkel in `player.gd`, gleiche Werte wie in `rig.py`), die Faust liegt über dem Griff.
- Aufladen: Nach dem Schlag hebt Kael das Schwert in 0,24 s hoch und lädt oben auf. Entscheidung nach Jans Rückmeldung.

**2.3.0:** Die Schwierigkeit ändert jetzt auch den Kampf. Gegnerzahl über alle Karten 209 / 316 / 432 (leicht / normal / schwer; die Verstärkung auf schwer erscheint nie in der Wand oder direkt bei Kael), Lauftempo ×0,88 / 1 / 1,12, Geschosse ×0,72 / 1 / 1,25, Vorwarnung ×1,3 / 1 / 0,85, Pausen ×1,4 / 1 / 0,75, Verteidigungswellen einer weniger / mehr. Auf leicht greifen Gegner nacheinander an. Bosse: Pausen und Betäubung länger oder kürzer. Lebenspunkte und Schaden wie bisher. Beschreibung im Auswahlmenü. Tests: 328 ohne Fehler, Geschichte Kapitel 1 und 2 auf leicht und schwer durchgespielt (Tempel übersprungen).

**2.2.1:** Schneekobold wirft wieder sichtbar Schneebälle. Seit 2.1.1 sahen alle nicht magischen Geschosse (Samen, Messer, Brand- und Eispfeile, Schneebälle) wie einfache Pfeile aus, weil in `shot.gd` ein `elif` am falschen `if` hing; Schneebälle waren wegen des fehlenden 20. Bilds schon vorher Pfeile. Neue Prüfung dafür. Schneeball mit Spur und Aufprall. Tests: 325 ohne Fehler.

**2.2.0:** Musik komplett neu (`tools/musik.py`, Noten in `tools/noten.json`): 80 Stücke und vier Fanfaren mit echten Instrumentenaufnahmen (VSCO 2 CE, CC0) in Stereo. Alle bisherigen Stücke neu instrumentiert, dazu acht Hausmelodien, neun Nachtfassungen, zwölf eigene Stücke für Wildnisgebiete und sieben für Nebendungeons, Höhlen und Erinnerungsorte. Weiche Überblendung, Orte merken sich vier Minuten lang die Stelle ihres Stücks, Dörfer wechseln in der Dämmerung. Tests: 324 ohne Fehler.

**2.1.1:** Alle Zauber und magischen Geschosse neu (`tools/stil2/zauber.py`): je Art sechs bewegte Bilder, eigener Einschlag, Funkenspur und Licht. Behebt den verrutschten Feuerball (Blatt `proj` hatte 19 statt 20 Bilder). Lichtstrahl, Erdspalte, Chronokristall und Schattenmantel mit eigener Wirkung, Kael streckt beim Zaubern die Hand aus. Beim Aufladen bleibt die Klinge auf der Seite, auf der der Hieb geendet hat, und schwingt von dort herum. Tests: 320 ohne Fehler.

**2.1.0:** Neues Gehen für alle Figuren, Kael rennt mit gehaltenem Ausweichen (120 statt 86, ohne Ausdauer). Schilde neu gezeichnet: mittig auf dem Rücken, von der Seite schmal, beim Blocken vor dem Körper. Bewaffnete Gegner tragen ihre Waffe jetzt immer: Schwert, Säbel, Bogen oder Stab hängen an der gezeichneten Hand (`data/hand.json`, `tools/stil2/schilde.py`), Schilde ersetzen das frühere Inventarbild. Lichtpfeil, Goldpfeil und Frostpfeil neu, Bogen und Hammer bei Kael sichtbar. Zerschlagene Fässer geben den Weg frei (vorher blieben Schatten und Sperre, 58 Fässer auf 17 Karten). Niemand steht mehr an zwei Orten (Gerlind, Altair, Lyra), sieben Leute mit geliehenem Aussehen haben ein eigenes; `inhalt_schlank.py` bricht ab, wenn es wieder passiert. Rast statt sofortiger Heilung bei Hilda, Greta, Samira, Mira und im eigenen Bett (`scripts/world/rast.gd`). Herz-Sprechblasen waren leer, weil die Schrift kein Herz kennt. Roter Faden einstellbar: aus, immer oder auf Knopfdruck (H, am Controller linker Stick). Tests: 316 ohne Fehler.

**2.0.2:** Hänger beim Kartenwechsel behoben.
- Ursache (aus Jans Aufnahme): Nachbearbeitung und Wasserwellen legten je Karte einen neuen Shader an, die Grafikkarte übersetzte ihn beim ersten Zeigen neu. Shader und Materialien sind jetzt statisch, `World._aufwaermen` zeigt sie einmal im Dunkeln.
- Standflächen stehen fertig in `data/foot.json` (`--fuss` erzeugt sie neu, nötig nach neuen Dingen). Messung: `--lade`, `--hang`.
- Vorspann und Enden zeigen ganze Figuren, heller Streifen auf den Himmelsinseln entfernt.

**2.0.1:** Rückmeldungen zu 2.0.0.
- Kein Bild ragt mehr über seinen Rahmen (`passen()` in tools/stil2/tiere.py misst und verkleinert), Porträts zeigen die ganze Frisur.
- Bilder und Geräusche werden im Hintergrund vorgeladen (`Game.vorladen`); HD-Bilder kommen als Image ohne Umweg über die Grafikkarte.
- Laufbilder mit erhobener Klinge (`kael_*_laden`), Aufstehen direkt aus dem Bett, Dachs im Dachsbau.
- Kapitel 1: weniger und leichtere Gegner. Besiegte Gegner im Freien bleiben zehn Spielminuten weg (`Game.s.slain`). Nach Szenen ist der Umkreis frei (`World.luft`).
- Dorngar: 64 statt 48 Leben, zielt voraus, neuer Dornenring, kürzere Pausen. Bosse lassen beim Phasenwechsel keine Herzen mehr fallen.

**2.0.0:** Das ganze Spiel neu gezeichnet, in doppelter Auflösung (Stil 2): 106 Figuren mit allen Bewegungen, 50 Gegner und Tiere, alle Bosse, 100 Gegenstände, Häuser aller Landschaften, Natur, Möbel, Rätselteile, Effekte und die Böden aller 189 Karten.
- Entscheidung: `Game.tex()` nimmt `assets/hd/<name>.png`, falls vorhanden, und meldet die alten Maße. Spielregeln, Kollisionen, Kamera und Spielstände bleiben dadurch gleich.
- Von den großen Karten bleiben nur die letzten acht im Speicher, die Weltkarte nutzt die kleinen Fassungen.
- „Weich aus“ zeigt jetzt ganzzahlig vergrößerte, volle Auflösung statt 320×180.

**1.4.0:** Übergänge geglättet, roter Faden sichtbar.
- Endet eine Szene im Schwarzen, bleibt es schwarz, bis die nächste Karte steht. Beginnt eine Szene im Schwarzen, startet sie, bevor man die Karte sieht. Nach dem Laden springt die Blende nicht mehr.
- Nach Szenen gleitet die Kamera zu Kael zurück, Figuren blenden über, Filmbalken fahren ein und aus. `--reise` sucht jetzt Bild für Bild nach Sprüngen.
- Entführung: Kael fliegt im Bogen, bleibt liegen und wacht danach im Bett auf.
- Miras roter Faden (`scripts/world/faden.gd`) spannt sich in den Szenen und blitzt beim Spielen auf dem Weg zum nächsten Ziel auf. Abschaltbar in den Einstellungen, nicht in Dungeons und nicht im Nebelrätsel.

**1.3.5:** Katze (sitzt jetzt auch), Ziege und Kamel neu gezeichnet. Tiere lassen sich mit der Aktionstaste streicheln, auch Flocke; Katze, Huhn, Ente, Schaf und Ziege laufen danach eine Weile mit. Flocke schickt man jetzt bei Oskar nach Hause. Jan meldet konstante 240 Bilder pro Sekunde.

**1.3.4:** Kael läuft jetzt mit erhobenem Schild und beim Schieben von Blöcken, statt im Standbild zu gleiten (acht neue Bilder je Richtung, 31 statt 23 Spalten).

**1.3.3:** Feuergeräusch in Häusern und Aschenlanden entfernt, dort läuft nur Musik. Künstlich erzeugt klang es in drei Anläufen nicht gut.

**1.3.2:** Kamin und Glut ganz ohne Rauschen, nur noch vereinzeltes, leises Holzknacken (das Rauschen klang wie Pusten ins Mikrofon).

**1.3.1:** Kaminfeuer neu: viel leiser, tief und warm, nur vereinzelt ein weicher Knacks, 45 s statt 16 s Schleife; Glutknistern der Aschenlande ebenso beruhigt. Laufen von vorn und hinten: Arme schwingen gegengleich an der Seite, statt vor der Brust zu klappen (alle menschlichen Figuren).

**1.3.0:** Aufgeräumt und neue Lichtstimmung.
- 97 statt 167 Gegenstände, 16 statt 30 Nebenquests, 10 statt 18 Läden. Materialien: Eisen, Stahl, Sternenerz, Kristall, Kraut, Leder. Alles Weitere in `tools/inhalt_schlank.py`.
- Lose Funde nur noch 15 in der ganzen Welt, davon neun alte Münzen (eine je Region, reichen genau für alles bei Mordain). Quest-Dinge erscheinen erst, wenn jemand darum bittet.
- Alte Spielstände werden beim Laden umgetauscht (`data/swap.json`, `Game._swap_old`): Ersatz oder Münzen. Die Herzsplitter gestrichener Quests liegen in der Welt, die Gesamtzahl bleibt gleich.
- Farbstimmung je Landschaft, Tempel, Tageszeit, Regen, Bosskampf und bei wenig Leben (`LightFx.LOOKS`), weiches Tone Mapping, Dunst, Hitzeflimmern, Lichtreflexe auf Wasser und Lava aus Rauschen, Wind in Bäumen, Büschen und Gras per Vertex-Shader. Alles hängt am Schalter „Licht“.
- Kein GPU-Instancing: höchstens 250 Zeichenaufrufe je Bild in vier gemessenen Gebieten, der Aufwand brächte nichts. Kein HDRI, das gibt es in 2D nicht; Licht und Schatten werden je Region gefärbt.
- Gezeitenstiefel: leuchtende Ringe und Spritzer beim Laufen übers Wasser.
- Gestrichen: Bogenschießen und das Wettrennen in Aerion. Erdspalte bleibt, weil ein Rätsel in der Mine sie braucht.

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
| Animationen | Abgenommen | alle menschlichen Figuren, 31 Bilder je Richtung |
| Gegner | Getestet | 65 Arten und ein Zahnrad-Hindernis, Schwächen je Element |
| Bosse | Getestet | 7 Minibosse, 7 Hauptbosse, 5 optionale, Morvath und Vaelkor, je 3 Phasen |
| Regionen | Getestet | 9 von 9, dazu 17 Zwischengebiete, 4 Höhlen, 37 Häuser |
| Hauptdungeons | Getestet | 7 von 7 mit je 10 Räumen, dazu Morvaths Festung |
| Optionale Dungeons | Getestet | 5 von 5 |
| Hauptgeschichte | Getestet | 8 Kapitel mit Vorspiel und 42 Szenen, Ende A, Ende B und geheimes Ende C |
| Nebenquests | Getestet | 16 von 16, davon 7 mehrstufig, eine mit zwei Ausgängen |
| Schatzsuchen, versteckte Aufgaben | Getestet | 5 Schatzkarten, 10 Aufgaben |
| Minispiele | Getestet | Angeln, Wettrennen, Arena, Schatzsuche, dazu der Spiegel der Erinnerung |
| Items | Getestet | 97, jedes mit Bild, Text und erreichbarem Fundort |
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

## Letzter Testlauf (1.3.0)
- `--test`: 282 Prüfungen, 0 Fehler, dazu neu der Umtausch alter Spielstände.
- `--objekte`: 982 Objekte ansprechbar, kein Weg versperrt, keine neue Lücke.
- `--reise`: ganze Geschichte in zwei Teilen ohne Fehler. `--q`: 48 Prüfungen, 0 Fehler.
- `--bot`: alles am Stück mit drei Enden, 219 Prüfungen, 3 Fehler, alle am Testspieler: eine Münze im ersten Anlauf verfehlt (Kapitel 2 danach einzeln in Ordnung), Schleierbrücke wie bisher erst im zweiten Versuch, eine Prüfung fragte noch nach einem gestrichenen Gegenstand (korrigiert, `--o5` ohne Fehler). 49 Notheilungen (1.2.0: 41).
- Bildrate: bei Jan konstant 240 Bilder pro Sekunde (1.3.x, Radeon RX 9070 XT).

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
