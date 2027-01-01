class_name Menu extends UiBase
## Alle Menüs. Listenbasiert, vollständig mit Tastatur und Controller bedienbar.
signal command(c: String, arg: int)
const DOCS := ["dmap", "compass", "letter", "note", "spin_scroll"]
## Inventarbereiche: [Name, Kategorien, Symbol]
const TABS := [["tab_all", [], "coin"], ["tab_1", ["weapon", "shield"], "sword"], ["tab_2", ["armor", "ring", "amulet", "boots", "upgrade"], "leather"], ["tab_3", ["tool", "spell"], "lightbow"], ["tab_4", ["consumable"], "potion_s"], ["tab_5", ["material"], "iron"], ["tab_6", ["quest"], "key"], ["tab_7", ["fertig"], "star_shard"], ["tab_8", ["doc"], "scroll"]]
const CATS := ["weapon", "shield", "armor", "ring", "amulet", "boots", "tool", "spell", "upgrade", "consumable", "material", "quest", "collectible"]
var sorting := 0
## Bilder der Enden: [Karte, Ausschnitt, Tönung, Figuren [Bild, x, y, Reihe, geht], Text]
const SLIDES := {
	"i": [["schmiede", Vector2(0, 0), Color(0.75, 0.8, 1.1), [["magus", 118, 100, 0, 0], ["CORE", 160, 78, 0, 0], ["maga", 202, 100, 0, 0], ["eldrin", 142, 118, 1, 0], ["elenya", 178, 118, 1, 0]], "intro1"],
		["schatten", Vector2(120, 20), Color(0.55, 0.4, 0.75), [["shademage", 160, 96, 0, 0]], "intro2"],
		["hainfurt", Vector2(130, 70), Color(1, 0.8, 0.66), [["mira", 146, 98, 0, 0], ["kael", 166, 98, 0, 0], ["dog", 210, 104, 0, 0]], "intro3"]],
	"a": [["herz", Vector2(0, 0), Color(1, 0.85, 0.95), [["kael", 160, 100, 1, 0], ["CORE", 160, 78, 0, 0]], "ea1"],
		["herz", Vector2(0, 0), Color(1.1, 1.05, 1), [["kael", 142, 98, 2, 0], ["elenya", 178, 98, 0, 0]], "ea2"],
		["schatten", Vector2(120, 20), Color(0.75, 0.7, 0.95), [["arvand", 160, 96, 0, 0]], "ea3"],
		["hainfurt", Vector2(16, 40), Color(1, 0.92, 0.8), [["kael", 90, 106, 0, 0], ["elenya", 116, 106, 0, 0], ["mira", 64, 106, 0, 0], ["dog", 150, 112, 0, 0]], "ea4"],
		["hainfurt", Vector2(150, 80), Color(0.42, 0.48, 0.85), [["kael", 150, 92, 1, 0]], "ea5"]],
	"b": [["herz", Vector2(0, 0), Color(1, 0.9, 1), [["kael", 142, 100, 2, 0], ["elira", 178, 100, 0, 0], ["CORE", 160, 78, 0, 0]], "eb1"],
		["herz", Vector2(0, 0), Color(0.8, 0.9, 1.2), [["kael", 160, 108, 1, 0], ["elenya", 160, 74, 0, 0]], "eb2"],
		["hainfurt", Vector2(130, 90), Color(1, 0.95, 0.85), [["mira", 130, 88, 2, 0], ["arvand", 156, 92, 0, 0], ["rurik", 190, 90, 0, 0]], "eb3"],
		["silberhafen", Vector2(0, 170), Color(1, 0.86, 0.72), [["SHIP", 62, 112, 0, 0], ["kael", 150, 74, 2, 1], ["elira", 176, 74, 2, 1], ["doran", 120, 74, 0, 0]], "eb4"],
		["himmel", Vector2(320, 100), Color(0.5, 0.55, 0.95), [["kael", 150, 96, 1, 0], ["elira", 172, 96, 1, 0]], "eb5"]],
	"c": [["schmiede", Vector2(0, 0), Color(1.1, 1.0, 0.85), [["kael", 160, 104, 1, 0], ["CORE", 160, 78, 0, 0]], "ec1"],
		["schmiede", Vector2(0, 0), Color(1.2, 1.15, 1.05), [["kael", 160, 108, 1, 0], ["magus", 120, 92, 2, 0], ["maga", 200, 92, 0, 0], ["CORE", 160, 78, 0, 0]], "ec2"],
		["winterfels", Vector2(110, 90), Color(0.75, 0.82, 1.1), [["eldrin", 160, 96, 0, 0], ["magus", 134, 98, 2, 0], ["maga", 186, 98, 0, 0]], "ec3"],
		["hainfurt", Vector2(130, 130), Color(1, 0.86, 0.72), [["kael", 160, 98, 1, 0], ["mira", 138, 100, 1, 0], ["rurik", 182, 100, 1, 0]], "ec4"],
		["hainfurt", Vector2(150, 60), Color(0.4, 0.46, 0.85), [["pip", 140, 96, 1, 0], ["lumi", 158, 96, 1, 0], ["dog", 184, 98, 0, 0]], "ec5"]]}
var stack := []            # [{s: name, i: cursor, ...}]
var t := 0.0
var msg := ""
var msg_t := 0.0
var in_game := false
var intro_i := 0
var up: Update

func open() -> bool: return not stack.is_empty()
func top() -> Dictionary: return stack.back()
func push(n: String, extra := {}) -> void:
	stack.append({"s": n, "i": 0, "sc": 0}.merged(extra)); visible = true; t = 0; Sfx.play("ok"); queue_redraw()
func pop() -> void: stack.pop_back(); visible = open(); Sfx.play("back")
func close() -> void: stack.clear(); visible = false
func say(k: String) -> void: msg = Game.t(k); msg_t = 1.8

func onoff(b: bool) -> String: return Game.t("on" if b else "off")
func bar(n: int) -> String: return "%d" % n

