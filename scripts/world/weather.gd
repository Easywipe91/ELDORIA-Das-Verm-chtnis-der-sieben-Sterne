class_name Weather extends Node2D
## Regen, Blätter, Glühwürmchen und Staub. Nur Stimmung, kein Einfluss auf Treffer.
var world
var rain := 0.0
var t := 0.0
var pts := []

func _init() -> void:
	z_index = 20
	for i in 110: pts.append(Vector3(randf() * 720, randf() * 360, randf()))

func tick(dt: float) -> void:
	t += dt
	var want := 0.0
	if not world.indoor and not world.theme in ["snow", "void"]:
		var h: int = int(Game.s.clock) + int(Game.s.kills) / 40
		want = 1.0 if h % 11 in [3, 4] else 0.0
	rain = move_toward(rain, want, dt * 0.3)
	queue_redraw()

func _draw() -> void:
	position = world.cam.round()
	var c: Vector2 = world.cam
	var vw := Game.view.x + 10
	var vh := Game.view.y + 10
	var n := int(46 * Game.view.x / 320.0)
	if rain > 0:
		for p in pts.slice(0, n):
			var x := fposmod(p.x - t * 60 - c.x * 0.9, vw)
			var y := fposmod(p.y + t * (230 + p.z * 60) - c.y * 0.9, vh)
			draw_line(Vector2(x, y), Vector2(x - 2, y + 7), Color(0.7, 0.8, 1, 0.45 * rain), 1)
	if world.theme == "snow":
		for i in n:
			var p: Vector3 = pts[i]
			var q := Vector2(fposmod(p.x + sin(t + i) * 9 - t * (14 + p.z * 22) - c.x, vw), fposmod(p.y + t * (26 + p.z * 34) - c.y, vh))
			draw_rect(Rect2(q.round(), Vector2.ONE * (1 + int(p.z > 0.6))), Color(1, 1, 1, 0.55 + p.z * 0.4))
		return
	# Asche, Sand, Wolkenfetzen und sichtbarer Wind
	if world.theme in ["ash", "desert"] and not world.indoor:
		var col := Color(1, 0.6, 0.3, 0.8) if world.theme == "ash" else Color(0.95, 0.85, 0.6, 0.55)
		for i in n:
			var p: Vector3 = pts[i]
			var q := Vector2(fposmod(p.x + t * (10 if world.theme == "ash" else 70 + p.z * 60) + sin(t + i) * 6 - c.x, vw), fposmod(p.y - t * (14 + p.z * 16 if world.theme == "ash" else -6.0) - c.y, vh))
			draw_rect(Rect2(q.round(), Vector2(1 if world.theme == "ash" else 3, 1)), col if i % 3 else Color(0.35, 0.3, 0.35, 0.6))
		return
	for z in world.m.get("wind", []) + ([[0, 0, world.size.x, world.size.y, world.gale.x, world.gale.y]] if world.gale != Vector2.ZERO else []):
		var d := Vector2(z[4], z[5])
		for i in int(z[2] * z[3] / 5.0) + 3:
			var p: Vector3 = pts[i % pts.size()]
			var o := Vector2(fposmod(p.x * 3.7 + d.x * t * 2.2, z[2] * 16), fposmod(p.y * 5.3 + d.y * t * 2.2, z[3] * 16)) + Vector2(z[0], z[1]) * 16 - c.round()
			draw_line(o, o + d.normalized() * (7 + p.z * 6), Color(1, 1, 1, 0.4), 1)
	for i in n / 3:
		var p: Vector3 = pts[i]
		var q := Vector2(fposmod(p.x + sin(t * 0.7 + i) * 14 + t * (4 if world.theme != "forest" else 11) - c.x, vw), fposmod(p.y + cos(t * 0.5 + i * 2) * 9 + (t * 9 if world.theme == "forest" and not Game.is_night() else 0.0) - c.y, vh))
		if world.indoor: draw_rect(Rect2(q.round(), Vector2.ONE), Color(0.8, 0.9, 1, 0.3 + 0.2 * sin(t + i)))
		elif Game.is_night() or world.theme in ["mystic", "void"]:
			var a := maxf(0, sin(t * 1.6 + i * 1.7))
			draw_circle(q.round(), 3, Color(0.8, 1, 0.4, a * 0.18) if world.theme != "void" else Color(1, 0.3, 0.6, a * 0.2)); draw_rect(Rect2(q.round(), Vector2.ONE), Color(2, 2, 1, a))
		elif world.theme == "forest" and i % 2 == 0: draw_rect(Rect2(q.round(), Vector2(2, 1 + int(sin(t * 5 + i) > 0))), Color(0.7, 0.8, 0.35, 0.9))
