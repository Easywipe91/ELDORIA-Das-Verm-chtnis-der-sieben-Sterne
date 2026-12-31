class_name Protokoll extends RefCounted
## Spielprotokoll: schreibt nur auf diesem Rechner mit, wo es schwer wird oder hakt (user://protokoll/protokoll.txt).
## Eine Zeile je Ereignis: Spielzeit; Ereignis; Karte; Einzelheiten. Es wird nichts verschickt.
static var ordner := "user://protokoll/"
static var pruefung := false   # nur für die Selbstprüfung
const GROSS := 1500000         # darüber wandert das alte Protokoll nach protokoll_alt.txt
static var an := true
static var karte := ""
static var seit := 0.0         # Spielzeit beim Betreten der Karte
static var schaden := 0
static var paraden := 0
static var tode := 0
static var hakt := 0           # Bilder über 100 ms auf dieser Karte
static var hakt_max := 0.0
static var bild := 0
static var boss := ""
static var boss_zeit := 0.0
static var boss_schaden := 0
static var ziel := ""
static var ziel_zeit := 0.0
static var stufe := 0          # so oft wurde ein festhängendes Ziel schon vermerkt
static var letzter := "?"      # was Kael zuletzt getroffen hat

static func datei() -> String: return ordner + "protokoll.txt"
static func aus() -> bool: return not an or Controls.use_bot and not pruefung
static func zeile(was: String, info := "") -> void:
	if aus(): return
	DirAccess.make_dir_recursive_absolute(ordner)
	if FileAccess.file_exists(datei()) and stufe_gross(): DirAccess.remove_absolute(ordner + "protokoll_alt.txt"); DirAccess.rename_absolute(datei(), ordner + "protokoll_alt.txt")
	var f := FileAccess.open(datei(), FileAccess.READ_WRITE if FileAccess.file_exists(datei()) else FileAccess.WRITE)
	if f == null: return
	f.seek_end(); f.store_line("%s; %s; %s; %s" % [Game.time_text(float(Game.s.get("time", 0))) + ":%02d" % (int(Game.s.get("time", 0)) % 60), was, karte, info])
static func stufe_gross() -> bool:
	var f := FileAccess.open(datei(), FileAccess.READ)
	return f != null and f.get_length() > GROSS

static func beginn(neu: bool) -> void:
	karte = ""; boss = ""; ziel = ""; ziel_zeit = float(Game.s.time); stufe = 0; _leer()
	zeile("NEUES SPIEL" if neu else "GELADEN", "%s, ELDORIA %s, Schwierigkeit %d, %s" % [Time.get_datetime_string_from_system(false, true), ProjectSettings.get_setting("application/config/version"), int(Game.s.diff), RenderingServer.get_video_adapter_name()])
static func _leer() -> void: schaden = 0; paraden = 0; hakt = 0; hakt_max = 0.0; seit = float(Game.s.time)
## Karte gewechselt: die verlassene Karte zusammenfassen
static func ort(neu: String) -> void:
	if aus(): return
	if karte != "" and (karte != neu or schaden > 0): zeile("Karte", "%d s, Schaden %d, perfekte Blocks %d%s" % [int(float(Game.s.time) - seit), schaden, paraden, ", Hänger %d (max %d ms)" % [hakt, int(hakt_max * 1000)] if hakt > 0 else ""])
	if boss != "": zeile("Boss verlassen", "%s nach %d s" % [boss, int(float(Game.s.time) - boss_zeit)]); boss = ""
	karte = neu; _leer()
static func schluss() -> void: if karte != "": ort(""); zeile("BEENDET")
static func treffer(n: int, von: String) -> void: schaden += n; boss_schaden += n; letzter = von
static func kampf(id: String) -> void:
	boss = id; boss_zeit = float(Game.s.time); boss_schaden = 0
	zeile("Boss beginnt", "%s, Herzen %d/%d, Waffe %s, Rüstung %s" % [id, int(Game.s.hp), int(Game.s.max_hp), Game.s.weapon, Game.s.armor])
static func sieg() -> void:
	if boss == "": return
	zeile("Boss besiegt", "%s in %d s, Schaden %d" % [boss, int(float(Game.s.time) - boss_zeit), boss_schaden]); boss = ""
static func tod() -> void:
	tode += 1; zeile("GESTORBEN", "durch %s%s" % [letzter, ", Boss nach %d s" % int(float(Game.s.time) - boss_zeit) if boss != "" else ""]); boss = ""
## Läuft jeden Schritt mit: Ziele, an denen man lange hängt, und Ruckler
static func tick(echt: float, g: String) -> void:
	if aus(): return
	if echt > 0.1 and echt < 3.0 and Engine.get_process_frames() != bild: bild = Engine.get_process_frames(); hakt += 1; hakt_max = maxf(hakt_max, echt)
	var t: float = float(Game.s.time)
	if g != ziel:
		if ziel != "": zeile("Ziel erreicht", "%s nach %d min" % [ziel, int((t - ziel_zeit) / 60)])
		ziel = g; ziel_zeit = t; stufe = 0
	elif g != "" and t - ziel_zeit > 900 * (stufe + 1): stufe += 1; zeile("Hängt fest?", "%s seit %d min" % [g, int((t - ziel_zeit) / 60)])
static func oeffnen() -> void:
	DirAccess.make_dir_recursive_absolute(ordner); OS.shell_show_in_file_manager(ProjectSettings.globalize_path(datei() if FileAccess.file_exists(datei()) else ordner))