## Einträge: [Text, Aktion, Wert (optional)]
func rows() -> Array:
	match top().s:
		"title":
			var r := []
			if Game.last_slot() > 0: r.append(["continue", "continue"]); r.append(["load", "go:load"])
			return r + [["new", "go:new"], ["settings", "go:settings"], ["controls", "go:controls"], ["update", "update"], ["credits", "go:credits"], ["quit", "quit"]]
		"pause": return [["resume", "resume"], ["inventory", "go:inv"], ["quests", "go:quests"], ["map", "go:map"], ["stats", "go:stats"], ["save", "go:save"], ["settings", "go:settings"], ["controls", "go:controls"], ["to_menu", "to_menu"]]
		"choice": return [["end_a_t", "end:a", Game.t("seen") if Game.flag("seen_a") else ""], ["end_b_t", "end:b", Game.t("seen") if Game.flag("seen_b") else ""], ["not_yet", "resume"]]
		"turm": return [["turm_start", "turm:start"], ["not_yet", "resume"]]
		"turm_raus": return [["turm_weiter", "resume"], ["turm_gehen", "turm:aus"]]
		"stats": return [["ngplus", "ngplus"]] if Game.quest("main8") == "done" else []
		"quick": return Game.usable().map(func(k): return ["i_" + k, "pick:" + k, "", "", k])
		"mirror":
			var r := []
			for k in Game.maps: for e in Game.maps[k].ent: if e[0] == "boss" and (Game.flag("boss_" + e[1]) or Game.s.best.has(e[1])): r.append(["b_" + e[1], "replay:" + e[1], "%.1f s" % Game.s.best[e[1]] if Game.s.best.has(e[1]) else "-"])
			return r
		"update": match up.stand:
			"neu": return [["up_laden" if Update.geht() else "up_seite", "up:lade"], ["up_spaeter", "up:weg"]]
			"fertig": return [["up_start", "up:start"], ["up_spaeter", "up:weg"]]
			"fehler": return [["up_nochmal", "up:suche"], ["up_spaeter", "up:weg"]]
			_: return []
		"over": return [["retry", "retry"], ["to_menu", "to_menu"]]
		"shrine": return [["save", "go:save"], ["travel", "go:travel"], ["resume", "resume"]]
		"travel":
			var r := []
			for k in Game.maps: if Game.s.visited.has("shrine_" + k) and k != Game.s.map: r.append([Game.maps[k].area, "travel:" + k, Game.t("entrance") if Game.maps[k].has("doors") else ""])
			return r if not r.is_empty() else [["no_travel", "none"]]
		"diff": return [["easy", "start:0"], ["normal", "start:1"], ["hard", "start:2"]]
		"load", "new", "save":
			var r := []
			for i in range(1, Game.SLOTS + 1):
				var p := Game.peek(i)
				var v := Game.t("empty") if not Game.slot_exists(i) else (Game.t("corrupt") if p.is_empty() else "%s  %s" % [Game.t(Game.maps[p.map].area), Game.time_text(p.time)])
				r.append(["slot", "%s:%d" % [top().s, i], v, str(i)])
			return r
		"settings":
			var s := Game.set_
			return [["language", "set:lang"], ["music", "set:music", bar(s.music)], ["effects", "set:sfx", bar(s.sfx)], ["ambience", "set:amb", bar(s.amb)], ["voices", "set:voice", onoff(s.voice)], ["fullscreen", "set:full", onoff(s.full)], ["smooth", "set:smooth", onoff(s.smooth)], ["fps", "set:fps", onoff(s.fps)],
				["deadzone", "set:deadzone", "%d%%" % (s.deadzone * 10)], ["sens", "set:sens", bar(s.sens)], ["vibration", "set:vibration", onoff(s.vibration)], ["shake", "set:shake", onoff(s.shake)], ["flash", "set:flash", onoff(s.flash)], ["wide", "set:wide", onoff(s.wide)], ["light", "set:light", onoff(s.light)], ["thread", "set:thread", Game.t(["off", "thread_on", "thread_key"][int(s.thread)])], ["protokoll", "protokoll", ""], ["bigtext", "set:bigtext", onoff(s.bigtext)]] + ([["difficulty", "set:diff", Game.t(["easy", "normal", "hard"][int(Game.s.diff)])]] if in_game else [])
		"controls":
			var r := []
			for a in Controls.REBIND: r.append(["act_" + a, "bind:" + a])
			return r + [["reset", "bindreset"]]
		"shop":
			var sh: Dictionary = Game.shops[top().id]
			var r := []
			if top().get("sell", false):
				for k in Game.sellable(): r.append(["i_" + k, "sell:" + k, "+%d" % Game.items[k].sell, "", k])
				return r
			for i in sh.rows.size():
				var q: Dictionary = sh.rows[i]
				if q.get("if", "") == "" or Game.check(q["if"]): r.append(["i_" + q.item, "buy:%d" % i, Game.t("owned") if Game.can_buy(q) == "owned" else str(int(q.coins)), "", q.item])
			return r
		"inv":
			var f: Array = TABS[top().get("tab", 0)][1]
			var r := []
			for k in Game.items:
				var c: String = "doc" if k in DOCS or k.begins_with("map") else Game.items[k].category
				var fertig := Game.erledigt(k)      # hat seine eigene Seite und belegt sonst keine Felder
				if Game.trage(k) > 0 and (fertig and ("fertig" in f or c in f and c != "quest") or not fertig and (f.is_empty() or c in f)): r.append(["i_" + k, "useitem:" + k, "", "", k])
			r.sort_custom(_before)
			return r
		"lager": return _lager_reihe(int(top().get("seite", 0)))
		"quests":
			var r := []
			for k in Game.s.quests: if Game.quest(k) != "done": r.append(["q_" + k, "none", "", "", k])
			for k in Game.s.quests: if Game.quest(k) == "done": r.append(["q_" + k, "none", "", "", k])
			return r
	return []

## Lagerkiste: links (0) was Kael trägt, rechts (1) was in der Kiste liegt
func _lager_reihe(seite: int) -> Array:
	var r := []
	for k in Game.items:
		if seite == 0 and Game.lagerbar(k) and Game.trage(k) > 0 or seite == 1 and int(Game.s.lager.get(k, 0)) > 0: r.append(["i_" + k, "lager:" + k, "", "", k])
	r.sort_custom(_before); return r
const LS := 6      # Spalten je Seite
func _lager_tick(r: Array) -> void:
	var tp := top(); var n := Controls.nav; var o: int = tp.i; var so: int = tp.get("seite", 0)
	tp.i = clampi(tp.i, 0, maxi(0, r.size() - 1))
	if n.x != 0:
		var sp: int = tp.i % LS + n.x
		if (sp < 0 or sp >= LS or tp.i + n.x >= r.size()) and (so == 0) == (n.x > 0): _lager_seite(tp.i / LS, 0 if n.x > 0 else LS - 1)
		elif sp >= 0 and sp < LS and tp.i + n.x < r.size(): tp.i += n.x
	elif n.y != 0 and tp.i + n.y * LS >= 0:
		if tp.i + n.y * LS < r.size(): tp.i += n.y * LS
		elif tp.i / LS < (r.size() - 1) / LS: tp.i = r.size() - 1      # letzte, nicht volle Reihe
	if o != tp.i or so != tp.get("seite", 0): Sfx.play("ui")
	if Controls.just("aim"): sorting = (sorting + 1) % 3; Sfx.play("ui"); say("sort_%d" % sorting)
	if Controls.just("cycle"): _lager_seite(0, 0); Sfx.play("ui")
	elif Controls.just("item") and r.size() > 0: _umlagern(r[mini(tp.i, r.size() - 1)][4], 1)
