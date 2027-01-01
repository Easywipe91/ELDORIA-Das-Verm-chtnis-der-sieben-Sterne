extends Node
## Zentrale Daten, Spielzustand, Quests, Speichern und Sprache.
signal toast(text: String)
const SAVE_VERSION := 3
const SLOTS := 3
const DUNGEON_ITEMS := ["key", "big_key", "dmap", "compass"]   # zählen je Dungeon getrennt
var lang := {}
var items := {}
var weapons := {}
var enemies := {}
var quests := {}
var maps := {}
var npcs := {}
var shops := {}
var icons := {}
var secrets := {}
var swap := {}                   # gestrichene Gegenstände: Ersatz und Münzwert für alte Spielstände
var raining := false
var view := Vector2(320, 180)    # sichtbarer Ausschnitt in Spielpixeln, im Breitbild größer
var s := {}                      # aktueller Spielstand
var slot := 1
var save_dir := "user://"
var set_ := {"lang": 0, "music": 7, "sfx": 8, "amb": 6, "deadzone": 3, "vibration": true, "shake": true, "flash": true, "light": true, "thread": 1, "wide": true, "bigtext": false, "voice": true, "smooth": true, "fps": false, "sens": 5, "full": false, "binds": {}}
var _tex := {}

var scenes := {}
var steps := {}
var funde := {}                  # Truhen mit Überraschung
var lagen := {}                  # Kacheln veränderlicher Tempelräume je Zustand
var foot := {}                   # Breite der Standflächen je Bild
var hand: Array = []             # Handpositionen je Blickrichtung und Bild
var flag_n := 0                 # zählt jede Änderung, damit Karten nur dann nachsehen
## Bildzahl mehrteiliger Weltobjekte
const sheets := {"campfire": 4, "windrad": 4, "hebel": 4, "bluete": 2, "fahne": 4, "seelenspiegel": 2, "gussform": 3, "sterntor": 3, "portal": 3, "altar": 2, "bell": 2, "songstone": 2, "lantern": 2, "seedlight": 3, "lever": 2, "kaefig": 2, "mural": 1}

func _ready() -> void:
	for n in ["lang", "items", "weapons", "enemies", "quests", "maps", "npcs", "shops", "icons", "secrets", "scenes", "steps", "swap", "foot", "hand", "lagen", "funde"]:
		set(n, JSON.parse_string(FileAccess.get_file_as_string("res://data/%s.json" % n)))
	if not OS.get_locale_language() == "de": set_.lang = 1
	load_settings()
	new_state()
	apply_display()

## Vollbild und weiche Bewegung. Weich: Bewegung in Bildschirmpixeln und mit der Bildrate des Monitors.
func apply_display() -> void:
	var sm: bool = set_.smooth and DisplayServer.get_name() != "headless"
	get_window().content_scale_mode = Window.CONTENT_SCALE_MODE_CANVAS_ITEMS      # die feineren Bilder brauchen die volle Auflösung
	get_window().content_scale_stretch = Window.CONTENT_SCALE_STRETCH_FRACTIONAL if set_.smooth else Window.CONTENT_SCALE_STRETCH_INTEGER      # sonst bleibt bei krummen Fenstergrößen ein schwarzer Rand
	get_tree().physics_interpolation = sm
	if DisplayServer.get_name() == "headless": return
	var fs := DisplayServer.window_get_mode() in [DisplayServer.WINDOW_MODE_FULLSCREEN, DisplayServer.WINDOW_MODE_EXCLUSIVE_FULLSCREEN]
	if set_.full != fs: DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_EXCLUSIVE_FULLSCREEN if set_.full else DisplayServer.WINDOW_MODE_MAXIMIZED)
func px(v: Vector2) -> Vector2: return v if set_.smooth else v.round()

func apply_view() -> void:
	var w := get_window()
	w.content_scale_aspect = Window.CONTENT_SCALE_ASPECT_EXPAND if set_.wide else Window.CONTENT_SCALE_ASPECT_KEEP
	view = w.get_visible_rect().size.floor().clamp(Vector2(320, 180), Vector2(720, 360))

func t(k: String) -> String:
	if not lang.has(k): return k
	return lang[k][int(set_.lang)]

## Figuren haben 9 Spalten: Stand und 8 Laufbilder, je 22x28.
const FIG := 31      # Bilder je Richtung, siehe gen_figuren.py
func is_figure(n: String) -> bool: return tex("sprites/" + n).get_size() == Vector2(FIG * 32, 96)

