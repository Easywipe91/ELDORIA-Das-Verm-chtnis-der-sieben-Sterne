class_name Hud extends UiBase
var world: World
var toasts := []
var area := ""
var area_t := 0.0
var ghost_hp := 0.0

var tip := ""                # Hilfe im Bosskampf
var tip_t := 0.0
var bark := []               # Zwischenruf: [wer, Text, Restzeit]
var goal := []               # neues Ziel: [Text, Restzeit]
var part := ""               # "left" und "item" sind eigene Knoten, damit sie einzeln durchscheinen können
var parts: Array[Hud] = []

func _ready() -> void:
	if part != "": return
	for k in ["left", "item"]: var h := Hud.new(); h.part = k; h.world = world; parts.append(h); add_child(h)
	Game.toast.connect(func(x): toasts.append([x, 2.6]); if toasts.size() > 4: toasts.pop_front())
func show_area(a: String) -> void: if a != area: area = a; area_t = 2.6

func tick(dt: float) -> void:
	for x in toasts: x[1] -= dt
	toasts = toasts.filter(func(x): return x[1] > 0)
	area_t = maxf(0, area_t - dt)
	tip_t = maxf(0, tip_t - dt) if world.arena else 0.0
	if not bark.is_empty(): bark[2] -= dt; if bark[2] <= 0: bark = []
	if not goal.is_empty() and not world.cine: goal[1] -= dt; if goal[1] <= 0: goal = []
	bars = move_toward(bars, 1.0 if world.cine else 0.0, minf(dt, 0.05) * 3.5)      # Filmbalken fahren ein und aus
	for h in parts: h.visible = world.cine == null and bars < 0.5; h.modulate.a = 1 - bars * 2
	if world.boss: ghost_hp = lerpf(ghost_hp, world.boss.hp, dt * 4)
	queue_redraw()
	for h in parts: h.world = world; h.queue_redraw(); h.modulate.a = move_toward(h.modulate.a, 0.28 if _covers(h.part) else 1.0, dt * 5)

## Liegt unter diesem Teil der Anzeige gerade etwas Wichtiges?
func _covers(k: String) -> bool:
	var pad := maxf(0, floorf((Game.view.x - 460) / 2))
	var r := Rect2(pad, 0, 100 if Game.s.max_hp > 14 else 74, 36) if k == "left" else Rect2(Game.view.x - pad - 44, 0, 44, 36)
	return world.watched.any(func(w): return r.intersects(Rect2(w + world.position - Vector2(8, 18), Vector2(16, 18))))

var bars := 0.0
func _bars() -> void:
	var v := Game.view; var h := 14 * bars * (2 - bars)
	if h > 0.2: draw_rect(Rect2(0, 0, v.x, h), Color("070514")); draw_rect(Rect2(0, v.y - h, v.x, h), Color("070514"))

func _cinema() -> void:
	var c := world.cine
	var v := Game.view
	if c.star >= 0 and c.star < 2.2:      # fallender Stern
		var u := c.star / 2.2
		var p := Vector2(lerpf(v.x * 0.9, v.x * 0.42, u), lerpf(-20, v.y * 0.5, u * u))
		for i in 14: draw_circle(p + Vector2(i * 7, -i * 6.5) * (0.4 + u), 5.5 - i * 0.36, Color(0.7 + 0.02 * i, 0.9, 1, 0.8 - i * 0.055))
		draw_circle(p, 7, Color(0.8, 0.95, 1, 0.5)); draw_circle(p, 4, Color.WHITE)
	if c.black > 0: draw_rect(Rect2(Vector2.ZERO, v), Color(0.02, 0.01, 0.06, c.black))
	if c.white > 0: draw_rect(Rect2(Vector2.ZERO, v), Color(1, 1, 0.95, minf(1, c.white)))
	_bars()
	if c.herzen and c.black < 0.9:      # Herzen füllen sich mitten im Bild
		var n := int(Game.s.max_hp) / 2; var je := mini(n, 10); var x0 := roundf(v.x / 2 - je * 11 / 2.0)
		for i in n:
			var neu: float = clampf(c.heil / 0.3, 0, 1) if c.mode == "heilen" and i == int(Game.s.hp) / 2 - 1 else 0.0
			var g := 1.2 + 0.5 * neu; var m := Vector2(x0 + (i % 10) * 11 + 5.5, 30 + i / 10 * 11)
			draw_texture_rect_region(Game.tex("sprites/hearts"), Rect2(m - Vector2(4.5, 4) * g, Vector2(9, 8) * g), Rect2(clampi(int(Game.s.hp) - i * 2, 0, 2) * 9, 0, 9, 8), Color(1, 1, 1, 1 - c.black))
	var tw := width(Game.t("skip")) + width(Controls.glyph("pause")) + 14; var w := glyph(Vector2(v.x - tw, 1), "pause"); text(Vector2(v.x - tw + w + 2, 10), Game.t("skip"), DIM)