func _lager_seite(reihe: int, spalte: int) -> void:
	var tp := top(); tp["seite"] = 1 - int(tp.get("seite", 0)); var z := _lager_reihe(tp.seite).size()
	tp.i = clampi(mini(reihe, maxi(0, z - 1) / LS) * LS + spalte, 0, maxi(0, z - 1))
func _umlagern(k: String, n: int) -> void:
	var hin: bool = int(top().get("seite", 0)) == 0
	if hin and Game.equipped(k): say("lager_traegt"); Sfx.play("no"); return
	if (Game.lager_hin(k, n) if hin else Game.lager_her(k, n)) > 0: Sfx.play("pickup")
	else: say("full"); Sfx.play("no")
	top().i = clampi(top().i, 0, maxi(0, rows().size() - 1))

func _before(a: Array, b: Array) -> bool:
	var x: Dictionary = Game.items[a[4]]
	var y: Dictionary = Game.items[b[4]]
	if sorting == 1 and x.rarity != y.rarity: return x.rarity > y.rarity
	if sorting < 2 and x.category != y.category: return CATS.find(x.category) < CATS.find(y.category)
	return Game.t(a[0]) < Game.t(b[0])

func tick(dt: float) -> void:
	t += dt
	msg_t = maxf(0, msg_t - dt)
	queue_redraw()
	if Controls.capture != "": return
	var tp := top()
	if tp.s == "intro":
		if (Controls.ok() or Controls.just("pause")) and t > 0.5:
			if intro_i + 1 >= SLIDES.i.size(): command.emit("intro_done", 0)
			else: t = 0; intro_i += 1
		return
	if tp.s == "ending":
		if tp.p < SLIDES[tp.e].size():
			if (Controls.ok() or Controls.just("dodge")) and t > 1.2 or t > 14: t = 0; tp.p += 1
		elif t > 26 or (Controls.ok() and t > 2): var e: String = tp.e; command.emit("ending_done:" + e, 0)
		return
	var r := rows()
	var n := Controls.nav
	if tp.s == "lager": _lager_tick(r); r = rows()
	var cols := 8 if tp.s == "inv" else 12 if tp.s == "quick" else 1
	if r.size() > 0 and tp.s != "lager":
		var o: int = tp.i
		tp.i = clampi(tp.i, 0, r.size() - 1)
		if cols > 1: tp.i = clampi(tp.i + n.x + (n.y * cols if tp.i + n.y * cols >= 0 and tp.i + n.y * cols < r.size() else 0), 0, r.size() - 1)
		elif n.y != 0: tp.i = posmod(tp.i + n.y, r.size())
		if o != tp.i: Sfx.play("ui")
	if tp.s == "settings" and n.x != 0: _change(r[tp.i][1].substr(4), n.x)
	if tp.s == "inv" and Controls.just("aim"): sorting = (sorting + 1) % 3; Sfx.play("ui"); say("sort_%d" % sorting)
	if tp.s == "inv" and Controls.just("item") and r.size() > 0: _drop(r[tp.i][4]); return
	if tp.s == "quick" and Controls.just("cycle"): pop(); return
	if tp.s in ["inv", "shop"] and Controls.just("cycle") or (tp.s == "inv" and Controls.just("shield")): _tab()
	if Controls.back() or (tp.s == "inv" and Controls.just("inventory")) or (tp.s == "map" and Controls.just("map")):
		if tp.s == "title" or tp.s == "over": return
		if tp.s in ["pause", "shrine"] or stack.size() == 1: close(); Sfx.play("back")
		else: pop()
	elif Controls.ok() and r.size() > 0: _do(r[tp.i][1])

## Ein Stück ablegen. Ausgerüstetes, Quest- und Einzelstücke bleiben geschützt.
func _drop(k: String) -> void:
	if not Game.items[k].category in ["consumable", "material"]: say("cant_drop"); Sfx.play("no"); return
	if top().get("drop", "") != k: top()["drop"] = k; say("drop_ask"); Sfx.play("ui"); return
	Game.take(k); say("dropped"); Sfx.play("back"); top()["drop"] = ""

func _tab() -> void:
	var tp := top()
	if tp.s == "shop":
		if not Game.shops[tp.id].sell: return
		tp["sell"] = not tp.get("sell", false)
	else: tp["tab"] = (tp.get("tab", 0) + 1) % TABS.size()
	tp.i = 0
	Sfx.play("ui")

func _do(a: String) -> void:
	var p := a.split(":")
	match p[0]:
		"none": return
		"go": push(p[1])
		"resume": close()
		"set": _change(p[1], 1)
		"protokoll": Sfx.play("ok"); Protokoll.oeffnen()
		"update":
			if up == null: up = Update.new(); add_child(up)
			if not up.stand in ["laedt", "fertig"]: up.suche()
			push("update")
		"up":
			Sfx.play("ok"); top().i = 0
			match p[1]:
				"lade": up.lade()
				"suche": up.suche()
				"start": up.neustart()
				"weg": pop()
		"bind": Controls.capture = p[1]; Sfx.play("ok")
		"bindreset": Controls.reset(); Sfx.play("ok")
		"end": command.emit("end:" + p[1], 0)
		"turm": command.emit(a, 0)
		"pick": Game.choose(p[1]); close(); Sfx.play("ok")
		"ngplus":
			if not top().has("ask"): top()["ask"] = 1; say("ng_ask"); Sfx.play("no")
			else: command.emit("ngplus", 0)
		"travel", "replay": command.emit(p[0] + ":" + p[1], 0)
		"new":
			if Game.slot_exists(int(p[1])) and top().get("ask", 0) != int(p[1]): top()["ask"] = int(p[1]); say("overwrite"); Sfx.play("no"); return
			push("diff", {"slot": int(p[1]), "i": 1})
		"start": command.emit("new", top().slot * 10 + int(p[1]))
		"load":
			if Game.peek(int(p[1])).is_empty(): Sfx.play("no")
			else: command.emit("load", int(p[1]))
		"save":
			if Game.save_game(int(p[1])): say("saved"); Sfx.play("save")
			else: say("save_failed"); Sfx.play("no")
		"buy":
			var q: Dictionary = Game.shops[top().id].rows[int(p[1])]
			var e := Game.can_buy(q)
			if e != "": say(e); Sfx.play("no")
			else: Game.buy(q); Sfx.play("block" if top().id == "brom" else "coin"); say("forged" if top().id == "brom" else "got")
		"sell": Game.sell(p[1]); Sfx.play("coin")
		"useitem": _use(p[1])
		"lager": _umlagern(p[1], 0)
		_: command.emit(p[0], 0)