func tex(n: String) -> Texture2D:
	if _tex.has(n): return _tex[n]
	if n.begins_with("maps/"):      # Karten sind groß: nur die zuletzt besuchten im Speicher halten
		_karten.append(n)
		if _karten.size() > 8: _tex.erase(_karten.pop_front())
	var hd := "res://assets/hd/%s.png" % n
	if ResourceLoader.exists(hd):      # doppelt so fein gezeichnet, zählt aber überall mit den alten Maßen
		_schloss.lock(); var im: Image = _bild.get(n); _bild.erase(n); _schloss.unlock()
		if im == null: im = ResourceLoader.load(hd, "", ResourceLoader.CACHE_MODE_IGNORE)
		var tx := ImageTexture.create_from_image(im); tx.set_size_override(im.get_size() / 2); tx.set_meta("base", "res://assets/%s.png" % n); _tex[n] = tx
	else: _tex[n] = load("res://assets/%s.png" % n)
	return _tex[n]
var _karten: Array[String] = []
var _klein := {}
# Alle Figuren, Dinge und Geräusche im Hintergrund vorladen, damit mitten im Spiel nichts stockt.
var _bild := {}
var _offen: Array[String] = []
var _ton := []
var _schloss := Mutex.new()
var _lader := -1
func vorladen() -> void:
	if _lader >= 0: return
	for f in DirAccess.get_files_at("res://assets/hd/sprites"):
		var n := "sprites/" + f.trim_suffix(".import").trim_suffix(".png")
		if not n in _offen: _offen.append(n)
	_lader = WorkerThreadPool.add_task(_laden.bind(_offen.duplicate()), false, "Bilder")
func _laden(namen: Array) -> void:
	for n in namen:
		if _ende: return
		var im = ResourceLoader.load("res://assets/hd/%s.png" % n, "", ResourceLoader.CACHE_MODE_IGNORE)
		_schloss.lock(); _bild[n] = im; _schloss.unlock()
	for f in DirAccess.get_files_at("res://assets/audio"):
		if _ende: return
		if f.ends_with(".wav.import"): _ton.append(load("res://assets/audio/" + f.trim_suffix(".import")))
var _ende := false
func _process(_dt: float) -> void:      # je Bild höchstens eine Textur anlegen
	while not _offen.is_empty() and _tex.has(_offen[0]): _offen.pop_front()
	if _offen.is_empty(): return
	_schloss.lock(); var da := _bild.has(_offen[0]); _schloss.unlock()
	if da: tex(_offen.pop_front())
func _exit_tree() -> void:
	_ende = true
	if _lader >= 0: WorkerThreadPool.wait_for_task_completion(_lader)
func klein(n: String) -> Texture2D:      # kleine Fassung für die Weltkarte, bleibt im Speicher
	if not _klein.has(n): _klein[n] = load("res://assets/%s.png" % n)
	return _klein[n]

# --- Spielstand -------------------------------------------------------------
func new_state() -> void:
	s = {"map": "hainfurt", "pos": [6 * 16 + 8, 8 * 16], "hp": 8, "max_hp": 8, "mp": 20.0, "max_mp": 20, "coins": 0,
		"inv": {"amulet": 1, "clothes": 1, "boots": 1}, "weapon": "", "shield": "", "item": "", "amu": "amulet", "fav": [], "stat": {}, "secret": {}, "seen": {}, "best": {}, "comp": "", "guest": "", "ng": 0, "lamp": false, "flags": {"pro_done": true}, "quests": {"main": 0}, "marks": {},
		"kills": 0, "clock": 8.0, "time": 0.0, "diff": 1, "visited": {},
		"dung": {}, "armor": "clothes", "ring": "", "buff": {}, "lager": {}}

func flag(f: String) -> bool: return s.flags.has(f)
func set_flag(f: String) -> void: s.flags[f] = true; flag_n += 1

## Wer Kael begleitet: Reisegefährten der Geschichte gehen vor.
func mate() -> String: return s.guest if s.guest != "" else s.comp
func guest_line() -> String:
	var k := "g_%s_%s" % [s.guest, s.map]
	return k if lang.has(k) else "g_%s" % s.guest

## Aktuelles Ziel der Hauptgeschichte: {t: Text, map: Karte, ...}
func goal() -> Dictionary:
	if not flag("pro_done"): return _open("vor")
	for i in range(1, 9):
		var q := "main" if i == 1 else "main%d" % i
		var st := quest(q)
		if st in ["done", "none"]: continue
		var g := _open("%s:%s" % [q, st])
		return g if not g.is_empty() else {"t": "q_%s_%s" % [q, st], "map": ""}
	return {}