func _talkers() -> void:
	if not goal.is_empty() and world.age > 1.2 and not world.arena and not world.turm:
		var ls := wrapt(Game.t(goal[0]), 172)
		var a := minf(1, goal[1]) * minf(1, (6.0 - goal[1]) * 3)
		var h := 13 + ls.size() * 11
		draw_set_transform(Vector2(floorf((Game.view.x - 320) / 2), 0))
		draw_rect(Rect2(82, 2, 184, h), Color(0.06, 0.04, 0.14, 0.82 * a)); draw_rect(Rect2(82, 2, 184, 1), Color(GOLD, a)); draw_rect(Rect2(82, 1 + h, 184, 1), Color(GOLD, a * 0.6))
		for i in ls.size() + 1: text(Vector2(86, 12 + i * 11), Game.t("goal") if i == 0 else ls[i - 1], Color(GOLD if i == 0 else INK, a), 10, HORIZONTAL_ALIGNMENT_CENTER, 176)
	if not bark.is_empty():
		var ls := wrapt(Game.t(bark[1]), 214)
		var a := minf(1, bark[2] * 2) * minf(1, (5.5 - bark[2]) * 4)
		var h := maxf(28, 15 + ls.size() * 11)
		var y := Game.view.y - h - 8
		draw_set_transform(Vector2(floorf((Game.view.x - 320) / 2), 0))
		draw_rect(Rect2(28, y, 264, h), Color(0.06, 0.04, 0.14, 0.86 * a)); draw_rect(Rect2(28, y, 264, 1), Color(0.55, 0.45, 0.75, a))
		var dg: bool = bark[0].begins_with("dog")
		draw_texture_rect_region(Game.tex("sprites/dog" if dg else "sprites/" + Game.npcs[bark[0]].look), Rect2(32, y + 3, 28, 22) if not dg else Rect2(32, y + 7, 26, 18), Rect2(5, 0, 22, 17.3) if not dg else Rect2(0, 0, 16, 11), Color(1, 1, 1, a))
		text(Vector2(66, y + 11), Game.t("n_" + bark[0]), Color(GOLD, a))
		for i in ls.size(): text(Vector2(66, y + 22 + i * 11), ls[i], Color(INK, a))
	draw_set_transform(Vector2.ZERO)

func _left() -> void:
	var s := Game.s
	var ox := Game.view.x - 320
	var pad := maxf(0, floorf((Game.view.x - 460) / 2))
	draw_set_transform(Vector2(pad, 0))
	var row := 8 * ((int(s.max_hp) / 2 - 1) / 10)
	for i in int(s.max_hp) / 2:
		draw_texture_rect_region(Game.tex("sprites/hearts"), Rect2(5 + (i % 10) * 9, 5 + i / 10 * 8, 9, 8), Rect2(clampi(int(s.hp) - i * 2, 0, 2) * 9, 0, 9, 8))
	draw_set_transform(Vector2(pad, row))
	draw_rect(Rect2(5, 15, 52, 5), Color("0c0a18")); draw_rect(Rect2(6, 16, 50, 3), Color("2c3058"))
	draw_rect(Rect2(6, 16, roundf(50.0 * s.mp / s.max_mp), 3), Color("4c90f0")); draw_rect(Rect2(6, 16, roundf(50.0 * s.mp / s.max_mp), 1), Color("a8d8ff"))
	icon(Vector2(3, 21), "coin", 0.75); text(Vector2(16, 31), str(int(s.coins)))
	if Game.count("key") > 0: icon(Vector2(38, 21), "key", 0.75); text(Vector2(51, 31), str(Game.count("key")))
	var bx := 62
	for k in s.buff:     # laufende Nahrungswirkung
		text(Vector2(bx, 21), "%s %d" % [Game.t("buff_" + k), ceilf(s.buff[k][1])], Color("90e8a0")); bx += 50