func _use(k: String) -> void:
	var u: String = Game.items[k].use
	if Game.equip(k): Sfx.play("ok")
	elif u == "full" or u.begins_with("heal") or u.begins_with("mana") or u.begins_with("food"): Sfx.play("heal" if Game.use_item(k) else "no")
	elif u != "": Game.choose(k); Sfx.play("ok")
	else: Sfx.play("no")

func _change(k: String, d: int) -> void:
	var s := Game.set_
	match k:
		"lang": s.lang = 1 - int(s.lang)
		"music", "sfx", "amb": s[k] = clampi(int(s[k]) + d, 0, 10); Sfx.volumes()
		"deadzone": s.deadzone = 1 + posmod(int(s.deadzone) - 1 + d, 8); Controls.apply()
		"thread": s.thread = posmod(int(s.thread) + d, 3)
		"sens": s.sens = 1 + posmod(int(s.sens) - 1 + d, 10)
		"diff": Game.s.diff = posmod(int(Game.s.diff) + d, 3)
		"full", "smooth": s[k] = not s[k]; Game.apply_display()
		_: s[k] = not s[k]
	Game.save_settings()
	Sfx.play("ui")

# --- Zeichnen --------------------------------------------------------------------------
func _list(x: float, y: float, w: float, r: Array, n := 9, step := 13) -> void:
	var tp := top()
	tp.sc = clampi(tp.sc, maxi(0, tp.i - n + 1), mini(tp.i, maxi(0, r.size() - n)))
	for j in range(tp.sc, mini(r.size(), tp.sc + n)):
		var q: Array = r[j]
		var yy: float = y + (j - tp.sc) * step
		var sel: bool = j == tp.i
		if sel: draw_rect(Rect2(x - 4, yy - 9, w + 8, 12), Color("4a3a78")); draw_rect(Rect2(x - 4, yy - 9, 2, 12), GOLD)
		var tx := 0.0
		if q.size() > 4 and Game.icons.has(q[4]) and top().s != "quests": icon(Vector2(x - 1, yy - 9), q[4], 0.75); tx = 14
		text(Vector2(x + tx, yy), Game.t(q[0]) + ((" " + q[3]) if q.size() > 3 and q[3] != "" else ""), INK if sel else Color("c8c0d8"))
		if q.size() > 2: text(Vector2(x, yy), q[2], GOLD, 10, HORIZONTAL_ALIGNMENT_RIGHT, w)
	if r.size() > n: draw_rect(Rect2(x + w + 5, y - 9 + float(tp.sc) / r.size() * n * step, 2, float(n) / r.size() * n * step), GOLD)

func _draw() -> void:
	if not open(): return
	var tp := top()
	var r := rows()
	if not tp.s in ["title", "intro", "ending"]: draw_rect(full(), Color(0.03, 0.02, 0.08, 0.62))
	match tp.s:
		"title": _title(); _list(122, 94, 76, r, 8, 10)
		"update": _update(r)
		"intro": _intro()
		"ending": _ending(tp)
		"choice":
			panel(Rect2(40, 24, 240, 118)); center(40, Game.t("choice"), GOLD); _list(56, 58, 208, r, 3, 13)
			var yy := 104.0
			for l in wrapt(Game.t(["end_a_d", "end_b_d", "not_yet_d"][tp.i]), 210): center(yy, l); yy += 11
		"turm", "turm_raus":
			panel(Rect2(40, 34, 240, 104)); center(50, Game.t("r_turm"), GOLD); _list(56, 68, 208, r, 2, 13)
			var yt := 101.0
			for l in wrapt(Game.t("turm_regel" if tp.s == "turm" else "turm_aussteigen"), 212): center(yt, l, DIM); yt += 11
		"over": center(70, Game.t("game_over"), Color("f07080"), 19); panel(Rect2(84, 92, 152, 36)); _list(94, 106, 132, r)
		"pause": panel(Rect2(96, 18, 128, 138)); center(33, Game.t("act_pause"), GOLD); _list(108, 48, 104, r, 9, 12)
		"inv": _inv(r)
		"lager": _lager()
		"map": _map()
		"stats": _stats(r)
		"quick": _quick(r)
		"quests": _quests(r)
		"shop": _shop(r)
		"controls": _controls(r)
		"credits":
			panel(Rect2(40, 40, 240, 100)); center(56, Game.t("credits"), GOLD)
			var y := 74.0
			for k in ["credits_text", "credits_font"]: for l in wrapt(Game.t(k), 220): center(y, l); y += 12
		_:
			var ti: String = {"diff": "difficulty", "shrine": "shrine_t"}.get(tp.s, tp.s)
			panel(Rect2(56, 20, 208, 140)); center(35, Game.t(ti), GOLD); _list(72, 52, 176, r, 9, 12)
			if tp.s == "diff":
				var yd := 104.0
				for l in wrapt(Game.t(["diff_0", "diff_1", "diff_2"][clampi(int(tp.i), 0, 2)]), 180): center(yd, l); yd += 12
	if msg_t > 0:
		var w := width(msg) + 16
		panel(Rect2(160 - w / 2, 156, w, 18)); center(168, msg, GOLD)
	if not tp.s in ["title", "intro", "over", "ending"] and msg_t <= 0: hint(8, 165, [["interact", "confirm"], ["dodge", "back"]] + ([["item", "drop"], ["aim", "sort"]] if tp.s == "inv" else [["item", "lager_eins"], ["cycle", "lager_seite"]] if tp.s == "lager" else []))

func _update(r: Array) -> void:
	panel(Rect2(40, 24, 240, 132)); center(40, Game.t("update"), GOLD)
	center(54, "%s %s" % [Game.t("up_deine"), Update.version()], DIM)
	var y := 72.0
	match up.stand:
		"sucht", "aktuell": center(88, Game.t("up_" + up.stand))
		"neu":
			center(68, "%s: %s" % [Game.t("up_neu"), up.info.version], GOLD); y = 82
			var n = up.info.get("neu", {}); var l = n.get(["de", "en"][int(Game.set_.lang)], []) if n is Dictionary else []
			for a in (l if l is Array else []).slice(0, 4): for z in wrapt("- " + str(a), 212).slice(0, 2): if y < 118: text(Vector2(54, y), z); y += 11
			_list(72, 128, 176, r, 2, 12)
		"laedt":
			center(80, "%s … %d %%" % [Game.t("up_laedt"), int(up.anteil * 100)])
			draw_rect(Rect2(70, 90, 180, 8), Color("140c2c")); draw_rect(Rect2(71, 91, 178 * up.anteil, 6), GOLD)
			center(116, Game.t("up_sicher"), DIM)
		_:
			for z in wrapt(Game.t("up_fertig" if up.stand == "fertig" else up.grund), 212): center(y, z); y += 11
			if up.stand == "fertig": center(y + 4, Game.t("up_sicher"), DIM)
			_list(72, 128, 176, r, 2, 12)

