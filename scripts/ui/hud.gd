class_name Hud extends UiBase
var world: World
var toasts := []
var area := ""
var area_t := 0.0
var ghost_hp := 0.0

var tip := ""                # Hilfe im Bosskampf
var tip_t := 0.0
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
	if world.boss: ghost_hp = lerpf(ghost_hp, world.boss.hp, dt * 4)
	queue_redraw()
	for h in parts: h.world = world; h.queue_redraw(); h.modulate.a = move_toward(h.modulate.a, 0.28 if _covers(h.part) else 1.0, dt * 5)

## Liegt unter diesem Teil der Anzeige gerade etwas Wichtiges?
func _covers(k: String) -> bool:
	var pad := maxf(0, floorf((Game.view.x - 460) / 2))
	var r := Rect2(pad, 0, 100 if Game.s.max_hp > 14 else 74, 36) if k == "left" else Rect2(Game.view.x - pad - 44, 0, 44, 36)
	return world.watched.any(func(w): return r.intersects(Rect2(w + world.position - Vector2(8, 18), Vector2(16, 18))))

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
	var s := Game.s
	var ox := Game.view.x - 320
	var oy := Game.view.y - 180
	var pad := maxf(0, floorf((Game.view.x - 460) / 2))   # auf sehr breiten Monitoren zur Mitte rücken
	if Game.set_.fps: text(Vector2(0, Game.view.y - 4), "%d FPS" % Engine.get_frames_per_second(), GOLD, 10, HORIZONTAL_ALIGNMENT_RIGHT, Game.view.x - 4)
	draw_set_transform(Vector2(floorf(ox / 2), 0))
	if world.fire_t > 0 and not world.solved: center(40, "%d" % ceilf(world.fire_t), Color("ff9850"), 19)
	if not world.archery.is_empty(): center(38, "%.1f" % maxf(0, world.archery.t), GOLD, 19); center(50, "%d/%d" % [world.archery.hits, world.m.archery.need])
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
	if world.replay != "" and world.arena: center(38, "%.1f" % world.replay_t, GOLD, 19)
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
		var mx: float = b.max_hp if b is Boss else ceilf(b.d.hp * [0.75, 1.0, 1.35][int(s.diff)])
		center(161, Game.t("b_" + b.id))
		draw_rect(Rect2(69, 164, 182, 8), Color("0c0a18")); draw_rect(Rect2(70, 165, 180, 6), Color("3a2038"))
		draw_rect(Rect2(70, 165, roundf(180 * clampf(ghost_hp / mx, 0, 1)), 6), Color("f8e0a0")); draw_rect(Rect2(70, 165, roundf(180 * clampf(b.hp / mx, 0, 1)), 6), Color("c83048")); draw_rect(Rect2(70, 165, roundf(180 * clampf(b.hp / mx, 0, 1)), 2), Color("f87080"))
		if b is Boss: for i in [1, 2]: draw_rect(Rect2(70 + 60 * i, 165, 1, 6), Color("0c0a18"))
	draw_set_transform(Vector2.ZERO)
	var tg := world.target()
	var g := world.front_gate()
	if (tg or g != "") and not world.arena:
		var p := (tg.position + Vector2(0, -34 if tg.type == "npc" and not tg.key.begins_with("dog") else -26) if tg else world.player.position + Vector2(0, -38)) + world.position
		glyph(p + Vector2(-5, sin(world.age * 4)), "interact")
	draw_set_transform(Vector2(floorf(ox / 2), 0))
	if tip_t > 0:      # unten, damit der Boss frei bleibt; blasser, wenn Kael darunter steht
		var ls := wrapt(Game.t("tip") + ": " + tip, 286)
		var u := 0.35 if world.player.position.y + world.position.y > Game.view.y - 60 else 1.0
		var ty: float = Game.view.y - 25 - ls.size() * 11
		draw_rect(Rect2(10, ty - 10, 300, 5 + ls.size() * 11), Color(0.06, 0.04, 0.14, 0.88 * u))
		for l in ls: center(ty, l, Color(GOLD, maxf(u, 0.7))); ty += 11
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