func _open(k: String) -> Dictionary:
	for x in steps.get(k, []): if not all_true(x.until): return x
	return {}
## Karte draußen, auf der das Haus steht (für die Weltkarte)
func aussen(k: String) -> String:
	if maps[k].has("wpos"): return k
	for m in maps: for q in maps[m].get("inside", {}).values(): if q[0] == k: return m
	return k
## Nachts sind Leute mit eigenem Zuhause dort, außer die Zeit steht still
func schlaeft(k: String) -> bool: return is_night() and npcs[k].has("heim") and not (npcs[k].has("frozen") and all_true(npcs[k].frozen))
func area() -> String: return maps[s.map].area
func bag(id: String) -> Dictionary:
	if not id in DUNGEON_ITEMS: return s.inv
	if not s.dung.has(area()): s.dung[area()] = {}
	return s.dung[area()]
## Was Kael besitzt. Ausrüstung und Material in der Lagerkiste zählen mit, damit Schmied und Aufgaben sie finden.
func count(id: String) -> int: return trage(id) + (int(s.lager.get(id, 0)) if items.has(id) and items[id].category in LAGER_ZAEHLT else 0)
## Was Kael wirklich bei sich trägt
func trage(id: String) -> int: return int(bag(id).get(id, 0))

# --- Lagerkiste: ein gemeinsamer Inhalt für alle Kisten
const LAGER_ZAEHLT := ["weapon", "shield", "armor", "ring", "amulet", "material"]
func lagerbar(id: String) -> bool: return items[id].category in LAGER_ZAEHLT + ["consumable"] and not id in ["clothes", "boots"]
## Umlagern. n = 0: so viel wie möglich. Gibt zurück, wie viele Stücke gewandert sind.
func lager_hin(id: String, n := 0) -> int:
	if not lagerbar(id) or equipped(id): return 0
	n = mini(n if n > 0 else 9999, trage(id)); if n <= 0: return 0
	s.inv[id] = trage(id) - n; if s.inv[id] <= 0: s.inv.erase(id); s.fav.erase(id)
	s.lager[id] = int(s.lager.get(id, 0)) + n; return n
func lager_her(id: String, n := 0) -> int:
	n = mini(mini(n if n > 0 else 9999, int(s.lager.get(id, 0))), cap(id) - trage(id)); if n <= 0: return 0
	s.lager[id] = int(s.lager[id]) - n; if s.lager[id] <= 0: s.lager.erase(id)
	s.inv[id] = trage(id) + n; return n

## Sachen, mit denen man nichts mehr tun muss: Siegel, Gesammeltes, dauerhafte Verbesserungen und verbrauchte Questsachen
const NACH_QUEST := {"old_map": "treasure", "village_key": "ghost", "moonflower": "flowers", "shell": "shells", "feather": "feathers", "spice": "spice", "note": "melody", "letter": "letter", "reply": "letter"}
func erledigt(id: String) -> bool:
	return items[id].category in ["collectible", "upgrade"] or id.begins_with("seal_") or id in ["star_seal", "spin_scroll"] or NACH_QUEST.has(id) and quest(NACH_QUEST[id]) == "done"

# --- Andenken im Regal zu Hause: eins je bezwungenem Tempel
const ANDENKEN := ["dorngar", "aion", "neryx", "ignar", "kharum", "zephar", "veyra"]
func andenken_offen() -> Array: return ANDENKEN.filter(func(b): return flag("boss_" + b) and not flag("an_" + b))

## Name des Kael-Bildes zur getragenen Ausrüstung.
func kael() -> String:
	var n := "kael" + ("_" + str(s.armor) if not s.armor in ["", "clothes"] else "") + ("_tide" if s.inv.has("tide_boots") else "") + ("_cape" if s.inv.has("wind_cloak") else "")
	return n if ResourceLoader.exists("res://assets/sprites/%s.png" % n) else "kael"

# --- Ausrüstungswerte
func gear(k: String) -> float:
	var v := 0.0
	for g in [s.armor, s.ring, s.weapon, s.amu]: if g != "": v += float(items[g].stats.get(k, 0))
	if k == "spd" and s.inv.has("storm_boots"): v += 0.1
	if s.buff.has(k): v += float(s.buff[k][0])
	return v
func tick_buffs(dt: float) -> void:
	for k in s.buff.keys():
		s.buff[k][1] -= dt
		if s.buff[k][1] <= 0: s.buff.erase(k)
