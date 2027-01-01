extends Node2D
## Ablauf: Titel, Spiel, Überblendungen, Menüs. Alles läuft über step(), auch in den Tests.
var world: World
var hud: Hud
var dialog: Dialog
var menu: Menu
var fishing: Fishing
var fade: ColorRect
var playing := false
var fade_t := 0.0
var fade_dir := 0            # 1 = abdunkeln, -1 = aufhellen
var fade_cb := Callable()
var fade_len := 0.16
var auto_step := true
var tt := 0.0
var over_t := -1.0

func _ready() -> void:
	RenderingServer.set_default_clear_color(Color("070514"))
	Update.aufraeumen()
	world = World.new(); add_child(world)
	var l := CanvasLayer.new(); l.layer = 2; add_child(l)
	hud = Hud.new(); hud.world = world; l.add_child(hud)
	dialog = Dialog.new(); dialog.visible = false; l.add_child(dialog)
	menu = Menu.new(); l.add_child(menu)
	fishing = Fishing.new(); fishing.visible = false; l.add_child(fishing)
	fishing.finished.connect(_fished)
	fade = ColorRect.new(); fade.color = Color(0.02, 0.01, 0.06, 0); fade.size = Vector2(320, 180); fade.mouse_filter = Control.MOUSE_FILTER_IGNORE; l.add_child(fade)
	world.leave.connect(_leave)
	world.talk.connect(func(n, a, b): dialog.start(n, a, b))
	world.dark_left.connect(keep_dark)
	world.quick.connect(func(): if not Game.usable().is_empty(): menu.push("quick"))
	world.tip.connect(func(k): hud.tip = Game.t(k); hud.tip_t = 7.0)
	world.bark.connect(func(n, k): hud.bark = [n, k, 5.5])
	world.goal.connect(func(k): if playing: hud.goal = [k, 6.0])
	world.died.connect(func(): over_t = 1.8)
	dialog.finished.connect(_after_talk)
	menu.command.connect(_cmd)
	title()
	if DisplayServer.get_name() != "headless": Game.vorladen()
	var a := OS.get_cmdline_user_args()
	if Array(a).any(func(x): return x.begins_with("--o") or x in ["--q", "--hang", "--lade", "--ton", "--fuss", "--neu", "--reise", "--bilder", "--s", "--atlas", "--trailer"]) or a.has("--test") or a.has("--shots") or a.has("--shots2") or a.has("--shots3") or a.has("--k2") or a.has("--k3") or a.has("--k4") or a.has("--k5") or a.has("--k6") or a.has("--k7") or a.has("--k8") or a.has("--muster") or a.has("--film") or a.has("--glatt") or a.has("--bot"):
		auto_step = false
		add_child(load("res://tests/runner.gd").new())

func title() -> void:
	playing = false
	world.replay = ""
	hud.visible = false
	Protokoll.schluss()
	# Nächtliches Hainfurt als Kulisse
	Game.new_state()
	Game.s.clock = 22.0
	world.load_map("hainfurt", Vector2(280, 200))
	world.player.visible = false
	world.weather.visible = false
	Game.new_state()
	menu.close(); menu.in_game = false; menu.push("title")
	Sfx.music("title"); Sfx.ambience("")

func _notification(was: int) -> void: if was == NOTIFICATION_WM_CLOSE_REQUEST: Protokoll.schluss()
func _physics_process(dt: float) -> void: if auto_step: step(dt)