func _title() -> void:
	draw_rect(full(), Color(0.04, 0.03, 0.14, 0.3))
	for i in 7:
		var a := i * TAU / 7 + t * 0.12
		icon(Vector2(160, 48) + Vector2(cos(a) * 118, sin(a) * 34) - Vector2(6, 6), "seal_light" if i == 0 and Game.flag("boss_dorngar") else "star_shard", 0.75, Color(1, 1, 1, 0.45 + 0.4 * sin(t * 2 + i)))
	var w := width("ELDORIA", 56)
	for o in [Vector2(-2, 0), Vector2(2, 0), Vector2(0, -2), Vector2(0, 3), Vector2(2, 3), Vector2(-2, 3)]: draw_string(big, Vector2(roundf(160 - w / 2), 60) + o, "ELDORIA", HORIZONTAL_ALIGNMENT_LEFT, -1, 56, Color("1a1030"))
	draw_string(big, Vector2(roundf(160 - w / 2), 61), "ELDORIA", HORIZONTAL_ALIGNMENT_LEFT, -1, 56, Color("a06820"))
	draw_string(big, Vector2(roundf(160 - w / 2), 60), "ELDORIA", HORIZONTAL_ALIGNMENT_LEFT, -1, 56, Color("ffdc78"))
	center(74, Game.t("subtitle"), Color("d0e4ff"))
	panel(Rect2(94, 82, 132, 91), 0.8)
	text(Vector2(284, 175), "v" + str(ProjectSettings.get_setting("application/config/version")), DIM)

func _intro() -> void:
	draw_rect(full(), Color("070514"))
	if intro_i >= SLIDES.i.size(): return
	_slide(SLIDES.i[intro_i])
	if intro_i == 0:      # der Stern fällt
		var k := clampf((t - 0.6) / 1.5, 0, 1)
		var p := Vector2(290, 0).lerp(Vector2(96, 92), k)
		if k > 0 and k < 1:
			for i in 16: draw_circle(p + Vector2(194, -92).normalized() * i * 4, 4 - i * 0.22, Color(0.7, 0.9, 1, 0.8 - i * 0.05))
			icon(p - Vector2(8, 8), "star_shard")
		elif k >= 1:
			var u := t - 2.1
			for i in 3: draw_circle(p, 14 + 5 * i + 2 * sin(t * 4), Color(0.6, 0.88, 1, 0.22))
			icon(p - Vector2(8, 8), "star_shard")
			if u < 0.5:
				draw_arc(p, 10 + u * 160, 0, TAU, 48, Color(0.8, 0.95, 1, 1 - u * 2), 3)
				if Game.set_.flash: draw_rect(full(), Color(1, 1, 1, 0.6 - u * 1.2))
	elif intro_i == 1:
		var c := Vector2(160, 62 + sin(t * 2) * 3)
		for i in 4: draw_circle(c, 40 - i * 8, Color(0.6, 0.8, 1, 0.09))
		for i in 7: var a := i * TAU / 7 + t * 0.6; draw_circle(c + Vector2.from_angle(a) * 30, 1.5, Color(1, 0.95, 0.6, 0.5 + 0.5 * sin(t * 3 + i)))
		icon(c - Vector2(20, 20), "amulet", 2.5)
	elif intro_i == 2:      # Schattenfetzen ziehen mit
		for i in 34:
			var r := 13.0 + i * 7 % 11; draw_texture_rect(Game.tex("sprites/light"), Rect2(Vector2(fposmod(i * 47.0 - t * (20 + i % 5 * 4), 380) - 30, 106 + sin(t * 2 + i * 1.7) * 7) - Vector2(r * 1.7, r), Vector2(r * 3.4, r * 2)), false, Color(0.1, 0.02, 0.18, 0.75))
	if t > 0.8: glyph(Vector2(298, 164), "interact")

func _ending(tp: Dictionary) -> void:
	var f := full()
	draw_rect(f, Color("070514"))
	if tp.p >= SLIDES[tp.e].size():
		for i in 90: draw_rect(Rect2(f.position + Vector2(fmod(i * 97.3, f.size.x), fmod(i * 53.7 + t * 3, f.size.y)), Vector2(1, 1)), Color(1, 1, 1, 0.3 + 0.5 * absf(sin(t + i))))
		var y := 190.0 - t * 13
		for l in [["ELDORIA", 1], ["subtitle", 0], ["", 0], ["end_%s_t" % tp.e, 1], ["", 0], ["cr1", 0], ["cr2", 0], ["cr3", 0], ["credits_font", 0], ["", 0], ["", 0], ["thanks", 1]]:
			for w in wrapt(Game.t(l[0]), 260): center(y, w, GOLD if l[1] else INK, 19 if l[0] == "ELDORIA" else 10); y += 14
		return
	_slide(SLIDES[tp.e][tp.p])

func _slide(s: Array) -> void:
	var f := full()
	var m: Dictionary = Game.maps[s[0]]
	var o: Vector2 = s[1] - (f.size - Vector2(320, 180)) / 2 + Vector2(minf(t, 14) * 0.8, 0)
	draw_set_transform(f.position)
	draw_texture_rect_region(Game.tex("maps/" + s[0]), Rect2(Vector2.ZERO, f.size), Rect2(o.round(), f.size), s[2])
	var things := []      # nach Tiefe sortiert: [y, Bild, Ziel, Ausschnitt]
	for y in m.tiles.size(): for x in m.tiles[y].length():
		var c: String = m.tiles[y][x]
		if not c in "TLB": continue
		var tr: Array = m.get("trees", ["tree0", "tree1"])
		var tx := Game.tex("sprites/" + ({"L": "lamp", "B": "barrel"}.get(c, tr[(x * 7 + y * 13) % tr.size()]) as String))
		things.append([y * 16 + 15, tx, Rect2(Vector2(x * 16 + 8 - tx.get_width() / 2, y * 16 + 16 - tx.get_height()) - o.round(), tx.get_size()), Rect2(Vector2.ZERO, tx.get_size())])
	for e in m.ent: if e[0] == "house":
		var tx := Game.tex("sprites/" + e[1])
		things.append([e[3] * 16 + 47, tx, Rect2(Vector2(e[2] * 16 + 40 - tx.get_width() / 2, e[3] * 16 + 50 - tx.get_height()) - o.round(), tx.get_size()), Rect2(Vector2.ZERO, tx.get_size())])
	for q in s[3]:
		var p: Vector2 = Vector2(q[1], q[2]) + (f.size - Vector2(320, 180)) / 2
		var big_: bool = q[0] in ["CORE", "SHIP", "dog", "MORVATH"]
		var tx := Game.tex("sprites/" + (q[0].to_lower() if q[0] != "kael" else Game.kael()))
		var sz: Vector2 = Vector2(tx.get_width() / {"CORE": 3, "SHIP": 1, "dog": 2, "MORVATH": 4}[q[0]], tx.get_height()) if big_ else Vector2(32, 32)
		var fr := Vector2((1 + int(t * 8) % 8 if q[4] else 0), q[3]) if not big_ else Vector2.ZERO
		if q[4]: p.x -= minf(t, 14) * 3
		things.append([p.y + o.y, tx, Rect2((p - Vector2(sz.x / 2, sz.y)).round(), Vector2(-sz.x if q[4] else sz.x, sz.y)), Rect2(Vector2.ZERO, sz) if big_ else Rect2(fr * 32, sz)])   # Gehende laufen nach links
	things.sort_custom(func(a, b): return a[0] < b[0])
	for q in things: if q[2].abs().intersects(Rect2(Vector2.ZERO, f.size)): draw_texture_rect_region(q[1], q[2], q[3], s[2])
	draw_set_transform(Vector2.ZERO)
	draw_rect(Rect2(f.position, Vector2(f.size.x, 14)), Color("070514")); draw_rect(Rect2(f.position.x, 124, f.size.x, f.end.y - 124), Color("070514"))
	if t < 0.8: draw_rect(f, Color(0.03, 0.02, 0.08, 1 - t / 0.8))
	var y := 142.0
	for l in wrapt(Game.t(s[4]), 290): center(y, l, Color(INK, clampf(t - 0.3, 0, 1))); y += 12
	if t > 1.2: glyph(Vector2(298, 164), "interact")

