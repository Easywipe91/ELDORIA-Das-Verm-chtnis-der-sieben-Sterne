# ELDORIA – Das Vermächtnis der sieben Sterne

2D-Action-Adventure in Godot 4.5.1 (GDScript). Stand **2.1.1**: neun Regionen mit 17 Zwischengebieten, dreizehn Dungeons, vierzehn Hauptbosse, 16 Nebenquests, drei Enden. Spielzeit und Schwierigkeit sind noch nicht mit echten Spielern erprobt.
Was fertig ist und was fehlt: [documentation/STATUS.md](documentation/STATUS.md)

## Steuerung
| Aktion | Tastatur | Xbox / PlayStation |
|---|---|---|
| Bewegen | WASD / Pfeile | Stick / Steuerkreuz |
| Schwert (halten = aufladen) | Leertaste | X / Viereck, RT / R2 |
| Interagieren | E | A / Kreuz |
| Rolle, gehalten: rennen | Shift | B / Kreis |
| Roter Faden (Weg zeigen) | H | Linker Stick drücken |
| Schild | F | RB / R1 |
| Item nutzen / wechseln | Q / R | Y / Dreieck, LB / L1 |
| Blickrichtung halten | Strg | LT / L2 |
| Inventar, Karte, Pause | I, M, Esc | RS, Back, Start |

Windmantel (ab Kapitel 6): Ausweichen gedrückt halten, um zu gleiten.
Schattenmantel (ab Kapitel 7): als Item benutzen und durch Schleier gehen.
Schwertwirbel (nach Fund der Schriftrolle): voll aufladen, dann Ausweichen. Alles ist im Spiel änderbar.

Begleiter: Liora (nach ihrer Schatzsuche), Flocke (nach dreimal Streicheln) und Elira (nach dem Ende) kommen auf Wunsch mit. Ansprechen schickt sie wieder heim.
Geheimes Ende: alle Sternensplitter, alle optionalen Dungeons, fünf besondere Geschichten und das Sternensiegel öffnen die Tür hinter dem Herz der Schöpfung.

## Bauen
1. Godot 4.5.1 mit Export-Vorlagen installieren, Projekt öffnen.
2. `godot --headless --path . --import`
3. `godot --headless --path . --export-release Windows build/ELDORIA.exe`

## Tests
- `godot --headless --path . -- --test` prüft die Systeme.
- `godot --headless --path . -- --bot` spielt Kapitel 1 bis 8 komplett durch, `--k2` bis `--k8` nur ein Kapitel, `--objekte` Standflächen und Ansprechbarkeit auf allen Karten, `--reise` nur die Geschichte zwischen den Dungeons (`KAP=3 BIS=4` für einen Ausschnitt), `--o1` bis `--o5` nur einen optionalen Dungeon, `--q` Nebenquests und geheimes Ende.
- `SHOTS=ordner godot --path . -- --shots` (oder `--shots2`, `--shots3`) macht Bilder.

## Inhalte ändern
Texte, Items, Gegner, Dialoge, Läden und Karten stehen in `tools/gen_data.py`.
Gebiete, Szenen und Ziele der Geschichte stehen in `tools/inhalt_reise.py`.
Danach im Projektordner: `python3 tools/gen_data.py && python3 tools/gen_maps.py`.
Items: `tools/inhalt_items.py`, Dungeons: `inhalt_dungeons.py`, Nebenquests: `inhalt_quests.py`. Grafik, Schrift, Audio: `tools/gen_art.py`, `gen_figuren.py`, `gen_dungeons.py`, `gen_neu.py` (Tiere, Gegner), `gen_dinge.py` (Möbel, Dinge), `gen_font.py`, `gen_audio.py`, `gen_klang.py` (Musik), `gen_sfx.py` (kurze Geräusche). Seit 2.0.0 kommt das sichtbare Bild aus `assets/hd` (doppelt so fein): `tools/stil2/figuren.py`, `tiere.py`, `bosse.py`, `umwelt.py`, `symbole.py`, `karten.py`; die alten Bilder bleiben als Maß für Größen und Standflächen (numpy, scipy, Pillow, ffmpeg).