func equip(id: String) -> bool:
	match items[id].category:
		"weapon": s.weapon = id
		"shield": s.shield = id
		"armor": s.armor = "clothes" if s.armor == id else id
		"amulet": s.amu = id
		"ring": s.ring = "" if s.ring == id else id
		_: return false
	return true
func equipped(id: String) -> bool: return id in [s.weapon, s.shield, s.item, s.armor, s.ring, s.amu]

## Fassungsvermögen: Stapelgröße, durch Köcher und Bombentasche verdoppelt.
func cap(id: String) -> int:
	return int(items[id].stack) * (2 if id.begins_with("arrow") and s.inv.has("quiver") or id == "bomb" and s.inv.has("bombbag") else 1)
func room_for(id: String, n := 1) -> bool: return id == "coin" or (count(id) if int(items[id].stack) == 1 else trage(id)) + n <= cap(id)

## Zähler für Statistik und versteckte Aufgaben.
func stat(k: String, v := 1.0) -> void:
	s.stat[k] = float(s.stat.get(k, 0)) + v
	for q in secrets:
		if secrets[q][0] == k and s.stat[k] >= secrets[q][1] and not s.secret.has(q):
			s.secret[q] = true
			s.coins = int(s.coins) + 40; give("magic_crystal", 1)
			toast.emit(t("secret_found")); toast.emit(t("s_" + q)); Sfx.jingle("j_secret")

func spell_cost(id: String) -> float: return maxf(1, float(weapons[id].mana) - (1 if s.inv.has("focus") else 0) - gear("wise"))
func spell_damage(id: String) -> int: return int(ceilf(weapons[id].damage * (1.3 if s.inv.has("focus") else 1.0)))

## Gibt false zurück, wenn der Stapel voll ist. Es geht dann nichts verloren.
func give(id: String, n := 1) -> bool:
	if id == "coin": s.coins = int(s.coins) + n; return true
	if not room_for(id, n): return false
	bag(id)[id] = trage(id) + n
	s.seen[id] = true
	if id == "mana_flask": s.max_mp = int(s.max_mp) + 5 * n; s.mp = float(s.max_mp)
	if items[id].category == "amulet" and s.amu == "": s.amu = id
	if id == "key_frag" and count("key_frag") >= 3: take("key_frag", 3); give("ruin_key"); toast.emit("%s: %s" % [t("got"), t("i_ruin_key")])
	if weapons.has(id) and weapons[id].has("reach"):
		if s.weapon == "" or weapons[id].damage > weapons[s.weapon].damage: s.weapon = id
	if items[id].category == "shield" and (s.shield == "" or items[id].rarity >= items[s.shield].rarity): s.shield = id
	if items[id].category == "armor" and (s.armor == "" or items[id].stats.get("def", 0) > items[s.armor].stats.get("def", 0)): s.armor = id
	if items[id].category == "ring" and s.ring == "" and not items[id].stats.has("curse"): s.ring = id
	if s.item == "" and items[id].use != "": s.item = id
	while count("heart_piece") >= 4:
		take("heart_piece", 4)
		s.max_hp = int(s.max_hp) + 2
		s.hp = s.max_hp
		toast.emit(t("heart_up"))
	return true

func take(id: String, n := 1) -> bool:
	if count(id) < n: return false
	var fehlt := n - trage(id)
	if fehlt > 0: s.lager[id] = int(s.lager[id]) - fehlt; n -= fehlt; if s.lager[id] <= 0: s.lager.erase(id)      # Rest aus der Lagerkiste
	bag(id)[id] = trage(id) - n
	if bag(id)[id] <= 0:
		bag(id).erase(id)
		if s.weapon == id:      # abgegebene Waffe: nächstbeste in die Hand
			s.weapon = ""
			for k in s.inv: if weapons.has(k) and weapons[k].has("reach") and (s.weapon == "" or weapons[k].damage > weapons[s.weapon].damage): s.weapon = k
		if s.item == id: s.item = ""; cycle_item()
	return true

func usable() -> Array:
	return items.keys().filter(func(k): return items[k].use != "" and count(k) > 0)

func cycle_item() -> void:
	var fav: Array = s.fav.filter(func(k): return count(k) > 0)
	if fav.size() >= 2: s.item = fav[(fav.find(s.item) + 1) % fav.size()]; return
	var u := usable()
	s.item = "" if u.is_empty() else u[(u.find(s.item) + 1) % u.size()]

## Item wählen. Die letzten fünf gewählten bilden die Runde für die Wechseltaste.
func choose(id: String) -> void:
	s.item = id
	if not id in s.fav: s.fav.append(id)
	if s.fav.size() > 5: s.fav.pop_front()