func _quick(r: Array) -> void:
	var n := ceili(r.size() / 12.0)
	panel(Rect2(20, 30, 280, 30 + n * 22)); center(43, Game.t(r[top().i][0]) if r.size() > 0 else Game.t("quick"), GOLD)
	for i in r.size():
		var p := Vector2(29 + i % 12 * 22, 50 + i / 12 * 22)
		draw_rect(Rect2(p, Vector2(20, 19)), Color("3a3058")); draw_rect(Rect2(p + Vector2.ONE, Vector2(18, 17)), Color("38406c") if r[i][4] in Game.s.fav else Color("14102a"))
		icon(p + Vector2(2, 1), r[i][4])
		if Game.count(r[i][4]) > 1: text(p + Vector2(0, 18), str(Game.count(r[i][4])), INK, 10, HORIZONTAL_ALIGNMENT_RIGHT, 19)
		if i == top().i: draw_rect(Rect2(p, Vector2(20, 19)), GOLD, false, 1)

func num(v: float) -> String: return ("%.1f" % v).replace(".", "," if Game.set_.lang == 0 else ".")
func _stats(r: Array) -> void:
	panel(Rect2(20, 8, 280, 152)); center(23, "%s: %s %%" % [Game.t("st_total"), num(Game.percent())], GOLD)
	var pr := Game.progress()
	var y := 40.0
	for k in pr:
		text(Vector2(32, y), Game.t(k), Color("80e0a0") if pr[k][0] >= pr[k][1] else INK); text(Vector2(32, y), "%d/%d" % pr[k], GOLD, 10, HORIZONTAL_ALIGNMENT_RIGHT, 118); y += 12
	y = 40
	for q in [["st_time", Game.time_text(Game.s.time)], ["st_kills", str(int(Game.s.kills))], ["st_shots", num(float(Game.s.stat.get("walk", 0)) / 16000.0)], ["st_diff", Game.t(["easy", "normal", "hard"][int(Game.s.diff)]) + ("" if int(Game.s.ng) == 0 else " +%d" % Game.s.ng)]]:
		text(Vector2(164, y), Game.t(q[0]), DIM); text(Vector2(164, y), q[1], INK, 10, HORIZONTAL_ALIGNMENT_RIGHT, 124); y += 12
	var found: Array = Game.s.secret.keys()      # gefundene Geheimnisse nacheinander im Klartext
	if not found.is_empty():
		y += 6
		for l in wrapt(Game.t("s_" + str(found[int(t / 3) % found.size()])), 124): text(Vector2(164, y), l, Color("80e0a0")); y += 11
	if r.size() > 0: _list(168, 150, 116, r, 1)

func _inv(r: Array) -> void:
	var tp := top()
	panel(Rect2(12, 10, 296, 148))
	var x := 22.0
	for i in TABS.size():
		var on: bool = i == tp.get("tab", 0)
		if on: draw_rect(Rect2(x - 1, 14, 15, 14), Color("4a3a78"))
		icon(Vector2(x, 15), TABS[i][2], 0.75, Color.WHITE if on else Color(1, 1, 1, 0.45)); x += 16
	text(Vector2(x + 4, 25), Game.t(TABS[tp.get("tab", 0)][0]), GOLD)
	glyph(Vector2(286 - width(Controls.glyph("cycle")), 16), "cycle")
	var row0 := maxi(0, tp.i / 8 - 2)
	for i in range(row0 * 8, row0 * 8 + 24):
		var p := Vector2(22 + i % 8 * 22, 32 + (i / 8 - row0) * 22)
		draw_rect(Rect2(p, Vector2(20, 19)), Color("3a3058")); draw_rect(Rect2(p + Vector2.ONE, Vector2(18, 18)), Color("14102a"))
		if i < r.size():
			var k: String = r[i][4]
			if Game.equipped(k): draw_rect(Rect2(p + Vector2.ONE, Vector2(18, 18)), Color("38406c"))
			icon(p + Vector2(2, 2), k)
			if Game.trage(k) > 1: text(p + Vector2(0, 19), str(Game.trage(k)), INK, 10, HORIZONTAL_ALIGNMENT_RIGHT, 19)
		if i == tp.i and r.size() > 0: draw_rect(Rect2(p, Vector2(20, 19)), GOLD, false, 1)
	_balken(199.5, 32, 64, row0, 3, (r.size() + 7) / 8)
	panel(Rect2(204, 30, 96, 68))
	var st := [["damage", str(int(Game.weapons[Game.s.weapon].damage)) if Game.s.weapon != "" else "-"], ["time", Game.time_text(Game.s.time)]]
	draw_texture_rect_region(Game.tex("sprites/" + Game.kael()), Rect2(207, 32, 40, 50), Rect2((1 + int(t * 8) % 8) * 32 + 3.5, 0, 25, 31.2))
	text(Vector2(248, 46), "HP %d/%d" % [Game.s.hp, Game.s.max_hp], Color("ff9098")); text(Vector2(248, 57), "MP %d" % Game.s.max_mp, Color("90c0ff"))
	icon(Vector2(246, 60), "coin", 0.75); text(Vector2(259, 70), str(int(Game.s.coins)))
	icon(Vector2(209, 82), "sword", 0.75); text(Vector2(223, 92), str(int(st[0][1]) + int(Game.gear("atk")) + 2 * int(Game.s.inv.has("whet1"))), INK); icon(Vector2(246, 82), "shield", 0.75); text(Vector2(260, 92), "%d%%" % roundi(Game.gear("def") * 100), INK)
	if r.size() > 0:
		var k: String = r[tp.i][4]
		var it: Dictionary = Game.items[k]
		text(Vector2(22, 114), Game.t("i_" + k), RAR[int(it.rarity)]); text(Vector2(22, 114), Game.t("rarity_%d" % it.rarity), DIM, 10, HORIZONTAL_ALIGNMENT_RIGHT, 274)
		var y := 127.0
		for l in wrapt(Game.t("id_" + k), 270): text(Vector2(22, y), l); y += 11
		if Game.equipped(k): text(Vector2(22, 151), Game.t("equipped"), GOLD)