func step(dt: float) -> void:
	Controls.poll(dt)
	Game.apply_view()
	_layout()
	tt += dt
	if not playing: world.position = Vector2((Game.view.x - 576) / 2 + sin(tt * 0.07) * maxf(0, (576 - Game.view.x) / 2 - 8), (Game.view.y - 400) / 2 + cos(tt * 0.05) * maxf(0, (400 - Game.view.y) / 2 - 8)).round()
	if fade_dir != 0:
		if fresh > 0: fresh -= 1
		else: fade_t += minf(dt, 0.034) * fade_dir / fade_len
		fade.color.a = clampf(fade_t, 0, 1)
		if fade_dir > 0 and fade_t >= 1: fade_dir = -1; fade_len = maxf(0.28, fade_len); fresh = 2; fade_cb.call(); fade.color.a = 1.0
		elif fade_dir < 0 and fade_t <= 0: fade_dir = 0
		if fade_dir > 0: return
	elif hold > 0:      # Szene endete dunkel, ohne die Karte zu wechseln: weich aufblenden
		fade.color.a = hold; hold = maxf(0, hold - minf(dt, 0.034) / 0.7)
		if hold <= 0: fade.color.a = 0
	if playing: hud.tick(dt)
	if over_t >= 0:
		over_t -= dt
		if over_t < 0: menu.push("over")
	if world.cine and Controls.just("pause"): dialog.open = false; dialog.visible = false; world.cine.skip(); return
	if dialog.open:
		dialog.tick(dt)
		if world.cine: world.cine_breathe(dt)
		return
	if menu.open(): menu.tick(dt); return
	if fishing.open: fishing.tick(dt); return
	if not playing: return
	if world.cine: world.cine_tick(dt); return
	if over_t < 0 and world.player.state != Player.S.DEAD:
		if Controls.just("pause"): menu.push("pause"); return
		if Controls.just("inventory"): menu.push("inv"); return
		if Controls.just("map"): menu.push("map"); return
	world.tick(dt)
	Protokoll.tick(get_process_delta_time(), world.goal_seen)

## Ein Bildwechsel beginnt dort, wo das Schwarz schon ist
var hold := 0.0
var fresh := 0            # Bilder nach dem Laden: Zeit nicht weiterlaufen lassen, sonst springt die Blende
func keep_dark(a: float) -> void: hold = a; if a > 0: fade.color.a = maxf(fade.color.a, a)

func _layout() -> void:
	var o := ((Game.view - Vector2(320, 180)) / 2).floor()
	menu.position = o
	fishing.position = o
	dialog.position = Vector2(o.x, Game.view.y - 180)
	fade.size = Game.view

func do_fade(cb: Callable, len_ := 0.16) -> void:
	if fade_dir > 0: return
	fade_len = len_
	fade_dir = 1; fade_t = hold; hold = 0; fade.color.a = fade_t; fade_cb = cb

func _leave(m: String, pos: Vector2, dir: Vector2) -> void:
	do_fade(_arrive.bind(m, pos, dir))

func _von_leiter(p: Prop) -> void: if is_instance_valid(p): world.player.ankommen(p)
func _arrive(m: String, pos: Vector2, dir: Vector2) -> void:
	enter(m, pos, dir)
	if Player.von_leiter:      # aus einer Luke oder von einer Leiter: dort weiterklettern
		Player.von_leiter = false
		for p in world.props: if p.type == "leiter" and p.position.distance_to(pos) < 30: _von_leiter.call_deferred(p); break
	if Andenken.bereit(world): world.play_scene("andenken", Andenken.befehle())
	elif m == "hainfurt" and Game.flag("pro_done") and world.cine == null and not Game.andenken_offen().is_empty(): world.bark.emit("mira_z", "an_ruf")
	if not Game.maps[m].has("waves") and world.replay == "": Game.save_game()   # in der Arena nie speichern, sonst säße man fest

func enter(m: String, pos: Vector2, dir := Vector2.DOWN) -> void:
	playing = true
	over_t = -1.0
	world.visible = true
	hud.visible = true
	menu.close()
	menu.in_game = true
	Protokoll.ort(m)
	world.load_map(m, pos)
	world.player.face = dir
	hud.bark = []
	world.story.dark_start()
	hud.show_area(Game.maps[m].area)
	if world.arena and world.boss:
		Protokoll.kampf(world.boss.id)
		hud.ghost_hp = world.boss.hp
		dialog.start("", ["intro_" + world.boss.id], [])
		Sfx.play("roar")
		Sfx.music(Game.maps[m].get("mini_music", "boss") if world.boss is Enemy else Game.maps[m].get("boss_music", "boss"))