func heal(n: int) -> void: s.hp = mini(int(s.hp) + n, int(s.max_hp))

## Trank benutzen. False, wenn er nichts bewirken würde.
func use_item(id: String) -> bool:
	var u: PackedStringArray = items[id].use.split(":")
	if u[0] == "full" and count(id) > 0:
		if s.hp >= s.max_hp and s.mp >= s.max_mp: return false
		s.hp = s.max_hp; s.mp = float(s.max_mp); take(id)
		return true
	if count(id) < 1 or u.size() < 2: return false
	if u[0] == "food":     # food:Wert:Stärke:Sekunden:Heilung – gleiche Wirkung wird ersetzt, nie gestapelt
		s.buff = {u[1]: [float(u[2]), float(u[3])]}
		heal(int(u[4]))
	elif u[0] == "heal":
		if s.hp >= s.max_hp: return false
		heal(int(ceilf(int(u[1]) * (1.5 if gear("heal") > 0 else 1.0))))
	else:
		if s.mp >= s.max_mp: return false
		s.mp = minf(s.mp + int(u[1]), s.max_mp)
	take(id)
	return true

# --- Handel -----------------------------------------------------------------
func can_buy(r: Dictionary) -> String:
	if r.once and count(r.item) > 0: return "owned"
	if not room_for(r.item, r.n): return "full"
	if s.coins < r.coins: return "no_money"
	for k in r.need:
		if count(k) < r.need[k]: return "no_money"
	return ""

func buy(r: Dictionary) -> bool:
	if can_buy(r) != "": return false
	s.coins = int(s.coins) - int(r.coins)
	for k in r.need: take(k, int(r.need[k]))
	return give(r.item, int(r.n))

func sellable() -> Array: return s.inv.keys().filter(func(k): return items[k].sell > 0 and items[k].category != "quest" and not equipped(k))

func sell(id: String) -> bool:
	if not id in sellable(): return false
	take(id)
	s.coins = int(s.coins) + int(items[id].sell)
	return true

# --- Quests / Regeln ----------------------------------------------------------
func quest(q: String) -> String:
	if not s.quests.has(q): return "none"
	return "done" if int(s.quests[q]) < 0 else str(int(s.quests[q]))

func set_quest(q: String, v: String) -> void: flag_n += 1; s.quests[q] = -1 if v == "done" else int(v)

func check(c: String) -> bool:
	if "|" in c: return Array(c.split("|")).any(check)
	if "&" in c: return Array(c.split("&")).all(check)
	if c.begins_with("!"): return not check(c.substr(1))
	var p := c.split(":")
	match p[0]:
		"flag": return flag(p[1])
		"has": return count(p[1]) >= int(p[2])
		"kills": return int(s.kills) - int(s.marks.get(p[1], 0)) >= int(p[2])
		"night": return is_night()
		"fit": return s.hp >= s.max_hp and s.mp >= s.max_mp * 0.5
		"lost": return int(s.marks.get("lost", 0)) == int(p[1])
		"rain": return raining
		"stat": return float(s.stat.get(p[1], 0)) >= float(p[2])
		"comp": return s.comp == p[1]
		"guest": return s.guest == p[1]
		"flags": return s.flags.keys().filter(func(k): return k.begins_with(p[1])).size() >= int(p[2])
		"from": return s.clock >= float(p[1])
		"dz": return Lage.wert(p[1]) == int(p[2])
		"quest": return quest(p[1].split("=")[0]) == p[1].split("=")[1]
	push_error("Unbekannte Bedingung " + c)
	return false

func all_true(a: Array) -> bool: return a.all(check)

func rule_for(npc: String) -> Dictionary:
	for r in npcs[npc].rules:
		if all_true(r.get("if", [])): return r
	return {}

