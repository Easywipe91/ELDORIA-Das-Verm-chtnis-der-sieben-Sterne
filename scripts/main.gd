extends Node2D
## Ablauf: Titel, Spiel, Überblendungen, Menüs. Alles läuft über step(), auch in den Tests.
var world: World
var hud: Hud
var dialog: Dialog
var menu: Menu
var fade: ColorRect
var playing := false
var fade_t := 0.0
var fade_dir := 0            # 1 = abdunkeln, -1 = aufhellen
var fade_cb := Callable()
var auto_step := true
var tt := 0.0
var over_t := -1.0

func _ready() -> void:
	RenderingServer.set_default_clear_color(Color("070514"))
	world = World.new(); add_child(world)
	var l := CanvasLayer.new(); l.layer = 2; add_child(l)
	hud = Hud.new(); hud.world = world; l.add_child(hud)
	dialog = Dialog.new(); dialog.visible = false; l.add_child(dialog)
	menu = Menu.new(); l.add_child(menu)
	fade = ColorRect.new(); fade.color = Color(0.02, 0.01, 0.06, 0); fade.size = Vector2(320, 180); fade.mouse_filter = Control.MOUSE_FILTER_IGNORE; l.add_child(fade)
	world.leave.connect(_leave)
	world.talk.connect(func(n, a, b): dialog.start(n, a, b))
	world.died.connect(func(): over_t = 1.8)
	dialog.finished.connect(_after_talk)
	menu.command.connect(_cmd)
	title()
	var a := OS.get_cmdline_user_args()
	if a.has("--test") or a.has("--shots") or a.has("--muster") or a.has("--bot"):
		auto_step = false
		add_child(load("res://tests/runner.gd").new())

func title() -> void:
	playing = false
	hud.visible = false
	# Nächtliches Hainfurt als Kulisse
	Game.new_state()
	Game.s.clock = 22.0
	world.load_map("hainfurt", Vector2(280, 200))
	world.player.visible = false
	world.weather.visible = false
	Game.new_state()
	menu.close(); menu.in_game = false; menu.push("title")
	Sfx.music("title"); Sfx.ambience("")

func _physics_process(dt: float) -> void: if auto_step: step(dt)

func step(dt: float) -> void:
	Controls.poll(dt)
	tt += dt
	if not playing: world.position = Vector2(-128 + sin(tt * 0.07) * 110, -105 + cos(tt * 0.05) * 90).round()
	if fade_dir != 0:
		fade_t += dt * fade_dir / 0.16
		fade.color.a = clampf(fade_t, 0, 1)
		if fade_dir > 0 and fade_t >= 1: fade_dir = -1; fade_cb.call()
		elif fade_dir < 0 and fade_t <= 0: fade_dir = 0
		if fade_dir > 0: return
	if playing: hud.tick(dt)
	if over_t >= 0:
		over_t -= dt
		if over_t < 0: menu.push("over")
	if dialog.open: dialog.tick(dt); return
	if menu.open(): menu.tick(dt); return
	if not playing: return
	if over_t < 0 and world.player.state != Player.S.DEAD:
		if Controls.just("pause"): menu.push("pause"); return
		if Controls.just("inventory"): menu.push("inv"); return
		if Controls.just("map"): menu.push("map"); return
	world.tick(dt)

func do_fade(cb: Callable) -> void:
	if fade_dir > 0: return
	fade_dir = 1; fade_t = 0; fade_cb = cb

func _leave(m: String, pos: Vector2, dir: Vector2) -> void:
	do_fade(func(): enter(m, pos, dir); Game.save_game())

func enter(m: String, pos: Vector2, dir := Vector2.DOWN) -> void:
	playing = true
	over_t = -1.0
	world.visible = true
	hud.visible = true
	menu.close()
	menu.in_game = true
	world.load_map(m, pos)
	world.player.face = dir
	hud.show_area(Game.maps[m].area)
	if world.arena:
		var b := world.boss is Dorngar
		hud.ghost_hp = world.boss.hp
		dialog.start("", ["boss_intro" if b else "mini_intro"], [])
		Sfx.play("roar")
		Sfx.music("boss")

func _cmd(c: String, a: int) -> void:
	match c:
		"new":
			Game.new_state()
			Game.s.diff = a % 10
			Game.slot = a / 10
			menu.close(); menu.intro_i = 0; menu.push("intro")
		"intro_done": do_fade(func(): enter("hainfurt", Vector2(Game.s.pos[0], Game.s.pos[1])); Game.save_game(); Game.toast.emit(Game.t("hint_controls")))
		"continue": _load(Game.last_slot())
		"load": _load(a)
		"retry": _load(Game.slot)
		"to_menu": do_fade(title)
		"quit": get_tree().quit()

func _load(i: int) -> void:
	do_fade(func():
		if not Game.load_game(i): title(); return
		Game.s.hp = maxi(int(Game.s.hp), mini(8, int(Game.s.max_hp)))
		enter(Game.s.map, Vector2(Game.s.pos[0], Game.s.pos[1])))

func _after_talk(acts: Array) -> void:
	for a in acts:
		if Game.act(a): continue
		var p: PackedStringArray = a.split(":")
		match p[0]:
			"shop": menu.push("shop", {"id": p[1]})
			"save": menu.push("save", {"i": Game.slot - 1})
			"hide": world.remove_npc("dog")
			"victory": world.player.hold_up("seal_light"); Sfx.music("temple"); Game.save_game()
			"ending": menu.push("credits"); Game.toast.emit(Game.t("end_title")); Game.save_game()
	if acts.has("give:sword:1"): Sfx.jingle("j_item")
