class_name Weather extends Node2D
## Regen, Blätter, Glühwürmchen und Staub. Nur Stimmung, kein Einfluss auf Treffer.
var world
var rain := 0.0
var t := 0.0
var pts := []

func _init() -> void:
	z_index = 20
	for i in 46: pts.append(Vector3(randf() * 320, randf() * 180, randf()))

func tick(dt: float) -> void:
	t += dt
	var want := 0.0
	if not world.indoor and world.theme != "snow":
		var h: int = int(Game.s.clock) + int(Game.s.kills) / 40
		want = 1.0 if h % 11 in [3, 4] else 0.0
	rain = move_toward(rain, want, dt * 0.3)
	queue_redraw()

func _draw() -> void:
	position = world.cam.round()
	var c: Vector2 = world.cam
	if rain > 0:
		for p in pts:
			var x := fposmod(p.x - t * 60 - c.x * 0.9, 330)
			var y := fposmod(p.y + t * (230 + p.z * 60) - c.y * 0.9, 190)
			draw_line(Vector2(x, y), Vector2(x - 2, y + 7), Color(0.7, 0.8, 1, 0.45 * rain), 1)
	if world.theme == "snow":
		for i in pts.size():
			var p: Vector3 = pts[i]
			var q := Vector2(fposmod(p.x + sin(t + i) * 9 - t * (14 + p.z * 22) - c.x, 330), fposmod(p.y + t * (26 + p.z * 34) - c.y, 190))
			draw_rect(Rect2(q.round(), Vector2.ONE * (1 + int(p.z > 0.6))), Color(1, 1, 1, 0.55 + p.z * 0.4))
		return
	for i in 16:
		var p: Vector3 = pts[i]
		var q := Vector2(fposmod(p.x + sin(t * 0.7 + i) * 14 + t * (4 if world.theme != "forest" else 11) - c.x, 330), fposmod(p.y + cos(t * 0.5 + i * 2) * 9 + (t * 9 if world.theme == "forest" and not Game.is_night() else 0.0) - c.y, 190))
		if world.indoor: draw_rect(Rect2(q.round(), Vector2.ONE), Color(0.8, 0.9, 1, 0.3 + 0.2 * sin(t + i)))
		elif Game.is_night():
			var a := maxf(0, sin(t * 1.6 + i * 1.7))
			draw_circle(q.round(), 3, Color(0.8, 1, 0.4, a * 0.18)); draw_rect(Rect2(q.round(), Vector2.ONE), Color(2, 2, 1, a))
		elif world.theme == "forest" and i < 9: draw_rect(Rect2(q.round(), Vector2(2, 1 + int(sin(t * 5 + i) > 0))), Color(0.7, 0.8, 0.35, 0.9))