func _cmd(c: String, a: int) -> void:
	if c.begins_with("end:"):
		menu.close(); menu.push("ending", {"e": c.substr(4), "p": 0}); Sfx.music("ending"); Sfx.ambience("")
		return
	if c.begins_with("ending_done:"):      # die Welt bleibt danach offen, das zweite Ende auch
		var e := c.substr(12)
		Game.s.flags.erase("end_a"); Game.s.flags.erase("end_b")
		Game.set_flag("end_" + e); Game.set_flag("seen_" + e)
		Game.set_quest("main8", "done")
		Game.s.clock = 9.0; Game.s.hp = Game.s.max_hp
		do_fade(func(): enter("hainfurt", Vector2(7 * 16, 10 * 16)); Game.save_game(); Game.toast.emit(Game.t("after_end")), 1.1)
		return
	if c.begins_with("turm:"): _turm(c.substr(5)); return
	if c.begins_with("replay:"):      # Spiegel der Erinnerung
		var b := c.substr(7)
		menu.close()
		Game.s.marks["mx"] = int(world.player.position.x / 16); Game.s.marks["my"] = int(world.player.position.y / 16); Game.save_game()
		for k in Game.maps: for e in Game.maps[k].ent: if e[0] == "boss" and e[1] == b:
			world.replay = b; Game.s.hp = Game.s.max_hp; Game.s.mp = float(Game.s.max_mp)
			_leave(k, Vector2(Game.maps[k].start[0] * 16 + 8, Game.maps[k].start[1] * 16 + 12), Vector2.UP)
		return
	if c.begins_with("travel:"):
		var k := c.substr(7)
		for e in Game.maps[k].ent: if e[0] == "shrine": _leave(k, Vector2(e[2] * 16 + 8, e[3] * 16 + 30), Vector2.DOWN)
		menu.close()
		return
	match c:
		"ngplus":
			Game.new_game_plus(); menu.close()
			do_fade(func(): enter("hainfurt", Vector2(Game.s.pos[0], Game.s.pos[1])); Game.save_game(); Game.toast.emit(Game.t("ng_start")))
		"new":
			Game.new_state(); Game.s.flags.erase("pro_done")
			Game.s.diff = a % 10
			Game.slot = a / 10
			menu.close(); menu.intro_i = 0; menu.push("intro")
		"intro_done": do_fade(func(): Game.s.clock = 18.6; Protokoll.beginn(true); enter("haus0", Vector2(160, 100)); Game.save_game(); Game.toast.emit(Game.t("hint_controls")), 1.1)      # das letzte Bild bleibt stehen, bis es schwarz ist
		"continue": _load(Game.last_slot())
		"load": _load(a)
		"retry": _load(Game.slot)
		"to_menu": do_fade(title)
		"quit": Protokoll.schluss(); get_tree().quit()

func _load(i: int) -> void:
	world.replay = ""
	do_fade(func():
		if not Game.load_game(i): title(); return
		var pause := Time.get_unix_time_from_system() - FileAccess.get_modified_time(Game.path(i)) if FileAccess.file_exists(Game.path(i)) else 0.0
		Protokoll.beginn(false)
		Game.s.hp = maxi(int(Game.s.hp), mini(8, int(Game.s.max_hp)))
		enter(Game.s.map, Vector2(Game.s.pos[0], Game.s.pos[1]))
		if pause > PAUSE: rueckblick())

## Was bisher geschah: nach längerer Pause zwei Sätze zur Geschichte und das nächste Ziel
const PAUSE := 8 * 3600.0
func rueckblick() -> void:
	if dialog.open or world.cine or world.arena or Turm.laeuft() or not Game.flag("pro_done"): return
	var letztes := "rec_vor"
	for i in range(1, 9):
		var q := "main" if i == 1 else "main%d" % i
		if Game.quest(q) == "done": letztes = "rec_" + q
	var z := [Game.t("rec_titel") + " " + Game.t(letztes)]; var g: Dictionary = Game.goal()
	if g.has("t"): z.append(Game.t("rec_jetzt") + " " + Game.t(g.t))
	dialog.start("", z, [])

