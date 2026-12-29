# Architektur

- `scripts/core`: `game` (Daten, Spielstand, Quests, Handel, Speichern), `controls` (Eingabe), `sfx` (Audio). Autoloads.
- `scripts/combat`: `actor` (Basis), `player`, `enemy`, `boss` (Basis) mit `dorngar`, `aion`, `neryx`, `ignar`, `kharum`, `zephar`, `shot`.
- `scripts/world`: `world` (Karte, Türen, Rätsel, Kollision), `prop`, `fx`, `weather`, `light_fx`.
- `scripts/ui`: `ui_base`, `hud`, `dialog`, `menu`, `fishing`.
- `scripts/main.gd`: Ablauf. Alles läuft über `step(dt)`, dadurch sind Tests ohne Bild möglich.
- `data/*.json`: erzeugte Daten. NPC-Dialoge sind Regeln aus Bedingungen (`if`) und Folgen (`do`).

## Entscheidungen
- Eigene Kachel-Kollision statt Godot-Physik: exakt, testbar, mit Eckenhilfe an Türen.
- Klingenbild und Trefferbox nutzen dieselbe Zeitkurve (`swing_k`, `is_active`).
- Waffenwerte stehen zentral in `weapons.json`.
- Kartenböden werden vorab gebacken, Kollision kommt aus dem Kachelraster.
- Spielstand: Version, Prüfsumme, Temp-Datei, `.bak`. Neue Felder erhalten beim Laden Standardwerte.
- Magie regeneriert langsam, damit der Bosskampf nie unlösbar wird.

## Kacheln in den Karten
`.` Boden, `:` Weg, `#` Mauer, `T` Baum/Rand, `~` Wasser, `l` Lava, `g` Abgrund, `i` Eis, `s` Treibsand, `I` Eisblock, `X` Riss, `P` Pflock, `o` Hakenpfosten, `c` Kaktus, `,` Gras.
Zusätzliche Kartenfelder: `wind` (Schubzonen), `waves` (Arena), `race` (Rennen), `portals`, `spike` (Aussehen der Bodenangriffe), `dark`, `beam`, `torch` (Licht).

## Optionale Dungeons
Räume und Texte stehen in `tools/inhalt_dungeons.py`, Bilder in `tools/gen_dungeons.py`, Endgegner in `scripts/combat/` (vitra, nefrun, grahl, lunara, astraios).
Neue Objekte: `cave` (Eingang mit Bedingung), `vault` (braucht `vault_key`), `lens`/`prism`/`goal` (Lichtstrahl), `moon` mit den Kacheln `M`/`N` (Mondphasen), `glass` (Zeitprüfung).

## Geschichte und Szenen (ab 1.1.0)
- `data/scenes.json`: Szenen als Befehlslisten und Zwischenrufe. `scripts/world/cine.gd` spielt sie ab, `puppet.gd` sind die Darsteller. Pause überspringt: `skip()` führt alle Folgen (`act`) trotzdem aus.
- `data/steps.json`: aktuelles Ziel je Quest-Stufe, abgefragt über `Game.goal()`. Questlog, Weltkarte und Einblendung nutzen dieselbe Quelle.
- `scripts/world/story.gd`: Auslöser, Schafherde, Floß, Fluchten, Verteidigungswellen, Schleichen, Klangfolge.
- `scripts/combat/wildlife.gd`: 20 Verhaltensweisen der neuen Gegner. `scripts/world/critter.gd`: friedliche Tiere.
- Bedingungen: `a|b` oder, `a&b` und, `!a` nicht. Folgen zusätzlich: `scene:`, `defend:`, `goto:`, `guest:`.
- Die Quest-Stufen sind unverändert, die neue Vorgeschichte läuft über Flags. `Game.migrate` setzt sie bei älteren Ständen je nach erreichtem Kapitel.
- Unterbrochene Verteidigungen beginnen beim nächsten Betreten der Karte neu (`defend.….if`).