## Führt eine Datenaktion aus. Gibt true zurück, wenn sie hier erledigt wurde.
## Stufe eines Segens im laufenden Turmlauf, sonst 0
func segen(k: String) -> int: return int(s.turm.segen.get(k, 0)) if s.has("turm") else 0
func act(a: String) -> bool:
	var p := a.split(":")
	match p[0]:
		"give":
			if give(p[1], int(p[2])): toast.emit("%s: %s" % [t("got"), t("i_" + p[1])])
			else: s.coins = int(s.coins) + 30; toast.emit("+30")
		"take": take(p[1], int(p[2]))
		"coins": s.coins = int(s.coins) + int(p[1]); toast.emit("+%s" % p[1])
		"quest": set_quest(p[1], p[2])
		"flag": set_flag(p[1])
		"unflag": s.flags.erase(p[1]); flag_n += 1
		"guest": s.guest = p[1] if p.size() > 1 else ""
		"dz":
			if not s.has("dz"): s["dz"] = {}
			s.dz[p[1]] = int(p[2])
		"clock": s.clock = float(p[1])
		"spend": s.coins = maxi(0, int(s.coins) - int(p[1]))
		"stat": stat(p[1])
		"comp": s.comp = "" if s.comp == p[1] else p[1]
		"mark": s.marks[p[1]] = s.kills
		"unlock": s.visited[p[1]] = true
		"heal": s.hp = s.max_hp; s.mp = float(s.max_mp)
		"herz": s.max_hp = int(s.max_hp) + 2; s.hp = s.max_hp; toast.emit(t("heart_up"))
		_: return false
	return true

# --- Speichern ----------------------------------------------------------------
func path(i: int) -> String: return "%sslot%d.json" % [save_dir, i]

func save_game(i := -1) -> bool:
	if i > 0: slot = i
	var body := JSON.stringify(s)
	return _write_safe(path(slot), JSON.stringify({"version": SAVE_VERSION, "sum": body.md5_text(), "data": body}))

## Erst Temp-Datei schreiben und prüfen, dann alte Datei als .bak behalten.
func _write_safe(p: String, txt: String) -> bool:
	var f := FileAccess.open(p + ".tmp", FileAccess.WRITE)
	if f == null: return false
	f.store_string(txt)
	f.close()
	if FileAccess.get_file_as_string(p + ".tmp") != txt: return false
	if FileAccess.file_exists(p) and not _read(p).is_empty():
		DirAccess.remove_absolute(p + ".bak")
		DirAccess.rename_absolute(p, p + ".bak")
	elif FileAccess.file_exists(p): DirAccess.remove_absolute(p)
	return DirAccess.rename_absolute(p + ".tmp", p) == OK

func _read(p: String) -> Dictionary:
	if not FileAccess.file_exists(p): return {}
	var js := JSON.new()
	if js.parse(FileAccess.get_file_as_string(p)) != OK or not js.data is Dictionary: return {}
	var w: Dictionary = js.data
	if not w.has("data") or str(w.data).md5_text() != w.get("sum", ""): return {}
	if js.parse(w.data) != OK: return {}
	return migrate(js.data, int(w.version))

func migrate(d: Dictionary, _from: int) -> Dictionary:
	var cur := s
	new_state()
	var base := s
	s = cur
	base.merge(d, true)      # neue Felder bekommen Standardwerte
	for k in DUNGEON_ITEMS:  # bis 0.2.0 lagen Dungeon-Items im normalen Inventar
		if base.inv.has(k):
			if not base.dung.has("r_temple"): base.dung["r_temple"] = {}
			base.dung["r_temple"][k] = base.inv[k]
			base.inv.erase(k)
	for i in range(6, 9):    # Kapitel, die es beim Speichern noch nicht gab, schließen direkt an
		var nx := "main%d" % (i + 1)
		if quests.has(nx) and base.quests.get("main%d" % i, 0) == -1 and not base.quests.has(nx): base.quests[nx] = 0
	for k in ["clothes", "boots"]: base.inv[k] = 1      # seit 0.10.0 eigene Gegenstände
	if base.armor == "": base.armor = "clothes"
	if not d.has("guest"):      # Stände vor 1.1.0: Vorspiel und übersprungene Vorgeschichten gelten als erlebt
		base.flags["pro_done"] = true
		for z in [["main", "wurzel", -1], ["main2", "lawine", 1], ["main3", "liora_da", 1], ["main6", "k6_flug", 1], ["main7", "nebel_frei", 1], ["main8", "k8_flucht", 1]]:
			var q := int(base.quests.get(z[0], 0))
			if base.quests.has(z[0]) and (q == -1 or z[2] > 0 and q >= z[2]): base.flags[z[1]] = true
	if _from < 2:      # ab 2.7.0 haben die Haupttempel andere Räume: Wer mittendrin gespeichert hat, steht am Eingang. Gefundenes bleibt.
		var pre: String = String(base.map).get_slice("_", 0)
		if pre.length() == 1 and pre in "tcwfpsvm" and maps.has(pre + "_entry"): base.map = pre + "_entry"; base.pos = [160.0, 140.0]
	if _from < 3:      # ab 2.8.0 dasselbe für die umgebauten Nebentempel
		var pr: String = String(base.map).get_slice("_", 0)
		if pr.length() == 1 and pr in "kgnb" and maps.has(pr + "_entry"): base.map = pr + "_entry"; base.pos = [160.0, 140.0]
	_swap_old(base)
	for k in base.inv: base.seen[k] = true
	return base

