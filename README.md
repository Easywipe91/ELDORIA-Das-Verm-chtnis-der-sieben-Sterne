# ELDORIA – Das Vermächtnis der sieben Sterne

2D-Action-Adventure in Godot 4.5.1 (GDScript). Stand **0.4.0: Kapitel 1 bis 3** (Waldtempel, Chronostempel, Versunkener Tempel).
Was fertig ist und was fehlt: [documentation/STATUS.md](documentation/STATUS.md)

## Steuerung
| Aktion | Tastatur | Xbox / PlayStation |
|---|---|---|
| Bewegen | WASD / Pfeile | Stick / Steuerkreuz |
| Schwert (halten = aufladen) | Leertaste | X / Viereck, RT / R2 |
| Interagieren | E | A / Kreuz |
| Ausweichen | Shift | B / Kreis |
| Schild | F | RB / R1 |
| Item nutzen / wechseln | Q / R | Y / Dreieck, LB / L1 |
| Blickrichtung halten | Strg | LT / L2 |
| Inventar, Karte, Pause | I, M, Esc | RS, Back, Start |

Schwertwirbel (nach Fund der Schriftrolle): voll aufladen, dann Ausweichen. Alles ist im Spiel änderbar.

## Bauen
1. Godot 4.5.1 mit Export-Vorlagen installieren, Projekt öffnen.
2. `godot --headless --path . --import`
3. `godot --headless --path . --export-release Windows build/ELDORIA.exe`

## Tests
- `godot --headless --path . -- --test` prüft die Systeme.
- `godot --headless --path . -- --bot` spielt Kapitel 1 bis 3 komplett durch (rund 5 bis 10 Minuten), `--k2` und `--k3` nur ein Kapitel.
- `SHOTS=ordner godot --path . -- --shots` (oder `--shots2`) macht Bilder.

## Inhalte ändern
Texte, Items, Gegner, Dialoge, Läden und Karten stehen in `tools/gen_data.py`.
Danach im Projektordner: `python3 tools/gen_data.py && python3 tools/gen_maps.py`.
Grafik, Schrift, Audio: `tools/gen_art.py`, `gen_font.py`, `gen_audio.py` (numpy, scipy, Pillow, ffmpeg).
