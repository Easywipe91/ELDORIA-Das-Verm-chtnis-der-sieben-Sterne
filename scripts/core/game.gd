extends Node
## Zentrale Daten, Spielzustand, Quests, Speichern und Sprache.
signal toast(text: String)
const SAVE_VERSION := 1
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
var view := Vector2(320, 180)    # sichtbarer Ausschnitt in Spielpixeln, im Breitbild größer
var s := {}                      # aktueller Spielstand
var slot := 1
var save_dir := "user://"
var set_ := {"lang": 0, "music": 7, "sfx": 8, "amb": 6, "deadzone": 3, "vibration": true, "shake": true, "flash": true, "light": true, "wide": true, "binds": {}}
var _tex := {}

func _ready() -> void:
	for n in ["lang", "items", "weapons", "enemies", "quests", "maps", "npcs", "shops", "icons"]:
		set(n, JSON.parse_string(FileAccess.get_file_as_string("res://data/%s.json" % n)))
	if not OS.get_locale_language() == "de": set_.lang = 1
	load_settings()
	new_state()

func apply_view() -> void:
	var w := get_window()
	w.content_scale_aspect = Window.CONTENT_SCALE_ASPECT_EXPAND if set_.wide else Window.CONTENT_SCALE_ASPECT_KEEP
	view = w.get_visible_rect().size.floor().clamp(Vector2(320, 180), Vector2(720, 360))

func t(k: String) -> String:
	if not lang.has(k): return k
	return lang[k][int(set_.lang)]

## Figuren haben 9 Spalten: Stand und 8 Laufbilder, je 22x28.
func is_figure(n: String) -> bool: return tex("sprites/" + n).get_size() == Vector2(198, 84)

func tex(n: String) -> Texture2D:
	if not _tex.has(n): _tex[n] = load("res://assets/%s.png" % n)
	return _tex[n]

# --- Spielstand -------------------------------------------------------------
func new_state() -> void:
	s = {"map": "hainfurt", "pos": [6 * 16 + 8, 8 * 16], "hp": 8, "max_hp": 8, "mp": 20.0, "max_mp": 20, "coins": 0,
		"inv": {"amulet": 1}, "weapon": "", "shield": "", "item": "", "flags": {}, "quests": {"main": 0}, "marks": {},
		"kills": 0, "clock": 8.0, "time": 0.0, "diff": 1, "visited": {},
		"dung": {}, "armor": "", "ring": "", "buff": {}}

func flag(f: String) -> bool: return s.flags.has(f)
func set_flag(f: String) -> void: s.flags[f] = true
func area() -> String: return maps[s.map].area
func bag(id: String) -> Dictionary:
	if not id in DUNGEON_ITEMS: return s.inv
	if not s.dung.has(area()): s.dung[area()] = {}
	return s.dung[area()]
func count(id: String) -> int: return int(bag(id).get(id, 0))

## Name des Kael-Bildes zur getragenen Ausrüstung.
func kael() -> String:
	var n := "kael" + ("_" + str(s.armor) if s.armor != "" else "") + ("_tide" if s.inv.has("tide_boots") else "") + ("_cape" if s.inv.has("wind_cloak") else "")
	return n if ResourceLoader.exists("res://assets/sprites/%s.png" % n) else "kael"

# --- Ausrüstungswerte
func gear(k: String) -> float:
	var v := 0.0
	for g in [s.armor, s.ring, s.weapon]: if g != "": v += float(items[g].stats.get(k, 0))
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
		"armor": s.armor = "" if s.armor == id else id
		"ring": s.ring = "" if s.ring == id else id
		_: return false
	return true
func equipped(id: String) -> bool: return id in [s.weapon, s.shield, s.item, s.armor, s.ring]

func room_for(id: String, n := 1) -> bool: return count(id) + n <= int(items[id].stack)