func _after_talk(acts: Array) -> void:
	for a in acts:
		if Game.act(a): continue
		var p: PackedStringArray = a.split(":")
		match p[0]:
			"shop": menu.push("shop", {"id": p[1]})
			"shrine": menu.push("shrine")
			"fish": fishing.start()
			"choice": menu.push("choice")
			"hunt": world.start_hunt()
			"mirror": menu.push("mirror")
			"lager": menu.push("lager")
			"end": _cmd(a, 0)
			"race": world.start_race()
			"scene": world.play_scene(p[1])
			"rast": _rast(p[1])
			"turm": _turm(p[1])
			"weg": if is_instance_valid(world.weg_): world.weg_.nach(p[1])
			"heim": do_fade(func(): enter(heim[0], heim[1], heim[2]); Game.save_game(), 0.4)
			"defend": world.story.start_fight(p[1])
			"goto": _leave(p[1], Vector2(int(p[2]) * 16 + 8, int(p[3]) * 16 + 12), Vector2.UP if p.size() < 5 else Puppet.DIR[p[4]])
			"portal": var d: Array = Game.maps[world.id].portals[p[1]]; Sfx.play("magic"); _leave(d[0], Vector2(d[1] * 16 + 8, d[2] * 16 + 12), Vector2.DOWN)
			"hide": world.remove_npc(p[1])
			"victory": world.player.hold_up(p[1]); Sfx.music(world.musik()); Game.save_game()
			"ending": Game.toast.emit(Game.t(p[1])); Game.save_game()
	world.refresh(); world.sync_mate(); world.talking = null
	# Nach Quest- und Geschenkgesprächen sofort sichern (nicht in der Arena)
	if acts.any(func(a): return a.begins_with("quest:") or a.begins_with("give:")) and not world.m.has("waves"): Game.save_game()
	if acts.has("give:sword:1"): Sfx.jingle("j_item")

## Sternenturm: Tor, Aufstieg, Ausstieg
const TOR := Vector2(20 * 16 + 8, 5 * 16 + 14)
func _turm(was: String) -> void:
	match was:
		"tor", "frage": menu.push("turm" if was == "tor" else "turm_raus")
		"start", "hoch":
			menu.close(); var z: Array = Turm.start() if was == "start" else Turm.weiter(); Sfx.play("magic")
			world.replay = z[1]; var o: Array = Game.maps[z[0]].start
			_leave(z[0], Vector2(o[0] * 16 + (8 if z[1] != "" else 0), o[1] * 16 + 12), Vector2.UP)
		"aus":
			menu.close(); var x := Turm.ende(); world.replay = ""; fade_dir = 0
			do_fade(func(): enter("hainfurt", TOR, Vector2.DOWN); Game.save_game(); dialog.start("", ["turm_ende", x], []), 0.6)

## Rast: hinein ins Haus, kleine Szene, danach zurück an dieselbe Stelle
var heim := []
func _rast(wirt: String) -> void:
	if wirt != "" and Game.check("fit"): return
	heim = [world.id, world.player.position, world.player.face]
	do_fade(func():
		var o: Array = Rast.ORT[wirt]; var nacht := Game.is_night()
		if wirt == "" or nacht and not o[3].is_empty(): world.rast()
		enter(o[0], Vector2(9 * 16 + 8, 7 * 16 + 12), Vector2.UP); hud.area_t = 0.0
		for q in world.props: if q.type == "npc" and q.key == wirt: q.visible = false
		world.play_scene("rast", Rast.befehle(wirt, nacht)), 0.5)

func _fished(success: bool) -> void:
	if not success: Game.toast.emit(Game.t("fish_lost")); return
	Game.stat("fish")
	var c := 40 if randf() < (0.35 if Game.count("gold_rod") > 0 else 0.15) else 10      # selten ein Prachtfisch
	Game.give("coin", c); Game.toast.emit(Game.t("fish_sold") % c); world.player.hold_up("coin")
