class_name Update extends Node
## Sucht auf GitHub nach einer neueren Version und tauscht auf Wunsch die Exe aus.
## Quelle ist der Zweig „updates“ im öffentlichen Repository: neu.json und dazu die Exe in gepackten Stücken von 8 MB.
## Stücke, die in der laufenden Exe schon gleich drin stehen, werden nicht geladen. Jedes Stück und die fertige Datei werden per SHA-256 geprüft.
## Spielstände liegen in user:// und werden hier nie angefasst.
const QUELLE := "https://raw.githubusercontent.com/Easywipe91/ELDORIA-Das-Verm-chtnis-der-sieben-Sterne/updates/"
const SEITE := "https://github.com/Easywipe91/ELDORIA-Das-Verm-chtnis-der-sieben-Sterne"
static var quelle := QUELLE
static var proxy := ""             # nur für die Selbstprüfung
static var probe := ""             # nur für die Selbstprüfung: diese Datei statt der laufenden Exe
var stand := "sucht"              # sucht, aktuell, neu, laedt, fertig, fehler
var grund := ""
var info := {}
var anteil := 0.0
var geladen := 0
var http: HTTPRequest
var lauf := 0
var code := 0

static func version() -> String: return str(ProjectSettings.get_setting("application/config/version"))
static func exe() -> String: return probe if probe != "" else OS.get_executable_path()
static func neu_pfad() -> String: return exe().get_basename() + ".neu"
static func geht() -> bool: return probe != "" or OS.has_feature("windows") and OS.has_feature("template")
## Ist a neuer als b? „2.10.0“ ist neuer als „2.9.3“.
static func neuer(a: String, b: String) -> bool:
	var x := a.split("."); var y := b.split(".")
	for i in maxi(x.size(), y.size()):
		var p := int(x[i]) if i < x.size() else 0; var q := int(y[i]) if i < y.size() else 0
		if p != q: return p > q
	return false
static func sha(b: PackedByteArray) -> String:
	var h := HashingContext.new(); h.start(HashingContext.HASH_SHA256); h.update(b); return h.finish().hex_encode()
static func _hex(t) -> bool: return t is String and t.length() == 64 and t.is_valid_hex_number()
## Reste vom letzten Update wegräumen
static func aufraeumen() -> void:
	if geht() and FileAccess.file_exists(neu_pfad()): DirAccess.remove_absolute(neu_pfad())
	if FileAccess.file_exists("user://update.cmd"): DirAccess.remove_absolute("user://update.cmd")

func _ready() -> void:
	http = HTTPRequest.new(); http.use_threads = true; http.timeout = 90.0; http.body_size_limit = 24000000; add_child(http)
	var c := load("res://assets/zertifikate.crt") as X509Certificate      # eigene Liste (Mozilla): Auf manchem Windows fehlt das Stammzertifikat von GitHub
	if c: http.set_tls_options(TLSOptions.client(c))
	if proxy != "": http.set_https_proxy(proxy.get_slice(":", 0), int(proxy.get_slice(":", 1)))
func fehler(k: String) -> void:
	stand = "fehler"; grund = k
	if geht() and FileAccess.file_exists(neu_pfad()): DirAccess.remove_absolute(neu_pfad())
func _hole(n: String) -> PackedByteArray:
	code = 0
	if http.request(quelle + n) != OK: return PackedByteArray()
	var r: Array = await http.request_completed; code = int(r[1])
	return r[3] if r[0] == HTTPRequest.RESULT_SUCCESS and int(r[1]) == 200 else PackedByteArray()

func suche() -> void:
	lauf += 1; stand = "sucht"; info = {}
	var b := await _hole("neu.json?t=%d" % int(Time.get_unix_time_from_system()))
	if b.is_empty(): fehler("up_leer" if code == 404 else "up_netz"); return
	var d = JSON.parse_string(b.get_string_from_utf8())
	if not d is Dictionary or not d.get("version") is String or not d.get("teile") is Array or not _hex(d.get("sha256")) or int(d.get("stueck", 0)) != 8388608 or int(d.get("groesse", 0)) < 1000 or int(d.groesse) > 900000000: fehler("up_kaputt"); return
	if d.teile.size() != ceili(float(d.groesse) / d.stueck) or not d.teile.all(func(h): return _hex(h)): fehler("up_kaputt"); return
	info = d; stand = "neu" if neuer(d.version, version()) else "aktuell"

func lade() -> void:
	if stand != "neu": return
	if not geht(): OS.shell_open(SEITE); return
	stand = "laedt"; anteil = 0; geladen = 0
	var ziel := FileAccess.open(neu_pfad(), FileAccess.WRITE)
	if ziel == null: fehler("up_ordner"); return
	var alt := FileAccess.open(exe(), FileAccess.READ)
	var ganz := HashingContext.new(); ganz.start(HashingContext.HASH_SHA256)
	for i in info.teile.size():
		var soll := mini(int(info.stueck), int(info.groesse) - i * int(info.stueck)); var h: String = info.teile[i]
		var b := PackedByteArray()
		if alt and alt.get_length() >= i * int(info.stueck) + soll: alt.seek(i * int(info.stueck)); b = alt.get_buffer(soll)
		if b.size() != soll or sha(b) != h:
			b = PackedByteArray()
			for v in 3:
				var g := await _hole("teile/%s.gz" % h)
				if not g.is_empty(): geladen += g.size(); b = g.decompress(soll, FileAccess.COMPRESSION_GZIP)
				if b.size() == soll and sha(b) == h: break
				b = PackedByteArray(); await get_tree().create_timer(1.0).timeout
			if b.is_empty(): ziel.close(); fehler("up_netz"); return
		ziel.store_buffer(b); ganz.update(b); anteil = float(i + 1) / info.teile.size()
		if ziel.get_error() != OK: ziel.close(); fehler("up_ordner"); return
		await get_tree().process_frame
	ziel.close(); if alt: alt.close()
	if ganz.finish().hex_encode() != info.sha256: fehler("up_kaputt"); return
	stand = "fertig"

## Windows gibt eine laufende Exe nicht frei: Ein kleines Skript wartet, bis das Spiel zu ist, tauscht die Datei und startet neu.
static func skript(neu: String, alt: String) -> String:
	var q := func(p: String) -> String: return p.replace("/", "\\").replace("%", "%%")
	return "\r\n".join(["@echo off", "chcp 65001 >nul", "set n=0", ":warte", "ping -n 2 127.0.0.1 >nul", "move /y \"%s\" \"%s\" >nul 2>&1 && goto start" % [q.call(neu), q.call(alt)], "set /a n+=1", "if %n% lss 40 goto warte", ":start", "start \"\" \"%s\"" % q.call(alt), ""])
func neustart() -> void:
	if stand != "fertig": return
	var f := FileAccess.open("user://update.cmd", FileAccess.WRITE)
	if f == null: fehler("up_ordner"); return
	f.store_string(skript(neu_pfad(), exe())); f.close()
	if OS.create_process("cmd.exe", ["/d", "/c", ProjectSettings.globalize_path("user://update.cmd").replace("/", "\\")]) < 0: fehler("up_ordner"); return
	get_tree().quit()