## Balken am Rand: zeigt, dass es ober- oder unterhalb weitergeht
func _balken(x: float, y: float, h: float, ab: int, sicht: int, alle: int) -> void:
	if alle <= sicht: return
	draw_rect(Rect2(x, y, 3, h), Color("14102a")); draw_rect(Rect2(x, y + h * ab / alle, 3, h * sicht / alle), GOLD)
	if ab + sicht < alle and fmod(t, 1.0) < 0.6: draw_colored_polygon(PackedVector2Array([Vector2(x - 1, y + h + 1), Vector2(x + 4, y + h + 1), Vector2(x + 1.5, y + h + 4)]), GOLD)

func _lager() -> void:
	var tp := top(); var an: int = tp.get("seite", 0)
	panel(Rect2(10, 8, 300, 150)); var wahl := ""
	for s in 2:
		var r := _lager_reihe(s); var x0 := 20.0 + s * 146; var i0: int = clampi(tp.i, 0, maxi(0, r.size() - 1)) if s == an else 0
		text(Vector2(x0, 21), Game.t("lager_" + str(s)), GOLD if s == an else DIM)
		var ab := maxi(0, i0 / LS - 3)
		if s != an: ab = mini(int(tp.get("ab%d" % s, 0)), maxi(0, (r.size() + LS - 1) / LS - 4))
		tp["ab%d" % s] = ab
		for i in range(ab * LS, ab * LS + 4 * LS):
			var p := Vector2(x0 + i % LS * 21, 26 + (i / LS - ab) * 21)
			draw_rect(Rect2(p, Vector2(20, 19)), Color("3a3058") if s == an else Color("2a2440")); draw_rect(Rect2(p + Vector2.ONE, Vector2(18, 18)), Color("14102a"))
			if i < r.size():
				var k: String = r[i][4]; var z: int = Game.trage(k) if s == 0 else int(Game.s.lager[k])
				if s == 0 and Game.equipped(k): draw_rect(Rect2(p + Vector2.ONE, Vector2(18, 18)), Color("38406c"))
				icon(p + Vector2(2, 2), k)
				if z > 1: text(p + Vector2(0, 19), str(z), INK, 10, HORIZONTAL_ALIGNMENT_RIGHT, 19)
				if s == an and i == i0: wahl = k
			if s == an and i == i0: draw_rect(Rect2(p, Vector2(20, 19)), GOLD, false, 1)
		_balken(x0 + 127.5, 26, 82, ab, 4, (r.size() + LS - 1) / LS)
	if wahl == "": text(Vector2(20, 125), Game.t("lager_leer"), DIM); return
	text(Vector2(20, 123), Game.t("i_" + wahl), RAR[int(Game.items[wahl].rarity)])
	if an == 0 and Game.equipped(wahl): text(Vector2(20, 123), Game.t("equipped"), GOLD, 10, HORIZONTAL_ALIGNMENT_RIGHT, 280)
	var y := 135.0
	for l in wrapt(Game.t("id_" + wahl), 278).slice(0, 2): text(Vector2(20, y), l); y += 11

func _quests(r: Array) -> void:
	panel(Rect2(20, 12, 280, 146)); center(27, Game.t("quests"), GOLD)
	_list(32, 44, 110, r, 8)
	if r.size() > 0:
		var k: String = r[top().i][4]
		var dn := Game.quest(k) == "done"
		text(Vector2(160, 44), Game.t("done" if dn else "active"), Color("80e0a0") if dn else GOLD)
		if dn and Game.lang.has("rec_" + k):
			var y := 58.0
			for l in wrapt(Game.t("rec_" + k), 128): text(Vector2(160, y), l, DIM); y += 11
		if not dn:
			var y := 58.0
			var g: Dictionary = Game.goal() if k.begins_with("main") else {}
			for l in wrapt(Game.t(g.get("t", "q_%s_%s" % [k, Game.quest(k)])), 128): text(Vector2(160, y), l); y += 11
			var nd: Dictionary = Game.quests[k].get("need", {})
			for q in nd: icon(Vector2(158, y - 4), q, 0.75); text(Vector2(174, y + 5), "%d/%d" % [mini(int(nd[q]), Game.count(q)), nd[q]], GOLD)
			if k == "wager": text(Vector2(160, y + 4), "%d/6" % mini(6, int(Game.s.kills) - int(Game.s.marks.get("wager_kills", 0))), GOLD)

func _shop(r: Array) -> void:
	var tp := top()
	var sh: Dictionary = Game.shops[tp.id]
	panel(Rect2(24, 12, 272, 146))
	text(Vector2(36, 27), Game.t(sh.title) + ("" if not sh.sell else "  –  " + Game.t("sell" if tp.get("sell", false) else "buy")), GOLD)
	if sh.sell: var w := glyph(Vector2(170, 18), "cycle"); text(Vector2(174 + w, 27), Game.t("buy" if tp.get("sell", false) else "sell"), DIM)
	icon(Vector2(250, 17), "coin", 0.75); text(Vector2(263, 27), str(int(Game.s.coins)))
	_list(36, 45, 150, r, 7)
	if r.size() == 0: return
	tp.i = mini(tp.i, r.size() - 1)
	var k: String = r[tp.i][4]
	icon(Vector2(230, 34), k, 2)
	var y := 78.0
	for l in wrapt(Game.t("id_" + k), 88): text(Vector2(204, y), l); y += 11
	text(Vector2(204, y + 2), "%d/%d" % [Game.count(k), Game.cap(k)], DIM)
	if not tp.get("sell", false):
		var x := 204.0
		var need: Dictionary = sh.rows[int(r[tp.i][1].split(":")[1])].need
		for q in need: icon(Vector2(x, 128), q, 0.75); text(Vector2(x + 14, 138), "%d/%d" % [Game.count(q), need[q]], INK if Game.count(q) >= need[q] else Color("f07080")); x += 40