## Gibt false zurück, wenn der Stapel voll ist. Es geht dann nichts verloren.
func give(id: String, n := 1) -> bool:
	if not room_for(id, n): return false
	bag(id)[id] = count(id) + n
	if weapons.has(id) and weapons[id].has("reach"):
		if s.weapon == "" or weapons[id].damage > weapons[s.weapon].damage: s.weapon = id
	if items[id].category == "shield" and (s.shield == "" or items[id].rarity >= items[s.shield].rarity): s.shield = id
	if items[id].category == "armor" and (s.armor == "" or items[id].stats.def > items[s.armor].stats.def): s.armor = id
	if items[id].category == "ring" and s.ring == "": s.ring = id
	if s.item == "" and items[id].use != "": s.item = id
	while count("heart_piece") >= 4:
		take("heart_piece", 4)
		s.max_hp = int(s.max_hp) + 2
		s.hp = s.max_hp
		toast.emit(t("heart_up"))
	return true

func take(id: String, n := 1) -> bool:
	if count(id) < n: return false
	bag(id)[id] = count(id) - n
	if bag(id)[id] <= 0:
		bag(id).erase(id)
		if s.item == id: s.item = ""; cycle_item()
	return true

func usable() -> Array:
	return items.keys().filter(func(k): return items[k].use != "" and count(k) > 0)

func cycle_item() -> void:
	var u := usable()
	s.item = "" if u.is_empty() else u[(u.find(s.item) + 1) % u.size()]

func heal(n: int) -> void: s.hp = mini(int(s.hp) + n, int(s.max_hp))

## Trank benutzen. False, wenn er nichts bewirken würde.
func use_item(id: String) -> bool:
	var u: PackedStringArray = items[id].use.split(":")
	if count(id) < 1 or u.size() < 2: return false
	if u[0] == "food":     # food:Wert:Stärke:Sekunden:Heilung – gleiche Wirkung wird ersetzt, nie gestapelt
		s.buff = {u[1]: [float(u[2]), float(u[3])]}
		heal(int(u[4]))
	elif u[0] == "heal":
		if s.hp >= s.max_hp: return false
		heal(int(u[1]))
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

func set_quest(q: String, v: String) -> void: s.quests[q] = -1 if v == "done" else int(v)

func check(c: String) -> bool:
	if c.begins_with("!"): return not check(c.substr(1))
	var p := c.split(":")
	match p[0]:
		"flag": return flag(p[1])
		"has": return count(p[1]) >= int(p[2])
		"kills": return int(s.kills) - int(s.marks.get(p[1], 0)) >= int(p[2])
		"quest": return quest(p[1].split("=")[0]) == p[1].split("=")[1]
	push_error("Unbekannte Bedingung " + c)
	return false

func all_true(a: Array) -> bool: return a.all(check)

func rule_for(npc: String) -> Dictionary:
	for r in npcs[npc].rules:
		if all_true(r.get("if", [])): return r
	return {}

## Führt eine Datenaktion aus. Gibt true zurück, wenn sie hier erledigt wurde.
func act(a: String) -> bool:
	var p := a.split(":")
	match p[0]:
		"give":
			if give(p[1], int(p[2])): toast.emit("%s: %s" % [t("got"), t("i_" + p[1])])
			else: s.coins = int(s.coins) + 30
		"take": take(p[1], int(p[2]))
		"coins": s.coins = int(s.coins) + int(p[1]); toast.emit("+%s" % p[1])
		"quest": set_quest(p[1], p[2])
		"flag": set_flag(p[1])
		"mark": s.marks[p[1]] = s.kills
		"unlock": s.visited[p[1]] = true
		"heal": s.hp = s.max_hp; s.mp = float(s.max_mp)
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
	return base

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

func time_text(sec: float) -> String: return "%d:%02d" % [int(sec) / 3600, int(sec) / 60 % 60]
func is_night() -> bool: return s.clock < 5.5 or s.clock > 20.0