func _item() -> void:
	var s := Game.s
	var ox := Game.view.x - 320
	var pad := maxf(0, floorf((Game.view.x - 460) / 2))
	draw_set_transform(Vector2(ox - pad, 0))
	draw_rect(Rect2(291, 4, 24, 24), Color("0c0a18")); draw_rect(Rect2(292, 5, 22, 22), Color("d0a850")); draw_rect(Rect2(293, 6, 20, 20), Color("1c1732", 0.95))
	if s.item != "":
		icon(Vector2(295, 8), s.item)
		if Game.items[s.item].stack > 1: text(Vector2(305, 26), str(Game.count(s.item)))
	glyph(Vector2(288 - maxf(0, width(Controls.glyph("item")) - 6), 22), "item")

func _draw() -> void:
	if world == null or world.player == null: return
	if part == "left": _left(); return
	if part == "item": _item(); return
	if world.cine: _cinema(); return
	_bars()
	var s := Game.s
	var ox := Game.view.x - 320
	var oy := Game.view.y - 180
	var pad := maxf(0, floorf((Game.view.x - 460) / 2))   # auf sehr breiten Monitoren zur Mitte rücken
	if Game.set_.fps: text(Vector2(0, Game.view.y - 4), "%d FPS" % Engine.get_frames_per_second(), GOLD, 10, HORIZONTAL_ALIGNMENT_RIGHT, Game.view.x - 4)
	draw_set_transform(Vector2(floorf(ox / 2), 0))
	if world.fire_t > 0 and not world.solved: center(40, "%d" % ceilf(world.fire_t), Color("ff9850"), 19)
	if not world.race.is_empty():
		center(38, "%.1f" % world.race.t, GOLD, 19)
		center(50, "%d/%d" % [world.race.i, world.m.race.points.size()])
		var g: Array = world.m.race.points[world.race.i]
		draw_set_transform(Vector2.ZERO)
		var q := (Vector2(g[0] * 16 + 8, g[1] * 16 + 4) + world.position).clamp(Vector2(14, 14), Game.view - Vector2(14, 14))
		draw_circle(q, 7 + sin(world.age * 8), Color(GOLD, 0.35)); icon(q - Vector2(8, 8 + 2 * sin(world.age * 6)), "seal_light")
		draw_set_transform(Vector2(floorf(ox / 2), 0))
	if not world.hunt.is_empty():
		var h: int = world.hunt_heat()
		center(38, "%.0f" % ceilf(world.hunt.t), GOLD, 19); center(50, "%d/%d" % [world.hunt.n, world.m.hunt.need])
		center(64, Game.t("hot_%d" % h), Color("8cc8ff").lerp(Color("ff6040"), h / 4.0), 19)
	if world.turm:
		var tu := world.turm; draw_set_transform(Vector2.ZERO); var ty_ := 42.0
		text(Vector2(pad + 5, ty_), "%s %d" % [Game.t("turm_etage"), tu.n()], GOLD); var ix := pad + 4.0
		for k in tu.stand.segen:
			icon(Vector2(ix, 46), Turm.SEGEN[k], 0.7); ix += 14
			if int(tu.stand.segen[k]) > 1: text(Vector2(ix - 5, 60), str(int(tu.stand.segen[k])))
		draw_set_transform(Vector2(floorf(ox / 2), 0))
		if tu.regel != "" and tu.teil < 2: center(20, Game.t("rg_" + tu.regel) + (" %d" % ceilf(tu.uhr) if tu.regel == "eile" and tu.teil == 1 else ""), Color("ffb070"))
		if tu.hinweis != "": draw_rect(Rect2(20, 8, 280, 26), Color(0.06, 0.04, 0.14, 0.88)); center(18, Game.t("sg_" + tu.hinweis), GOLD); center(29, Game.t("sd_" + tu.hinweis))
	if world.replay != "" and world.arena and not world.turm: center(38, "%.1f" % world.replay_t, GOLD, 19)
	if Game.gear("seek") > 0:      # Ring der Schatzsuche
		draw_set_transform(Vector2.ZERO)
		for q in world.secrets_near(130):
			var c: Vector2 = q.position + world.position + Vector2(0, -20 - 2 * sin(world.age * 5))
			for i in 4: draw_line(c, c + Vector2.from_angle(i * PI / 2 + world.age) * (4 + sin(world.age * 6)), Color(1, 0.9, 0.4, 0.9), 1)
		draw_set_transform(Vector2(floorf(ox / 2), 0))
	if world.slow_t > 0: draw_rect(Rect2(120, 6, 80, 4), Color("0c0a18")); draw_rect(Rect2(121, 7, 78 * world.slow_t / Game.weapons.chrono.time, 2), Color("90d8ff"))
	draw_set_transform(Vector2(floorf(ox / 2), oy))
	if world.boss and world.age > 0.3:
		var b = world.boss
		var mx: float = b.max_hp
		center(161, Game.t("b_" + b.id))
		draw_rect(Rect2(69, 164, 182, 8), Color("0c0a18")); draw_rect(Rect2(70, 165, 180, 6), Color("3a2038"))
		draw_rect(Rect2(70, 165, roundf(180 * clampf(ghost_hp / mx, 0, 1)), 6), Color("f8e0a0")); draw_rect(Rect2(70, 165, roundf(180 * clampf(b.hp / mx, 0, 1)), 6), Color("c83048")); draw_rect(Rect2(70, 165, roundf(180 * clampf(b.hp / mx, 0, 1)), 2), Color("f87080"))
		if b is Boss: for i in [1, 2]: draw_rect(Rect2(70 + 60 * i, 165, 1, 6), Color("0c0a18"))
	draw_set_transform(Vector2.ZERO)
	var tg := world.target()
	var g := world.front_gate()
	var tier = world.pet_target() if tg == null and g == "" and world.hunt.is_empty() else null
	if tier and not world.arena and world.player.state == Player.S.MOVE: glyph(tier.position + world.position + Vector2(-5, -28 + sin(world.age * 4)), "interact")
	if (tg or g != "") and not world.arena:
		var p := (tg.position + Vector2(0, -34 if tg.type == "npc" and not tg.key.begins_with("dog") else -26) if tg else world.player.position + Vector2(0, -38)) + world.position
		var kp: Vector2 = world.player.position + world.position      # nicht mitten auf Kael
		if absf(p.x - kp.x) < 16 and p.y > kp.y - 42 and p.y < kp.y + 6: p.y = kp.y - 42
		glyph(p + Vector2(-5, sin(world.age * 4)), "interact")
	draw_set_transform(Vector2(floorf(ox / 2), 0))
	if tip_t > 0:      # unten, damit der Boss frei bleibt; blasser, wenn Kael darunter steht
		var ls := wrapt(Game.t("tip") + ": " + tip, 286)
		var u := 0.35 if world.player.position.y + world.position.y > Game.view.y - 60 else 1.0
		var ty: float = Game.view.y - 25 - ls.size() * 11
		draw_rect(Rect2(10, ty - 10, 300, 5 + ls.size() * 11), Color(0.06, 0.04, 0.14, 0.88 * u))
		for l in ls: center(ty, l, Color(GOLD, maxf(u, 0.7))); ty += 11
	_talkers()
	draw_set_transform(Vector2(floorf(ox / 2), 0))
	if area_t > 0:
		var a := minf(1, area_t) * minf(1, (2.6 - area_t) * 3)
		center(58, Game.t(area), Color(GOLD, a), 19)
		draw_rect(Rect2(120, 63, 80, 1), Color(GOLD, a * 0.7))
	draw_set_transform(Vector2(pad, oy))
	var y := 142.0 if not world.boss else 128.0
	for x in toasts:
		var w := width(x[0]) + 10
		draw_rect(Rect2(6, y - 9, w, 13), Color(0.06, 0.04, 0.12, 0.82 * minf(1, x[1] * 2)))
		text(Vector2(11, y), x[0], Color(INK, minf(1, x[1] * 2)))
		y -= 14