func _controls(r: Array) -> void:
	panel(Rect2(30, 8, 260, 150)); center(22, Game.t("controls") if Controls.capture == "" else Game.t("press_new"), GOLD)
	var tp := top()
	tp.sc = clampi(tp.sc, maxi(0, tp.i - 8), mini(tp.i, maxi(0, r.size() - 9)))
	for j in range(tp.sc, mini(r.size(), tp.sc + 9)):
		var y: float = 38 + (j - tp.sc) * 13
		if j == tp.i: draw_rect(Rect2(38, y - 9, 244, 12), Color("4a3a78") if Controls.capture == "" else Color("78503a"))
		text(Vector2(44, y), Game.t(r[j][0]))
		if j < Controls.REBIND.size(): glyph(Vector2(150, y - 10), Controls.REBIND[j], 0); glyph(Vector2(220, y - 10), Controls.REBIND[j], 1)

func _map() -> void:
	panel(Rect2(12, 10, 296, 148))
	var cur: String = Game.s.map
	center(22, Game.t(Game.area()), GOLD)
	if Game.maps[cur].has("doors"): _dungeon_map(cur)
	else: _world_map(cur)

func _dungeon_map(cur: String) -> void:
	var full := Game.count("dmap") > 0
	var comp := Game.count("compass") > 0
	for k in Game.maps:
		var m: Dictionary = Game.maps[k]
		if not m.has("cell") or m.area != Game.area(): continue
		var seen: bool = Game.s.visited.has(k)
		if not seen and not full: continue
		var q := Rect2(60 + m.cell[0] * 42, 32 + m.cell[1] * 24, 36, 19)
		for d in m.doors: if d in ["n", "e"]: draw_rect(Rect2(q.get_center() + Vector2(-2, -13), Vector2(4, 5)) if d == "n" else Rect2(q.end.x, q.get_center().y - 2, 6, 4), Color("8070b0"))
		draw_rect(q, Color("0c0a18")); draw_rect(q.grow(-1), Color("5868a0") if seen else Color("38344c"))
		if k == cur and fmod(t, 0.8) < 0.5: draw_rect(q.grow(-1), Color("f8f0c0"), false, 1); draw_texture_rect_region(Game.tex("sprites/kael"), Rect2(q.get_center() - Vector2(6, 6), Vector2(12, 11)), Rect2(6.5, 0, 19, 17.4))
		if comp:
			var c := 0
			for e in m.ent: if e[0] == "chest" and not Game.flag("chest_" + e[1]): c += 1
			for i in c: draw_rect(Rect2(q.position + Vector2(3 + i * 5, 3), Vector2(4, 3)), GOLD)
			for e in m.ent: if e[0] == "boss" and not Game.flag("boss_" + e[1]): draw_circle(q.get_center(), 4, Color("e04058")); draw_rect(Rect2(q.get_center() - Vector2(1, 2), Vector2(2, 4)), Color("fff0c0"))
	var y := 34
	for k in ["dmap", "compass", "big_key"]: icon(Vector2(268, y), k, 1, Color(1, 1, 1, 1.0 if Game.count(k) > 0 else 0.2)); y += 20

func _world_map(cur: String) -> void:
	for k in Game.maps:      # Wege zwischen den Gebieten
		var a: Dictionary = Game.maps[k]
		if a.has("wpos") and Game.s.visited.has(k): for d in a.get("exits", {}): var z: Dictionary = Game.maps[a.exits[d][0]]; draw_line(Vector2(a.wpos[0] + 14, a.wpos[1] + 9), Vector2(z.wpos[0] + 14, z.wpos[1] + 9), Color("8a6c44"), 2)
	for k in Game.maps:
		var m: Dictionary = Game.maps[k]
		if not m.has("wpos"): continue
		var h: int = m.tiles.size()
		var sc := minf(0.6, 20.0 / h)   # Pixel je Kachel
		var r := Rect2(Vector2(m.wpos[0], m.wpos[1]), (Vector2(m.tiles[0].length(), h) * sc).round())
		draw_rect(r.grow(2), Color("6a5030")); draw_rect(r.grow(1), Color("0c0a18"))
		if not Game.s.visited.has(k):
			draw_rect(r, Color("201a38")); text(r.position + Vector2(0, r.size.y / 2 + 4), "?", DIM, 10, HORIZONTAL_ALIGNMENT_CENTER, r.size.x)
			continue
		draw_texture_rect(Game.klein("maps/" + k), r, false)
		for yy in h: for xx in m.tiles[yy].length(): if m.tiles[yy][xx] == "T": draw_rect(Rect2((r.position + Vector2(xx, yy) * sc).floor(), Vector2(1, 1)), Color({"snow": "6c98a8", "ash": "2c2028", "desert": "b88448", "sky": "3c8450", "mystic": "4c50a8", "coast": "3c7c48", "void": "4c3468"}.get(m.theme, "245c3c")))
		for e in m.ent:
			var p: Vector2 = r.position + Vector2(e[2], e[3]) * sc
			if e[0] == "house": draw_rect(Rect2(p, Vector2(3, 2)), Color("b05840"))
			if e[0] == "dig" and Game.flag("pick_map" + e[1].substr(3)) and not Game.flag(e[1]): draw_line(p - Vector2(3, 3), p + Vector2(3, 3), Color("ff4050"), 2); draw_line(p + Vector2(3, -3), p + Vector2(-3, 3), Color("ff4050"), 2)
			if e[0] == "cave": draw_circle(p + Vector2(0, 1), 1.5, Color("ffc850"))
			if e[0] == "shrine": draw_circle(p + Vector2(1, 1), 1.5, Color("a0f0ff"))
		for w in m.get("warp", {}): var p: PackedStringArray = w.split(","); icon(r.position + Vector2(int(p[0]), int(p[1])) * sc - Vector2(3, 4), "seal_light", 0.4)
		if k == cur and fmod(t, 0.7) < 0.45: draw_circle(r.position + Vector2(Game.s.pos[0], Game.s.pos[1]) / 16 * sc, 2.5, Color("f04050")); draw_circle(r.position + Vector2(Game.s.pos[0], Game.s.pos[1]) / 16 * sc, 1.2, Color.WHITE)
	var g := Game.goal()
	if g.get("map", "") != "": g = {"map": Game.aussen(g.map)}
	if g.get("map", "") != "" and Game.maps[g.map].has("wpos"):
		var q := Vector2(Game.maps[g.map].wpos[0] + 14, Game.maps[g.map].wpos[1] - 5 + 2 * sin(t * 5))
		draw_colored_polygon(PackedVector2Array([q + Vector2(-5, -5), q + Vector2(5, -5), q + Vector2(0, 3)]), Color("0c0a18")); draw_colored_polygon(PackedVector2Array([q + Vector2(-3, -4), q + Vector2(3, -4), q + Vector2(0, 1)]), GOLD)