## Seit 1.3.0 gibt es weniger Gegenstände und Nebenquests. Altes wird umgetauscht, was nicht mehr passt, wird zu Münzen.
const PAID := {"tools": "pick_hp_tools", "sled": "pick_hp_sled"}      # Herzsplitter, die es früher für diese Quests gab
func _swap_old(b: Dictionary) -> void:
	for f in [["archery", "pick_hp_archery"], ["race_aerion", "pick_hp_glide"]]: if b.flags.has(f[0]): b.flags[f[1]] = true; b.flags.erase(f[0])
	for q in b.quests.keys():
		if quests.has(q): continue
		if PAID.has(q) and int(b.quests[q]) < 0: b.flags[PAID[q]] = true
		b.quests.erase(q)
	var into := func(id: String) -> String: return str(swap[id].to) if swap.has(id) else id
	for id in b.inv.keys():
		if not swap.has(id): continue
		var to: String = swap[id].to; var have := int(b.inv[id]); var rest := have
		b.inv.erase(id)
		if to != "":
			var lim := int(items[to].stack) * (2 if to == "bomb" and b.inv.has("bombbag") else 1)
			rest = maxi(0, int(b.inv.get(to, 0)) + have - lim)
			b.inv[to] = int(b.inv.get(to, 0)) + have - rest
		b.coins = int(b.coins) + rest * int(swap[id].coins)
	for k in ["weapon", "shield", "armor", "ring", "amu", "item"]:
		b[k] = into.call(str(b[k]))
		if b[k] != "" and not b.inv.has(b[k]): b[k] = ""
	if b.weapon == "" or not weapons.has(b.weapon):
		b.weapon = ""
		for k in b.inv: if weapons.has(k) and weapons[k].has("reach") and (b.weapon == "" or weapons[k].damage > weapons[b.weapon].damage): b.weapon = k
	if b.armor == "": b.armor = "clothes"
	if b.shield == "":
		for k in b.inv: if items.has(k) and items[k].category == "shield" and (b.shield == "" or items[k].rarity >= items[b.shield].rarity): b.shield = k
	if b.amu == "" and b.inv.has("amulet"): b.amu = "amulet"
	b.fav = b.fav.map(into).filter(func(k): return k != "" and items.has(k) and items[k].use != "")
	var fav := []
	for k in b.fav: if not k in fav: fav.append(k)
	b.fav = fav
	for k in b.seen.keys(): if swap.has(k): b.seen.erase(k); if into.call(k) != "": b.seen[into.call(k)] = true

# --- Wetter ---------------------------------------------------------------------------
## Wechselt alle zweieinhalb Minuten. Je Landschaft andere Möglichkeiten: "", rain, storm, fog, sand, blizzard
const WEATHER := {"village": ["", "", "", "", "rain", "rain", "storm", "fog"], "forest": ["", "", "", "rain", "rain", "storm", "fog", "fog"], "lake": ["", "", "", "rain", "rain", "fog", "storm", ""], "coast": ["", "", "", "rain", "storm", "fog", "", ""], "mystic": ["", "", "fog", "fog", "fog", "rain", "", ""], "snow": ["", "", "", "", "", "blizzard", "blizzard", "fog"], "desert": ["", "", "", "", "sand", "sand", "sand", ""], "sky": ["", "", "", "storm", "fog", "", "", "rain"], "ash": ["", "", "", "", "", "storm", "", ""]}
var force_weather := "-"        # für Tests und Bilder
func weather(theme: String) -> String:
	if force_weather != "-": return force_weather
	var n := int(float(s.time) / 150.0)
	if n == 0 or not WEATHER.has(theme): return ""
	return WEATHER[theme][posmod(hash("%s%d" % [theme, n]), 8)]

# --- Sternenschmiede --------------------------------------------------------------------
const OPT := ["vitra", "nefrun", "grahl", "lunara", "astraios"]
const STORY := ["merchant", "ghost", "love", "kids", "stars"]
## Was für das geheime Ende noch fehlt: [[Text, erreicht, gesamt]]
func forge_needs() -> Array:
	var sh: Array = progress().st_shard
	return [["st_shard", sh[0], sh[1]], ["need_opt", OPT.filter(func(b): return flag("boss_" + b)).size(), 5], ["need_story", STORY.filter(func(q): return quest(q) == "done").size(), 5], ["need_seal", int(count("star_seal") > 0), 1]]
func forge_open() -> bool: return forge_needs().all(func(n): return n[1] >= n[2])

# --- Abschluss --------------------------------------------------------------------
## Übersicht: Name -> [erreicht, gesamt]
func progress() -> Dictionary:
	var c := [0, 0]; var sh := [0, 0]; var b := [0, 0]; var mi := [0, 0]
	for k in maps: for e in maps[k].ent:
		if e[0] == "chest" or e[0] == "vault":
			c[1] += 1; c[0] += int(flag("chest_" + e[1]))
			if e[4] == "star_shard": sh[1] += 1; sh[0] += int(flag("chest_" + e[1]))
		if e[0] == "boss": b[1] += 1; b[0] += int(flag("boss_" + e[1]))
		if e[0] == "mini": mi[1] += 1; mi[0] += int(flag("mini_" + k))
	var mq := quests.keys().filter(func(q): return q.begins_with("main"))
	var sq := quests.keys().filter(func(q): return not q.begins_with("main"))
	var fin := func(a: Array) -> int: return a.filter(func(q): return quest(q) == "done").size()
	var known := items.keys().filter(func(k): return not k in DUNGEON_ITEMS)
	var o := {"st_main": [fin.call(mq), mq.size()], "st_side": [fin.call(sq), sq.size()], "st_boss": b, "st_mini": mi, "st_chest": c, "st_shard": sh,
		"st_items": [known.filter(func(k): return s.seen.has(k)).size(), known.size()], "st_secret": [s.secret.size(), secrets.size()], "st_ends": [["a", "b", "c"].filter(func(e): return flag("seen_" + e)).size(), 3]}
	return o
func percent() -> float:
	var v := 0.0
	var p := progress()
	for k in p: v += float(p[k][0]) / maxi(1, p[k][1])
	return floorf(v / p.size() * 1000) / 10

## Neues Spiel +: Geschichte und Welt von vorn, Ausrüstung, Werte und Übersicht bleiben.
func new_game_plus() -> void:
	var o := s
	new_state()
	for k in o.inv: if items[k].category in ["weapon", "shield", "armor", "ring", "amulet", "boots", "tool", "spell", "upgrade", "consumable", "material"]: s.inv[k] = o.inv[k]
	for k in ["max_hp", "max_mp", "coins", "lager", "weapon", "shield", "armor", "ring", "amu", "item", "fav", "stat", "secret", "seen", "best", "kills", "time", "diff"]: s[k] = o[k]
	if o.has("turm_best"): s["turm_best"] = o.turm_best
	for e in ["a", "b", "c"]: if o.flags.has("seen_" + e): s.flags["seen_" + e] = true
	s.inv["spin_scroll"] = 1
	s.hp = s.max_hp; s.mp = float(s.max_mp); s.ng = int(o.ng) + 1

func peek(i: int) -> Dictionary:
	var d := _read(path(i))
	return d if not d.is_empty() else _read(path(i) + ".bak")

func slot_exists(i: int) -> bool: return FileAccess.file_exists(path(i)) or FileAccess.file_exists(path(i) + ".bak")

func load_game(i: int) -> bool:
	var d := _read(path(i))
	if d.is_empty():
		d = _read(path(i) + ".bak")
		if d.is_empty(): return false
		toast.emit(t("recovered"))
	s = d
	slot = i
	return true

func last_slot() -> int:
	var best := 0
	var bt := -1
	for i in range(1, SLOTS + 1):
		if not peek(i).is_empty():
			var m := FileAccess.get_modified_time(path(i)) if FileAccess.file_exists(path(i)) else 0
			if m > bt: bt = m; best = i
	return best

func save_settings() -> void: _write_plain("user://settings.json", JSON.stringify(set_))
func _write_plain(p: String, x: String) -> void:
	var f := FileAccess.open(p, FileAccess.WRITE)
	if f: f.store_string(x)

func load_settings() -> void:
	if FileAccess.file_exists("user://settings.json"):
		var d = JSON.parse_string(FileAccess.get_file_as_string("user://settings.json"))
		if d is Dictionary: set_.merge(d, true)
	set_.thread = int(set_.thread)      # 0 aus, 1 immer, 2 auf Knopfdruck; bis 2.0.2 nur an oder aus

func time_text(sec: float) -> String: return "%d:%02d" % [int(sec) / 3600, int(sec) / 60 % 60]
func time_text2(sec: float) -> String: return "%d:%02d" % [int(sec) / 60, int(sec) % 60]
func is_night() -> bool: return s.clock < 5.5 or s.clock > 20.0
